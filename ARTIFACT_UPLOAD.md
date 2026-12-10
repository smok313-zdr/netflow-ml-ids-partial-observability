# Add the frozen result bundle to GitHub

The binary result artifacts are supplied separately as `netflow-ml-ids-partial-observability-results.zip`. The connected GitHub interface used to create the notebook and documentation commits does not support transferring local binary files directly.

From a local clone of this repository, extract the archive at the repository root so that the extracted `results/universal_v3/` directory merges with the existing `results/README.md` and `results/KEY_RESULTS.md`. Then commit and push:

```powershell
Expand-Archive .\netflow-ml-ids-partial-observability-results.zip -DestinationPath .
git add results\universal_v3
git commit -m "Add frozen Universal V3 result artifacts"
git push
```

Do not add the original NF-UNSW-NB15-v2 ZIP, extracted dataset CSV, model binaries, or exploratory V1/V2 artifacts.
