"""v14 Table 1: rules scored by estimated note benefit (real displays; all, displayed < 6 h, >= 12 h) beside the
remaining-spread benchmarks (X never displayed, Twitter, Weibo; values read from the v13 table so they stay identical).
Usage: python make_table1_v14.py"""
import json, re
from common import RES

PAPER = RES.parent / "paper"
old = (RES.parent.parent / "v13-reframe" / "paper" / "table_opportunity.tex").read_text(encoding="utf-8")
bench = {}
for line in old.splitlines():
    m = re.match(r"^(.*?) & ([\d.\\{}a-z]+) & ([\d.\\{}a-z]+) & ([\d.\\{}a-z]+)\\\\$", line.strip())
    if m and not m.group(1).startswith(("Rule", " ")):
        bench[m.group(1).strip()] = [re.sub(r"\\textbf\{(.*)\}", r"\1", v) for v in m.group(2, 3, 4)]
b = json.loads((RES / "benefit.json").read_text())
st = b["display_age_strata_10pct"]; al = b["budgets"]["0.1"]["rules"]
rows = [("Reposts so far $N$", "Reposts so far", "Reposts so far $N$"),
        ("Predicted final size $\\Vhat$", "Predicted final size", "Predicted final size $\\Vhat$"),
        ("Final size minus observed $\\Vhat-N$", "Final size minus observed", "Converted final size $\\Vhat-N$"),
        ("Last-hour reposts", "Last-hour reposts", "Recent reposts"),
        ("Age + last hour $\\Rtwo$", "Age + last hour (remaining)", "Age + recent reposts $\\Rtwo$"),
        ("Full remaining forecast $\\Rhat$", "Predicted remaining", "Full remaining forecast $\\Rhat$")]
for _, _, k in rows:
    assert k in bench, k
cols = [[100 * al[r]["oracle_share"] for _, r, _ in rows], [100 * st["display < 6 h"][r] for _, r, _ in rows], [100 * st["display >= 12 h"][r] for _, r, _ in rows]]
cols += [[float(bench[k][j]) for _, _, k in rows] for j in range(3)]
best = [max(c) for c in cols]
L = [r"\begin{tabular}{@{}lrrr|rrr@{}}", r"\toprule",
     r" & \multicolumn{3}{c|}{Averted reposts, real displays} & \multicolumn{3}{c}{Remaining spread} \\",
     r"Rule at review time & All & $<$6\,h & $\geq$12\,h & X & Twitter & Weibo\\",
     f" & {b['n_posts']:,} & {st['display < 6 h']['n']:,} & {st['display >= 12 h']['n']:,} & 193,938 & 575 & 2,313\\\\", r"\midrule"]
for i, (lab, _, _) in enumerate(rows):
    L.append(lab + " & " + " & ".join((r"\textbf{%.1f}" if abs(c[i] - bm) < 1e-9 else "%.1f") % c[i] for c, bm in zip(cols, best)) + r"\\")
L += [r"\bottomrule", r"\end{tabular}"]
(PAPER / "table_opportunity.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
