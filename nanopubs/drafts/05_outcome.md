# 05 — FORRT Replication Outcome

> Run the pre-flight checklist in `docs/forrt-form-fields.md` § Pre-flight checklist before drafting.
>
> **Verify the actual numerical results first** by reading `results/` and `notebooks/03_analysis.py`. Don't quote numbers from memory. See `docs/verify-before-drafting.md`.

## Field-by-field draft

<!-- field: outcome -->
### Short URI suffix for outcome ID (text input, required)

Slug. Use kebab-case.

```
coastal-dggs-index-scaling-outcome
```

<!-- field: label -->
### Plain-text label for the outcome (text input, required)

Descriptive title.

```
Index truncation misassigns points in H3 and not in HEALPix: Celtic Sea outcome
```

<!-- field: study -->
### Choose study (search/select, required)

URI of the Replication Study published in step 04. Pull from `nanopubs/PUBLISHED.md`.

```

```

<!-- field: repo -->
### Repository URL (text input, required)

Use the Zenodo **version DOI** URL for the release the results came from — not a
bare branch URL, and not the concept DOI.

> **Why not the bare repo URL.** `https://github.com/ORG/REPO` names a *moving
> branch*. This Outcome asserts "this code produced this number", in a signed,
> immutable record. A branch URL means that assertion points at whatever `main`
> happens to be years from now — code that may never have produced the number
> above. A concept DOI has the same flaw: it resolves to the latest version.
> The version DOI pins the exact release. `docs/chain-decision-tree.md` § Anchor
> ranks the options: SWHID > Zenodo DOI > repo URL > Wayback.
>
> Both DOIs and the SWHID are in `CITATION.cff` under `identifiers:`, recorded
> automatically at release by `.github/workflows/release-identifiers.yml`. Take
> the one described as *"Version DOI"*.

```
https://doi.org/{{ZENODO_VERSION_DOI}}
```

<!-- field: date -->
### Choose completion date (text input, required)

```
2026-12-26
```

<!-- field: validationStatus -->
### Choose validation status (dropdown, required)


This dropdown maps to the CiTO intention in step 06: Validated → `confirms`, PartiallySupported → `qualifies`, Contradicted → `disputes`.

- [ ] contradicted
- [ ] inconclusive
- [ ] not tested
- [ ] partially supported
- [x] validated

<!-- field: confidenceLevel -->
### Choose confidence level (dropdown, required)

- [x] high - Strong evidence, mostly agrees with original
- [ ] low - Limited evidence, significant disagreement
- [ ] moderate - Adequate evidence, partial agreement
- [ ] very high - Extensive evidence, high agreement with original
- [ ] very low - Minimal evidence, major disagreement

<!-- field: conclusion -->
### Describe the overall conclusion about the original claim (textarea, required)

Substantive interpretation. Headline comparison: replication's number vs the paper's number, sign + significance.

```
The claim holds in a new region with new data. Moving from H3 resolution 11 to resolution 10 by truncating the index placed 7.2 percent of uniformly drawn points in a parent cell that does not contain them. This agrees with the 7 percent of child area outside the parent that Bousquin (2021) derived from the geometry. Real occurrence sites in the Celtic Sea gave the same share, 7.2 percent.

The effect does not extend to every hierarchical grid. In HEALPix with NESTED ordering on the WGS84 ellipsoid, truncating the index and re-indexing the coordinates gave the same cell for every point. This is what exact nesting implies, so it confirms the implementation and is not a surprising result. The misassignment therefore comes from cells that do not nest, not from scaling by index as such.
```

<!-- field: evidence -->
### Describe the evidence that supports your conclusion (textarea, required)

Numerical results, test statistics, model coefficients. Read directly from `results/`.

```
H3 resolution 11 to 10, truncated parent against re-indexed coordinates:
- Uniform points: 71,598 of 1,000,000 changed cell (7.16 percent).
- OBIS sites: 129 of 1,790 changed cell (7.21 percent), carrying 5.98 percent of the records.
- 118 of 1,574 occupied resolution 11 cells held at least one changed site. The number of sites came out wrong in 223 resolution 10 cells, where 1,436 are occupied when coordinates are re-indexed.

H3 resolution 11 to each of 9, 8, 7 and 6: between 6.13 and 6.55 percent of uniform points and between 5.75 and 8.60 percent of sites changed cell, so the error did not accumulate steadily.

HEALPix depth 17 to each of 16 to 10: 0 of 1,000,000 uniform points and 0 of 1,790 sites changed cell.

All values are in results/scale_change.csv.
```

<!-- field: limitations -->
### Describe what limits the conclusions of the study (textarea, optional)

Honest caveats. If the result is partial or contradicted, say so plainly. Don't overclaim.

```
One region was tested, 11W to 4W and 48N to 53N. H3 cells vary in shape and size over the globe, so the share may differ elsewhere.

The paper's 5 percent counts changed hexagon assignments and the percentages here count points, so the two should not be compared. The agreement is with the paper's geometric figure. Its Tampa Bay analysis was not re-run.

The sites are unique coordinates of occurrence records, which cluster where people sampled. Only 1,410 of the 21,321 records state a position uncertainty, with a median of 100 m, and 62 percent of those exceed the 76 m edge of a resolution 10 cell. At this scale such records may be in the wrong cell whichever grid or method is used. The uniform points do not have this problem.

OBIS is a live database, so a later download may return slightly different records. The uniform sample has a fixed seed and does not depend on it.

Only assignment was tested, not computing cost, neighbour finding or the effect on a later analysis. As the paper notes, re-indexing the coordinates at the new scale avoids the error in H3.
```

## Publication note

After publishing, paste the resulting URI into `nanopubs/PUBLISHED.md` step 05.
