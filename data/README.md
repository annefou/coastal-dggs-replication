# `data/` — downloaded artefacts, never committed

This directory holds the raw and cleaned datasets used by the replication pipeline. **Files in this directory are never committed to git** (`.gitignore` excludes everything except this README).

## Why download-on-first-run

Every replication must be self-contained: a user clones the repo and runs `snakemake --cores 1` (or executes notebook 01 directly), and the code fetches its own input data. No "ask the author for the dataset" steps; no folder-of-CSVs that drift out of sync with the analysis.

## Where data comes from

| File | Source | Written by |
|---|---|---|
| `raw/obis_celtic_sea_2020h1.parquet` | OBIS API, 11W to 4W, 48N to 53N, January to June 2020 | `notebooks/01_data_download.py` |
| `raw/sources.json` | The query, retrieval date, SHA-256 and contributing datasets | `notebooks/01_data_download.py` |
| `clean/sites.parquet` | Unique coordinates with their number of records | `notebooks/02_data_clean.py` |

No credentials are needed. OBIS mints no DOI for a query, so each contributing dataset is cited instead, in `results/obis_datasets.csv`.
