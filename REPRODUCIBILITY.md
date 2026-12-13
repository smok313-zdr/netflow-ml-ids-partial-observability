# Reproducibility and methodological provenance

This document explains what can be reproduced from the public repository, what files are required, and which parts of the original preparation process are supplied as frozen artifacts.

## Key terms

- **Feature-availability scenario:** a defined subset of the 37 flow features supplied to the detector. S0 is the complete profile; S1–S8 omit specified feature groups. See the [main README](README.md#terminology-and-reading-guide) for the full definitions.
- **Universal V3 split:** the final train/validation/test partition. Records whose feature projections are identical under any tested scenario are linked transitively into connected components; each component is assigned to only one partition. Universal V1 and V2 are earlier partitioning iterations, not versions of the classifier.
- **Experiments A, B, and C:** respectively, scenario-specific training, one fixed full-feature model with inference-time imputation, and training with randomized feature-group masking.
- **K-stage identifiers:** internal labels used in artifact filenames. Their plain-language meanings are listed in [results/README.md](results/README.md#internal-analysis-stage-identifiers).

## Supported reproduction scope

The repository is designed to reproduce the final experiments and statistical analyses using the **frozen Universal V3 distribution-priority split**. The exact train/validation/test row indices are supplied in:

results/universal_v3/optimizer_K96/final_splits/data_splits_universal_v3_distribution_priority_seed42.npz

The mapping from dataset rows to connected components, required by the paired component bootstrap, is supplied in:

results/universal_v3/component_feature_profiles_v1/row_component_compact.npy

The notebook retrains Experiments A, B, and C from the source dataset, then performs the imputation and threshold sensitivity analysis, B-Best selection, paired bootstrap comparisons, and final S4/component diagnostics. Archived result tables, model probabilities needed for bootstrap/audit, C training-mask assignments, and final diagnostics are retained for independent inspection.

## Google Colab execution

1. Mount Google Drive and clone this repository to MyDrive/ICMCIS_2027_reproduction.
2. Place the original fe6cb615d161452c_MOHANAD_A4706.zip archive in that directory. It is ignored by Git.
3. Open notebooks/01_reproduce_universal_v3.ipynb in Colab.
4. Run the notebook sequentially. Training and bootstrap stages are computationally intensive; use a high-RAM runtime and preserve the Drive working directory between sessions.

The notebook writes generated experiment outputs under results/universal_v3/. To preserve the archived results, perform a fresh clone or copy the repository before re-running the pipeline.

## Fixed split and optimization boundary

The final partition was produced by a two-pass greedy coordinate-descent procedure over a candidate pool of 1,600 connected components, starting from an earlier partitioning iteration. The selected distribution-priority solution accepted 1,096 moves. The frozen objective weights are 0.10 for partition size, 0.20 for attack-category counts, 0.60 for feature-distribution divergence, and 0.10 for component concentration. Connected components remain indivisible. The optimizer is a bounded heuristic; it does not establish a globally optimal allocation.

The repository includes the frozen objective specification, the optimizer run record, final split metrics, an integrity report, and the exact final split. It does **not** include the approximately 1.33 GB of feature-histogram intermediates used during split optimization. Therefore, the split is supplied as a frozen input for exact downstream reproduction, but the complete optimization process from the raw data is not independently rerunnable from this repository alone.

## Final experimental stages

| Experiment or analysis | What it does | Main result location |
|---|---|---|
| Experiment A | Trains one detector separately for each feature-availability scenario. | experiment_A_distribution_priority/ |
| Experiment B | Trains one detector on all 37 features and tests it with missing fields represented at inference. | experiment_B_distribution_priority/ |
| Experiment C | Trains one detector using randomized feature-group masking and evaluates it under all nine scenarios. | experiment_C_distribution_priority/ |
| Imputation and threshold sensitivity | Compares NaN, zero, and median representations and selects thresholds on validation data. | experiment_B_sensitivity_K103/ |
| Paired component bootstrap | Compares models while resampling connected test components in paired fashion. | experiment_K104_paired_cluster_bootstrap/ |
| Consolidated results | Collects scenario metrics and false-alarm / missed-attack rates. | experiment_K105_final_summary/ |
| B-Best selection | Selects the best Experiment B imputation separately for each scenario using validation Macro-F1. | experiment_K106_B_best_audit/ |
| S4 false-positive analysis | Examines the concentration of false positives among connected components. | experiment_K107_S4_false_positive_concentration/ |
| Final S4 bootstrap | Provides the focused S4 AP comparisons with 5,000 replications. | experiment_K108_S4_final_bootstrap/ |
| Final diagnostics | Summarizes scenario degradation and component-level patterns. | experiment_K109_final_diagnostics/ |

For final S4 inferential statements, use the focused final bootstrap analysis rather than the earlier cross-scenario AP rows: it uses 5,000 replications for S4 AP comparisons. Other cross-scenario AP comparisons retain 1,500 replications. Confusion-metric comparisons use 5,000 replications.

## Interpretation limits

- The binary Label field is the prediction target: benign versus attack. The ten values in Attack are used to stratify the randomized assignment of training profiles in Experiment C; they are not the detector's prediction target.
- Validation data is used for threshold selection and B-Best selection. Test labels are not used for those choices.
- The four Experiment C masking seeds vary the randomized assignment of training records to feature-availability profiles. They do not represent independent datasets or alternative train/validation/test splits.
- Experiment C does not demonstrate universal superiority over Experiment A. In S4, the four-seed robust advantage over B-Best is established for AP and attack recall, not for all metrics.
- The benchmark is public and non-military. It does not constitute operational validation on military network telemetry.
