# CRITERIA_FROZEN: one blind battery for every December 2026 technosignature / Dyson-style infrared claim

Frozen 2026-12-13, **before the battery is run on any claim**. The SHA-256 of this file and of
`claims/claims_frozen.csv` goes in `FREEZE.txt`.

**Already seen before the freeze, disclosed here.** The orchestrator's spot checks (ELG-1 W2 swing 47% vs 6–12% for
controls; ELG-4 7%; ELG-5 steady; WISE J1258+2725 passes the hot-DOG cuts and has a COMAi source 1.3" away), plus
the claimants' own pages. These are treated as inputs to re-derive, never as results. This lane's owner also
wrote Skydex #113 (Hephaistos A–J vetting). That is a conflict of interest: the battery runs fresh on Hephaistos,
and the referee is told about it.

Every later change goes in `AMENDMENTS.md` with the date, the reason and the before/after verdicts. None is silent.

**Wording rule, all outputs:** never "alien", "Dyson sphere" or "technosignature" as a conclusion. The headline is
"we checked every claim".

## 1. Which claims are in

- **Frame:** every claim made public 2026-12-01 to 2026-12-13 that an object shows an anomalous infrared excess,
  where the claim itself or the project that produced it frames it as a technosignature, Dyson-sphere or waste-heat
  candidate (**tier T**). Sources:
  - Skydex (github.com/macrogrants/skydex, clone `0648f9b`, 2026-12-13);
  - pharaouk/elg-discoveries (`e7979ca`);
  - X items relayed by the orchestrator (chiefofautism).
  - The literature Hephaistos A–J are included because Skydex carries them (#113, hz-hosts-300k-hephaistos-f).
- **Tier N, reported separately and never in the headline:** Skydex infrared-excess claims on non-degenerate stars
  that are framed as natural dust. They get the same battery, because it is the same physics and gives the
  calibration.
- **Unit:** one claim = one object. Batch findings are split by object.
- **Listed, not scored:**
  - null-result and limit findings (G-HAT K-III, Clarke exobelts, NIRPS laser lines, Breakthrough Listen maser
    null, Roman+WISE excess/dimming null, hz-hosts-300k as a search);
  - ELG-6 to ELG-50 (compact binaries, HVS, quasars, galaxies: no infrared-excess claim);
  - white-dwarf debris disks (WDJ170125, WISEA J180159, CWISE J042312, ZTF J0328, PG 1057), a different regime
    where the AGN and hot-DOG cuts do not apply;
  - gwam's Roman PID 1089 C1–C3 (transients). The roman-live lane's verdict is quoted, and the battery does not
    apply.
- Withdrawn claims (ELG-2, ELG-3) are scored and shown with their status.

## 2. Data (all public, no sign-in)

| Source | Use |
|---|---|
| Gaia DR3 (ESA TAP) | position, parallax, PM, RUWE, ipd flags, BP−RP |
| Gaia DR4 (ESA TAP), where served | the same fields, as a cross-check |
| AllWISE (IRSA `allwise_p3as_psd`) | W1–W4, cc_flags, ext_flg, ph_qual, nb, positions |
| CatWISE2020 (IRSA) | W1/W2 positions and PM |
| NEOWISE-R single exposures (IRSA `neowiser_p1bs_psd`) | W1/W2 epoch photometry |
| 2MASS PSC (IRSA) | J, H, Ks for the photosphere |
| Legacy Surveys DR10 Tractor: NOIRLab Data Lab TAP `ls_dr10.tractor`, or the public brick files on portal.nersc.gov if TAP fails | deblended forced W3/W4 fluxes per source, morphological type |
| Radio, via VizieR on the CfA mirror and IRSA/HEASARC when CDS is down | FIRST (VIII/92), NVSS (VIII/65), VLASS (J/ApJS/255/30), LoTSS DR2 (J/A+A/659/A1), RACS-low (CASDA/VizieR) |
| SIMBAD (CfA TAP mirror) and NED (astroquery) | 10" cones |
| Debris-disk and YSO catalogues on VizieR | Cotten & Song 2016 (J/ApJS/225/15), Marton 2016 WISE YSO, SPICY (Kuhn 2021), VSX |
| Subaru HSC-SSP | only if reachable without signing in; otherwise recorded as NOT USED |
| SPHEREx DR1 | informational only, where a spectrum already exists on Skydex or in our Hephaistos lane; no new SPHEREx photometry in v1 |

Every query fails closed: a query that fails is recorded as UNVERIFIED, never CLEAR.

## 3. The battery (B1–B8)

All positions are propagated from Gaia to the WISE epoch (AllWISE mean epoch MJD 55400) with Gaia PM before any
match. "The star" means the Gaia source. "The IR source" means the AllWISE source within 3" of the propagated star
position (nearest; none → B0 NO-IR-SOURCE).

**B0 Excess reproduced?**
- Photosphere at W3 and W4: 2MASS Ks extrapolated with the empirical dwarf colours Ks−W3 and Ks−W4 as functions of
  dereddened BP−RP. The table is derived in the freeze by fitting the median Ks−W3 and Ks−W4 of all Gaia DR3
  stars within 100 pc with W3 S/N ≥ 10 in bins of 0.25 mag of BP−RP.
- If 2MASS is missing, use W1 with W1−W3 instead.
- Excess significance χ3 = (F_W3,obs − F_W3,phot) / sqrt(σ_obs² + (0.05·F_phot)²), and the same for W4.
- **Excess reproduced** if χ3 ≥ 5, or χ4 ≥ 5 with W4 ph_qual A/B.
- If not reproduced, the verdict is **NO EXCESS (claim not reproduced)** and the remaining tests are recorded but
  do not change it.
- Galaxies (ELG-2, ELG-3) have no photosphere model. B0 is N/A for them, and B2–B8 decide.

**B1 AllWISE quality.** Flag Q if any of these holds:
- cc_flags in W3 or W4 is not '0' (D, P, H or O);
- ext_flg > 0;
- nb > 1;
- the W3 ph_qual (or the W4 ph_qual, when only W4 carries the excess) is not A or B.

**B2 Tractor deblend (decisive when available).**
- All Legacy DR10 Tractor sources within 12" of the star.
- Sum of the positive forced W3 flux (and W4) of all sources: S_tot.
- Share carried by the star's own Tractor source, matched within 1.0" after PM propagation to the Legacy epoch
  (2016.0 is used, with a 1.5" match radius if PM > 100 mas/yr): f_star.
- B2-SECURE-BLEND if, for the band carrying the claimed excess, both hold:
  - the star's own forced flux is consistent with its photosphere (χ < 3);
  - another source within 12" carries ≥ 3σ positive flux in that band.
- B2-SOFT if f_star < 0.5, or if a non-PSF source (REX/EXP/DEV/SER) with r < 23 lies within 6.5" of the star.
- N/A outside the Legacy footprint, or if the star is saturated or not in Tractor.

**B3 Colour cuts on the AllWISE IR source.** Flag C if either holds:
- AGN (Stern 2012): W1−W2 ≥ 0.8 with W2 < 15.05;
- hot DOG (Eisenhardt 2012): W1 > 17.4 and either (W4 < 7.7 and W2−W4 > 8.2) or (W3 < 10.6 and W2−W3 > 5.3).

These are applied to the catalogued magnitudes. Stars brighter than W1 = 17.4 cannot pass the hot-DOG cut by
construction, and that is recorded.

**B4 Astrometry.**
- Offset between the AllWISE position and the propagated Gaia position, in units of the AllWISE positional
  uncertainty (sigra, sigdec, plus a 0.1" floor).
- Flag O if the offset is > 3σ and > 0.5".
- Gaia RUWE > 1.4 is flagged R (informational: an unresolved companion).
- ipd_frac_multi_peak > 2 or a Gaia neighbour within 3" with ΔG < 4 is flagged R2 (blend, informational).

**B5 NEOWISE W1/W2 variability (informational).**
- Statistic: visit medians (qual_frame > 0, cc_flags '00', moon_masked '00', saa_sep > 5, visits ≥ 4 points, gaps > 30 d), then the
  fractional peak-to-peak flux range of the visit medians in W2 (and W1).
- Controls: 30 AllWISE sources within 30' with |ΔW2| < 0.25 mag, cc_flags '0000', ext_flg 0, W3 S/N < 3 (no
  excess), measured the same way.
- **Variable** if the target is above the 99th percentile of its controls, or above the maximum when there are
  fewer than 100 controls.
- Variability never makes a verdict on its own. It is reported, because known extreme debris disks vary.

**B6 Radio.**
- Counterpart within 3" (FIRST, VLASS, LoTSS), within 10" (RACS), or within 15" (NVSS) of the star or the IR
  source.
- Flag RAD.
- RAD-SECURE if the radio position is closer to a non-stellar Legacy source or to the IR source than to the star,
  and the star is not a catalogued radio star, or if published VLBI places the radio source on a background AGN.

**B7 Prior catalogues.**
- SIMBAD within 10": object types that explain the excess. Galaxy, AGN or QSO types → K-GAL. YSO, Orion
  variable or T Tauri → K-YSO. Debris disk or a published IR-excess star → K-DISK.
- NED within 10": a galaxy or QSO with a measured or photometric redshift → K-GAL.
- Debris-disk, YSO and VSX catalogues: listed as found.
- A K-DISK match is reported separately ("known natural dust star"). It does not hide the result of B0–B6.

**B8 Literature or Skydex refutation (informational).**
- A published or Skydex refutation that names a specific contaminant is recorded with its source.
- It counts only if one of B1–B7 independently reproduces the contaminant.

## 4. Verdict per claim (applied in this order)

1. **NO EXCESS:** B0 not reproduced.
2. **natural explanation SECURE:** any of the following.
   - B2-SECURE-BLEND.
   - RAD-SECURE.
   - K-GAL or K-YSO with the catalogued object at the IR position.
   - B4 flag O with the IR source within 1.5" of a non-PSF Legacy source or a NED galaxy.
   - B1 shows W3 and W4 cc_flags artefacts (D/H/O/P) in exactly the bands carrying the excess.
   - Galaxies (ELG-2, ELG-3): K-GAL is not used (they are galaxies by claim). SECURE needs RAD/AGN colours plus a
     catalogued AGN classification.
3. **natural explanation LIKELY:** no SECURE test fires, but at least one soft flag does: B1 Q, B2-SOFT, B3 C, B4 O,
   or B6 RAD.
4. **UNEXPLAINED by contamination:** the excess is reproduced and no contamination test fires.
   - Fixed wording: "the excess is real and on the star as far as these data can tell; a warm circumstellar dust
     disk is the default natural explanation, which broadband photometry cannot distinguish from other thermal
     emitters."
   - K-DISK and B5 variability are reported next to it.

Each verdict lists the deciding test(s). A test that could not run is N/A, and the verdict says which tests
were N/A.

## 5. Controls, run before any claim

- **C1 Known extreme debris-disk stars:** BD+20 307, HD 23514, TYC 8241-2652-1, ID8 (2MASS J08090250−4858172),
  HD 15407A, V488 Per.
  - Expected: B0 reproduced, no contamination, so UNEXPLAINED-by-contamination with K-DISK. This calibrates what the
    UNEXPLAINED bin means.
  - Expected: B5 variable for ID8 and TYC 8241-2652-1, which are known to vary.
- **C2 Known contaminants:**
  - Hot DOG W1814+3412 (WISE J181417.29+341224.9): B3 must flag C.
  - Gaia DR3 1376763865657488512, the Lehmann case (also claim 18), expected B2-SECURE-BLEND or B2-SOFT. Its
    expectation is declared here, before running.
- **C3 Plain stars:** 20 Gaia DR3 M0–M4 and K dwarfs at 70–200 pc, |b| > 20°, chosen by a fixed random seed (2026)
  from stars whose AllWISE W3 S/N > 3. Expected: B0 NOT reproduced for ≥ 18/20. This checks the false-excess rate
  of the photosphere model.
- **C4 NEOWISE pipeline:** a known W1/W2 variable YSO from SPICY/Marton must come out variable. A constant AllWISE
  star must not.
- **Stop rule:** if C1 fails B0 for more than 1 of 6 stars, or C3 shows more than 2 false excesses, or C2's hot DOG
  is not flagged, the battery is fixed by an amendment before any claim is run.

## 6. Referee and release

- **Referee:** a blind clean-room referee (clean-room `claude -p`, with the repo copy stripped of the claimants'
  narrative pages) re-derives every SECURE and UNEXPLAINED verdict. It stops after REVISE twice on the same core
  claim.
- **Release:** Zenodo DOI, LAUNCH_FACTS.md, and `egress-gate scan` before any upload. Nothing is posted by this lane.
- **Phase 2** (our own infrared-excess search with this battery) is frozen separately later and is not part of v1.
