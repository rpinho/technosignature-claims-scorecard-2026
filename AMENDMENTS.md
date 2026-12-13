# AMENDMENTS and deviations from CRITERIA_FROZEN.md

Each entry is dated and says whether it was made before any claim result was inspected.

## D1 (2026-12-13, before claims): photosphere calibration sample capped by the server
- The Gaia archive returned exactly 50,000 rows for the 100 pc calibration query. That is a server row cap: the
  first join variant returned an HTTP 500, and the fallback returned 50,000 rows.
- 44,857 stars remain after the cc_flags/ext_flg cuts, and every BP−RP bin from 0.0 to 4.5 has 39 or more stars
  (W3).
- The cap selects by archive row order, which follows source_id (sky position), not colour. The colour medians
  are therefore not biased by it. W4 medians are missing above BP−RP 3.25 (fewer than 10 stars with W4 S/N ≥ 5),
  so W4 photospheres there come from the last bin, by interpolation clamped at the edge.
- C3 (20 plain stars, 0 false excesses) validates the table as used.

## D2 (2026-12-13, before claims): Legacy DR10 Tractor via brick files
- NOIRLab Data Lab TAP returned JDBC pool errors all session.
- B2 uses the public Tractor brick files (`dr10/south`, falling back to `dr9/north`) from portal.nersc.gov. The
  freeze names this fallback route.

## D3 (2026-12-13, before claims): implementation fixes, no change of rule
- NED column names (`Phys Type`, `Redshift (z)`).
- RACS-low VizieR id `J/other/PASA/38.58` (the first table is used).
- The IRSA TAP upload id column changed to an integer, because IRSA rejects unicode columns.
- Both fixes were made before any claim was run. Control caches written with the old code were moved to the
  Trash and re-run.

## A1 (2026-12-13, before claims' B5 was run or seen): B5 control selection
- The frozen rule "W3 S/N < 3 (no excess)" selects no controls for stars brighter than about W2 = 12, because
  their photospheres are detected in W3 (for example C3-01: 34 sources in 30' at ±0.25 mag W2, all with W3
  S/N ≈ 8).
- The intent was "no W3 excess". Rule now: W3 S/N < 3 **or** W2 − W3 < 0.5 (photospheric for K/M dwarfs, whose
  W2 − W3 is 0.0–0.3).
- B5 is informational and never decides a verdict, so no verdict can change through this amendment.
- The first B5 control outputs, made with the old rule, were moved to the Trash.
- Remaining limit: for very bright stars (W2 < 7, e.g. BD+20 307, HD 15407A) there are still no matched
  controls within 30', so B5 is N/A for them. NEOWISE also saturates there.

## D4 (2026-12-13, decided before any claim verdict was read): dereddening in B0
- The freeze says B0 uses dereddened BP−RP. The battery code first ran without dereddening.
- Gaia DR3 GSP-Phot `ebpminrp_gspphot` is 0.2–0.5 mag for the C3 M dwarfs at 70–200 pc. That is a known
  GSP-Phot bias for M dwarfs: the Local Bubble within ~200 pc is nearly dust-free.
- Rule: E(BP−RP) = 0 for d < 200 pc. Beyond 200 pc, use `ebpminrp_gspphot` where available, else 0.
- Direction of the effect: dereddening makes a star bluer, so the predicted photosphere is fainter and the
  excess larger. Not dereddening is therefore conservative against finding excess.
- B0 for the d > 200 pc targets is recomputed from cached photometry (`scripts/04b_b0_dered.py`). The raw B0
  is kept as `B0_raw`.

## D5 (2026-12-13): a claim with no Gaia star (chief-J1258)
- WISE J125822.90+272519.4 has no Gaia DR3 source within 2". The freeze did not cover that case, and the
  code stopped with an error.
- Rule now: B0 is N/A, because there is no photosphere model. B2 is N/A, because there is no star to match.
  B1, B3, B4 (offset not computable), B6 and B7 decide.
- K-GAL **stays active**, unlike the galaxy rule, because the claim does not say the object is a galaxy.
- Fixed after this target's error, before its verdict was computed.

## D6 (2026-12-13, after the first verdict table): when B2 is valid
- B2 is now N/A when the star's Tractor source has no WISE forced photometry (flux and S/N exactly 0;
  Hephaistos-C's brick).
