# Replication design: DGGS for coastal environments

Working draft. Started 26 December 2026, revised the same day once the measurements landed.

**Target.** Bousquin, J. (2021), Discrete Global Grid Systems as scalable geospatial frameworks for
characterizing coastal environments. *Environmental Modelling & Software*.
[doi:10.1016/j.envsoft.2021.105210](https://doi.org/10.1016/j.envsoft.2021.105210).
Single author, Justin Bousquin (US EPA), ORCID 0000-0001-5797-4322. 53 citations, influence
class C4. Replication Radar status: **open**, no verdicts, no claims extracted. **Open access**
via PubMed Central, PMC8958999; read in full on 26 December 2026.

(An earlier draft of this file cited it as "Lewin et al.", a name I invented from the abstract
without checking. Corrected here and in the repository by PR #14.)

**Criterion targeted: 3, "connect flows across the land-sea interface."** Chosen over criteria 1
and 2 because it is the only one of the three that is ecology rather than data plumbing, and
because it is where HEALPix is plausibly *worse* than H3. Criteria 1 and 2 ask whether a grid
preserves quantities, which equal area settles; criterion 2's claim is already in the corpus with
three verifications. Criterion 3 asks whether a grid preserves relationships.

**Relation to our existing chain.** A claim of ours is validated once already
(`10.5281/zenodo.19848749`, anchored on Sahr et al. 2003): the HEALPix family is fit for purpose as
the common DGGS substrate for biodiversity x Copernicus EO x Destination Earth integration.
Connectivity is a *different purpose*. Establishing where that claim stops is the contribution,
which is why this is designed so a result against HEALPix is publishable.

---

## What the paper claims

From the abstract, verbatim:

1. "geospatial frameworks at the land-sea interface are either adapted from open-water frameworks
   or extended from watershed frameworks" (the problem)
2. "dggridR was simpler with more flexibility to match scales and use smaller units"
3. "**H3 was more performant, identifying neighbors and moving between scales more efficiently**"
4. "Point, line and grid data were aggregated to H3 units ... H3 performed these additional tasks
   well."

Three criteria: aggregate to the scales of existing frameworks, integrate data across frameworks,
**connect flows across the land-sea interface**. The systems compared were dggridR and H3.
**HEALPix was not among them.**

### What it actually did, from the full text

- **Study area:** Tampa Bay, as defined by the NCCA survey programme, chosen for being data-rich.
- **Data:** Water Quality Portal point water temperatures (1995-2020, surface only, above 5 m);
  NOAA Continually Updated Shoreline Product as the line data, scored present/absent per hexagon;
  MUR 1 km daily sea surface temperature as the grid data.
- **Resolutions:** dggridR hex aperture-4, H3 hex aperture-7.
- **Networking:** NHDPlus `PlusFlow`. Ocean catchments and H3 hexagons overlapping or adjacent to
  a land catchment were added downstream of it; each open-water ocean catchment was given its four
  non-diagonal neighbours as downstream. H3 neighbours come from its own index methods (`hexRange`).
- **Its own conclusion is modest:** "even existing hexagon implementations are already an effective
  alternative to existing spatial frameworks". It does not claim H3 is optimal.

### The number the comparison actually turns on

Not in the abstract. Bousquin quantifies what H3's cheap index-based scaling costs, because
aperture-7 hexagons are **not congruent between scales**:

> "14.375% of the area of a parent scale unit is non-congruent with units of a child"

That is 7 percent of child area outside the parent and 7 percent of parent area outside the
children. Truncating the index changed **97 hexagon assignments in Tampa Bay, 5 percent of
the 1904 hexagons at scale 10**, relative to
re-indexing the coordinates. dggridR's aperture-4 is worse, about **43 percent** of child area
outside the parent, which is why he rules index-based scaling out for it entirely. His stated
remedy is to re-index from coordinates at each scale: the expensive path.

**HEALPix NESTED pays none of this.** Four children exactly partition their parent, so
`parent = cell >> 2` is simultaneously the cheap path and the exact one.
`examples/hierarchy_exactness.py` measures the roll-up at about 300x cheaper than rebuilding and
agreeing to 2.3e-13, against a double-precision step of 2.2e-16.

So "H3 was more performant ... moving between scales more efficiently" **stands**, and carries a
documented accuracy cost HEALPix does not have. This is the sharpest available form of the
qualification, and it is measured against a figure the paper publishes itself rather than one we
chose.

---

## What is now measured (merged, PR #13)

### Adjacency isotropy, `examples/grid_adjacency.py`

Spread (max/min of a cell's edge-neighbour distances) at matched cell area:

| latitude | HEALPix d10 | H3 r6 | lon/lat |
|---|---:|---:|---:|
| 0 | **1.000** | 1.043 | 1.000 |
| 30 | **1.000** | 1.040 | 1.155 |
| 41 | **1.000** | 1.042 | 1.325 |
| 45 | 1.344 | **1.043** | 1.414 |
| 60 | 1.396 | **1.045** | 2.000 |
| 85 | 1.442 | **1.034** | **11.474** |

Three findings, in the order they matter:

- **H3 is the most isotropic**, 1.03 to 1.06 at every latitude. Bousquin is right about
  neighbours and that finding should stand. Not perfectly isotropic: hexagons distort on the
  icosahedron too.
- **HEALPix is exactly isotropic below 41.8 degrees** and 1.34 to 1.44 above, the break being
  where it leaves its equatorial belt (`|sin lat| = 2/3`). Swept over all longitudes and depths 6
  to 13, the polar-cap median moves only from 1.3939 to 1.3965: **refining does not reduce it.**
  It is patterned, with a 45 degree longitude period from 1.77 at a base pixel edge to 1.00 at its
  centre, so a model assuming a uniform step would show artefacts aligned to the base pixel
  lattice.
- **But HEALPix beats lon/lat at every latitude** and its distortion is **bounded** at about 1.85
  where lon/lat's is not. Most biodiversity and climate data ships on a lon/lat grid, so HEALPix is
  a large improvement on the status quo even while H3 is better still.

The bias only bites a model that assumes a uniform step. Weighting each edge by true geodesic
distance handles it exactly, at a convenience and performance cost.

Also checked and *not* the problem: exactly 24 cells per depth have 7 neighbours instead of 8, a
constant count, so 0.012 percent at depth 7 and 24 of 805 million at depth 13. H3 has its own 12
pentagons. And the equatorial edge-to-vertex ratio of 1.41 is sqrt(2), correctable by a constant.

### The chain, `examples/coastal_connectivity.py`

**No graph code was written.** `healpix_analyse.obstacles` already implements criterion 3 and is
more careful than anything we would have produced: `open_fraction_from_polygons` (sea share per
cell, error bounded at `2**-refine`, with a floor so a channel narrower than a sub-cell still
counts as open), `passages_from_polygons` (edges, where two cells join only when sea meets their
*shared edge*), `reachable_leaves` (components, keeping the basin holding a point).

Celtic Sea with the Bristol Channel and Lough Derg, depth 10, Natural Earth 10m ocean and lakes:

| step | time | result |
|---|---:|---|
| open fraction | 0.78 s | 5,321 all sea, 744 coastal, 980 land, 230,629 km2 |
| passages | 0.48 s | 11,724 edges over 6,065 wet cells, mean degree 3.87 |
| reachable | 0.02 s | 6,056 in the basin, 9 wet but cut off (Lough Derg) |

The Bristol Channel narrows below one cell and stays connected, which is what the floor is for.

Of 21,321 OBIS records, 99.59 percent are in the reachable sea; 87 are on dry cells, spanning 92
ICES statistical rectangles.

---

## Two corrections the data forced

**Records on land are not errors.** Of the 87, 53 are *Larus fuscus* and most of the rest are other
birds. OBIS holds marine-associated birds and a gull on a beach is a correct record. An automated
"on land, therefore discard" filter would discard valid seabird records. Connectivity is **triage**:
it selects what a taxonomist should look at.

**OBIS's own ON_LAND flag is silent, not negative.** Zero of 21,321 records carry any flag, and
`obis.FIELDS` does request `flags`. So it cannot serve as a control in this region, and a
comparison that read 87-versus-0 as disagreement would have been wrong.

---

## What is covered, and the one real gap

| criterion | status |
|---|---|
| 1, aggregate to existing scales | **done.** EEA 1 km and 10 km, UTM, ICES rectangles, ICES ecoregions, EMODnet c-squares, measured to 0.0007 degC at EEA 10 km |
| 2, integrate point, grid and polygon data across frameworks | **done for points, grids and polygons.** OBIS, CHELSA, EMODnet, Natura 2000 and ICES polygons as cell sets |
| 2, *line* data | **not done.** We have no line source |
| 3, flows across the land-sea interface | **marine half done.** Open water, passages, basins, on real coastlines |
| 3, river and watershed half | **not done.** Needs a network; Hydrography90m is CC-BY-NC, which bars a redistributable derivative |

The earlier draft said criterion 3 was blocked on flow data. That was wrong for the marine case:
`open_fraction_from_polygons` wants open-area polygons, and for the sea that is the complement of
the coastline, which Natural Earth supplies in the public domain.

---

## What remains before a claim can be published

1. ~~Read the paper in full.~~ **Done, 26 December 2026** (PMC8958999). Study area, data, method
   and the scaling-distortion figures are above. It also corrected the authorship.
2. **Show the anisotropy changes a flow model's answer, or show it does not.** A 1.4x directional
   weighting is suggestive; nothing yet demonstrates it alters a least-cost path or a dispersal
   result. Without this the measurement is geometry, not a finding about modelling.
3. **A line or network source** under a licence permitting a redistributable derivative, if the
   watershed half of criterion 3 is to be in scope.
4. **Scaffold** from `github.com/ScienceLiveHub/forrt-replication-template` once 1 and 2 are
   settled, writing a discovery handoff so the in-repo session starts with target, data and
   software chosen. The chain is Quote -> Claim -> Study -> Outcome -> CiTO, and must use
   independent data and method, which ours is: different grid family, region and data.
5. **Write the atomic claim.** Now possible, and it should be about scale change rather than
   adjacency, since that is where the paper publishes a number we can beat exactly.
6. **Superseded for the first chain, which is narrowed to scale change and uses `confirms`; see
   `DISCOVERY.md`.** For the broader comparison, the expected CiTO relation is **`qualifies`**, not `confirms` or `disputes`: H3's advantage on
   neighbours is real and should stand, and the contribution is that the comparison omitted a grid
   for which index-based scaling is exact, and omitted the lon/lat baseline that most real data
   actually uses.

---

## Two things to raise upstream, not fix here

- **The GRID4EARTH stack is split across package channels.** `healpix-analyse` requires
  `healpix-geo >= 0.5`, which exists only on PyPI; conda-forge's newest is 0.4.1, which is what
  `healpix-connector` pins. The two halves of the project's own stack cannot currently share one
  conda environment. Our `connectivity` feature works around it with `no-default-feature` and a
  PyPI `healpix-geo`. The fix is a conda-forge release of `healpix-geo 0.5`.
- **`healpix-analyse` has no `obstacles` on PyPI.** Its published releases predate the module, so
  we pin a git commit. Worth a release.
