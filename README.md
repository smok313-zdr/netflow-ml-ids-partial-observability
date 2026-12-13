# Robustness of machine-learning intrusion detection under partial NetFlow observability

This repository accompanies the study **“Robustness of Machine Learning-Based Intrusion Detection Under Partial NetFlow Observability for Military Communication Networks”** (ICMCIS 2027).

The study examines a practical monitoring problem: a network intrusion detector may receive flow records containing different sets of fields because exporters, observation points, or telemetry configurations differ. We study one binary classification task (benign versus attack) and use the same classifier family throughout. Depending on the strategy, the experiments train separate instances of that classifier or a single model exposed to several feature profiles.

The experiments use the public NF-UNSW-NB15-v2 benchmark. They do **not** use operational military network traffic. The military relevance is therefore in the monitoring and system-design implications, not in field validation.

## Terminology and reading guide

The terms below are used throughout the paper, notebook, and result files. They are defined here before the repository uses their abbreviated labels.

| Term | Meaning in this study |
|---|---|
| **NetFlow / IPFIX** | Technologies for exporting summaries of network flows; IPFIX stands for Internet Protocol Flow Information Export. A flow record contains metadata such as protocol, byte and packet counts, duration, or packet-length statistics; it is not the full packet payload. |
| **IDS / ML-IDS** | Intrusion detection system / machine-learning-based intrusion detection system. In this study, the term refers to the flow-based detection task and classifier, not to a comparison of different commercial IDS products. |
| **Feature** | One field in a flow record that can be supplied to the machine-learning detector. The complete reference input contains 37 features. |
| **Partial observability / feature availability** | A situation in which only some of the flow-record fields are available to the detector. In this experiment, it is represented by removing predefined groups of features. |
| **Scenario S0–S8** | One of nine controlled feature-availability profiles. **S0** retains all 37 features. **S1** removes protocol identifiers; **S2** removes volume and duration fields; **S3** removes Transmission Control Protocol (TCP) state, retransmission, and TCP-window fields; **S4** removes packet-characteristic fields; **S5** removes directional-rate fields; **S6** removes all application metadata; **S7** removes Domain Name System (DNS) metadata; and **S8** removes protocol identifiers together with DNS and File Transfer Protocol (FTP) metadata. |
| **S4** | The profile that removes 11 packet-characteristic features, including Time to Live (TTL), packet-length, and packet-size-distribution fields. It retains 26 of the original 37 features. It is a test scenario, not a model or software version. |
| **NaN** | A standard numerical marker meaning “not a number”; here it represents a feature value that is unavailable, rather than a measured zero. |
| **Experiment A — scenario-specific training** | A separate detector is trained for each feature-availability scenario, using only the features available in that scenario. |
| **Experiment B — fixed full-feature model** | One detector is trained using all features in S0 and then kept unchanged at inference. Missing fields are represented using NaN, zero, or the training-set median. |
| **B-Best** | For each scenario, the Experiment B imputation method that achieves the highest Macro-F1 on the validation data. The test data is not used to select it. |
| **Experiment C — randomized masking during training** | One detector is trained on a mixture of feature-availability profiles. Each training record is assigned one profile, and unavailable fields are set to NaN. At evaluation, the detector is tested separately under all nine profiles. |
| **Masking seed** | A seed controlling the randomized assignment of training records to feature-availability profiles. The four seeds test variation in that assignment; they are not four independent datasets or data splits. |
| **Universal V1 / V2 / V3** | Names for successive versions of the cross-scenario data-partitioning procedure, **not versions of the machine-learning detector**. This public repository contains the final Universal V3 split. |
| **Feature projection** | The subset of a record's feature values retained by one particular scenario. Two records can therefore have the same projection in one scenario even if their complete 37-feature records differ. |\n| **Universal V3 split** | The final train/validation/test partition. Records with identical feature projections under any of the nine scenarios are linked; links are closed transitively into connected components, and each component is kept wholly within one partition. This reduces overlap of identical model inputs across partitions; it is not a session- or five-tuple-based split and does not prove complete statistical independence. |
| **Distribution-priority split** | The selected Universal V3 partition. Its optimization places the greatest weight on similarity of feature distributions across the three partitions, while also considering partition sizes, attack-category counts, and component concentration. |
| **Component** | A group of records connected through identical feature projections in at least one tested scenario, including transitive links. Components are kept intact during partitioning and are also used as the resampling unit in the paired bootstrap. |
| **component_feature_profiles_v1** | The name of a supporting artifact folder containing component-level feature-distribution summaries and the row-to-component mapping. The “v1” suffix identifies this artifact representation, not a version of the detector. |
| **Threshold selection** | Choosing the score threshold that converts the detector's output into benign/attack predictions. Thresholds are selected on validation data, not on the test data. |
| **Macro-F1** | The unweighted mean of the F1 scores for the benign and attack classes. It evaluates performance at a selected decision threshold. |
| **Average precision (AP)** | A summary of precision across recall levels. It evaluates score ranking across thresholds rather than performance at one selected threshold. |
| **False-positive rate (FPR)** | The proportion of benign records incorrectly classified as attacks. It is reported because false alerts can create an operational workload. |
| **Paired component bootstrap** | An uncertainty analysis that resamples test components and applies the same resampled weights to both models in a comparison. This preserves pairing and keeps related records together. |\n| **SD (standard deviation)** | A measure of variation across the four randomized training-mask runs; it is not an estimate of variation across independent datasets. |
| **K-stage labels (for example, K98 or K108)** | Internal identifiers used when the experiments were developed and saved. They are bookkeeping labels for analysis stages, not model versions or methods. The result index explains the stages in plain language. |

