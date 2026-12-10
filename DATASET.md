# Dataset

The experiments use the public **NF-UNSW-NB15-v2** benchmark. The archive and extracted CSV are deliberately excluded from this repository.

Place the original archive in the root of the Google Drive working copy:

```text
MyDrive/ICMCIS_2027_reproduction/
└── fe6cb615d161452c_MOHANAD_A4706.zip
```

The notebook expects this member inside the ZIP:

```text
fe6cb615d161452c_MOHANAD_A4706/data/NF-UNSW-NB15-v2.csv
```

The data loader verifies the record count (2,390,275), the 37 model features, the binary `Label` distribution, and all ten `Attack` category counts before proceeding.

Obtain the dataset from its original distributor and follow its citation and usage conditions. Do not upload the archive or extracted CSV to this repository.
