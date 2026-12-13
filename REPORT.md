# Technosignature claims scorecard, December 2026: we checked every claim

**What this is.** In early December 2026, 24 objects were put forward in public as infrared-excess technosignature,
Dyson-sphere or waste-heat candidates. The sources were Skydex, pharaouk's ELG discoveries, chiefofautism's posts on X,
and the literature Hephaistos list that Skydex carries. We ran every one of them through one blind battery of
tests, frozen before any claim was looked at. The same battery also ran on known debris disks, a hot dust-obscured
galaxy, a young star and 20 plain stars. Eight further infrared-excess claims framed as natural dust are scored
separately (tier N).

**What a verdict means.**
- **NO EXCESS:** the infrared excess is not reproduced from AllWISE photometry against a photosphere model.
- **natural explanation SECURE / LIKELY:** a specific mundane cause is found, such as a blended background galaxy,
  a radio-loud AGN or a known young star.
- **UNEXPLAINED by contamination:** the excess is real and no contaminant was found. For a star, the default
  explanation is still warm circumstellar dust. *This is the verdict our own battery gives to four of the six famous
  debris disks we used as controls.* It is not a finding of anything artificial.

Frozen criteria: `CRITERIA_FROZEN.md` (sha in `FREEZE.txt`). Every change after the freeze: `AMENDMENTS.md`
(D1–D7, A1). Per-test output: `out/scorecard.csv`, `out/cache/*.json`, `out/neowise/`.

## 1. Controls, run first (stop rule passed)

| control | expected | got |
|---|---|---|
| C1: 6 known extreme debris disks (BD+20 307, HD 23514, TYC 8241-2652-1, ID8, HD 15407A, V488 Per) | excess reproduced | 6/6 reproduced. 4 UNEXPLAINED (+ known-disk flag); ID8 and TYC 8241 SECURE as young stars (SIMBAD Y*O / Y*?) |
| C2: hot DOG W1814+3412 | SECURE galaxy/AGN | SECURE (NVSS + LoTSS radio, hot-DOG colours, SIMBAD QSO) |
| C3: 20 random plain stars (seed 2026) | no excess | 0/20 false excesses (largest χ_W3 = 1.5) |
| C4: V1647 Ori | SECURE young star | SECURE (K-YSO) |

Calibration that matters for reading the claims: **UNEXPLAINED is where real debris disks land.**

## 2. Tier T: the 24 technosignature-framed claims

