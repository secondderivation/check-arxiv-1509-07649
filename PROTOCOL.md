# Review protocol for 1509.07649v1

Public edition of the original decision rules, with scope qualifications in EVIDENCE.md. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 denotes a minor issue and S1 a local review flag. R means a match, W a weaker match and M a miss. A denotes the first implementation and B the independent one.

See [the numerical conventions](conventions.json). The convention file uses dataset names in place of local paths. The original conventions and control records are fingerprinted for provenance.

## Original decision rules

~~~text
Tolerance = half-unit of the last printed digit + k x printed 1 sigma (k = 0.05 centre, 0.07 offsets). R inside, W inside twice, else mismatch, per reading (convention variant x E1/E2 x W1/W2 x centre mean/median/mode/best fit x equal-tail/HPD). Reproduced if R under at least one named reading, full matrix reported. Mismatch under every reading: S0 candidate; w centre off by > 0.5 printed sigma under every reading for a convention: S1 review flag. Prior-edge mass > 5 %: prior-bounded, lower limits not interpretable. C2 outside rounding: S0 table note.
~~~

## Current scope

Compare aperture and corrected dispersions and the inferred equation of state. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
