# Discovery decisions

Carried over from the discovery session of 26 December 2026. `gh repo create --template` copies a
BLANK template and records none of this, so this file bridges the gap for the fresh in-repo
session and for `/init-template`.

## Target

**Bousquin, J. (2021).** Discrete Global Grid Systems as scalable geospatial frameworks for
characterizing coastal environments. *Environmental Modelling & Software* 146, 105210.
DOI `10.1016/j.envsoft.2021.105210`.

Single author: Justin Bousquin, US EPA, ORCID `0000-0001-5797-4322`. **Not "Lewin et al."** --
an earlier draft of this work invented that name from the abstract. The misattribution was caught
and corrected; do not reintroduce it.

**Open access, green.** Full text at PubMed Central `PMC8958999`
(https://europepmc.org/articles/PMC8958999). The Europe PMC `fullTextXML` endpoint returned 500
on 26 December 2026; NCBI efetch worked:

```
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC8958999&rettype=xml
```

Put the PDF in `paper/` before Phase 1. The paper has been read in full, so the summary below is
from the text, not the abstract.

## What the paper did

- **Study area:** Tampa Bay, as defined by the NCCA survey programme, chosen for being data-rich.
- **Systems compared:** dggridR (hex aperture-4) and H3 (hex aperture-7). HEALPix was not among
  them.
- **Data:** Water Quality Portal point water temperatures (1995-2020, surface only, above 5 m);
  NOAA Continually Updated Shoreline Product as line data, scored present/absent per hexagon;
  MUR 1 km daily sea surface temperature as grid data.
- **Networking:** NHDPlus `PlusFlow`. Ocean catchments and H3 hexagons overlapping or adjacent to
  a land catchment were added downstream of it; each open-water ocean catchment was given its four
  non-diagonal neighbours as downstream.
- **Three criteria:** aggregate data to the scales of existing frameworks, integrate data across
  frameworks, connect flows across the land-sea interface.
- **Its own conclusion is modest:** "even existing hexagon implementations are already an
  effective alternative to existing spatial frameworks." It does not claim H3 is optimal.

## The number this replication turns on

Not in the abstract. Section "Data scaling distortion" quantifies what H3's cheap index-based
scaling costs, because aperture-7 hexagons are **not congruent between scales**:

> "14.375% of the area of a parent scale unit is non-congruent with units of a child"

That is 7 percent of child area outside the parent and 7 percent of parent area outside the
children. Truncating the index changed **97 hexagon assignments in Tampa Bay, 5 percent of
the 1904 hexagons at scale 10**, relative to re-indexing the coordinates. That counts hexagons,
not observations. dggridR's aperture-4 is worse, about **43 percent** of child area
outside the parent, which is why he rules index-based scaling out for it entirely. His stated
remedy is to re-index from coordinates at each scale: the expensive path.

**HEALPix NESTED pays none of this.** Four children exactly partition their parent, so
`parent = cell >> 2` is simultaneously the cheap path and the exact one. Measured in
`healpix-connector`'s `examples/hierarchy_exactness.py`: the roll-up is about 300x cheaper than
rebuilding and agrees to 2.3e-13, against a double-precision step of 2.2e-16.

So "H3 was more performant ... moving between scales more efficiently" **stands**, and carries a
documented accuracy cost HEALPix does not have. That is the sharpest available form of the
qualification, and it is measured against a figure the paper publishes itself.

## Independent dataset

- OBIS occurrence records (https://api.obis.org)
- Natural Earth 10m ocean and lakes, public domain, for open water
- EMODnet Human Activities fishing intensity, **CC-BY-4.0, "No limitations on public access"**,
  originator Cogea Srl, derived by ICES from VMS
- CHELSA bioclimatic layers
- ICES statistical rectangles and ecoregions, **CC-BY-4.0**, from
  `gis.ices.dk/gis/rest/services/ICES_reference_layers/`
- EEA reference grid (ETRS89-LAEA, EPSG:3035) as a delivery target

**Protected Planet (WDPA) was deliberately rejected**: its terms bar sub-licensing "including
within Derivative Works", which a published DGGS conversion would be. Do not reach for it.

**EEA's data platform was down** on 26 December 2026 -- a purpose-built outage page, 503 on every
data subdomain (`sdi.`, `eunis.`, `natura2000.`) while `www.eea.europa.eu` stayed up. Natura 2000
vector is DOI `10.2909/91357f39-7866-41ce-b447-43905c364ec8`, CC-BY-4.0, eleven layers including
`HABITATS` and `HABITATCLASS` (a Member State's own reported composition, a far better validation
than the EUNIS raster alone). Retry it.

## Reusable software

- **`healpix-connector`** -- https://github.com/annefou/healpix-connector, MIT, public. The
  engine. Note the owner: it is **not** in the GRID4EARTH organisation, and
  `GRID4EARTH/healpix-connector` is a 404. A move has been discussed and has not happened.
- `healpix-geo` -- ellipsoidal HEALPix primitives
- `healpix-analyse` -- https://github.com/GRID4EARTH/healpix-analyse, the `obstacles` module
  (`open_fraction_from_polygons`, `passages_from_polygons`, `reachable_leaves`). **PyPI's latest
  release does not contain `obstacles`**; pin a git rev. It also requires `healpix-geo >= 0.5`,
  which exists only on PyPI -- conda-forge's newest is 0.4.1. The two halves of the stack
  therefore cannot share one conda environment yet; `healpix-connector` works around it with a
  `no-default-feature` pixi environment.
- `h3-py` -- for the comparison, in its own pixi feature so CI does not pull it

## What is already measured

All of it lives in `annefou/healpix-connector` on `main`, each figure produced by a committed
script that writes JSON to `examples/results/`. Reuse rather than recompute.

| question | script | result |
|---|---|---|
| hierarchy exactness | `hierarchy_exactness.py` | roll-up vs rebuild agrees to 2.3e-13, ~300x cheaper |
| adjacency isotropy | `grid_adjacency.py` | H3 1.03-1.06; HEALPix exactly 1.000 below 41.8 deg, 1.34-1.44 above, bounded ~1.85; lon/lat 1.00 to 11.47, unbounded |
| land-sea connectivity | `coastal_connectivity.py` | Celtic Sea depth 10: 5321 all-sea / 744 coastal / 980 land cells; 11724 edges; Lough Derg correctly cut off |
| reporting-grid delivery | `bmd_celtic_sea_grids.py` | EEA 10 km and 1 km, UTM; 0.0007 degC against a direct aggregation |
| equal-area fidelity | `grid_area_fidelity.py` | HEALPix and EEA both CV 0; lon/lat and ICES rectangles do not |
| ICES rectangles | `ices_rectangles.py` | codec validated against the live layer: 6000 rectangles, 0 mismatches |
| fishing intensity | `ices_fishing_intensity.py` | area correction does not reorder ICES ecoregions, but understates the Barents Sea by 85 percent |

## Drafts already written and validated

`nanopubs/drafts/02_aida.md` and `nanopubs/drafts/04_study.md` are filled and come back clean from
`validate_drafts` (zero errors, zero warnings). Field ids, labels and the study-type URI were
taken from the live templates on 26 December 2026, not from memory.

**The AIDA was split to satisfy atomicity.** The first version joined three findings with "and",
which `CLAUDE.md` forbids. What is in the draft is the scale-change finding alone:

> Changing scale in an aperture-7 hexagonal Discrete Global Grid System by truncating the cell
> index can assign data to a parent cell that does not contain the original coordinate.

A **second AIDA, on a separate Claim**, is still needed for the connectivity criterion. A
candidate, not yet refined:

> A Discrete Global Grid System connects flows across the land-sea interface by indexing the cells
> adjacent to a coastal catchment.

**CiTO relation for this chain: `confirms`**, decided 26 December 2026 once it was narrowed to scale
change: H3 behaves as the paper says, on new data. The reasoning below was written for the broader
comparison and now applies to the second Claim.

Expected CiTO relation for the broader comparison: **`qualifies`**. Not `confirms`, because the scale-change cost is real and
HEALPix avoids it; not `disputes`, because Bousquin's findings stand as measured. His
neighbour-identification result is explicitly **not contested**: H3 is the most isotropic of the
three grids tested, and the replication says so.

**Scope narrowed on 26 December 2026.** This chain now covers the scale-change finding only, which
is what its Quote and AIDA state, and `04_study.md` describes only what `notebooks/` runs.
Connectivity, adjacency and reporting-grid delivery belong to the second Claim.

## What is NOT yet demonstrated

State this honestly in the Outcome; do not let it drift into a claim.

1. **Whether the adjacency anisotropy changes a flow model's answer.** A 1.4x directional
   weighting is suggestive, not a demonstrated bias. Nothing yet shows it moves a least-cost path
   or a dispersal result. This is the one genuinely new piece of scientific work the study needs.
2. **The watershed half of the land-sea criterion.** No river network reachable to us carries a
   licence permitting a redistributable derivative (Hydrography90m is CC-BY-NC). The marine half
   is done; say that the other half is out of scope rather than implying coverage.
3. **Line data integration.** No source. Bousquin used NOAA CUSP.

## healpix-geo traps

`DOMAIN.md` used to ship a `healpix-geo` example that could not run: it called an `ang2pix` and a
`pix2ang` that do not exist, and `docs/eopf-zarr-conversion.md` passed a `level=` keyword and a
lowercase `"wgs84"` that both raise. That is fixed upstream
(ScienceLiveHub/forrt-replication-template#47, merged 26 December 2026) and the fix has been
copied into this repo, so `DOMAIN.md` here is correct and documents the traps itself.

Keeping them here too, because each is silent or near-silent and two have already cost real time:

- Resolution is **`depth`**, not `nside` (`nside = 2**depth`). Both are plain ints, so a mix-up
  raises nothing.
- The default is **`ellipsoid="sphere"`**. Omitting `ellipsoid="WGS84"` does not raise, it returns
  a *different cell*: at 7.5W 50N depth 10, sphere gives 3534306 and WGS84 gives 3534282. It is
  also case-sensitive, so `"wgs84"` raises.
- **`healpix_to_lonlat` returns longitude in [0, 360).** Fed to a grid specified in [-180, 180)
  it silently drops everything west of Greenwich. This cost a day in `healpix-connector`
  (`ices.py`, PR #12), and the failure was invisible because the function returns "" for a cell
  genuinely outside its grid.

## Next, in a fresh agent session inside this repo

1. `/init-template` -- bootstrap. Author is Anne Fouilloux, ORCID `0000-0002-1784-2920`,
   LifeWatch ERIC. The paper DOI is above.
2. Put the Bousquin PDF in `paper/`.
3. Phase 1: the verbatim Quote must be copied character-for-character from the PDF. Candidates are
   in the "Data scaling distortion" section; do not paraphrase, and do not quote from this file --
   quote from the paper.
4. `/import-from-nanopub` is worth running first. A **validated FORRT chain by the same author
   already exists** on the DGGS question, anchored on Sahr et al. 2003
   (`10.1559/152304003100011090`), verdict Validated / HighConfidence, CiTO `extends`. Its
   `limitations` field names the open parts verbatim, and this replication closes two of them.
5. Reuse the measurements above rather than recomputing them.
6. **Done, `tests/test_healpix_calls.py`: a test that the three healpix-geo traps cannot recur in
   our own code.** The upstream template now checks that its *docs* teach a real API
   (`scripts/check_doc_apis.py`, ScienceLiveHub/forrt-replication-template#48 and #49), but that
   is maintainer tooling for the template's docs and was deliberately **not** copied here: its CI
   job is hard-guarded to the template repo, so it would never run, and the pixi environment it
   needs would add roughly 3,900 lines to an already 14,000-line lockfile for nothing.

   The traps bite in the replication's own code, not in docs that are now correct and static, so
   guard them there instead. Roughly fifteen lines over the notebooks:

   - every `lonlat_to_healpix` and `healpix_to_lonlat` call passes `ellipsoid="WGS84"` -- omitting
     it does not raise, it silently returns a different cell
   - every `healpix_to_lonlat` result is wrapped before it meets anything specified in
     [-180, 180), because the function returns [0, 360)
   - no call passes `level=`; the parameter is `depth`

   This is the check that would have caught the `ices.py` bug in `healpix-connector`, which cost a
   day precisely because nothing raised.

## Standing constraints

- **Commits are authored as Anne only.** No `Co-Authored-By: Claude` trailer, no session line,
  anywhere. `USER_PREFERENCES.md` already defaults `add_co_authored_by_claude_trailer: false`;
  leave it false.
- **No PRs, branches or commits in the GRID4EARTH organisation.** Work stays under `annefou/`.
- This repository is **private** for now, by decision on 26 December 2026. Flip it public at
  Zenodo release time. Note that a private repo breaks the chain wizard's `?draft=<raw URL>`
  route, so either publish each step by hand in the Science Live UI or make the repo public first.
