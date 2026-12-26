# ---
# jupyter:
#   jupytext:
#     formats: py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.0
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # 02 — Data clean
#
# Reduces the records to **sites**: unique coordinates, each with its number of
# records. Bousquin (2021) also indexes sample sites, not individual measurements.
# Coordinates are used exactly as OBIS serves them, with no rounding.

# %%
from pathlib import Path

import pandas as pd

CLEAN_DIR = Path("../data/clean")
CLEAN_DIR.mkdir(parents=True, exist_ok=True)
WEST, SOUTH, EAST, NORTH = -11.0, 48.0, -4.0, 53.0

# %%
records = pd.read_parquet("../data/raw/obis_celtic_sea_2020h1.parquet")
coords = records.rename(columns={"decimalLongitude": "lon", "decimalLatitude": "lat"})
inside = coords["lon"].between(WEST, EAST) & coords["lat"].between(SOUTH, NORTH)
print(f"{(~inside).sum()} of {len(coords):,} records dropped as missing or outside the box")

sites = coords[inside].groupby(["lon", "lat"]).size().rename("records").reset_index()
assert sites["records"].sum() == inside.sum()
sites.to_parquet(CLEAN_DIR / "sites.parquet", index=False)
print(f"{len(sites):,} sites holding {sites['records'].sum():,} records")
sites.describe()
