# Archived results and experiment artifacts

This directory contains a curated subset of the final Universal V3 outputs. The original source dataset, trained model binaries, obsolete V1/V2 runs, exploratory outputs, and the large K96 feature-histogram cache are excluded.

## Layout

- `universal_v3/objective_freeze_K94/`: frozen objective configuration and audit.
- `universal_v3/optimizer_K96/`: optimizer provenance, final split metrics, integrity report and exact `distribution_priority` split.
- `universal_v3/component_feature_profiles_v1/`: compact row-to-component mapping and component metadata required for component-level analysis.
- `universal_v3/experiment_A_distribution_priority/`: feature definitions and Experiment A results.
- `universal_v3/experiment_B_distribution_priority/`: fixed-threshold inference-masking baseline.
- `universal_v3/experiment_B_sensitivity_K103/`: NaN/zero/median sensitivity metrics, validation thresholds and predictions.
- `universal_v3/experiment_C_distribution_priority/`: four-seed Experiment C metrics and training-mask assignments.
- `universal_v3/experiment_K104_paired_cluster_bootstrap/`: point metrics, thresholds, probabilities and paired component-bootstrap results.
- `universal_v3/experiment_K105_final_summary/`: consolidated metrics and operational rates.
- `universal_v3/experiment_K106_B_best_audit/`: validation-only B-Best selection and test metrics.
- `universal_v3/experiment_K107_S4_false_positive_concentration/`: S4 false-positive concentration diagnostics.
- `universal_v3/experiment_K108_S4_final_bootstrap/`: authoritative final S4 AP update and C-versus-B-Best four-seed consistency.
- `universal_v3/experiment_K109_final_diagnostics/`: final scenario degradation table, component profiles and figure.
- `universal_v3/K102_expert_review_diagnostics/`: supplementary expert-review diagnostics.

## Which files to use

Use `K105_final_metrics_long.csv` and `K105_operational_summary.csv` for the consolidated point-metric view; `K106_B_best_selection.csv` and `K106_B_best_test_metrics.csv` for the validation-selected B-Best comparison; and **K108** (not the older K104 AP rows) for final S4 bootstrap inference. K108 updates S4 AP comparisons to 5,000 replications; other scenario AP comparisons retain 1,500 K104 replications.
