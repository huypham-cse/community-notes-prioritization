"""Figure 2. (a) value of each ordering on displayed notes by display delay (band: refit interval of the final-size
shortfall); (b) queue value by capacity. Reads saved results only."""
import json, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
from common import ART, RES

sys.path.insert(0, str(ART / "code"))
from paperfig import apply_style, BLUE, ORANGE, AQUA, YELLOW, VIOLET, GRAY

QUEUE = ART / "results/research-v6/queue-features/summary.json"
LIGHT = tuple(.55 + .45 * c for c in matplotlib.colors.to_rgb(BLUE))
DARK = "#222222"


def main():
    q = json.loads(QUEUE.read_text())
    apply_style()
    fig, ax = plt.subplots(1, 2, figsize=(3.35, 2.3), gridspec_kw={"wspace": .47})
    # (a) displayed notes: value of each ordering inside seven display-delay bins (10% budget, refit run)
    # points lost relative to the remaining forecast; band: refit interval of the final-size shortfall
    # first point: all notes shown within 6 hours (the <3 h bin alone holds only 625 posts)
    rs = json.loads((RES / "benefit_refit.json").read_text())["summary"]; bj = json.loads((RES / "benefit.json").read_text())
    rf = [rs["groups"][0]] + rs["fine"][2:]; fine = [bj["display_age_strata_10pct"]["display < 6 h"]] + bj["display_fine_bins_10pct"][2:]
    labs = ["<6", "6–9", "9–12", "12–18", "18–24", "≥24"]; xs = range(len(fine))
    rules = [("Predicted final size", "Pred. final size", YELLOW, "^", "-."), ("Final size minus observed", "Final size $-$ N", DARK, "P", "-"),
             ("Age + last hour (remaining)", "Age + last hour", VIOLET, "v", "--")]
    ax[0].axhline(0, color=BLUE, lw=1.0, label="Pred. remaining")
    for r, lab, col, mk, ls in rules:
        ax[0].plot(xs, [100 * (g["Predicted remaining"] - g[r]) for g in fine], color=col, marker=mk, ls=ls, label=lab, ms=2.6)
    ax[0].fill_between(xs, [100 * c["reuse_cost"][0] for c in rf], [100 * c["reuse_cost"][1] for c in rf], color=YELLOW, alpha=.22, lw=0)
    ax[0].set_xticks(list(xs)); ax[0].set_xticklabels(labs, fontsize=5.6, rotation=35, ha="right", rotation_mode="anchor"); ax[0].set_xlim(-.3, len(fine) - .7); ax[0].set_ylim(-4, 19)
    ax[0].set_xlabel("Note shown after (h)"); ax[0].set_ylabel("Points lost vs. pred. remaining")
    ax[0].set_title("(a) Real note displays", loc="left"); ax[0].grid(True)
    ax[0].legend(loc="upper left", handlelength=1.6, borderaxespad=.2, fontsize=5.0, labelspacing=.15)
    vals = {}
    cells = sorted([d for d in q["cells"] if d["variant"] == "const" and d["lag_h"] == 0], key=lambda d: d["capacity"])
    styles = [("size_so_far", "Size so far", ORANGE, "s", "--"), ("pred_virality", "Pred. final size", YELLOW, "^", "-."),
              ("age_velocity", "Age + last hour", VIOLET, "v", "--"), ("velocity", "Last hour", AQUA, "D", "-"),
              ("hoarc", "HOaRC-style", GRAY, "x", ":"), ("pred_virality_pois_minus_N", "Final size $-$ N", DARK, "P", "-"),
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
    fig.savefig(out); fig.savefig(RES / "fig_main.png", dpi=200); plt.close(fig)
    print("ok", out)


HERE_PAPER = RES.parent / "paper"
if __name__ == "__main__":
    main()
