# ML-IDS robustness under partial NetFlow observability

Research code and curated experimental artifacts for the study **“Robustness of Machine Learning-Based Intrusion Detection Under Partial NetFlow Observability for Military Communication Networks”** (ICMCIS 2027).

This repository contains the selected Universal V3 workflow and its frozen result artifacts. Exploratory V1/V2 model runs, obsolete split variants, duplicate notebook snapshots, trained model binaries, and the source dataset are excluded.

## Contents

- `notebooks/01_reproduce_universal_v3.ipynb`: selected workflow K98–K109, with notebook outputs cleared.
- `results/README.md` and `results/KEY_RESULTS.md`: result index and selected final findings.
- `results/universal_v3/`: frozen split, experiment A/B/C outputs, sensitivity analyses, bootstrap results and final diagnostics.
- `REPRODUCIBILITY.md`: execution order, provenance and reproducibility boundaries.
- `DATASET.md`: source dataset setup.
- `scripts/validate_artifacts.py`: validator for the frozen split and feature configuration.

## Final workflow

The notebook runs Experiment A (dedicated models), Experiment B (inference-time masking), Experiment C (four randomized training-mask initializations), B imputation/threshold sensitivity, validation-selected B-Best, paired component bootstrap, and final S4/component diagnostics.

The exact Universal V3 `distribution_priority` split is committed under `results/universal_v3/optimizer_K96/final_splits/`. K94 objective specification and K96 optimizer provenance are included, but the approximately 1.33 GB of feature-histogram intermediates used by K96 are not. Thus, downstream experiments can be reproduced against the supplied split; the full split optimization is not a one-click rerun.

## Selected findings

- S4 is the most severely affected feature-availability scenario in the final analysis.
- In S4, validation-selected zero imputation is the B-Best strategy; test AP = 0.642290 and Macro-F1 = 0.815423.
- For C versus B-Best in S4, AP and attack recall show a favourable, statistically significant result in all four masking-seed comparisons in the 5,000-replication paired component bootstrap.
- The results do not establish that C is generally superior to A, or that C improves every metric consistently across four initializations.

The study uses a public benchmark, not operational military network telemetry. Its military relevance should be interpreted as design and evaluation implications, not field validation.

## Environment

Recorded Colab versions: Python 3.13.18, NumPy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1 and Matplotlib 3.10.0. See `requirements.txt`.

## License

No software license is declared. Until a license is added, reuse and redistribution are not granted.