- B2 is also N/A when a second Tractor model with |W3 S/N| > 3 sits within 0.5" of the star (chief-2: two PSF
  models at 0.0", W4 fluxes of +/−1.4e5 nmgy).
- The first table had counted these as "B2 ran, nothing fired". No verdict changes, because no B2 flag had fired
  for either. Both now list B2 as N/A.

## D7 (2026-12-13, AFTER seeing Hephaistos-A's first verdict; disclosed as post-outcome): radio test at the survey epoch
- **Bug.** Radio separations from the star used its position at epoch 2000, while the IR source position is at
  AllWISE epoch 2010.6. For Hephaistos-A (PM 89 mas/yr), the "radio closer to the IR source than to the star"
  result (4.06" vs 4.88") came entirely from that epoch mismatch. The difference was also far below RACS
  positional errors.
- **New rule.** The star is placed at each survey's epoch: FIRST 1997, NVSS 1995, VLASS 2019, LoTSS 2016,
  RACS 2019.5. Survey 1σ position errors are taken as FIRST 1", NVSS 5", VLASS 1", LoTSS 1", RACS 2.5".
  RAD-SECURE now requires the radio source to be more than 3σ from the star **and** within 2σ of the IR source or
  of a non-PSF Legacy source. Otherwise any radio hit is the soft flag RAD.
- **Before/after.** Hephaistos-A goes from natural explanation SECURE (RAD-SECURE, RACS) to natural explanation
  LIKELY (RAD, RACS). No other verdict changes. Old table: `out/scorecard_v0_before_D6D7.csv`.

---
# Round 2: response to the blind referee (REFEREE_REPORT_r1.md, verdict REVISE), 2026-12-13

## Disclosure: the freeze did not cover the code
`FREEZE.txt` hashes only `CRITERIA_FROZEN.md` and `claims/claims_frozen.csv`.
- `out/photcal.csv` and `battery.py` were first committed with the controls (d90f670).
- `05_verdict.py` was first committed at f889e84, after claim battery outputs existed.
- From here on, `FREEZE_CODE.txt` hashes every script and table as of this round (see below). Any later change
  is an amendment.

## D8 (post-referee): K-YSO type set restored to the frozen text
- The code had accepted SIMBAD types {Y*O, Y*?, TT*, TT?, Or*, Ae*, Ae?, FU*, YSO, pr*, pA*, Be*}. The frozen text
  says "YSO, Orion variable or T Tauri".
- Now {Y*O, YSO, Or*, TT*}.
- **Before/after.** C1 TYC 8241-2652-1 (SIMBAD Y*?) goes from SECURE to UNEXPLAINED + K-DISK, which is the frozen
  C1 expectation. No claim changes (`out/scorecard_v1_before_D8.csv`).

## D9 (disclosure, no verdict change): B7 radii
- Frozen: SIMBAD and NED searched within 10". A SECURE call needs "the catalogued object at the IR position".
- Code: K-GAL counts only within 3.0", K-YSO only within 1.5" (the "at the IR position" reading). Objects at
  3–10" are listed in the cache and are not used.
- Check under a strict 10" reading: within 10" of a scored claim the only galaxy or YSO types are:
  - an SDSS galaxy at 9.0" from Hephaistos-H (already NO EXCESS);
  - a second SDSS galaxy at 9.8" from ELG-3 (a galaxy claim, where K-GAL is not used);
  - COMAi galaxies at 1.3–4.7" from WISE J1258, which have no redshift, and NED K-GAL needs one.
- No verdict changes.

## D10 (disclosure): B2-SECURE-BLEND uses |chi_star| < 3; the frozen text says chi_star < 3
- The difference affects only ELG-5 (star chi = −9.2: the star's own W3 is far *below* its photosphere, while
  compact galaxies 1.6" and 2.1" away carry the flux).
- Under the literal frozen text, ELG-5 would be SECURE rather than LIKELY. We keep the code's stricter reading
  for the scorecard and report this here.

## D11 (disclosure): K-DISK and the Gaia DR4 cross-check
- K-DISK uses only Cotten & Song 2016. Marton and SPICY are queried and cached but not carried to the scorecard.
- The Gaia DR4 cross-check ("where served") was not run.
- The tier N IDs that their sources label "Gaia DR4" were resolved as Gaia DR3 source_ids. For the three
  that give coordinates, the DR3 star matches the stated position within 0.1". N-2010421002384153472 gives no
  position.

