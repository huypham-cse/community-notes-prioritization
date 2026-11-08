> Historical 2026-10-08 sensitivity package. Current primary results and reproduction are documented in [REVISION-20261105.md](REVISION-20261105.md).

# Revision analyses, 2026-10-08

This package contains code, aggregate results, and the aggregate-only supplementary PDF. Raw data,
per-post arrays, donor matches, counterfactual paths, model caches, and the main manuscript's
illustrative individual trajectory are excluded. `MANIFEST.json` is the exact payload inventory.

## Reproduce with separately acquired inputs

Use the environment described in `README.md`. Acquire the three Chuai OSF files under their source
terms (see `DATA.md`), then run `prep_x.py`. From the project root:

```sh
OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 artifact/.venv/bin/python artifact/code/revision_analysis.py effects
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 artifact/.venv/bin/python artifact/code/revision_analysis.py rolling
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 artifact/.venv/bin/python artifact/code/revision_analysis.py optimal
artifact/.venv/bin/python artifact/code/make_revision_assets.py
artifact/.venv/bin/python artifact/code/test_revision.py
```

Compile `manuscript/supplement.tex` with `latexmk -pdf supplement.tex` from `manuscript/`.
Then run `artifact/code/build_revision_package.py`; it assembles a ZIP from a fixed allowlist,
verifies every member and hash, and writes a sidecar manifest and ZIP checksum. To verify an
existing ZIP, run the builder with `--verify PATH_TO_ZIP`.

The release is self-contained for inspecting aggregate evidence and compiling the supplement.
Full reruns require the separately acquired private inputs. The broader legacy README describes
additional studies whose scripts are intentionally outside this narrower revision package.

## Interpretation and remaining limits

- `revision_effects.json`: bias-function tipping points; 2,000 creation-week resamples of target
  and reused-donor contributions; five forecast/donor refits; matching specifications; balance;
  topic and delay heterogeneity; three-fold augmented ATT with propensity clipping checks.
- The refreshed matching estimate is 50.7%; the retained legacy estimate is 51.1%. The legacy
  model objects and match indices were not saved, and the current legacy script has evolved.
  The difference is disclosed, not treated as an exact reconstruction. Do not rerun the legacy
  `x_effects.py` expecting identical saved tables without reconciling that version difference.
- Neither original post intervals nor original queue week intervals refit models or matches.
  New block-contribution intervals also hold those fixed; five refits are separate split
  sensitivity, not nested-bootstrap confidence intervals. Fixed-neighbour bootstrap validity
  is not asserted.
- `revision_rolling.json`: January–June expanding-window forecasts and monthly cohort queues on
  never-displayed posts, one seed, complete training outcomes before each origin, fixed versus
  rolling models, fixed pre-2024 baseline tuning. June is a partial month in the release.
- `revision_optimal.json`: three weekly untreated subsets; integral assignment optimum versus
  greedy with the same capacity and eligibility. Both legacy and aligned-bin greedy values
  are saved. This is not a global bound for the full imputed-path replay.
- Language and pre-display rating trajectories are unavailable. Final rating status is excluded
  from adjustment. Snapshot author features may not be contemporaneous with display.
- Correctness probabilities and harm weights are not observed. The supplement specifies the
  next required deployment study; no deployment or superiority over real Community Notes is claimed.
- All effects remain conditional on the 36-hour repost panel and matched-donor assumptions.

The automatic aggregate audit rejects identifier keys, per-post file formats, private absolute
paths in results, and unreviewed long arrays. The explicit, content-reviewed allowlist is the
primary exclusion boundary; this is not a claim about privacy of the local working directory.
