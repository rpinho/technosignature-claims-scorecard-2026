# Technosignature claims scorecard, December 2026

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25147066.svg)](https://doi.org/10.5281/zenodo.25147066)

Between 1 and 13 December 2026, people posted 24 objects as infrared-excess technosignature, Dyson-sphere or
waste-heat candidates. I took every one I found in three public feeds and ran them through one battery of tests,
frozen before any claim was looked at:
- Skydex, including the literature Hephaistos A–J list it carries;
- pharaouk's ELG discoveries;
- five objects relayed from posts on X.

The same battery ran first on controls: known debris disks, a hot dust-obscured galaxy, young stars and 20 plain
stars.

The verdicts are natural explanation SECURE, LIKELY, or UNEXPLAINED by contamination. UNEXPLAINED is the verdict
5 of the 6 famous debris disks get. It means the excess is real and on the star as far as these data can tell, and
warm dust is the default explanation. It is not a claim of anything artificial.

## Result (24 technosignature-framed claims)

| frozen verdict | n |
|---|---|
| no excess at the frozen 5σ threshold | 5 (Hephaistos F–J; F and G marginal) |
| natural explanation SECURE | 1 (chief-4) |
| natural explanation LIKELY: a soft flag fired, no contaminant shown | 9 |
| UNEXPLAINED by contamination | 9 |

What the deblended Legacy Surveys forced photometry shows. This sorting is post hoc and labelled as such:

| group | n |
|---|---|
| no excess on the star itself | 2 (chief-3, chief-4) |
| no star, or a galaxy by claim | 3 (ELG-2, ELG-3, WISE J1258+2725) |
| deblend impossible or unreliable | 5 (ELG-5, Hephaistos-C, CoRoT-102631100, chief-1, chief-2) |
| excess on the star, no infrared neighbour within 7" | 6 (ELG-1, ELG-4, Hestia-2, Hephaistos-A, Hephaistos-E, Lehmann) |
| excess on the star, shared with a neighbour within 7" | 3 (Hestia-1, Hephaistos-B, Hephaistos-D) |

- For ELG-1, ELG-4 and Hestia-2, nothing I ran found a contaminant.
- The Lehmann object has an unmodelled galaxy in the Legacy residual image, and its finder calls it a false
  positive.
- The technosignature framing of the five objects relayed from X (chief-1…4, WISE J1258+2725) is **not verified**:
  I did not read the original posts.

Full write-up: [REPORT.md](REPORT.md). Facts for anyone quoting this: [LAUNCH_FACTS.md](LAUNCH_FACTS.md).

## How it was checked

- **Pre-registration.** Criteria and claim list were frozen before any claim was run: [CRITERIA_FROZEN.md](CRITERIA_FROZEN.md),
  with hashes in [FREEZE.txt](FREEZE.txt).
- **Amendments.** Every later change is in [AMENDMENTS.md](AMENDMENTS.md) with its before/after verdicts
  (D1–D13, A1).
- **Disclosures.** Some changes were made after seeing a verdict, and the code was not covered by the freeze.
  Both are stated there. [FREEZE_CODE.txt](FREEZE_CODE.txt) hashes the code as released.
- **Referee.** Two rounds by a blind AI referee in a clean room: REVISE, then MINOR REVISION. Reports:
  [REFEREE_REPORT_r1.md](REFEREE_REPORT_r1.md), [REFEREE_REPORT_r2.md](REFEREE_REPORT_r2.md).
- **Blind spots.** Read section 4 of the report: saturated stars, the 12" deblend radius, the Legacy footprint,
  and the failed Lehmann prediction.
- **Conflict of interest.** I wrote one of the Skydex vetting notes (#113) for the Hephaistos list.

## Credit

The claims are from:
- Farouk Elghamry (pharaouk, ELG-1–5);
- Paul Barbaste (Hestia);
- Suazo et al. 2024, MNRAS 531, 695 (Hephaistos A–J);
- Tim Lehmann;
- Sahin Torlakcik / Dyson Atlas (CoRoT-102631100);
- chiefofautism.

The natural-dust claims are from David Jimenez Alba, Rhys Sullivan, Hendrik, Adam Betka, Marce Coll and
parker-spec. Data: AllWISE and NEOWISE (IRSA), Legacy Surveys DR10, Gaia DR3, 2MASS, FIRST, NVSS, VLASS, LoTSS
DR2, RACS, SIMBAD, NED, SPICY.

## Reproduce

```bash
uv venv && uv pip install -r requirements.txt
python scripts/01_targets.py && python scripts/02_photcal.py && python scripts/battery.py
python scripts/04b_b0_dered.py && python scripts/neowise.py && python scripts/05_verdict.py
```

Public data only, no sign-in. The Tractor brick files download on first run. Post-hoc and late checks:
`scripts/06_residual_check.py` to `scripts/09_c4_frozen.py`.

## How this was made

I directed the work. AI agents (Claude) wrote the code and ran the analysis. A separate blind AI referee re-derived
the numbers in two rounds. Not peer-reviewed.

License: CC-BY-4.0.