| verdict | n | claims |
|---|---|---|
| NO EXCESS | 5 | Hephaistos F, G, H, I, J |
| natural explanation SECURE | 1 | chief-4 (W3 flux belongs to a galaxy 9.1" away in Legacy forced photometry; the star's own W3 is χ = 2.5) |
| natural explanation LIKELY | 9 | CoRoT-102631100 (WISE neighbour, nb=2); ELG-2, ELG-3 (LoTSS radio; withdrawn by claimant); ELG-5 (W3 goes to compact galaxies 1.6" and 2.1" away, star χ = −9); Hephaistos-A, -B (RACS radio, B also f_star 0.46); Hephaistos-D (galaxy 3.0"); Hestia-1 (WISE neighbour, nb=2); WISE J1258+2725 (no Gaia star; LoTSS radio + hot-DOG colours W1−W2 = 1.62) |
| UNEXPLAINED by contamination | 9 | ELG-1, ELG-4, Hephaistos-C, Hephaistos-E, Hestia-2, Lehmann (Gaia DR3 1376763865657488512), chief-1, chief-2, chief-3 |

Full table with deciding tests, soft flags and N/A tests: `out/scorecard.csv`.

### What the post-hoc checks say about the nine UNEXPLAINED (exploratory, not part of the frozen verdict)

Two checks were added after the verdicts were seen, because the Lehmann case exposed a blind spot. They are
labelled post hoc and do not change any verdict. Table: `out/posthoc.csv`.
- (a) **Legacy residual image.** This is the image with the Tractor model subtracted. A hidden source under or
  beside the star shows up here.
- (b) **The star's own Tractor W3 flux.** This is the infrared flux Legacy forced photometry assigns to the star
  itself, rather than everything in the WISE beam.

| claim | Tractor on-star χ_W3 | residual image | NEOWISE W1/W2 (B5, info) | reading |
|---|---|---|---|---|
| ELG-1 | 38 | clean | variable, ΔW1 0.28 / ΔW2 0.47 mag (100th pct of matched field stars) | robust on-star excess; the claimant now calls it a warm debris disk |
| ELG-4 | 36 | saturated, uninformative | variable but small, ΔW1 0.06 / ΔW2 0.07 mag | robust on-star excess |
| Hestia-2 | 83 | saturated, uninformative | variable, ΔW1 0.22 / ΔW2 0.38 mag (100th pct) | robust on-star excess |
| Hephaistos-C | no Tractor WISE fit in this brick | clean | not variable | untested by B2 |
| Hephaistos-E | 11.5 (f_star 0.69) | possible compact source within ~1" | not variable | contamination possible |
| Lehmann | 18 | unmodelled extended source 2–3" NE | not variable | **pre-declared as an expected blend; the frozen battery missed it** |
| chief-1 | 3.3 (f_star 0.62) | saturated | not variable | weak on-star excess; PSF neighbour 4.7" away has W3 S/N 10 |
| chief-2 | duplicate Tractor model | compact source ~3–4" S | not variable | contamination likely |
| chief-3 | **−2.2** (no on-star excess) | clean; large galaxy ~10–15" NW | not variable | AllWISE χ 8.5 vs Tractor none: conflict |

Bottom line on tier T:
- Of 24 claims, 15 are either not reproduced or have a mundane cause found by the frozen battery.
- Of the other 9, the post-hoc checks point to contamination for 3–4 (Lehmann, chief-2, chief-3, perhaps
  Hephaistos-E).
- That leaves ELG-1, ELG-4, Hestia-2 and Hephaistos-C. For these, the excess sits on the star, and nothing we
  tested explains it except the default: warm dust, exactly like the debris-disk controls.

**How to read the NEOWISE column.** It is informational and never decides a verdict.
- False-flag rate: the 20 plain stars gave 3 single-band "variable" flags out of 40 band tests.
- Known debris disks vary strongly: V488 Per ΔW1 1.25 mag; ID8 and TYC 8241 at the 100th percentile.
- So variability fits warm dust and does not single anything out.
- CoRoT-102631100 is also strongly variable (ΔW2 0.53 mag).
- Hestia-1 and WISE J1258 have no NEOWISE visits matched.

## 3. Tier N: natural-dust claims (calibration, not headline)

8 claims:
- NO EXCESS: 1 (CWISE J061548, no AllWISE source within 3").
- LIKELY: 2 (Gaia DR3 1768914166695591296, galaxy 2.8"; WISE J195159, extended).
- UNEXPLAINED: 5 (Gaia DR3 6308812594204740352, 4404112795931977984, 2010421002384153472 (W4 only), TYC 1924-1119-1,
  WISE J052821).

## 4. Blind spots and failures (read these)

1. **Lehmann.** We pre-declared it as an expected B2 blend. It came out UNEXPLAINED, because its galaxy is not in
   the Tractor catalogue at all and shows only in the residual image. So the frozen battery cannot see a source that
   Tractor did not model. The post-hoc residual check catches it. A v2 battery should include that check with a
   threshold set on plain stars: resid_frac > 2× the C3 maximum of 0.0049.
2. **Bright stars (G ≲ 14.5) saturate** in Legacy, so the residual check says nothing for them (ELG-4, Hestia-2,
   chief-1, and four tier N stars). NEOWISE also saturates for the C1 controls.
3. **B2 needs Legacy coverage.** CoRoT-102631100, many C1 stars and three tier N claims are outside the footprint.
4. **D7 was made after seeing a verdict** (Hephaistos-A, SECURE → LIKELY). The epoch bug is real (4.06" vs 4.88"
   came from 10 years of proper motion), but the timing is disclosed.
5. **Subaru HSC-SSP: NOT USED** (the freeze allowed it only without sign-in; it was not tried in v1). **SPHEREx:**
   informational only by freeze; no new SPHEREx photometry in v1.
6. Conflict of interest: this lane's owner wrote Skydex #113 (Hephaistos vetting). The battery ran fresh, and the
   referee is told.

## 5. Listed, not scored
- Null-result findings: G-HAT K-III, Clarke exobelts, NIRPS laser lines, Breakthrough Listen maser null, Roman+WISE
  null, the hz-hosts-300k search.
- ELG-6–50: no infrared-excess claim.
- White-dwarf debris disks: a different regime.
- gwam's Roman PID 1089 C1–C3: transients. These go to the roman-live lane; the battery does not apply.

## 6. Reproduce
`scripts/01_targets.py` → `02_photcal.py` → `battery.py` → `04b_b0_dered.py` → `neowise.py` → `05_verdict.py`. The
exploratory checks are `06_residual_check.py` and `07_posthoc_table.py`. Public data only, no sign-in. Python env
via `uv` (`.venv`).
