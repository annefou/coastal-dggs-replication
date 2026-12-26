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
# # 04 — Figures
#
# How often truncating the index puts a point in a cell that does not contain it.

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

FIGURES = Path("../figures")
plt.style.use("seaborn-v0_8-whitegrid")
COLOURS = {"H3": "#c2571a", "HEALPix": "#1f6fb2"}

# %%
results = pd.read_csv("../results/scale_change.csv")

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True, constrained_layout=True)
for ax, (sample, rows) in zip(axes, results.groupby("sample", sort=False)):
    for grid, line in rows.groupby("grid"):
        ax.plot(line["coarse_area_km2"], line["points_changed_pct"], "o-",
                color=COLOURS[grid], label=grid, clip_on=False, zorder=3)
    ax.set_xscale("log")
    ax.set_xlabel("Area of the coarser cell (km²)")
    ax.set_title(f"{sample} (n = {rows['points'].iloc[0]:,})")
axes[0].set_ylabel("Points in the wrong cell (%)")
axes[0].set_ylim(bottom=0)
axes[0].legend(frameon=True)
fig.suptitle("Points misplaced when the scale is changed by truncating the index")
fig.savefig(FIGURES / "main_result.png", dpi=150)
plt.show()
