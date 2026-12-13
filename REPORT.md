# Technosignature claims scorecard, December 2026: we checked every claim we found in three public feeds

**What this is.**
- We took 24 objects put forward in public, 1–13 December 2026, as infrared-excess technosignature,
  Dyson-sphere or waste-heat candidates, and ran them through one battery frozen before any claim was looked at.
- **Sources** (column `source` in `claims/claims_frozen.csv`):
  - Skydex, including the literature Hephaistos A–J list it carries;
  - pharaouk's ELG discoveries;
  - five objects (chief-1…4, WISE J1258+2725) whose coordinates were relayed from posts on X. This lane did not
    read the wording of those posts, so their technosignature framing is **not verified here**.
- Hestia-1 and Lehmann are in tier T because their projects are framed that way, even though their finders
  themselves favour natural dust (Hestia-1) or call it a false positive (Lehmann).
- The same battery ran on known debris disks, a hot dust-obscured galaxy, YSOs and 20 plain stars.
- Eight infrared-excess claims framed as natural dust are scored separately (tier N).

**Files.**
- Frozen criteria: `CRITERIA_FROZEN.md` (sha in `FREEZE.txt`).
- Every change after the freeze, including what the freeze did not cover (the code): `AMENDMENTS.md` (D1–D12, A1).
- Blind referee report and our response: `REFEREE_REPORT_r1.md`, `AMENDMENTS.md` round 2.
- Per-test output: `out/scorecard.csv`, `out/cache/*.json`, `out/neowise/`.

## 1. Controls

| control | expected (frozen) | got |
|---|---|---|
| C1: 6 known extreme debris disks (BD+20 307, HD 23514, TYC 8241-2652-1, ID8, HD 15407A, V488 Per) | excess reproduced; UNEXPLAINED + known disk | 6/6 reproduced. 5 UNEXPLAINED (4 with the K-DISK flag; V488 Per is not in Cotten & Song). ID8 SECURE as a young star (SIMBAD Y*O) |
| C2: hot DOG W1814+3412 | colour flag | flagged; SECURE (NVSS + LoTSS radio, hot-DOG colours, SIMBAD QSO) |
| C2: Lehmann case, declared before running | B2 blend flag | **failed**: UNEXPLAINED (section 4) |
| C3: 20 random plain stars (seed 2026) | ≤ 2 false excesses | 0/20 (largest χ_W3 = 1.5). W3 only; not a clean hold-out (AMENDMENTS, D4 disclosure) |
| C4: NEOWISE pipeline (run late, D12) | a variable YSO flagged, a constant star not | 1 of 1 measurable SPICY YSO flagged (2 of 3 N/A: crowded-field artefact flags); constant star not flagged |
| extra: V1647 Ori through the full battery (role label `C4` in `scorecard.csv`, kept for history) | — | SECURE young star |

**UNEXPLAINED is where real debris disks land: 5 of the 6 controls.**

## 2. Tier T: the 24 technosignature-framed claims

### 2a. Frozen verdicts

| frozen verdict | n | claims |
|---|---|---|
| NO EXCESS (below the frozen 5σ threshold) | 5 | Hephaistos F, G, H, I, J |
| natural explanation SECURE | 1 | chief-4 |
| natural explanation LIKELY (a soft flag fired; this does **not** mean a contaminant was shown) | 9 | CoRoT-102631100, ELG-2, ELG-3, ELG-5, Hephaistos-A, -B, -D, Hestia-1, WISE J1258+2725 |
| UNEXPLAINED by contamination | 9 | ELG-1, ELG-4, Hephaistos-C, -E, Hestia-2, Lehmann (Gaia DR3 1376763865657488512), chief-1, -2, -3 |

### 2b. The same 24 sorted by what the deblended data show

This sorting is post hoc, which is why it is reported next to the frozen verdicts rather than replacing them.
- "On-star χ" is the excess of the star's own flux in Legacy Surveys DR10 Tractor forced WISE photometry over its
  photosphere.
