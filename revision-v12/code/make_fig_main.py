"""v12 Figure 2. (a) target gap split into conversion + residual beside the feature gap for Twitter, Weibo and X,
with 95% refit-interval whiskers; (b) queue value by capacity (unchanged from v10). Reads saved results only."""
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
    w = .3; vals = {}
    for i, src in enumerate(["twitter", "weibo", "x"]):
        if src == "x":
            r = x["rules"]; g = lambda k: 100 * r[k]["capture@0.1"]["mean"]
            tg, fg, conv = g("pred_remaining") - g("pred_virality"), g("pred_remaining") - g("age_velocity"), g("pred_virality_minus_N") - g("pred_virality")
            m = xr["measures"]["remaining"]["0.1"]
        else:
            P = c["cells"][f"{src}-matched-false"]["budgets"]["0.1"]["paired"]
            conv = 100 * P["converted_terminal-full_terminal"]["point"]; tg = 100 * P["full_remaining-full_terminal"]["point"]
            fg = 100 * P["full_remaining-age_velocity"]["point"]
            m = cr["sources"][src]["measures"]["remaining"]["0.1"]
        res = tg - conv
        tlo, thi = [100 * v for v in m["target_gap"]["ci95"]]; flo, fhi = [100 * v for v in m["feature_gap"]["ci95"]]
        ax[0].bar(i - w / 2 - .02, conv, w, color=LIGHT, edgecolor=BLUE, lw=.5, label="Conversion" if i == 0 else None)
        ax[0].bar(i - w / 2 - .02, res, w, bottom=conv, color=BLUE, edgecolor=BLUE, lw=.5, label="Residual" if i == 0 else None)
        ax[0].errorbar(i - w / 2 - .02, tg, yerr=[[max(tg - tlo, 0)], [max(thi - tg, 0)]], color="k", capsize=1.5, elinewidth=.6, lw=0)
        ax[0].bar(i + w / 2 + .02, fg, w, color=VIOLET, edgecolor=VIOLET, lw=.5, label="Features" if i == 0 else None)
        ax[0].errorbar(i + w / 2 + .02, fg, yerr=[[max(fg - flo, 0)], [max(fhi - fg, 0)]], color="k", capsize=1.5, elinewidth=.6, lw=0)
        vals[src] = dict(conversion=conv, residual=res, target=tg, target_refit=[tlo, thi], feature=fg, feature_refit=[flo, fhi])
    ax[0].axhline(0, color=GRAY, lw=.6)
    ax[0].set_xticks([0, 1, 2]); ax[0].set_xticklabels(["Twitter", "Weibo", "X"]); ax[0].set_xlim(-.55, 2.55)
    lo = min(-5, min(v["feature_refit"][0] for v in vals.values()) - 1); hi = max(v["target_refit"][1] for v in vals.values()) + 2
    ax[0].set_ylim(lo, hi)
    ax[0].set_ylabel("Gain (oracle points)"); ax[0].set_title("(a) Target or features", loc="left")
    ax[0].grid(True, axis="y"); ax[0].legend(loc="upper right", handlelength=1., borderaxespad=.1, fontsize=5.4, labelspacing=.2)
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
    fig.savefig(out); fig.savefig(RES.parent / "scratch/fig_main_v12.png", dpi=200); plt.close(fig)
    (RES / "fig_main_values.json").write_text(json.dumps(vals, indent=1))
    print("ok", out)


HERE_PAPER = RES.parent / "paper"
if __name__ == "__main__":
    main()
