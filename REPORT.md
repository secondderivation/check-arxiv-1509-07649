# Cosmology with Strong Lensing Systems

[1509.07649v1](https://arxiv.org/abs/1509.07649v1) · Review 0.1.0-rc1

**Partly reproduced.** The aperture correction recovers the central velocity dispersions of all 118 systems to the quoted precision.

**Limit:** The dark energy fits miss at least one reported value in every parameter summary. The limits depend on priors and the summary chosen.

## Checked scope

- Velocity dispersions in 118 lenses · Compare aperture and corrected dispersions and the inferred equation of state

Not checked: The original likelihood implementation and identification of the inputs behind Figure 6

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Table 1 — Aperture corrections recover the listed central dispersions to half a kilometre per second. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Table 2 — None of the tested constant equation of state fits recovers a centre and both offsets for the same parameter. | independent\_implementation | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude conducted the initial review. Codex checked selected results separately before comparison and critique. Shared data and conventions limit independence. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Recalculate 118 central velocity dispersions using the published aperture correction. The full analysis and documentary observations are outside this replay.
