# CPU v2 evidence index


| Evidence | Authoritative location | Status / limits |
|---|---|---|
| Temporal effects/calibration/refits/support |effects/summary.json, seed-*.json, roles-*.json, execution_manifest.json |Complete computation; exploratory12,366-post supplement, not full26,523 bridge; model disagreement and primary uncertainty remain |
| Matching/within-score balance |balance/balance.json |Descriptive; snapshot metadata timing unknown; age/month standardization does not balance every covariate |
| Monthly/influence/identity/negative-R0/pre-display |effects-post/r2/ |Complete; r2 fixes missing Panel.ids integration. Attempt1 remains preserved, shared results/model reconciled byte-exact |
| Ground-truth inference audit |inference/simulation_summary.json, per-cell checkpoints |2,800 datasets; no uniform nominal coverage, no theorem-valid CI promotion |
| Landmark raw-timing/propensity feasibility |overlap/overlap_feasibility.json |336 cases/136,797 opportunities; no AIPW outcome fit, no causal estimate |
| Original full20-cell queue replay/alignment |queue/ |Complete execution;50/500 archive checks failed, gate not waived |
| Corrected shape greedy benchmark/derived summaries |queue-r2/summary.json, checkpoints/, shape_paired_comparisons.json, validation.json |Authoritative shape lineage;18fresh greedy replays; non-greedy vectors hash-reused; prior six shape normalizations superseded |
| Queue mode-bug preservation |queue/ old shape files, queue-r2/run_manifest.json |Original files unchanged; bug/fix explicitly documented |
| Verification |verification.json then verification-r2.json |63initial checks;897repair/reuse/binding checks. Initial check did not detect routing bug; passing algebra is not scientific validation |
| Minor source-hash clarification |queue-r2/provenance_clarification.json |Corrects embedded hash in old audit_clarifications without rewriting it; authoritative execution source is bound by run manifests |

Private fitted objects, post-level pairs, matches and score matrices stay under `artifact/work/acceptance-v2/`; they are local reproducibility evidence, **not release artifacts**. Original data/results, earlier independent-correction archive and rejected manuscript ZIP remain preserved. Failed/interrupted logs are part of the evidence, not canonical estimates.

Code entry points are `acceptance_effects_v2.py`, `acceptance_effects_post_v2.py`, `acceptance_balance_v2.py`, `acceptance_inference_v2.py`, `acceptance_overlap_v2.py`, `acceptance_queue_v2.py` and `acceptance_queue_shape_fix_v2.py` in artifact/code. The frozen original queue entry point contains the documented shape routing defect; current shape conclusions require the isolated fix. Do not run historical manuscript/figure generators. Do not rerun completed scientific entry points into these output directories: some resume paths rewrite a summary and strict ones refuse existing evidence. A new experiment must have separately versioned paths and source/protocol/environment bindings first.

Reusable numerical checks, from artifact/code:

```powershell
python -B -m unittest test_acceptance_queue_v2 test_acceptance_queue_shape_fix_v2 test_acceptance_effects_v2 test_acceptance_effects_review_v2 test_acceptance_effects_post_v2 test_joint_diagnostics test_revision
python -B acceptance_inference_v2.py --self-test
```

Final test run:38unittests pass; A4 has5additional self-checks. The intentional infinite mock forecast emits an expected warning before an explicit unsupported record. These checks do not justify full-pipeline coverage, causal identification, archive equivalence, acceptance or a final submission-ready package.
