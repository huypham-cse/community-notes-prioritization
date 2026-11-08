
# Artifact: prioritising fact-checks by remaining spread

Offline analysis of public cascade data. Saved aggregate outputs support the manuscript. The 2026-10-08 revision adds separately versioned
sensitivity analyses; see `REVISION-README.md` for the legacy/refreshed fit difference and package boundary.

## Layout
- `code/config.json` seeds, budgets, numbers of delay draws and bootstrap resamples.
- `code/download_data.py` fetches the raw data (see `DATA.md` for sources, terms and checksums).
- `code/prep_x.py`, `prep_twitter.py`, `prep_weibo.py` build per-cascade arrays in `data/processed/`.
- `code/cn_delays.py` note-delay distribution from the X Community Notes public snapshot.
- `code/descriptives.py` cascade tempo and the matched-clock scale factors.
- `code/x_effects.py` estimated note effects on noted X posts (matched donors, bias correction, placebo,
  pre-display check) and the no-note counterfactual trajectories used by the queue.
- `code/x_queue.py` queue replay on all flagged X posts of January-June 2024: temporal split,
  validation tuning of the HOaRC-style cap and the Hawkes decay, calendar-order queue.
- `code/x_queue_cn.py` timing versus selection decomposition for the notes actually shown.
- `code/x_experiment.py` one-shot selection on X posts (`main`, `iid`, `fixed`, `scaled`, `matched_all`, `h24`).
- `code/semi_synth.py` replication on Twitter15/16 and Weibo (`main`).
- `code/simulate_families.py` three synthetic diffusion families with a coupled intervention.
- `code/theory_check.py` numerical checks of the lemma, the crossover and the ceiling theorem.
- `code/make_paper_assets.py` writes `manuscript/generated/` (number macros, tables, figure).
- `PROOFS.md` full proofs.

## Reproduce
    python3 -m venv .venv && .venv/bin/pip install numpy scipy pandas scikit-learn matplotlib pyarrow
    cd code
    python download_data.py twitter; python download_data.py weibo; python download_data.py osf
    python download_data.py cn 2026/10/04   # one connection, several hours
    python prep_x.py; python prep_twitter.py; python prep_weibo.py; python cn_delays.py; python descriptives.py
    OMP_NUM_THREADS=3 python x_experiment.py fixed; python x_experiment.py main; python x_experiment.py iid
    python x_experiment.py matched_all; python x_experiment.py h24; python x_experiment.py scaled
    OMP_NUM_THREADS=3 python x_effects.py; python x_queue.py; python x_queue_cn.py
    OMP_NUM_THREADS=3 python semi_synth.py twitter main; python semi_synth.py weibo main
    python simulate_families.py 4000; python theory_check.py
    python make_paper_assets.py

Runtime on a laptop with three threads: about four hours in total. Python 3.14, numpy 2.5,
scikit-learn 1.9.

## Learner
Both predictors (final size and remaining spread) are scikit-learn HistGradientBoostingRegressor
models on log1p targets with at most 200 iterations (scikit-learn's default early stopping on a 10 %
validation split is active for more than 10,000 rows), learning rate 0.08, at most 31 leaves and at
least 50 samples per leaf, the same in every script and dataset; no hyperparameter tuning was done.
The count-scale final-size model uses the Poisson loss with the same settings. Predictions are
cross-fitted over five folds. On the noted X posts the models are trained on untreated posts only.

## What is observed and what is modelled
Observed: repost times or counts of every cascade, real note-writing (flag) times, real note delays,
real labels.
Estimated: per-post note effects on noted posts (matching on pre-display trajectories with a
regression bias correction; identification assumptions in `code/x_effects.py`).
Modelled: in the queue replay the checking capacity, display lag and effect size, and the
post-display trajectories of noted posts (their matched counterfactuals); in one-shot selection the
age at which a note would arrive (drawn from real delays); and in those analyses the effect of a note (proportional reduction of later reposts, with the reduction
taken from published estimates). The observational component estimates effects conditionally on matched-donor assumptions; the queue and one-shot simulations impose effect models instead.
Synthetic: `simulate_families.py` and `theory_check.py` only.

## What is shipped
`package_supplement.sh` builds the supplementary archive from `code/`, `results/` (aggregate
statistics only) and the three documents. The newer canonical builder supersedes this recursive packer. The legacy packer excludes `data/` (raw downloads and per-post arrays,
which the licences and platform terms do not let us redistribute), `.venv/` and run logs.

## 2026-10-08 revision

Run `code/revision_analysis.py` for sensitivity, balance, robustness, rolling-origin and exact-assignment
checks, then `code/make_revision_assets.py`. Full interpretation and limitations are in
`REVISION-README.md` and `manuscript/supplement.pdf`. The allowlisted release and its manifest are built
by `code/build_revision_package.py`; do not distribute the working `artifact/data/` tree.