- AllWISE, by contrast, measures everything in a 6.5" beam.
- Table: `out/posthoc.csv`.

| group | n | claims and the deciding numbers |
|---|---|---|
| **A. Excess not detected at the frozen threshold** | 5 | Hephaistos H, I, J (W3 S/N ≈ 2). F and G are marginal (combined χ 5.4 and 4.7, both bands positive). F also has a W3-bright galaxy 8.1" away (Tractor W3 S/N 14). Its Tractor W4 is noise-dominated in this field (neighbours swing between −13σ and +20σ), so the on-star W4 value is not used. G has a published VLBI radio AGN (arXiv:2501.05152) |
| **B. No star, or a galaxy by claim** | 3 | ELG-2, ELG-3 (galaxies; withdrawn by their discoverer; LoTSS radio). WISE J1258+2725 (no Gaia star within 2"; LoTSS radio and hot-DOG colours W1−W2 = 1.62; COMAi galaxies within 1.3–4.7") |
| **C. Deblended photometry puts no excess on the star** | 2 | chief-4 (on-star χ = 2.5; a galaxy 9.1" away has W3 S/N 21.5, so SECURE). chief-3 (on-star χ = −2.2; galaxies 12.3" and 15.0" away with W3 S/N 26 and 105, just outside the frozen 12" radius; AllWISE and Tractor disagree, and what carries the AllWISE excess is not shown) |
| **D. Deblend impossible or unreliable** | 5 | ELG-5 (star 65% *below* its photosphere next to compact galaxies 1.6" and 2.1" away: the sum is fixed, the split is degenerate). Hephaistos-C (the whole Legacy brick has no WISE forced photometry: excess seen in AllWISE only). CoRoT-102631100 (outside the Legacy footprint; AllWISE nb = 2). chief-2 (two degenerate Tractor models at the star, W3 +6631 / −6117 nmgy; a compact source 3–4" S in the residual image). chief-1 (on-star χ = 3.3, at the cut; a PSF source 4.7" away with W3 S/N 10.1, and W3-bright sources 13–17" away up to S/N 76; optically masked in Legacy) |
| **E1. Excess on the star; no W3 neighbour within 7"** | 6 | ELG-1 (χ 38), ELG-4 (36), Hestia-2 (83), Hephaistos-A (27), Hephaistos-E (11.5), Lehmann (18) |
| **E2. Excess on the star but shared with a W3 neighbour within 7" (split partly degenerate)** | 3 | Hestia-1 (χ 44, f_star 0.65; the neighbour 5.4" away is the brighter star TYC 5314-1934-1, W3 S/N 47). Hephaistos-B (15, f_star 0.46; REX 6.8" away, S/N 14). Hephaistos-D (10; faint galaxy 3.0" away, S/N 5) |

Caveats inside group E (E1 and E2 together):
- **Lehmann** has an unmodelled extended source 2–3" NE in the Legacy residual image, and its finder's own verdict
  is "false positive".
- **Hephaistos-E** shows a possible compact residual within ~1".
- **Hephaistos-A and -B** each have a RACS radio source consistent with the star's own position, which is not a
  demonstrated contaminant.
- **Saturation.** ELG-4, Hestia-2 and Hestia-1 are saturated in Legacy optical. B2 should have been N/A for them under the frozen text (D13). Their WISE forced fluxes are still reported.
- **The clean cases.** ELG-1, ELG-4 and Hestia-2 have the excess on the star with no contaminant found by anything
  we ran. ELG-4 and Hestia-2 saturate in Legacy optical, so the residual-image check is uninformative for them.
- **Warm dust is the default explanation** for all of group E. The discoverer of ELG-1 and ELG-4 now describes them
  the warm debris-disk reading: ELG-1 as a "warm debris-disk candidate", and for ELG-4 a warm circumstellar debris disk is "the leading natural interpretation" (`claims/source_notes.md`).

### 2c. NEOWISE (B5, informational; never decides a verdict)

