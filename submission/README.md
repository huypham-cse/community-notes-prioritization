# Submitted paper: source, analysis code and aggregate results

*When Can a Virality Forecast Order a Fact-Checking Queue? Evidence from Displayed Community Notes*
(anonymous WSDM 2027 short-paper submission).

- `paper/` LaTeX source, `main.pdf` and `supplement.pdf`. Every number in the text is a macro generated from `results/`.
- `code/` analysis scripts for the displayed-note evaluation and the robustness checks.
- `results/` aggregate outputs (JSON) with seeds, and run logs. No post-level records are included.

The scripts import the shared loaders in `../code/` and read processed inputs from `../data/processed/`, which are
not redistributed (see `../DATA.md` for how to obtain them).

## Paper element → script → result

| Paper element | Script | Result |
|---|---|---|
| Table 1, Fig. 2(a): displayed notes by budget and display delay; error-to-remaining ratio by delay | `benefit_rev.py` | `benefit.json` |
| Refit intervals, share recovered by subtraction, more averted reposts per reviewed post (Findings 1–3; S10.10) | `benefit_refit.py refit` | `benefit_refit.json` |
| Table 2, later posts with earlier training | `benefit_refit.py temporal` | `benefit_temporal.json` |
| Table 2, plain donor means / one random donor | `benefit_rev.py --path cf_cum_plain`, `--path cf_cum_single` | `benefit_cf_cum_plain.json`, `benefit_cf_cum_single.json` |
| Table 2, X benchmark, refit intervals, alternative value measures, larger models | `x_rev.py refit`, `x_rev.py strong`, `x_gru.py` | `x_refit.json`, `x_strong.json`, `x_gru.json` |
| Table 2, expanding-window training and per-target tuning | `x_temporal.py`, `tune_rev.py` | `x_temporal.json`, `x_tuned.json` |
| Table 2, point-process outputs | `seismic_rev.py` | `seismic.json` |
| Table 2, Twitter and Weibo refit intervals; life-cycle clocks | `cascade_rev.py` | `cascade_refit.json`, `cascade_refit_all.json`, `cascade_clocks.json` |
| Table 2 and Table 3, queue replay, refit intervals and variants | `queue_rev.py` (replay: `../code/research_queue_features_v6.py`) | `queue_refit.json`, `queue_observed.json`, `queue_variants.json`, `queue_decay.json`, `queue_imputation.json` |
| Finding 2, error-to-remaining ratio on real and injected-error forecasts | `conversion_diag.py`, `conversion_rev.py`, `observed_forecasts.py`, `diag_synth.py` | `conversion_diagnostic.json`, `conversion_shares.json`, `observed_forecasts.json`, `diag_synth*.json` |
| Number macros, tables, Fig. 2, supplement S10 | `make_numbers_v12.py`, `make_numbers_v15.py`, `make_fig_main.py`, `make_supp_v12.py`, `make_supp_v15.py` | `paper/numbers_v12.tex`, `paper/numbers_v15.tex`, `paper/table_opportunity.tex`, `paper/assets/fig_main.pdf`, `paper/supp_v12.tex`, `paper/supp_v15.tex` |

## Rebuilding the paper from the saved results

    cd code
    python make_numbers_v12.py && python make_numbers_v15.py
    python make_supp_v12.py && python make_supp_v15.py && python make_fig_main.py
    cd ../paper && latexmk -pdf main.tex && latexmk -pdf supplement.tex

## Rerunning the main evaluation (needs the processed inputs)

    cd code
    python benefit_rev.py                       # about 20 s
    python benefit_refit.py temporal            # about 30 s
    python benefit_refit.py refit --n-boot 300  # about 10 min on 12 threads

Environment: Python 3.12, numpy, scikit-learn, joblib, matplotlib.
