# Reproducibility and provenance

## Supported reproduction scope

This repository is designed to reproduce the downstream final experiments and statistical analyses against the **frozen Universal V3 `distribution_priority` split**. The exact train/validation/test row indices are supplied in:

`results/universal_v3/optimizer_K96/final_splits/data_splits_universal_v3_distribution_priority_seed42.npz`

The row-to-component mapping used by the paired component bootstrap is supplied in:

`results/universal_v3/component_feature_profiles_v1/row_component_compact.npy`

The notebook re-trains A, B and C from the source dataset, then performs K103–K109 analyses. Archived result tables, model probabilities needed for bootstrap/audit, C training-mask assignments, and final diagnostics are retained for independent inspection.

## Google Colab execution

1. Mount Google Drive and clone the repository to `MyDrive/ICMCIS_2027_reproduction`.
2. Place the original `fe6cb615d161452c_MOHANAD_A4706.zip` archive in that directory. It is ignored by Git.
3. Open `notebooks/01_reproduce_universal_v3.ipynb` in Colab.
4. Run the notebook sequentially. Training and bootstrap stages are computationally intensive; use a high-RAM runtime and preserve the Drive working directory between sessions.

The notebook writes generated experiment outputs under `results/universal_v3/`. To preserve the archived results, perform a fresh clone or copy the repository before re-running the pipeline.

## Fixed split and optimizer boundary

The V3 split was produced by a two-pass greedy coordinate-descent procedure over a candidate pool of 1,600 connected components, starting from Universal V1. It accepted 1,096 moves for the selected `distribution_priority` solution. The frozen objective weights are 0.10 for split size, 0.20 for category counts, 0.60 for feature-distribution divergence, and 0.10 for component concentration. Connected components remain indivisible. The optimizer is a bounded heuristic; it does not establish global optimality.

The repository includes the frozen K94 objective specification, K96 run manifest, final split metrics, integrity report and exact final split. It does **not** include the approximately 1.33 GB of feature-histogram intermediates used during K96 profile optimization. Therefore, the split is supplied as a frozen input for exact downstream reproduction, but the complete K96 optimization from raw data is not independently rerunnable from this repository alone.

## Final experimental stages

| Stage | Purpose | Primary outputs |
|---|---|---|
| K98 | Experiment A, dedicated model per scenario | `experiment_A_distribution_priority/` |
| K99 | Experiment B, inference-time masking at threshold 0.5 | `experiment_B_distribution_priority/` |
| K100 | Experiment C, four randomized training-mask initializations | `experiment_C_distribution_priority/` |
| K103 | B imputation and validation-threshold sensitivity | `experiment_B_sensitivity_K103/` |
| K104 | Point metrics and paired component bootstrap | `experiment_K104_paired_cluster_bootstrap/` |
| K105 | Consolidated final metrics / operational summary | `experiment_K105_final_summary/` |
| K106 | Validation-selected B-Best strategy | `experiment_K106_B_best_audit/` |
| K107 | S4 false-positive concentration | `experiment_K107_S4_false_positive_concentration/` |
| K108 | Updated S4 bootstrap, including 5,000 AP replicates | `experiment_K108_S4_final_bootstrap/` |
| K109 | Component-11 and scenario degradation diagnostics | `experiment_K109_final_diagnostics/` |

For final S4 inferential statements, use K108 rather than the earlier K104 AP rows: K108 updates S4 AP comparisons to 5,000 replications. Other scenario AP comparisons retain the 1,500 K104 replications. Confusion-metric comparisons use 5,000 replications.

## Interpretation limits

- Binary `Label` is the prediction target. The ten values in `Attack` are used to stratify C's training-mask assignment.
- Validation data is used for threshold selection and B-Best strategy selection; test labels are not used for those choices.
- K100's four repetitions vary masking assignments / random initializations, not the fixed train/validation/test split.
- C does not demonstrate universal superiority over A. In S4, the four-seed robust advantage over B-Best is established for AP and attack recall, not for all metrics.
- The benchmark is public and non-military. It does not constitute operational validation on military network telemetry.