- **Variable, at the top of their brightness-matched field stars:**
  - ELG-1 (ΔW1 0.28 / ΔW2 0.47 mag, above all 19 controls);
  - Hestia-2 (0.22 / 0.38);
  - CoRoT-102631100 (0.27 / 0.53);
  - ELG-4, small (0.06 / 0.07).
- **No light curve:** Hestia-1 and J1258 have too few matched visits.
- **The others:** not variable.
- **For calibration:**
  - known debris disks vary strongly (V488 Per ΔW1 1.25 mag);
  - plain stars give 3 single-band flags out of 40 band tests;
  - variability fits warm dust and singles nothing out.

## 3. Tier N: natural-dust claims (calibration, not headline)

8 claims:
- NO EXCESS: 1 (CWISE J061548, no AllWISE source within 3").
- LIKELY: 2 (Gaia DR3 1768914166695591296, a galaxy 2.8" away; WISE J195159, extended).
- UNEXPLAINED: 5 (Gaia DR3 6308812594204740352, 4404112795931977984, 2010421002384153472 (W4 only; W4 false-excess
  rate untested), TYC 1924-1119-1, WISE J052821).

## 4. Blind spots, failures and departures (read these)

1. **Lehmann.** We pre-declared a B2 blend and got UNEXPLAINED. Its galaxy is not in the Tractor catalogue and
   shows only in the residual image. A v2 battery should include the residual check
   (`scripts/06_residual_check.py`), with a threshold set on plain stars: residual annulus flux > 2× the C3 maximum
   of 0.49% of the star's flux.
2. **The 12" radius.** The frozen B2 radius decides chief-3. A post-hoc sensitivity run
   (`out/b2_radius_sensitivity.csv`) shows two things:
   - a W3 ≥ 3σ neighbour exists within 12" in 6/20 plain-star fields (11/20 within 20");
   - so a neighbour alone proves little. What carries the weight is the star's own deblended flux being
     photospheric.
3. **Bright stars (G ≲ 14.5) saturate** in Legacy. NEOWISE saturates for the brightest C1 stars, and its quality
   cut drops crowded Galactic-plane fields.
4. **Footprint.** B2 needs Legacy coverage. CoRoT-102631100, most C1 stars and three tier N claims are outside it.
5. **The freeze covered criteria and claims, not code.**
   - Code-only departures are listed as D8–D11. D8 (the YSO type set) changed one control, TYC 8241, from SECURE
     to UNEXPLAINED.
   - D7 (the radio epoch fix, which moved Hephaistos-A from SECURE to LIKELY) was made after seeing that verdict.
   - D12 (C4) was run after the referee report.
   - Code hashes as of this version are in `FREEZE_CODE.txt`.
6. **Not run:** Subaru HSC-SSP; new SPHEREx photometry (the freeze made SPHEREx informational only); the Gaia DR4
   cross-check.
7. **Conflict of interest.** This lane's owner wrote Skydex #113 (Hephaistos vetting). The battery ran fresh, and
   the referee was told. The F and G "refuted" notes in the claim list come from that earlier work and from the
   literature. They did not enter any verdict, because B0 returns NO EXCESS first.

## 5. Listed, not scored
- Null-result findings: G-HAT K-III, Clarke exobelts, NIRPS laser lines, Breakthrough Listen maser null, Roman+WISE
  null, the hz-hosts-300k search.
- ELG-6–50: no infrared-excess claim.
- White-dwarf debris disks: a different regime.
- gwam's Roman PID 1089 C1–C3: transients. These go to the roman-live lane; the battery does not apply.

## 6. Reproduce
`scripts/01_targets.py` → `02_photcal.py` → `battery.py` → `04b_b0_dered.py` → `neowise.py` → `05_verdict.py`. The
post-hoc and late scripts are `06_residual_check.py`, `07_posthoc_table.py`, `08_b2_radius.py` and
`09_c4_frozen.py`. Public data only, no sign-in. Python env via `uv`.
