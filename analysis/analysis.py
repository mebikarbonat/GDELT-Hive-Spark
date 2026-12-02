"""Analysis behind 'Benchmarking Query Processing in Hive and Spark: Engine-Layout
Interactions and Latency-Cost Trade-offs on Spatio-Temporal Big Data'.

Reads the per-run measurements in ../data/measurements (5 runs per
engine x layout x query) and writes into ./output:
  results.md            - every number quoted in the paper
  per_cell_summary.csv  - per engine/layout/query means, SD, CV, cost, LCI
  q2_gap.csv, sensitivity.csv, loqo.csv, loqo_summary.csv, fronts_sweep.json
Run figures.py afterwards to draw the figures.
"""
import itertools
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "measurements"
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# ---------------------------------------------------------------- pricing
# AWS Fargate, Linux/x86, US East (N. Virginia), per-second rates from the
# public pricing page (accessed Dec 2026): 0.000011244 USD per vCPU-second,
# 0.000001235 USD per GB-second.
P_VCPU_S = 0.000011244
P_GB_S = 0.000001235
KAPPA_BASE = P_VCPU_S / P_GB_S  # GB of memory priced like one vCPU (~9.10)

CONFIGS = ["A1", "A2", "B1", "B2", "C1", "C2", "D1", "D2", "E1", "E2"]
LAYOUT = {
    "A": ("Internal", "none"),
    "B": ("External", "none"),
    "C": ("Internal", "partitioned"),
    "D": ("Internal", "bucketed"),
    "E": ("Internal", "partitioned+bucketed"),
}
FORMAT = {"1": "TextFile", "2": "Parquet"}
# a-priori ordinal structural complexity (used only in the chi sensitivity)
CHI = {"A": 1, "B": 1, "C": 2, "D": 2, "E": 3}
ENGINES = ["Hive", "Spark"]
QUERIES = [1, 2, 3]


def load():
    t = pd.read_csv(DATA / "runtimes.csv").rename(columns={"runtime_s": "T"})
    rv = (pd.read_csv(DATA / "reserved_resources.csv")
          .rename(columns={"mb_seconds": "R", "vcore_seconds": "V"})
          .groupby(["query", "engine", "config", "run"], as_index=False)[["R", "V"]].sum())
    df = t.merge(rv, on=["query", "engine", "config", "run"], validate="one_to_one")
    hc = {(r.query, r.config): dict(stages=r.stages, mappers=r.mappers, reducers=r.reducers,
                                    hdfs_mb=r.hdfs_read_bytes / 1e6)
          for r in pd.read_csv(DATA / "hive_counters.csv").itertuples()}
    sc = {(r.query, r.config): dict(max_exec=r.max_executors, stages=r.stages, tasks=r.tasks)
          for r in pd.read_csv(DATA / "spark_job_counters.csv").itertuples()}
    # footprint (GB) used by the reservation-rate index C_rr = (R+V)/(1000*footprint*T)
    old = {(r.query, r.engine, r.config): dict(chi_old=r.footprint_gb)
           for r in pd.read_csv(DATA / "reservation_rate_index_inputs.csv").itertuples()}
    return df, hc, sc, old


def cost_usd(R_mbs, V_vcs, kappa=KAPPA_BASE):
    """Reserved-resource cost. Memory MB-s -> GB-s, priced at P_GB_S; vCore-s
    priced at kappa * P_GB_S (kappa = vCPU/GB price ratio)."""
    return (R_mbs / 1024.0) * P_GB_S + V_vcs * kappa * P_GB_S


def lci(T, E, Tstar, Estar, w, chi=None, lam=0.0):
    """Latency-Cost Index: weighted geometric mean of normalised latency and
    normalised reserved-resource cost (1 = best observed on both)."""
    val = (T / Tstar) ** w * (E / Estar) ** (1 - w)
    if chi is not None and lam:
        val = val * chi ** lam
    return val


