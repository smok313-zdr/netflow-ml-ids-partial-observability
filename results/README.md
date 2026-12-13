# Experimental results and supporting artifacts

This directory contains the selected outputs from the final experiments. It is intended as a guide for readers who want to inspect the results without needing to know the internal development history of the project.

For definitions of NetFlow, feature availability, scenarios S0–S8, Experiments A/B/C, Universal V3, and the evaluation metrics, see the **Terminology and reading guide** in the repository's [main README](../README.md#terminology-and-reading-guide).

## How to interpret the experiment labels

- **Experiment A — scenario-specific training:** a separate detector is trained for each feature-availability profile.
- **Experiment B — fixed full-feature model:** one detector is trained on the complete feature set and evaluated with missing fields represented as NaN, zero, or the training-set median.
- **B-Best:** for each profile, the Experiment B imputation selected using validation Macro-F1.
- **Experiment C — randomized masking during training:** one detector is trained on records assigned to different feature-availability profiles, then evaluated separately under each profile.
- **S0–S8:** the nine feature-availability profiles. S0 is the complete 37-feature profile; S4 removes packet-characteristic fields and retains 26 features.
- **Universal V3:** the final cross-scenario train/validation/test partition. V1 and V2 are earlier partitioning iterations, not detector versions. The similarly named component_feature_profiles_v1 folder contains a versioned supporting data representation, not a detector.
- **K-stage labels:** internal experiment-stage identifiers used in filenames. They identify when an artifact was generated; they are not separate algorithms or model versions.

## Folder and file guide

| Location | What it contains |
|---|---|
| universal_v3/objective_freeze_K94/ | The frozen specification of the objective used to construct the final data partition, plus configuration audits. |
| universal_v3/optimizer_K96/ | Records from the split-optimization run, final partition metrics, and the integrity report. |
| universal_v3/optimizer_K96/final_splits/ | The exact train/validation/test row indices and metrics for the selected distribution-priority partition. |
| universal_v3/component_feature_profiles_v1/ | The row-to-component mapping and component-level feature-distribution summaries used during split analysis and bootstrap. The v1 suffix identifies this artifact format, not a model version. |
| universal_v3/experiment_A_distribution_priority/ | Feature definitions and results for scenario-specific training. |
| universal_v3/experiment_B_distribution_priority/ | Baseline results for the fixed full-feature detector evaluated with missing features at the fixed 0.5 threshold. |
| universal_v3/experiment_B_sensitivity_K103/ | Comparison of NaN, zero, and median imputation, including validation-selected thresholds and test predictions. |
| universal_v3/experiment_C_distribution_priority/ | Results from the four randomized training-mask assignments and the corresponding assignments used during training. |
| universal_v3/experiment_K104_paired_cluster_bootstrap/ | Initial point estimates and paired component-bootstrap comparisons across scenarios. |
| universal_v3/experiment_K105_final_summary/ | Consolidated performance metrics and false-alarm / missed-attack rates per 10,000 flows. |
| universal_v3/experiment_K106_B_best_audit/ | Validation-only selection of the best imputation for each scenario and the corresponding test results. |
| universal_v3/experiment_K107_S4_false_positive_concentration/ | Analysis of how false positives are distributed among connected components in S4. |
| universal_v3/experiment_K108_S4_final_bootstrap/ | Final S4 paired-bootstrap analysis, including 5,000 AP replications and the four-seed consistency results. |
| universal_v3/experiment_K109_final_diagnostics/ | Final scenario-degradation tables, component profiles, and diagnostic figure. |
| universal_v3/K102_expert_review_diagnostics/ | Supplementary diagnostics prepared to support methodological review. |

## Internal analysis-stage identifiers

The K labels are retained in filenames so that the notebook, saved outputs, and provenance records can be traced to one another. The table translates them into the task performed.

| Identifier | Plain-language purpose |
|---|---|
| **K94** | Freeze and audit the objective used to optimize the data partition. |
| **K96** | Run the final data-partition optimization. |
| **K97** | Check partition integrity and consistency. |
| **K98** | Train and evaluate the scenario-specific models (Experiment A). |
| **K99** | Evaluate the fixed full-feature model at the baseline threshold (Experiment B). |
| **K100** | Train and evaluate the randomized-masking model (Experiment C) across four masking seeds. |
| **K102** | Generate supplementary methodological-review diagnostics. |
| **K103** | Compare missing-value representations and validation-selected thresholds for Experiment B. |
| **K104** | Calculate paired component-bootstrap comparisons across scenarios. |
| **K105** | Consolidate performance metrics and operational error rates. |
| **K106** | Select and audit B-Best using validation data only. |
| **K107** | Diagnose the concentration of false positives in S4. |
| **K108** | Update the focused S4 bootstrap analysis to 5,000 AP replications and assess four-seed consistency. |
| **K109** | Produce the final scenario-degradation and component-level diagnostics. |

## Which files should be used for final results?

- Use K105_final_metrics_long.csv and K105_operational_summary.csv for the consolidated performance and operational-error summaries.
- Use K106_B_best_selection.csv and K106_B_best_test_metrics.csv for the validation-selected B-Best strategy and its test results.
- For final S4 inferential statements, use **K108**, rather than the earlier K104 AP rows. K108 uses 5,000 replications for the S4 AP comparisons. Other cross-scenario AP comparisons retain the 1,500 replications from K104. Confusion-metric comparisons use 5,000 replications.

The four masking seeds share the same train/validation/test partition. They represent variation in the randomized training-profile assignment, not independent data replications.
