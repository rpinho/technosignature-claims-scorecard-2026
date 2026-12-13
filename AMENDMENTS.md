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
