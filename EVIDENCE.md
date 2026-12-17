# Velocity dispersions in 118 lenses | Evidence and limits

[Reviewed preprint 1509.07649v1](https://arxiv.org/abs/1509.07649v1) · [Journal record](https://doi.org/10.1088/0004-637x/806/2/185) · [Source versions, input URLs and checksums](SOURCES.json)

Table 1 gives the aperture radius, effective radius and measured dispersion. The dimensionless ratio of half the effective radius to the aperture radius enters with exponent −0.04. Each row passes after rounding. Narrow prior choices affect endpoints. The fixed slopes behind Figure 6 remain uncertain.

## What the code checks

Recalculate 118 central velocity dispersions using the published aperture correction. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence. The review does not establish a change to the published physical conclusions.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. The original likelihood implementation and identification of the inputs behind Figure 6 remain outside the checked scope.
