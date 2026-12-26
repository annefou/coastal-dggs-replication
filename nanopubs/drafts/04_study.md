# 04 — FORRT Replication Study

> Run the pre-flight checklist in `docs/forrt-form-fields.md` § Pre-flight checklist before drafting.
>
> **Verify code first:** read the actual reproduction script in `notebooks/03_analysis.py` before writing the methodology field. See `docs/verify-before-drafting.md`.

## Field-by-field draft

<!-- field: study -->
### Short URI suffix for study ID (text input, required)

Slug. Use kebab-case.

```
coastal-dggs-healpix-replication
```

<!-- field: label -->
### Label/name of replication study (text input, required)

Human-readable title.

```
HEALPix on WGS84 as a coastal DGGS framework: scale-change exactness against Bousquin (2021)
```

<!-- field: type -->
### Choose the study type (dropdown, required)

- [x] Replication Study - replication with different methodology or conditions
- [ ] Reproduction/Replication Study - study that is both, reproduction and replication
- [ ] Reproduction Study - direct reproduction: same methodology, same tools

<!-- field: claim -->
### Choose FORRT claim (search/select, required)

URI of the Claim published in step 03. Pull from `nanopubs/PUBLISHED.md`.

```

```

<!-- field: scope -->
### Describe what part of the claim is reproduced/replicated. (textarea, required)

The **scope** of the claim being tested. Which aspect, what's in/out of scope. NOT methodology. NOT results. See `docs/pico-study-outcome-levels.md`.

```
Two of the three comparison criteria, with the third only partly in scope.

Replicated in full: that a DGGS is an effective framework for aggregating coastal data to the
scales of existing reporting frameworks, and the efficiency claim about moving between scales.
The latter is the sharper target, because Bousquin publishes a figure for it that can be met
directly. Aperture-7 hexagons are not congruent between scales, so 14.375 percent of a parent's
area is non-congruent with its children, and truncating the index changed 97 hexagon assignments
in Tampa Bay relative to re-indexing the coordinates, 5 percent of the 1904 hexagons at scale 10.
He rules index-based scaling out for dggridR's aperture-4 entirely, at about 43 percent.

Replicated in part: that a DGGS can network units across the land-sea interface, for the marine
side only. Open water, passages across shared cell edges, and connected basins are demonstrated
on real coastlines. The watershed side, networking coastal units as downstream of river
catchments, is not, because no river network reachable to us carries a licence permitting a
redistributable derivative.

Not replicated: the integration of line data, for which we have no source; the data interpolation
section; and the comparison of dggridR against H3, since neither is the system under test.
Bousquin's finding that H3 identifies neighbours efficiently is not contested and should stand.
```

<!-- field: methodology -->
### Describe how the claim is reproduced/replicated. (textarea, required)

The **method** in plain prose. Read `notebooks/03_analysis.py` and any config files first. NOT exact numerical results.

```
A different grid family, a different region and different data, so the test is
independent rather than a re-run.

Grid: HEALPix in NESTED ordering on the WGS84 ellipsoid, via healpix-geo, at depths 9 to 13.
Region: the Celtic Sea with the Bristol Channel and Lough Derg, 11W to 4W and 48N to 53N. Data:
OBIS occurrence records; Natural Earth 10m ocean and lakes as open water; EMODnet fishing
intensity; CHELSA bioclimatic layers; and ICES statistical rectangles, ICES ecoregions and the
EEA reference grid as the existing frameworks to aggregate onto.

Scale change is tested by computing the same field at every depth two ways: rolled up by
parent = cell >> 2, and rebuilt from the source at each depth, with every depth binned from one
sample lattice so the hierarchy is isolated from the sampling. The quantity reported is the
relative difference between them, which is Bousquin's non-congruence question asked of HEALPix.

Land-sea connectivity uses healpix-analyse's obstacles module rather than new code:
open_fraction_from_polygons for the sea share of each cell, passages_from_polygons for the
graph's edges, which join two cells only where open water meets their shared edge, and
reachable_leaves for connected basins.

Adjacency isotropy is measured as the ratio of the largest to the smallest distance from a cell's
centre to its edge neighbours, swept over all longitudes and depths 6 to 13, for HEALPix, H3 and a
regular lon/lat grid at matched cell area.

Every figure is produced by a committed script that writes its result to JSON, so each is
re-runnable rather than quoted.
```

<!-- field: deviation -->
### Describe any deviations from original methodology. (textarea, optional)

What's different from the original method. Verify against the actual code, don't guess.

```
HEALPix was not among the systems Bousquin compared, which were dggridR and H3.
Adding it is the point of the replication, not an oversight corrected.

The region and data differ entirely. Bousquin used Tampa Bay, Water Quality Portal point
temperatures, NOAA CUSP shoreline and MUR sea surface temperature. There is no European equivalent
of NHDPlus and its PlusFlow table, so ICES statistical rectangles, ICES ecoregions and the EEA
reference grid stand in as the existing frameworks, and connectivity is derived geometrically from
coastlines rather than read from a catchment flow table.

Two axes are added that Bousquin measured but did not use for comparison. He reports H3's
scale-change non-congruence as a caveat; here it becomes a comparison axis, because a grid exists
for which it is zero. And a regular lon/lat grid is included as a baseline, which he omits,
although it is the grid most biodiversity and climate data actually ships on.

Connectivity is characterised geometrically. Whether the adjacency anisotropy changes a flow
model's answer is not demonstrated, and the study says so rather than implying it.
```

<!-- field: keyword -->
### Search keywords (Wikidata) (search/select, optional)

Provide labels (not QIDs) — the Wikidata search picks up labels.

- _Label 1: ___
- _Label 2: ___

<!-- field: discipline -->
### Search discipline (Wikidata) (search/select, optional)

Provide labels.

- _Discipline label: ___

## Publication note

After publishing, paste the resulting URI into `nanopubs/PUBLISHED.md` step 04.
