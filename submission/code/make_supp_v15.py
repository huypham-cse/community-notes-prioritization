"""Supplementary S10.10: refit intervals, display-delay bins, subtraction variants and temporal hold-out on displayed notes.
Reads saved results only. Usage: python make_supp_v15.py"""
import json
from common import RES

J = lambda n: json.loads((RES / n).read_text())
b, rf, tp = J("benefit.json"), J("benefit_refit.json"), J("benefit_temporal.json")
S = rf["summary"]; L = []; w = L.append
ci = lambda v, d=1: ("[%.*f, %.*f]" % (d, 100 * v[0], d, 100 * v[1])).replace("[-0.0,", "[0.0,").replace("[-0,", "[0,")
REM, FIN, CONV, POIS, TWO = "Predicted remaining", "Predicted final size", "Final size minus observed", "Poisson final size minus observed", "Age + last hour (remaining)"

w(r"\subsection{Displayed notes: refit intervals, display delay, subtraction variants and a temporal hold-out}")
w(r"\emph{Refit intervals.} The intervals of S10.9 resample posts with scores fixed. Here each of %d replicates resamples the never-displayed training posts with fresh review ages, refits every ranking model, and resamples the displayed posts; intervals are 2.5th--97.5th percentiles. Point estimates are those of S10.9 (three age draws, scores averaged). The reuse cost is positive in every replicate at every budget." % rf["n_boot"])
w(r"\begin{center}\small\begin{tabular}{@{}lrrrr@{}}\toprule Budget & 2\% & 5\% & 10\% & 20\%\\\midrule")
row = lambda lab, f: w(lab + " & " + " & ".join(f(q) for q in ("0.02", "0.05", "0.1", "0.2")) + r"\\")
R = lambda q: b["budgets"][q]["rules"]
row("Reuse cost (points)", lambda q: "%.1f %s" % (100 * (R(q)[REM]["oracle_share"] - R(q)[FIN]["oracle_share"]), ci(S[q]["reuse_cost"])))
row(r"More averted reposts per reviewed post (\%)", lambda q: "%.0f %s" % (100 * (R(q)[REM]["averted_per_post"] / R(q)[FIN]["averted_per_post"] - 1), ci(S[q]["relative_gain_averted"], 0)))
row(r"Share recovered by subtraction, same forecast (\%)", lambda q: "%.0f %s" % (100 * (R(q)[CONV]["oracle_share"] - R(q)[FIN]["oracle_share"]) / (R(q)[REM]["oracle_share"] - R(q)[FIN]["oracle_share"]), ci(S[q]["recovered_share"], 0)))
row(r"Share recovered, Poisson-loss forecast (\%)", lambda q: "%.0f %s" % (100 * (R(q)[POIS]["oracle_share"] - R(q)[FIN]["oracle_share"]) / (R(q)[REM]["oracle_share"] - R(q)[FIN]["oracle_share"]), ci(S[q]["recovered_share_poisson"], 0)))
row("Input gain, ten against two inputs (points)", lambda q: "%.1f %s" % (100 * (R(q)[REM]["oracle_share"] - R(q)[TWO]["oracle_share"]), ci(S[q]["feature_gap"])))
w(r"\bottomrule\end{tabular}\end{center}")
w(r"\emph{Subtraction variants.} The main text subtracts observed reposts from the same log-target final-size forecast that is being reused. Subtracting from a separately fitted Poisson-loss forecast gives similar point estimates but is less stable under refitting: it recovers less than half of the reuse cost in %.0f\%% of replicates at a 10\%% budget, against a minimum of %.0f\%% for the same-forecast variant." % (100 * S["0.1"]["recovered_share_poisson_below_half"], 100 * S["0.1"]["recovered_share_min"]))
g3 = S["groups"]
w(r"By display time at a 10\%% budget, refit intervals for the reuse cost are %s points for notes shown within 6 hours, %s at 6--12 hours and %s after 12 hours; the input gain intervals are %s, %s and %s." % tuple([ci(g["reuse_cost"]) for g in g3] + [ci(g["feature_gap"]) for g in g3]))
w(r"\emph{Display-delay bins} (10\% budget inside each bin). Observed share is the median of reposts received by the display time over the counterfactual 36-hour total. The error-to-remaining ratio is the median of $|\hat V-V|/\max(R,1)$ on a held-out half of never-displayed posts reviewed at ages in the bin, for the same forecast and for the Poisson-loss forecast.")
w(r"\begin{center}\small\begin{tabular}{@{}lrrrrrrlrr@{}}\toprule Shown after & Posts & Observed & $\hat R$ & $\hat V$ & $\hat V-N$ & Poisson & Reuse cost & Ratio & Ratio\\ (h) & & share & & & & $\hat V-N$ & [refit interval] & & (Poisson)\\\midrule")
for d, g in zip(b["display_fine_bins_10pct"], S["fine"]):
    lab = "%d--%d" % (d["lo"], d["hi"]) if d["hi"] < 37 else r"$\geq$%d" % d["lo"]
    w("%s & %s & %.0f\\%% & %.1f & %.1f & %.1f & %.1f & %.1f %s & %.2f & %.2f\\\\" % (lab, f"{d['n']:,}", 100 * d["observed_share_median"], 100 * d[REM], 100 * d[FIN], 100 * d[CONV], 100 * d[POIS],
                                                                              100 * (d[REM] - d[FIN]), ci(g["reuse_cost"]), d["error_to_remaining"], d["error_to_remaining_poisson"]))
w(r"\bottomrule\end{tabular}\end{center}")
w(r"The reuse cost rises with every later bin. Subtraction closes the gap in every bin up to 24 hours and stops doing so afterwards, in the bin where the error-to-remaining ratio is highest; the Poisson-loss forecast, whose ratio there exceeds 2, recovers nothing. The first bin holds few posts and its interval is wide.")
v = tp["values"]; t10 = v["0.1"]; tl = v["groups"][2]
w(r"\emph{Temporal hold-out.} Ranking models are trained only on the %s never-displayed posts created before the panel's median creation time and evaluated on the %s notes displayed on posts created after it (five age draws). At a 10\%% budget: predicted remaining %.1f, predicted final size %.1f, final size minus observed %.1f, two inputs %.1f, last-hour reposts %.1f. For notes shown after 12 hours: %.1f, %.1f, %.1f, %.1f and %.1f." % (
    f"{tp['n_train']:,}", f"{tp['n_test']:,}", *[100 * t10[k] for k in ("rem", "fin", "conv", "two", "last")], *[100 * tl[k] for k in ("rem", "fin", "conv", "two", "last")]))
(RES.parent / "paper" / "supp_v15.tex").write_text("\n".join(L).replace("\n\\emph{", "\n\n\\emph{").replace("\nBy display time", "\n\nBy display time") + "\n", encoding="utf-8")
print("\n".join(L))