## D12 (late control, post-referee): C4 run as frozen
- C4 had been replaced by V1647 Ori through the full battery, which was not the frozen C4.
- The frozen C4 (NEOWISE pipeline test) was run after the referee report: `scripts/09_c4_frozen.py`.
- Rule fixed before running: SPICY var=3, 10 < [4.5] < 12, with an AllWISE designation, the 3 lowest SPICY ids.
- **Result:**
  - SPICY 69088 is variable (ΔW1 0.95, ΔW2 0.47; thresholds 0.24 and 0.18).
  - SPICY 68271 and 68917 are N/A: every NEOWISE frame carries halo or diffraction cc_flags (h, d) in their
    crowded Galactic-plane fields, and the frozen quality cut drops them.
  - The constant star C3-01 is not variable.
- **Reading:** 1 of 1 measurable YSO is flagged and the constant star passes. The quality cut makes B5 N/A in
  crowded fields.

## Disclosure: D4 was set after seeing C3 photometry
D4's dereddening rule was chosen after looking at the C3 M dwarfs' GSP-Phot values, so the 0/20 C3 result is not
a clean hold-out. C3 also tests W3 only: chi_W4 is NaN for 19 of 20 stars.

## Post-hoc sensitivity, not a verdict change: B2 radius (`scripts/08_b2_radius.py`, `out/b2_radius_sensitivity.csv`)
- **Where it would bite.** At 15" the SECURE-BLEND test would fire for chief-3: the star's own Tractor
  chi_W3 = −2.2, and a SER source at 15.0" has W3 S/N 105. At 12" it does not.
- **Chance rate on plain-star fields** (C3, ignoring B0): a W3 ≥ 3σ neighbour exists in 6/20 fields within 12"
  and 11/20 within 20".
- **So the test rests on the star's own Tractor flux.** A neighbour alone proves little; what carries weight is
  the star's own Tractor flux being photospheric while AllWISE shows an excess.
- **Effect on reporting.** The frozen verdicts stay. The report gains a column for the deblended on-star excess.

---
# Round 3: response to referee round 2 (REFEREE_REPORT_r2.md, verdict MINOR REVISION), 2026-12-13

No frozen verdict changes in this round.

## D13 (disclosure): B2 ran on saturated or optically masked stars
- The frozen text sets B2 to N/A "if the star is saturated or not in Tractor". `battery.py` has no saturation check.
- Affected tier T stars, by Tractor r flux:
  - ELG-4 (4665 nmgy), Hestia-2 (4161) and Hestia-1 (3404): saturated in r;
  - chief-1 (flux_r = 0: optically masked).
- The WISE forced fluxes do not depend on the optical saturation, so their on-star chi values are reported.
- Under the literal frozen text, B2 would be N/A for these four:
  - ELG-4, Hestia-2 and chief-1 stay UNEXPLAINED, because no other flag fires;
  - Hestia-1 stays LIKELY via B1 nb=2.
- So no verdict changes.

## D7 addendum: practical effect
With the survey position errors in D7, RAD-SECURE can in practice fire only for FIRST, VLASS or LoTSS matches, or
through a literature VLBI entry. RACS and NVSS can only raise the soft flag RAD.

## Report regrouping (post hoc section 2b), per referee findings 1, 2, 4 and 5
- **ELG-5 moves from group C to group D.** Its star flux is 65% *below* photosphere next to positive neighbours
  1.6" and 2.1" away. The data fix the sum of the fluxes, not how they split between the objects: a degenerate
  deblend.
- **Group E is split.**
  - E1: excess on the star, no neighbour with W3 S/N ≥ 3 within 7".
  - E2: excess on the star but shared with a W3 neighbour within 7" (Hestia-1, Hephaistos-B, Hephaistos-D).
- **chief-1:** the PSF source at 4.7" with W3 S/N 10.1 is now named.
- **Hephaistos-F:** its Tractor W4 is noted as noise-dominated.
- **Wording:** the launch wording no longer says "a galaxy carries it" for chief-3.
- **Reproducibility:** `requirements.txt` added. The Tractor bricks download automatically on first run
  (`battery.tractor_file`).
- **Role label:** V1647 Ori keeps role label `C4` in `out/scorecard.csv` for history. The frozen C4 is the D12 test.
