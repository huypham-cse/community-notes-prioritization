# Inventory (Task 0.1–0.2)

Paths are relative to the project root (`<WORKSPACE>`).

| Item | Location |
|---|---|
| Revised paper source (this round) | `revision-work/v12/paper/` (`main.tex`, `supplement.tex`, `numbers.tex`, `numbers_v12.tex`, tables, `assets/`) |
| Starting point | `revision-work/overleaf-v11/WSDM-ShortPaper-overleaf-v11/` (v11 incl. the X two-input rerun) |
| Raw/processed data | `WSDM-10-CounterAct/WSDM-10-CounterAct/artifact/data/processed/{x_panel,x_noted_cf,twitter,weibo}.npz` (not redistributed) |
| Imputed queue paths | `artifact/results/rerun-20261011/x_noted_cf_rerun.npz` |
| Table 1, Twitter/Weibo | `artifact/code/research_cross_source_v6.py` → `results/research-v6/cross-source/summary.json` |
| Table 1, X | `revision-work/x-r2-run/code/x_experiment.py main` → `x-r2-run/results/x_main*.json` |
| Conversion / decomposition | `artifact/code/research_converted_terminal_v10.py` → `results/research-v10/converted-terminal/` |
| Table 2, Fig. 2(b) | `artifact/code/research_queue_features_v6.py` → `results/research-v6/queue-features/summary.json` |
| Figure 2 | `release-v10-anon/github-repo/paper/gen_fig_main_v10.py` (v12 version: `revision-work/v12/code/make_fig_main.py`) |
| New analyses (this round) | `revision-work/v12/code/{cascade_rev,x_rev,queue_rev}.py` → `revision-work/v12/results/*.json` |

## Data check (Task 0.2)

| Source | Expected | Found |
|---|---|---|
| X panel | 253,639 posts, 15-min bins, 36 h | 253,639 (`x_panel.npz`); never-displayed benchmark set 193,938 |
| Twitter 15/16 | 2,139 cascades, 575 false | 2,139 / 575 (asserted in `research_cross_source_v6.py`) |
| Weibo | 4,664 cascades, 2,313 false | 4,664 / 2,313 |
| Queue Jan–Jun 2024 | 104,545 posts | 104,545 (`build_population`) |
| Queue training | 81,011 posts before 2024 | 81,011 (`queue_variants.json`, `base`) |

Nothing is missing; no task is blocked on data.

## Build (Task 0.3)

`latexmk -pdf main.tex` (MiKTeX): v11 compiles to 5 pages (4 content + references), 0 overfull boxes;
only warning is acmart's "ACM reference format is mandatory" (expected in review mode). Page 4 is full.
