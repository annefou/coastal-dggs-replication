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
# # 03 — Does changing scale by index agree with the coordinates?
#
# Bousquin (2021, section 3.4) indexed Tampa Bay sites at H3 resolution 11, moved
# them to resolution 10 with `h3_to_parent`, and compared that with re-indexing the
# coordinates at resolution 10. Aperture-7 hexagons do not nest, so some assignments
# changed.
#
# This notebook asks the same question of two grids on the same positions:
#
# - **H3**, the paper's system, through `h3-py`;
# - **HEALPix** in NESTED ordering on the WGS84 ellipsoid, through `healpix-geo`,
#   where the parent is `cell >> 2`.
#
# It does so twice: on real OBIS sites, and on points drawn uniformly over the same
# region. The uniform points measure the geometry itself, free of where people sampled.

# %%
from pathlib import Path

import h3
import h3.api.basic_int as h3int
import numpy as np
import pandas as pd
from healpix_geo import nested

RESULTS = Path("../results")
RESULTS.mkdir(exist_ok=True)

WEST, SOUTH, EAST, NORTH = -11.0, 48.0, -4.0, 53.0
H3_FINE, H3_COARSE = 11, range(10, 5, -1)  # 11 to 10 is the paper's own step
HPX_FINE, HPX_COARSE = 17, range(16, 9, -1)  # depth 17 is close to H3 11 in cell area
N_UNIFORM = 1_000_000
SEED = 20261226


# %% [markdown]
# ## The two routes to a coarser cell


# %%
def h3_index(lon: np.ndarray, lat: np.ndarray, res: int) -> np.ndarray:
    cells = (h3int.latlng_to_cell(y, x, res) for x, y in zip(lon.tolist(), lat.tolist()))
    return np.fromiter(cells, dtype=np.uint64, count=len(lon))


def h3_parent(cells: np.ndarray, res: int) -> np.ndarray:
    parents = (h3int.cell_to_parent(c, res) for c in cells.tolist())
    return np.fromiter(parents, dtype=np.uint64, count=len(cells))


def hpx_index(lon: np.ndarray, lat: np.ndarray, depth: int) -> np.ndarray:
    return nested.lonlat_to_healpix(lon, lat, depth, ellipsoid="WGS84").astype(np.uint64)


def hpx_parent(cells: np.ndarray, depth: int) -> np.ndarray:
    return cells >> np.uint64(2 * (HPX_FINE - depth))


def hpx_area_km2(depth: int) -> float:
    """Every HEALPix cell has this area: the WGS84 surface over 12 * 4**depth."""
    return 510_065_621.724 / (12 * 4**depth)


GRIDS = {
    "H3": (H3_FINE, H3_COARSE, h3_index, h3_parent, h3.average_hexagon_area),
    "HEALPix": (HPX_FINE, HPX_COARSE, hpx_index, hpx_parent, hpx_area_km2),
}


# %% [markdown]
# ## Compare them
#
# Several counts are kept, because the paper's "5%" is a count of hexagons and not a
# share of the data:
#
# - `points_changed`: points whose truncated parent is not the cell that holds them;
# - `fine_cells_changed`: occupied fine cells holding at least one such point;
# - `coarse_cells_wrong_count`: coarse cells whose number of points comes out wrong.


# %%
def compare(lon: np.ndarray, lat: np.ndarray, weights: np.ndarray, sample: str) -> pd.DataFrame:
    rows = []
    for grid, (fine, coarser, index, parent, area) in GRIDS.items():
        fine_cells = index(lon, lat, fine)
        for scale in coarser:
            truncated, direct = parent(fine_cells, scale), index(lon, lat, scale)
            changed = truncated != direct
            counts = pd.concat(
                [pd.Series(truncated).value_counts(), pd.Series(direct).value_counts()], axis=1
            ).fillna(0)
            rows.append({
                "sample": sample, "grid": grid, "fine_scale": fine, "coarse_scale": scale,
                "coarse_area_km2": area(scale), "points": len(lon),
                "points_changed": int(changed.sum()),
                "points_changed_pct": 100 * changed.mean(),
                "records_changed_pct": 100 * weights[changed].sum() / weights.sum(),
                "fine_cells": len(np.unique(fine_cells)),
                "fine_cells_changed": len(np.unique(fine_cells[changed])),
                "coarse_cells": len(np.unique(direct)),
                "coarse_cells_wrong_count": int((counts.iloc[:, 0] != counts.iloc[:, 1]).sum()),
            })
    return pd.DataFrame(rows)


# %%
sites = pd.read_parquet("../data/clean/sites.parquet")
on_sites = compare(
    sites["lon"].to_numpy(), sites["lat"].to_numpy(), sites["records"].to_numpy(), "OBIS sites"
)
on_sites.round(3)

# %%
rng = np.random.default_rng(SEED)
lon = rng.uniform(WEST, EAST, N_UNIFORM)
lat = np.degrees(np.arcsin(rng.uniform(*np.sin(np.radians([SOUTH, NORTH])), N_UNIFORM)))
uniform = compare(lon, lat, np.ones(N_UNIFORM), "uniform points")
uniform.round(3)

# %% [markdown]
# ## Save
#
# `scale_change.csv` holds every row above. `summary.csv` holds the paper's own step,
# one H3 resolution, next to one HEALPix depth.

# %%
scale_change = pd.concat([on_sites, uniform], ignore_index=True)
scale_change.to_csv(RESULTS / "scale_change.csv", index=False)

one_step = scale_change["fine_scale"] - scale_change["coarse_scale"] == 1
summary = scale_change[one_step].reset_index(drop=True)
summary.to_csv(RESULTS / "summary.csv", index=False)
summary.round(3)
