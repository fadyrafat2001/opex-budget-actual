"""Opex budget vs actual by department, account and month, from Synthetic_Inputs.xlsx.

Budget and actual are summed separately and then compared, so budget rows are never repeated by a join.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["svg.hashsalt"] = "fixed"
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
SRC = ROOT / "Synthetic_Inputs.xlsx"
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)
BLUE, ORANGE, GREY = "#1f4e79", "#e08a1e", "#9aa5b1"


def clean(ax, title, ylabel=""):
    ax.set_title(title, loc="left", fontsize=11, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(IMG / name, format="svg")
    plt.close(fig)


b = pd.read_excel(SRC, sheet_name="FactBudget")
a = pd.read_excel(SRC, sheet_name="FactActual")
assert len(b) == 27 and len(a) == 54 and a.Entry_ID.is_unique
assert b.Budget_EGP.sum() == 351000 and abs(a.Actual_EGP.sum() - 361890) < 0.01


def cmp(cols):
    x = b.groupby(cols).Budget_EGP.sum().to_frame().join(a.groupby(cols).Actual_EGP.sum(), how="outer").fillna(0)
    x["Variance_EGP"] = x.Actual_EGP - x.Budget_EGP  # positive = overspend
    x["Variance_Pct"] = x.Variance_EGP / x.Budget_EGP * 100
    return x.round(2)


print(f"Budget {b.Budget_EGP.sum():,.0f} | actual {a.Actual_EGP.sum():,.0f} | variance {a.Actual_EGP.sum()-b.Budget_EGP.sum():,.0f}")
for name, cols in [("month", ["Month"]), ("department", ["Department"]), ("account", ["Account"]), ("department_account", ["Department", "Account"])]:
    x = cmp(cols); print("\n", x.to_string()); x.to_csv(ROOT / f"variance_by_{name}.csv")
assert abs(cmp(["Department"]).Variance_EGP.sum() - 10890) < 0.01

da = cmp(["Department", "Account"]).Variance_EGP.sort_values()
fig, ax = plt.subplots(figsize=(8, 4.6))
labels = [f"{d} / {c}" for d, c in da.index]
ax.barh(labels, da.values, color=[ORANGE if v > 0 else BLUE for v in da.values])
ax.axvline(0, color="black", lw=0.8)
clean(ax, "Variance by department and account (EGP, positive = overspend)")
save(fig, "variance_dept_account.svg")

m = cmp(["Month"])
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
x = range(len(m))
ax[0].bar([i - 0.2 for i in x], m.Budget_EGP, 0.4, label="Budget", color=GREY)
ax[0].bar([i + 0.2 for i in x], m.Actual_EGP, 0.4, label="Actual", color=BLUE)
ax[0].set_xticks(list(x), m.index); ax[0].legend(frameon=False, loc="upper left", ncols=2); ax[0].set_ylim(0, 160000); clean(ax[0], "Budget vs actual by month (EGP)")
d = cmp(["Department"])
ax[1].bar(d.index, d.Variance_EGP, color=[ORANGE if v > 0 else BLUE for v in d.Variance_EGP])
for i, v in enumerate(d.Variance_EGP):
    ax[1].text(i, v, f"{v:,.0f}", ha="center", va="bottom" if v >= 0 else "top", fontsize=9)
ax[1].axhline(0, color="black", lw=0.8); clean(ax[1], "Variance by department (EGP)")
save(fig, "budget_vs_actual.svg")
print("\nAll checks passed.")
