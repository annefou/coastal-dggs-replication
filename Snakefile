# Snakefile — orchestrates the replication pipeline end-to-end.
#
# One rule per pipeline stage. Each rule wraps a notebook executed via jupytext
# (so the notebook stays the source of truth and the Snakefile just sequences them).
#
# Usage:
#   snakemake --cores 1                  # run everything
#   snakemake --cores 1 -n               # dry run

NOTEBOOKS = "notebooks"
DATA = "data"
RESULTS = "results"
FIGURES = "figures"


rule all:
    input:
        f"{FIGURES}/main_result.png",
        f"{RESULTS}/summary.csv",
        f"{RESULTS}/obis_datasets.csv",


# ---------- 01: Data download ----------
# Every replication MUST be self-contained: data is downloaded by the notebook,
# never assumed to exist locally. See CLAUDE.md § Self-contained data.
rule data_download:
    output:
        f"{DATA}/raw/obis_celtic_sea_2020h1.parquet",
        f"{RESULTS}/obis_datasets.csv",
    log:
        f"{RESULTS}/logs/01_data_download.log",
    shell:
        f"cd {{NOTEBOOKS}} && jupytext --to notebook --execute 01_data_download.py 2>&1 | tee ../{{log}}"


# ---------- 02: Data clean ----------
rule data_clean:
    input:
        f"{DATA}/raw/obis_celtic_sea_2020h1.parquet",
    output:
        f"{DATA}/clean/sites.parquet",
    shell:
        f"cd {{NOTEBOOKS}} && jupytext --to notebook --execute 02_data_clean.py"


# ---------- 03: Analysis ----------
rule analysis:
    input:
        f"{DATA}/clean/sites.parquet",
    output:
        f"{RESULTS}/summary.csv",
        f"{RESULTS}/scale_change.csv",
    shell:
        f"cd {{NOTEBOOKS}} && jupytext --to notebook --execute 03_analysis.py"


# ---------- 04: Figures ----------
rule figures:
    input:
        f"{RESULTS}/scale_change.csv",
    output:
        f"{FIGURES}/main_result.png",
    shell:
        f"cd {{NOTEBOOKS}} && jupytext --to notebook --execute 04_figures.py"