The classifier family used in all three experiments is **HistGradientBoostingClassifier** from scikit-learn. The study compares training and inference strategies, not different IDS products or classifier families.

## Repository contents

- **notebooks/01_reproduce_universal_v3.ipynb** — the notebook for reproducing the selected experiments and downstream analyses.
- **results/README.md** — a plain-language guide to the result folders and analysis-stage identifiers.
- **results/KEY_RESULTS.md** — selected final results.
- **results/universal_v3/** — the frozen data split, experiment outputs, statistical analyses, and diagnostics.
- **REPRODUCIBILITY.md** — setup instructions, the supported reproduction scope, and methodological provenance.
- **DATASET.md** — instructions for obtaining and preparing the source dataset.
- **scripts/validate_artifacts.py** — checks the supplied split, component mapping, and feature configuration.

## Main findings

- For the fixed full-feature detector (Experiment B), removing packet-characteristic features in S4 causes the largest loss in average precision relative to a detector trained specifically for that scenario.
- In S4, B-Best selects zero imputation using validation Macro-F1. On the test set it achieves AP = 0.642290 and Macro-F1 = 0.815423.
- In S4, Experiment C has higher AP and attack recall than B-Best in all four masking-seed comparisons. The median gains are 31.06 percentage points in AP and 43.25 percentage points in recall; paired component-bootstrap intervals exclude zero in all four comparisons.
- This benefit is not universal. Experiment C does not consistently outperform the scenario-specific detector, and its S4 false-positive rate is higher and more variable than B-Best (0.0117 ± 0.0164 versus 0.0038).
- The results support profile-aware evaluation, not a claim that one strategy is best for every deployment.

## Reproduction scope

The repository includes the exact Universal V3 train/validation/test split and the mapping of records to connected components. The notebook retrains Experiments A, B, and C from the source dataset and reproduces the downstream sensitivity analyses, comparisons, bootstrap analyses, and diagnostics.

The repository also includes the specification of the split-optimization objective, the optimizer run record, split metrics, and an integrity report. It does **not** include approximately 1.33 GB of intermediate feature-histogram files used during split optimization. Consequently, the downstream experiments can be reproduced against the supplied split, but the complete split-optimization process cannot be rerun from this repository alone.

## Dataset

The NF-UNSW-NB15-v2 archive and extracted CSV are not redistributed here. Obtain the dataset from its original distributor and follow its citation and usage conditions. See DATASET.md for the expected archive location and integrity checks.

## Environment

The recorded Google Colab environment used Python 3.13.18, NumPy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1, and Matplotlib 3.10.0. See requirements.txt for the recorded package versions.
