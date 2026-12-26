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
Changing scale by cell index in H3 and HEALPix: a Celtic Sea replication of Bousquin (2021)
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
One finding from section 3.4 of Bousquin (2021): that changing scale in an aperture-7 hexagonal grid by truncating the cell index can assign data to a parent cell that does not contain the original coordinate. The paper tests this in Tampa Bay by moving sample sites from H3 resolution 11 to resolution 10, and derives the geometric non-congruence behind it.

In scope: whether the same effect appears in H3 for a different region and different data, and whether it appears in HEALPix, a grid the paper did not test and whose cells nest exactly.

Out of scope: matching hexagon areas to existing reporting frameworks, networking units across the land-sea interface, line and grid data, interpolation, dggridR, and computational cost. The paper's finding that H3 identifies neighbours efficiently is not tested or contested.
```

<!-- field: methodology -->
### Describe how the claim is reproduced/replicated. (textarea, required)

The **method** in plain prose. Read `notebooks/03_analysis.py` and any config files first. NOT exact numerical results.

```
Positions are OBIS occurrence records for the Celtic Sea and surrounding coasts, 11W to 4W and 48N to 53N, January to June 2020, reduced to unique coordinates (sites). A second sample of one million points, drawn uniformly by area over the same box with a fixed seed, measures the geometry independently of where people sampled.

Each point is indexed at a fine scale and then given a coarser cell in two ways: by truncating the fine cell's index, and by indexing the original coordinates again at the coarser scale. A point counts as changed when the two cells differ.

This is done for H3 (h3-py), from resolution 11 to each of resolutions 10 to 6, and for HEALPix in NESTED ordering on the WGS84 ellipsoid (healpix-geo), from depth 17 to each of depths 16 to 10, where truncation is a two-bit shift per level. Depth 17 is close to H3 resolution 11 in cell area.

Reported for each scale: the share of points changed, the share of records changed, the number of occupied fine cells holding a changed point, and the number of coarse cells whose point count comes out wrong. The code is in notebooks/01 to 04 and runs through the Snakefile.
```

<!-- field: deviation -->
### Describe any deviations from original methodology. (textarea, optional)

What's different from the original method. Verify against the actual code, don't guess.

```
The region and data differ: Celtic Sea OBIS occurrence positions replace Tampa Bay water temperature sites from the Water Quality Portal. The Tampa Bay analysis is not re-run.

HEALPix is added. The paper compared H3 and dggridR, and did not index-scale dggridR's aperture-4 hexagons. dggridR is not tested here.

The paper reports the number of hexagon assignments changed. Here the main measure is the share of points changed, so the two percentages are not directly comparable. Uniform random points are added so that the geometric share can be compared with the paper's own geometric figure.

The paper covers one step, resolution 11 to 10. Larger jumps from the same fine scale are added.

H3 uses h3-py 4 rather than 3.6.4, whose h3_to_parent is now named cell_to_parent.
```

<!-- field: keyword -->
### Search keywords (Wikidata) (search/select, optional)

Provide labels (not QIDs) — the Wikidata search picks up labels.

- discrete global grid
- HEALPix
- hexagonal tiling
- Celtic Sea

<!-- field: discipline -->
### Search discipline (Wikidata) (search/select, optional)

Provide labels.

- geoinformatics

## Publication note

After publishing, paste the resulting URI into `nanopubs/PUBLISHED.md` step 04.
