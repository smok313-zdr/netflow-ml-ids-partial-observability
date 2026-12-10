# Dataset setup

The notebook expects the public **NF-UNSW-NB15-v2** dataset. The dataset files are not included in this repository.

## Expected file layout in Google Drive

Create the following location in your Google Drive:

```text
MyDrive/
└── ICMCIS_2027/
    └── fe6cb615d161452c_MOHANAD_A4706.zip
```

The notebook reads this CSV member from the ZIP archive:

```text
fe6cb615d161452c_MOHANAD_A4706/data/NF-UNSW-NB15-v2.csv
```

If the archive obtained from the original dataset distributor has a different filename or internal directory structure, update the corresponding `zip_path` and `csv_name` definitions in the notebook before running it. The original source and citation should be taken from the dataset documentation referenced by the paper.

Do not commit the dataset, copies of the CSV, or derived data files to this repository.