def pareto(points):
    """points: list of (id, T, E); returns ids on the minimisation front."""
    front = []
    for i, ti, ei in points:
        dominated = any((tj <= ti and ej <= ei) and (tj < ti or ej < ei) for j, tj, ej in points if j != i)
        if not dominated:
            front.append(i)
    return front


def anova_two_way(sub, y="logT"):
    """Balanced two-way ANOVA (engine x config) with replication."""
    a_lv = sub["engine"].unique()
    b_lv = sub["config"].unique()
    n = sub.groupby(["engine", "config"]).size().iloc[0]
    gm = sub[y].mean()
    ma = sub.groupby("engine")[y].mean()
    mb = sub.groupby("config")[y].mean()
    mab = sub.groupby(["engine", "config"])[y].mean()
    ss_a = len(b_lv) * n * ((ma - gm) ** 2).sum()
    ss_b = len(a_lv) * n * ((mb - gm) ** 2).sum()
    ss_ab = n * sum((mab[(i, j)] - ma[i] - mb[j] + gm) ** 2 for i in a_lv for j in b_lv)
    ss_e = sum(((g[y] - g[y].mean()) ** 2).sum() for _, g in sub.groupby(["engine", "config"]))
    df_a, df_b = len(a_lv) - 1, len(b_lv) - 1
    df_ab, df_e = df_a * df_b, len(sub) - len(a_lv) * len(b_lv)
    ms_e = ss_e / df_e
    out = {}
    for name, ss, d in [("engine", ss_a, df_a), ("layout", ss_b, df_b), ("engine x layout", ss_ab, df_ab)]:
        F = (ss / d) / ms_e
        out[name] = dict(F=F, df=(d, df_e), p=stats.f.sf(F, d, df_e), partial_eta2=ss / (ss + ss_e),
                         share=ss / (ss_a + ss_b + ss_ab + ss_e))
    out["residual_share"] = ss_e / (ss_a + ss_b + ss_ab + ss_e)
    return out


def at(cell, q, e, c):
    m = (cell['query'] == q) & (cell['engine'] == e) & (cell['config'] == c)
    return cell[m].iloc[0]


