"""v13 Figure 2. (a) share of a final-size forecast's shortfall that subtracting observed reposts recovers, against the
error-to-remaining ratio: injected-error cells (10% budget, four error structures) and observed forecasts (stars,
conversion share of the target gap); (b) queue value by capacity (unchanged from v10). Reads saved results only."""
import json, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
from common import ART, RES

sys.path.insert(0, str(ART / "code"))
from paperfig import apply_style, BLUE, ORANGE, AQUA, YELLOW, VIOLET, GRAY

ROOT = ART.parents[2]
CONV = ART / "results/research-v10/converted-terminal/summary.json"
QUEUE = ART / "results/research-v6/queue-features/summary.json"
XR2 = ROOT / "revision-work/x-r2-run/results/x_main_age_velocity.json"
LIGHT = tuple(.55 + .45 * c for c in matplotlib.colors.to_rgb(BLUE))
DARK = "#222222"


def main():
    c = json.loads(CONV.read_text()); q = json.loads(QUEUE.read_text()); x = json.loads(XR2.read_text())
    cr = json.loads((RES / "cascade_refit.json").read_text()); xr = json.loads((RES / "x_refit.json").read_text())
    apply_style()
    fig, ax = plt.subplots(1, 2, figsize=(3.35, 2.0), gridspec_kw={"wspace": .47})
    # (a) when does subtraction suffice: injected-error cells (four error structures) and observed forecasts
    marks = {"iid": ("o", GRAY), "remaining": ("s", AQUA), "agescaled": ("^", VIOLET), "shrink": ("v", ORANGE)}
    for st, (mk, col) in marks.items():
        z = json.loads((RES / ("diag_synth.json" if st == "iid" else f"diag_synth_{st}.json")).read_text())["cells"]
        z = [e for e in z if e["budget"] == 0.1]
        ax[0].scatter([e["ratio"] for e in z], [100 * e["recovery"] for e in z], s=3, marker=mk, color=col, alpha=.55, lw=0,
                      label={"iid": "i.i.d.", "remaining": "unseen part", "agescaled": "age-scaled", "shrink": "shrinkage"}[st])
    ob = [e for e in json.loads((RES / "observed_forecasts.json").read_text())["cells"] if e["budget"] == 0.1]
    ax[0].scatter([e["ratio"] for e in ob], [100 * e["recovery"] for e in ob], s=20, marker="*", color=BLUE, zorder=5, lw=0, label="real forecasts")
    ax[0].axvspan(1e-3, .25, color=AQUA, alpha=.08, lw=0); ax[0].axvspan(1, 1e3, color=ORANGE, alpha=.08, lw=0)
    ax[0].set_xscale("log"); ax[0].set_xlim(.02, 20); ax[0].set_ylim(-80, 105); ax[0].axhline(0, color=GRAY, lw=.6)
    ax[0].set_xlabel("Error-to-remaining ratio"); ax[0].set_ylabel("Recovered by subtraction (%)")
    ax[0].set_title("(a) Subtract or retrain?", loc="left"); ax[0].grid(True)
    ax[0].legend(loc="lower left", handlelength=.8, borderaxespad=.1, fontsize=5.0, labelspacing=.15, markerscale=1.6)
    vals = {}
    cells = sorted([d for d in q["cells"] if d["variant"] == "const" and d["lag_h"] == 0], key=lambda d: d["capacity"])
    styles = [("size_so_far", "Size so far", ORANGE, "s", "--"), ("pred_virality", "Pred. final size", YELLOW, "^", "-."),
              ("age_velocity", "Age + velocity", VIOLET, "v", "--"), ("velocity", "Last hour", AQUA, "D", "-"),
              ("hoarc", "HOaRC-style", GRAY, "x", ":"), ("pred_virality_pois_minus_N", "Converted final", DARK, "P", "-"),
              ("pred_remaining", "Pred. remaining", BLUE, "o", "-")]
    for rule, label, color, mk, ls in styles:
        caps = [100 * d["capacity"] for d in cells]; v = [100 * d["rules"][rule]["vs_greedy"]["point"] for d in cells]
        ax[1].plot(caps, v, color=color, marker=mk, ls=ls, label=label, ms=2.6)
    ax[1].set_xscale("log"); ax[1].xaxis.set_minor_locator(NullLocator()); ax[1].set_xticks([2, 5, 10, 20, 50]); ax[1].set_xticklabels(["2", "5", "10", "20", "50"])
    ax[1].set_xlabel("Capacity (%)"); ax[1].set_ylabel("% of aligned greedy"); ax[1].set_ylim(20, 102); ax[1].set_yticks([20, 40, 60, 80, 100]); ax[1].grid(True)
    ax[1].set_title("(b) Queue replay", loc="left")
    hd, lb = ax[1].get_legend_handles_labels()
    ax[1].legend(hd[::-1], lb[::-1], loc="lower right", handlelength=1.6, borderaxespad=.2, fontsize=5.0, labelspacing=.15)
    out = HERE_PAPER / "assets/fig_main.pdf"
    fig.savefig(out); fig.savefig(RES.parent / "scratch/fig_main_v13.png", dpi=200); plt.close(fig)
    print("ok", out)


HERE_PAPER = RES.parent / "paper"
if __name__ == "__main__":
    main()
