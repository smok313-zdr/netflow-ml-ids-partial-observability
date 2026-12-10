# Robustness of Machine Learning-Based Intrusion Detection Under Partial NetFlow Observability for Military Communication Networks

Research code accompanying the ICMCIS 2027 study on machine-learning-based intrusion detection under partial NetFlow observability.

## Repository contents

This initial repository setup contains:

- `DATASET.md`: dataset setup instructions.
- `requirements.txt`: Python dependencies.
- `CITATION.cff`: citation metadata.
- `.gitignore`: exclusions for datasets and generated artifacts.
- `PREPARATION_MANIFEST.json`: checksums and preparation details for the publication notebook.

The publication notebook is prepared separately as a gzip-compressed Jupyter notebook. It preserves all 169 original code cells and has had all cell outputs and execution counters cleared. It is not yet included in this repository because the connected GitHub interface used for this setup cannot transfer binary notebook attachments. The prepared archive can be added as `notebooks/ICMCIS_2027_NetFlow_ML.ipynb.gz`; decompress it before opening in Google Colab or Jupyter.

## Research scope

The study evaluates the robustness of a machine-learning intrusion detection model under predefined feature-availability scenarios that emulate partial NetFlow observability. The notebook contains data inspection and integrity checks, feature preparation, group-aware data partitioning, HistGradientBoosting-based experiments, validation-based threshold selection, evaluation, and comparative diagnostics.

The research uses the public NF-UNSW-NB15-v2 benchmark. It does **not** use operational military network telemetry. Any implications for military communication or C5I networks should therefore be interpreted as design and evaluation considerations, not as evidence from deployed military systems.

## Dataset

The dataset is not redistributed in this repository. See [`DATASET.md`](DATASET.md) for the expected archive name, internal CSV path, and setup instructions. Obtain the dataset from its original distribution source and cite it as required by its documentation and the paper.

## Environment

The notebook was developed in Google Colab. The following versions were recorded in the notebook's environment check:

- Python: 3.13.18 (Google Colab runtime)
- NumPy: 2.4.6
- pandas: 2.2.3
- scikit-learn: 1.6.1
- Matplotlib: 3.10.0

The workflow also uses SciPy and joblib. `requirements.txt` lists the main Python dependencies. Google Colab provides the `google.colab` integration used for Drive mounting.

## Running the notebook

1. Add the prepared notebook to `notebooks/` and decompress it.
2. Open it in Google Colab.
3. Obtain the NF-UNSW-NB15-v2 dataset and place the archive in the Google Drive location described in `DATASET.md`.
4. Ensure sufficient Google Drive storage and Colab RAM are available. The dataset contains approximately 2.39 million records and several stages create large intermediate arrays.
5. Follow the stages in the notebook and preserve generated intermediate files in the project directory on Google Drive.

**Important reproducibility note:** this is a full research-development notebook, not a clean, linear `Run all` workflow. It contains exploratory and successive implementation stages. Some later cells expect intermediate files, models, or arrays created by earlier stages. Do not execute every cell blindly in sequence. The final A/B/C experiment code and associated diagnostics are located in the later K98–K109 sections; prerequisite data and split preparation occurs earlier.

The notebook writes intermediate and result artifacts to the Google Drive project directory `ICMCIS_2027`. These artifacts are intentionally excluded from this repository and must be generated locally by following the notebook.

## What is not included

- The NF-UNSW-NB15-v2 dataset or its ZIP archive.
- Train/validation/test index files and derived feature-profile arrays.
- Trained model files, predictions, bootstrap samples, result tables, and generated figures.
- Private Google Drive content or credentials.

The notebook's outputs have been cleared; published results should be taken from the paper, not inferred from the absence of saved notebook outputs.

## License

No software license has been assigned to this repository yet. Until a license is added, reuse and redistribution are not granted by this repository.
