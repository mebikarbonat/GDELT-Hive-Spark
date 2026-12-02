"""Figures of the paper (run analysis.py first; reads ./output and ../data/measurements)."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
DATA = HERE.parent / "data" / "measurements"
HIVE, SPARK = "#1f6fb4", "#d9480f"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "savefig.dpi": 300, "savefig.bbox": "tight"})

cell = pd.read_csv(OUT / "per_cell_summary.csv")
q2 = pd.read_csv(OUT / "q2_gap.csv")
fs = json.load(open(OUT / "fronts_sweep.json"))


def lci(T, E, Ts, Es, w):
    return (T / Ts) ** w * (E / Es) ** (1 - w)


# ---------------------------------------------------------------- Query 1 output
q1 = pd.read_csv(DATA / "q1_output.csv")
labels = [f"{n.title()} ({c})" for c, n in zip(q1.actor1_code, q1.actor1_name)]
counts = list(q1.event_count)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.barh(labels[::-1], counts[::-1], color="#5b7fa6")
for y, v in enumerate(counts[::-1]):
    ax.text(v, y, f" {v:,}", va="center", fontsize=8)
ax.set_xlabel("Distinct events (GLOBALEVENTID)")
ax.set_xlim(0, max(counts) * 1.15)
fig.savefig(OUT / "fig_q1_actor_counts.png")
plt.close(fig)

pol = list(q1.polarity_ratio)
order = np.argsort(pol)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.barh([labels[i] for i in order], [pol[i] for i in order],
        color=["#c0392b" if pol[i] < 1 else "#2e8b57" for i in order])
ax.axvline(1, color="0.3", lw=0.8, ls="--")
for y, i in enumerate(order):
    ax.text(pol[i], y, f" {pol[i]:.2f}", va="center", fontsize=8)
ax.set_xlabel(r"Polarity ratio $\phi$ (cooperation / (conflict + 1))")
ax.set_xlim(0, max(pol) * 1.15)
fig.savefig(OUT / "fig_q1_polarity.png")
plt.close(fig)

# ---------------------------------------------------------------- Q2 reversal
fig, axes = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1.15, 1]})
ax = axes[0]
x = np.arange(len(q2))
cols = ["#7a7a7a" if f == "TextFile" else "#3b8bc2" for f in q2["format"]]
ax.bar(x, q2["gap"], color=cols, yerr=[q2["gap"] - q2["lo"], q2["hi"] - q2["gap"]], capsize=3)
ax.axhline(0, color="k", lw=0.8)
ax.set_xticks(x, [f"{c}\n{m}m" + ("" if p < 0.05 else "\n(n.s.)") for c, m, p in zip(q2["config"], q2["hive_mappers"], q2["p"])], fontsize=8)
ax.set_ylabel("Hive − Spark runtime, Q2 (s)")
ax.text(0.01, 0.97, "above 0: Spark faster   below 0: Hive faster", transform=ax.transAxes, fontsize=8, va="top")
ax.set_ylim(-35, 75)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color="#7a7a7a", label="TextFile"), Patch(color="#3b8bc2", label="Parquet")],
          loc="upper right", fontsize=8, frameon=False)
ax.set_title("(a) Q2 cross-engine gap (95% CI; m = Hive mappers)", fontsize=10)

ax = axes[1]
groups = list("ABCDE")
width = 0.13
k = 0
for qi in [1, 2, 3]:
    for eng, col in [("Hive", HIVE), ("Spark", SPARK)]:
        r = []
        for g in groups:
            t1 = cell[(cell["query"] == qi) & (cell.engine == eng) & (cell.config == g + "1")].T_mean.item()
            t2 = cell[(cell["query"] == qi) & (cell.engine == eng) & (cell.config == g + "2")].T_mean.item()
            r.append(t2 / t1)
        ax.bar(np.arange(5) + (k - 2.5) * width, r, width, color=col,
               alpha=[0.35, 1.0, 0.65][qi - 1], label=f"{eng} Q{qi}")
        k += 1
ax.axhline(1, color="k", lw=0.8)
ax.set_xticks(np.arange(5), [f"{g}" for g in groups])
ax.set_xlabel("Layout group (same SQL within group)")
ax.set_ylabel("Runtime ratio Parquet / TextFile")
ax.legend(fontsize=7, ncol=3, frameon=False, loc="upper left")
ax.set_ylim(0, 2.0)
ax.set_title("(b) One-factor format effect", fontsize=10)
fig.tight_layout()
fig.savefig(OUT / "fig_q2_reversal.png")
plt.close(fig)

# ---------------------------------------------------------------- latency-cost plane
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
for qi, ax in zip([1, 2, 3], axes):
    s = cell[cell["query"] == qi]
    front = set(fs["fronts"][str(qi)])
    for _, r in s.iterrows():
        col = HIVE if r.engine == "Hive" else SPARK
        on = r.option in front
        ax.scatter(r.T_mean, r.E_mUSD, s=60 if on else 28, color=col, edgecolor="k" if on else "none",
                   marker="o" if r.config.endswith("1") else "s", zorder=3)
        ax.annotate(r.config, (r.T_mean, r.E_mUSD), xytext=(3, 2), textcoords="offset points", fontsize=7,
                    color=col, fontweight="bold" if on else "normal")
    f = s[s.option.isin(front)].sort_values("T_mean")
    ax.plot(f.T_mean, f.E_mUSD, color="k", lw=1, ls="--", zorder=2)
    ax.set_xscale("log")
    ax.set_yscale("log")
    from matplotlib.ticker import FixedLocator, ScalarFormatter, NullFormatter
    xt = [t for t in [10, 15, 20, 30, 50, 75, 100, 150, 200] if s.T_mean.min() * 0.85 <= t <= s.T_mean.max() * 1.15]
    ax.xaxis.set_major_locator(FixedLocator(xt))
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.xaxis.set_minor_formatter(NullFormatter())
    yt = [t for t in [0.3, 0.5, 1, 2, 5, 10, 20, 30] if s.E_mUSD.min() * 0.8 <= t <= s.E_mUSD.max() * 1.25]
    ax.yaxis.set_major_locator(FixedLocator(yt))
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_xlabel("Mean runtime T (s)")
    ax.set_title(f"Query {qi}", fontsize=10)
axes[0].set_ylabel("Reserved-resource cost E (10$^{-3}$ USD)")
from matplotlib.lines import Line2D
axes[2].legend(handles=[Line2D([], [], marker="o", ls="", color=HIVE, label="Hive"),
                        Line2D([], [], marker="o", ls="", color=SPARK, label="Spark"),
                        Line2D([], [], marker="o", ls="", color="0.4", label="TextFile (…1)"),
                        Line2D([], [], marker="s", ls="", color="0.4", label="Parquet (…2)"),
                        Line2D([], [], color="k", ls="--", label="Pareto front")],
               fontsize=7.5, frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(OUT / "fig_latency_cost.png")
plt.close(fig)

# ---------------------------------------------------------------- LCI vs weight
ws = np.linspace(0, 1, 201)
fig, axes = plt.subplots(1, 3, figsize=(12, 3.6), sharey=False)
for qi, ax in zip([1, 2, 3], axes):
    s = cell[cell["query"] == qi]
    Ts, Es = s.T_mean.min(), s.E_mean.min()
    s = s.assign(L50=lci(s.T_mean, s.E_mean, Ts, Es, 0.5)).sort_values("L50")
    show = list(s.option[:5])
    for o in show:
        r = s[s.option == o].iloc[0]
        col = HIVE if r.engine == "Hive" else SPARK
        ls = "-" if r.config.endswith("2") else ":"
        ax.plot(ws, lci(r.T_mean, r.E_mean, Ts, Es, ws), color=col, ls=ls, lw=1.6, label=o)
    sel = fs["sweep"][str(qi)]
    for i in range(1, len(sel)):
        if sel[i] != sel[i - 1]:
            ax.axvline(i / 100, color="0.5", lw=0.8)
            ax.text(i / 100, ax.get_ylim()[1] if False else 1.02, f" w*={i/100:.2f}", fontsize=8,
                    transform=ax.get_xaxis_transform())
    ax.set_xlabel("w (weight on latency)")
    ax.set_title(f"Query {qi}", fontsize=10, pad=14)
    ax.legend(fontsize=7, frameon=False)
axes[0].set_ylabel("LCI (1 = best observed T and E)")
fig.tight_layout()
fig.savefig(OUT / "fig_lci_weight.png")
plt.close(fig)
print("figures ok")