def main():
    df, hc, sc, old = load()
    df["E"] = cost_usd(df["R"], df["V"])
    df["logT"] = np.log(df["T"])
    md = []
    P = md.append

    # ------------------------------------------------ per-cell summary
    g = df.groupby(["query", "engine", "config"])
    cell = g.agg(T_mean=("T", "mean"), T_sd=("T", "std"), T_median=("T", "median"),
                 R_mean=("R", "mean"), V_mean=("V", "mean"), E_mean=("E", "mean")).reset_index()
    cell["T_cv"] = cell["T_sd"] / cell["T_mean"]
    cell["T_mean_runs2to5"] = g.apply(lambda x: x.loc[x.run > 1, "T"].mean()).values
    cell["avg_res_GB"] = cell["R_mean"] / cell["T_mean"] / 1024
    cell["avg_res_vcores"] = cell["V_mean"] / cell["T_mean"]
    cell["E_mUSD"] = cell["E_mean"] * 1000
    cell["option"] = cell["engine"].str[0] + "-" + cell["config"]
    cell["chi"] = cell["config"].str[0].map(CHI)
    cell["chi_old"] = [old[(q, e, c)]["chi_old"] for q, e, c in zip(cell["query"], cell["engine"], cell["config"])]
    cell.to_csv(OUT / "per_cell_summary.csv", index=False)

    P("# Revision analysis results\n")
    P(f"Price ratio kappa (vCPU-s / GB-s, AWS Fargate US-East Linux/x86): {KAPPA_BASE:.3f}\n")
    P("## 1. Run-to-run variability (5 runs)\n")
    P(f"- Median CV of runtime across all 60 cells: {cell['T_cv'].median():.3f}; max {cell['T_cv'].max():.3f} "
      f"({cell.loc[cell['T_cv'].idxmax(), ['option', 'query']].tolist()})")
    P(f"- Cells with CV > 0.10: {int((cell['T_cv'] > 0.10).sum())} of 60")
    rel = (cell["T_mean_runs2to5"] / cell["T_mean"] - 1).abs()
    P(f"- Excluding run 1 changes cell means by median {rel.median()*100:.1f}% (max {rel.max()*100:.1f}%)")
    # ranking robustness to dropping run 1
    taus = []
    for q in QUERIES:
        s = cell[cell["query"] == q]
        taus.append(stats.kendalltau(s["T_mean"], s["T_mean_runs2to5"]).statistic)
    P(f"- Kendall tau between option rankings with/without run 1 (Q1,Q2,Q3): {', '.join(f'{x:.3f}' for x in taus)}\n")

    # check means reproduce the published figure values
    P("## 2. Check against published values\n")
    chk = cell[["query", "option", "T_mean", "R_mean", "V_mean"]].copy()
    P("Means recomputed from the 5 runs (should equal Fig. 12 / CIA sheet):\n")
    P(chk.round(2).to_markdown(index=False))
    P("")

    # ------------------------------------------------ C_rr diagnosis
    P("## 3. Diagnosis of the reservation-rate index C_rr\n")
    cell["oldCI_recomputed"] = (cell["R_mean"] + cell["V_mean"]) / (1000 * cell["chi_old"] * cell["T_mean"])
    cell["old_CI"] = cell["oldCI_recomputed"]
    P(f"- chi used in the original index = file size in GB (Hive) / allocated memory in GB (Spark).")
    sp = stats.spearmanr(cell["oldCI_recomputed"], cell["avg_res_GB"] / cell["chi_old"]).statistic
    P(f"- Spearman(C_rr, average reserved GB / chi) = {sp:.4f}  -> the index is an average reservation rate; duration cancels.")
    P(f"- Spearman(C_rr, mean runtime) = {stats.spearmanr(cell['oldCI_recomputed'], cell['T_mean']).statistic:.3f}")
    # unit dependence: switch MB->GB
    alt = (cell["R_mean"] / 1024 + cell["V_mean"]) / (1000 * cell["chi_old"] * cell["T_mean"])
    taus_unit = [stats.kendalltau(cell.loc[cell['query'] == q, 'oldCI_recomputed'], alt[cell['query'] == q]).statistic for q in QUERIES]
    P(f"- Kendall tau of C_rr ranking when memory is expressed in GB-s instead of MB-s (Q1..Q3): "
      f"{', '.join(f'{x:.3f}' for x in taus_unit)}\n")

    # ------------------------------------------------ ANOVA
    P("## 4. Engine x layout two-way ANOVA on log runtime (5 runs per cell)\n")
    an_all = {}
    for q in QUERIES:
        a = anova_two_way(df[df["query"] == q])
        an_all[q] = a
        P(f"Q{q}: " + "; ".join(
            f"{k}: F{v['df']}={v['F']:.1f}, p={v['p']:.2g}, partial eta2={v['partial_eta2']:.3f}, SS share={v['share']*100:.1f}%"
            for k, v in a.items() if k != "residual_share") + f"; residual {a['residual_share']*100:.1f}%")
    # same-query subset: A/B only (identical SQL across configs)
    P("\nSame-SQL subset (A1,A2,B1,B2 only; identical query text across layouts):")
    for q in QUERIES:
        a = anova_two_way(df[(df["query"] == q) & df["config"].isin(["A1", "A2", "B1", "B2"])])
        P(f"Q{q}: " + "; ".join(f"{k}: SS share={v['share']*100:.1f}%, p={v['p']:.2g}" for k, v in a.items() if k != "residual_share"))
    P("")

    # ------------------------------------------------ Q2 reversal decomposition
    P("## 5. Query 2 cross-engine gap (Hive - Spark), mean of 5 runs, Welch 95% CI\n")
    q2rows = []
    for c in CONFIGS:
        h = df[(df["query"] == 2) & (df.engine == "Hive") & (df.config == c)]["T"].values
        s = df[(df["query"] == 2) & (df.engine == "Spark") & (df.config == c)]["T"].values
        d = h.mean() - s.mean()
        se = math.sqrt(h.var(ddof=1) / 5 + s.var(ddof=1) / 5)
        dof = se ** 4 / ((h.var(ddof=1) / 5) ** 2 / 4 + (s.var(ddof=1) / 5) ** 2 / 4)
        tcrit = stats.t.ppf(0.975, dof)
        p = stats.ttest_ind(h, s, equal_var=False).pvalue
        q2rows.append(dict(config=c, format=FORMAT[c[1]], layout=LAYOUT[c[0]][1], table=LAYOUT[c[0]][0],
                           hive=h.mean(), spark=s.mean(), gap=d, lo=d - tcrit * se, hi=d + tcrit * se, p=p,
                           hive_mappers=hc[(2, c)]["mappers"], hive_hdfs_mb=hc[(2, c)]["hdfs_mb"],
                           spark_tasks=sc[(2, c)]["tasks"],
                           hive_R=at(cell, 2, 'Hive', c)['R_mean'],
                           spark_R=at(cell, 2, 'Spark', c)['R_mean']))
    q2 = pd.DataFrame(q2rows)
    P(q2.round(3).to_markdown(index=False))
    # same for Q1/Q3 (sign only)
    for q in [1, 3]:
        signs = []
        for c in CONFIGS:
            h = at(cell, q, 'Hive', c)['T_mean']
            s = at(cell, q, 'Spark', c)['T_mean']
            signs.append(f"{c}:{h - s:+.1f}")
        P(f"\nQ{q} gap Hive-Spark: " + ", ".join(signs))
    # format effect within each engine & group (one-factor change, identical SQL)
    P("\nOne-factor format effect (Parquet vs TextFile, same layout group, same SQL), runtime ratio P/T:")
    for q in QUERIES:
        parts = []
        for e in ENGINES:
            for grp in "ABCDE":
                t1 = at(cell, q, e, grp + '1')['T_mean']
                t2 = at(cell, q, e, grp + '2')['T_mean']
                parts.append(f"{e[0]}-{grp}:{t2 / t1:.2f}")
        P(f"Q{q}: " + ", ".join(parts))
    P("\nHive mappers / HDFS MB per query (A1,A2,C1,C2,D1,D2,E1,E2):")
    for q in QUERIES:
        P(f"Q{q}: " + ", ".join(f"{c}:{hc[(q, c)]['mappers']}m/{hc[(q, c)]['hdfs_mb']:.1f}MB" for c in CONFIGS))
    P("")

    # ------------------------------------------------ cross-engine resource ratios
    P("## 6. Spark/Hive reserved-resource ratios (mean MB-s, vCore-s, cost)\n")
    for q in QUERIES:
        parts = []
        for c in CONFIGS:
            h = at(cell, q, 'Hive', c)
            s = at(cell, q, 'Spark', c)
            parts.append(f"{c}: mem {s.R_mean / h.R_mean:.2f}x, vc {s.V_mean / h.V_mean:.2f}x, cost {s.E_mean / h.E_mean:.2f}x")
        P(f"Q{q}: " + "; ".join(parts))
    P("")

    # ------------------------------------------------ LCI, Pareto, weight sweep
    P("## 7. Latency-Cost Index (LCI)\n")
    star = cell.groupby("query").agg(Tstar=("T_mean", "min"), Estar=("E_mean", "min"))
    cell = cell.join(star, on="query")
    cell["LCI50"] = lci(cell.T_mean, cell.E_mean, cell.Tstar, cell.Estar, 0.5)
    fronts = {}
    for q in QUERIES:
        s = cell[cell["query"] == q]
        fronts[q] = pareto(list(zip(s.option, s.T_mean, s.E_mean)))
        P(f"Q{q} Pareto front (T, cost mUSD): " + ", ".join(
            f"{o} ({s.set_index('option').loc[o, 'T_mean']:.1f}s, {s.set_index('option').loc[o, 'E_mUSD']:.3f})" for o in sorted(fronts[q], key=lambda o: s.set_index('option').loc[o, 'T_mean'])))
    P("")
    P("Per-option table (T mean, cost mUSD, LCI w=0.5, C_rr):")
    for q in QUERIES:
        s = cell[cell["query"] == q].sort_values("LCI50")
        P(f"\nQ{q}")
        P(s[["option", "T_mean", "T_sd", "R_mean", "V_mean", "E_mUSD", "avg_res_GB", "avg_res_vcores", "LCI50", "old_CI"]].round(3).to_markdown(index=False))

    ws_grid = np.round(np.linspace(0, 1, 101), 2)
    sweep = {}
    P("\nWeight sweep (w = weight on latency): selected option and switch points")
    for q in QUERIES:
        s = cell[cell["query"] == q]
        sel = [s.option.values[np.argmin(lci(s.T_mean.values, s.E_mean.values, s.Tstar.values, s.Estar.values, w))] for w in ws_grid]
        sweep[q] = sel
        segs = []
        start = 0
        for i in range(1, len(sel) + 1):
            if i == len(sel) or sel[i] != sel[start]:
                segs.append(f"w in [{ws_grid[start]:.2f},{ws_grid[i - 1]:.2f}] -> {sel[start]}")
                start = i
        P(f"Q{q}: " + "; ".join(segs))
    P("")

    # ------------------------------------------------ sensitivity
    P("## 8. Sensitivity of LCI rankings (Kendall tau vs baseline kappa=9.10, lambda=0)\n")
    kappas = [1, 2, 4, KAPPA_BASE, 16, 32]
    lams = [0, 0.5, 1.0]
    sens = []
    for q in QUERIES:
        base_s = df[df["query"] == q]
        for w in [0.25, 0.5, 0.75]:
            s0 = cell[cell["query"] == q]
            base = lci(s0.T_mean, s0.E_mean, s0.Tstar, s0.Estar, w)
            for kappa in kappas:
                E_k = cost_usd(s0.R_mean, s0.V_mean, kappa)
                for lam in lams:
                    v = lci(s0.T_mean, E_k, s0.T_mean.min(), E_k.min(), w, s0.chi, lam)
                    tau = stats.kendalltau(base, v).statistic
                    top = s0.option.values[np.argmin(v.values)]
                    sens.append(dict(query=q, w=w, kappa=round(kappa, 2), lam=lam, tau=tau, top=top,
                                     top_on_front=top in fronts[q]))
    sens = pd.DataFrame(sens)
    P(f"- min Kendall tau over all (q, w, kappa, lambda): {sens.tau.min():.3f}; median {sens.tau.median():.3f}")
    P(f"- min tau with lambda=0 (kappa varied only): {sens[sens.lam == 0].tau.min():.3f}")
    for q in QUERIES:
        for w in [0.25, 0.5, 0.75]:
            ss = sens[(sens["query"] == q) & (sens.w == w)]
            P(f"- Q{q} w={w}: top choices across kappa x lambda grid: {dict(ss.top.value_counts())}; "
              f"min tau {ss.tau.min():.3f}")
    P(f"- Top choice is Pareto-optimal (base T,E) in {sens.top_on_front.mean()*100:.0f}% of grid cells "
      f"(lambda>0 can move the choice off the T-E front by design).")
    P(f"- with lambda=0: {sens[sens.lam == 0].top_on_front.mean()*100:.0f}%\n")

    # bootstrap over runs
    P("## 9. Bootstrap over runs (2000 resamples of the 5 runs per cell), w=0.5\n")
    rng = np.random.default_rng(20261202)
    boot_top = {q: {} for q in QUERIES}
    for q in QUERIES:
        sub = df[df["query"] == q]
        groups = {o: gdf for o, gdf in sub.assign(option=sub.engine.str[0] + "-" + sub.config).groupby("option")}
        opts = sorted(groups)
        for _ in range(2000):
            Tm, Em = [], []
            for o in opts:
                idx = rng.integers(0, 5, 5)
                gg = groups[o].iloc[idx]
                Tm.append(gg["T"].mean())
                Em.append(gg["E"].mean())
            Tm, Em = np.array(Tm), np.array(Em)
            v = lci(Tm, Em, Tm.min(), Em.min(), 0.5)
            o = opts[int(np.argmin(v))]
            boot_top[q][o] = boot_top[q].get(o, 0) + 1
        P(f"Q{q}: " + ", ".join(f"{o}: {n / 20:.1f}%" for o, n in sorted(boot_top[q].items(), key=lambda x: -x[1])))
    P("")

    # ------------------------------------------------ leave-one-query-out
    P("## 10. Leave-one-query-out transfer test\n")
    P("Select on two queries (geometric mean of the rule's score), evaluate on held-out query.")
    P("Regret = held-out value of the selected option / best held-out value (1.00 = optimal).\n")

    def run_loqo(options_filter, label):
        rules = {"LCI w=0.25": 0.25, "LCI w=0.50": 0.5, "LCI w=0.75": 0.75,
                 "latency only (w=1)": 1.0, "cost only (w=0)": 0.0, "reservation-rate C_rr (min)": "old",
                 "Spark + fastest layout": "spark"}
        out = []
        for held in QUERIES:
            train = [q for q in QUERIES if q != held]
            s_all = cell[cell.config.isin(options_filter)]
            opts = sorted(s_all.option.unique())
            for name, w in rules.items():
                score = {}
                for o in opts:
                    vals = []
                    for q in train:
                        s = s_all[s_all["query"] == q]
                        r = s[s.option == o].iloc[0]
                        if w == "old":
                            vals.append(r.oldCI_recomputed)
                        elif w == "spark":
                            vals.append(r.T_mean if r.engine == "Spark" else np.inf)
                        else:
                            vals.append(lci(r.T_mean, r.E_mean, s.T_mean.min(), s.E_mean.min(), w))
                    score[o] = float(np.exp(np.mean(np.log(vals))))
                pick = min(score, key=score.get)
                h = s_all[s_all["query"] == held]
                r = h[h.option == pick].iloc[0]
                out.append(dict(space=label, held_out=f"Q{held}", rule=name, pick=pick,
                                regret_T=r.T_mean / h.T_mean.min(), regret_E=r.E_mean / h.E_mean.min(),
                                regret_LCI50=lci(r.T_mean, r.E_mean, h.T_mean.min(), h.E_mean.min(), 0.5) /
                                lci(h.T_mean, h.E_mean, h.T_mean.min(), h.E_mean.min(), 0.5).min(),
                                on_front=pick in pareto(list(zip(h.option, h.T_mean, h.E_mean)))))
        return pd.DataFrame(out)

    lo_all = run_loqo(CONFIGS, "all 20 options")
    lo_ab = run_loqo(["A1", "A2", "B1", "B2"], "same-SQL (A/B, 8 options)")
    lo = pd.concat([lo_all, lo_ab])
    lo.to_csv(OUT / "loqo.csv", index=False)
    P(lo.round(3).to_markdown(index=False))
    summ = lo.groupby(["space", "rule"]).agg(mean_regret_T=("regret_T", "mean"), mean_regret_E=("regret_E", "mean"),
                                              max_regret_T=("regret_T", "max"), max_regret_E=("regret_E", "max"),
                                              mean_regret_LCI50=("regret_LCI50", "mean"),
                                              on_front=("on_front", "mean")).reset_index()
    P("\nSummary:")
    P(summ.round(3).to_markdown(index=False))
    summ.to_csv(OUT / "loqo_summary.csv", index=False)

    (OUT / "results.md").write_text("\n".join(md), encoding="utf-8")
    cell.to_csv(OUT / "per_cell_summary.csv", index=False)
    q2.to_csv(OUT / "q2_gap.csv", index=False)
    sens.to_csv(OUT / "sensitivity.csv", index=False)
    json.dump({"fronts": fronts, "sweep": {str(k): v for k, v in sweep.items()}}, open(OUT / "fronts_sweep.json", "w"))
    print("ok")


if __name__ == "__main__":
    main()
