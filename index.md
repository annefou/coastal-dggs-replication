# coastal-dggs-replication

> **Discrete Global Grid Systems as scalable geospatial frameworks for characterizing coastal environments** — replication study.
>
> Reference paper: [10.1016/j.envsoft.2021.105210](https://doi.org/10.1016/j.envsoft.2021.105210)

## Result

Discrete global grids let you move data to a coarser scale by shortening the cell index, without going back to the coordinates. Bousquin (2021, section 3.4) reports that with aperture-7 hexagons this can put data in a cell that does not contain it. This study tests that in a new region with new data, and adds HEALPix, a grid whose cells nest exactly.

| Points placed in the wrong cell, one step coarser | H3 (resolution 11 to 10) | HEALPix (depth 17 to 16) |
|---|---|---|
| 1,000,000 uniform random points | 7.2% | 0 |
| 1,790 OBIS sites, Celtic Sea | 7.2% | 0 |

**The finding holds.** The H3 share agrees with the 7% of child area outside the parent that the paper derives from geometry. HEALPix gives zero, as exact nesting implies. The paper's own remedy, re-indexing the coordinates at the new scale, avoids the error in H3.

![Share of points in the wrong cell after truncating the index, for H3 and HEALPix](figures/main_result.png)

**Scope.** One region (11W to 4W, 48N to 53N) and one finding. The paper's Tampa Bay analysis is not re-run, and its results on neighbours, networking and data integration are not tested. The paper's "5%" counts hexagons, so it should not be compared with the percentages above.

## Data

Positions come from [OBIS](https://obis.org), January to June 2020, downloaded by the first notebook. No account is needed. OBIS is a live database, so a later run may return slightly different records. The raw records are not redistributed here, because some contributing datasets are licensed for non-commercial use only. Every dataset is listed with its citation and licence in [`results/obis_datasets.csv`](results/obis_datasets.csv).

## Quick start

```bash
git clone https://github.com/annefou/coastal-dggs-replication.git
cd coastal-dggs-replication
pixi install
pixi run snakemake --cores 1
```

Or with Docker:

```bash
docker run --rm ghcr.io/annefou/coastal-dggs-replication:latest
```

## Structure

- `paper/` — the source paper PDF.
- `notebooks/` — jupytext `.py` notebooks that drive the pipeline.
- `data/` — downloaded by `notebooks/01_data_download.py`, never committed.
- `nanopubs/` — drafts of the FORRT chain field-by-field, plus the published-URI registry.
- `docs/` — operating manuals (FORRT form fields, chain decision tree, claim-type vocabulary).
- `figures/` — curated figures used in the Jupyter Book.

## Nanopublication chain

The six steps are published on Science Live as a signed chain; the URI registry is [`nanopubs/PUBLISHED.md`](nanopubs/PUBLISHED.md).

<iframe src="https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RApT4Cz6Z_dPKDEYcs9T4_eM3n3t03iAbHy9GR7rM8dTQ" width="100%" height="450"></iframe>

The CiTO citation above links this replication's Outcome to the paper with the relation **confirms**. The full chain, in order:

1. [Quote-with-comment](https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RAYtCS1ceY5rzSK09xy9QukR3U9ki8xDBj9xMseORZwaA)
2. [AIDA sentence](https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RAyvsuB3cu7XZVaood1-T1M9QA1pTugZ4QXvhBjvMgI84)
3. [FORRT claim](https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RAojnxnourg_cMlA-LDJoWF1TEXhGO6KapZHMJPPJi26s)
4. [FORRT replication study](https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RAQkUIz73R-M9yqSdpJtV2S5uGBWVHpfTPskhAIHn6-5M)
5. [FORRT replication outcome](https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RATOL2lR7WaddekHJyZNANEaOxohI74K4-jNSTg5axWNM)
6. [CiTO citation](https://platform.sciencelive4all.org/np/?uri=https://w3id.org/sciencelive/np/RApT4Cz6Z_dPKDEYcs9T4_eM3n3t03iAbHy9GR7rM8dTQ)

## Citation

If you use this work, please cite:

- This software: [`CITATION.cff`](CITATION.cff) → DOI [10.5281/zenodo.25869104](https://doi.org/10.5281/zenodo.25869104).
- The OBIS datasets: `results/obis_datasets.csv`.
- The original paper: [10.1016/j.envsoft.2021.105210](https://doi.org/10.1016/j.envsoft.2021.105210).
