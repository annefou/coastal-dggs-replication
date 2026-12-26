# Paper summary

> Working scratchpad for Phase 1. It feeds the Quote / AIDA / Claim drafts and is not itself a nanopub. Everything here was read from `paper/bousquin-2021.pdf` (EPA author manuscript, PMC8958999). Page numbers are PDF pages.

**Reference paper:** Discrete Global Grid Systems as scalable geospatial frameworks for characterizing coastal environments

**DOI:** 10.1016/j.envsoft.2021.105210

**Authors:** Justin Bousquin (single author; US EPA, Gulf Breeze, FL)

**Year:** 2021

## Headline claim

> One source is the non-congruence of the aperture-7 hexagon units between scales when data is scaled by truncation, as it allows data to be assigned to a parent hexagon that does not overlap the original coordinate point (Fig. 8).

Section 3.4, "Data scaling distortion", page 10. Carried into `01_quote.md`.

This is not the paper's overall conclusion, which is that "even existing hexagon implementations are already an effective alternative to existing spatial frameworks" (page 15). It is the specific, measured claim this replication tests.

## Methodology summary

- **Systems:** H3 (Python v3.6.4, hexagons, aperture 7) and dggridR (R, hexagons, aperture 4). HEALPix was not tested; rHEALPix is only mentioned in the introduction.
- **Study area:** Tampa Bay, Florida, as defined by the NCCA survey program, chosen as data rich.
- **Data:** Water Quality Portal water temperatures, 1995 to 2020 (point); NOAA CUSP shoreline (line); MUR 1 km daily sea surface temperature (grid).
- **Sample sizes:** 12,356 unique sites returned, 9034 within Tampa Bay; 182,418 temperature results, 170,161 after pre-processing.
- **Scale matching:** average hexagon area compared with NHDPlus catchments, ATTAINS waterbodies and WBD HUC-08.
- **Networking:** hexagons and ocean catchments added to the NHDPlus PlusFlow table downstream of land catchments.
- **Scaling test:** sites indexed at H3 scale 11, moved to scale 10 by `h3_to_parent`, and compared with re-indexing the coordinates at scale 10. No statistical model.

**Headline numerical results (pages 10-11):**

| Quantity | Value |
|---|---|
| Parent area non-congruent with its children, H3 aperture 7 | 14.375% (7% child area outside parent, 7% parent area outside children) |
| Hexagon assignments changed by index-based scaling | 97, "5%" of 1904 scale-10 hexagons |
| Child area outside the parent, dggridR aperture 4 | ~43% |

## Replication design choice

- [ ] **Reproduction Study** — direct reproduction: same methodology, same tools.
- [x] **Replication Study** — replication with different methodology or conditions.
- [ ] **Reproduction/Replication Study** — both.

The grid family (HEALPix NESTED on WGS84), region (Celtic Sea) and data all differ from the paper's, so this is an independent test and not a re-run. Tampa Bay is not re-analysed.

## Notes for downstream drafts

- **The 5% counts hexagons, not observations.** The paper says the comparison missed sites wrongly assigned to a parent that already held another site, so it is not a rate of misassigned data.
- **The paper's scale-10 count is inconsistent:** 2904 hexagons on page 10, 1904 on page 11. 97 is 5.1% of 1904 and 3.3% of 2904, so 1904 fits the stated 5%. Coarsening from 2293 scale-11 hexagons also cannot give 2904.
- **The paper says truncation "allows" misassignment.** The AIDA should not imply it happens to every observation.
- **The author already gives the remedy:** re-indexing the coordinates at the new scale avoids the distortion, and was not costly at scale 11 (page 14).
