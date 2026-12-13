# REFEREE_REPORT: technosignature-claim scorecard (v1)

Referee scripts and logs are in `_referee_audit/`. Nothing was posted and nobody was contacted.

## Executive verdict: **REVISE**

The frozen battery is a sound design. Where I could re-derive it, the mechanics (Tractor deblend, AllWISE/2MASS photometry, SIMBAD/NED/radio) reproduce. The 9-object "UNEXPLAINED" bin and the 9-object "LIKELY" bin are not yet safe to publish as worded, for five reasons:

1. `chief-3` was filed as UNEXPLAINED. The test that would catch it does not fire only because of an arbitrary 12" cap. Wider radii find W3-bright galaxies, one with NED z = 0.065, at 12–15" (finding 2).
2. `LAUNCH_FACTS.md` says Hephaistos-C has "the excess on the star itself". Nothing in the data supports that (finding 1).
3. The "natural explanation LIKELY" label is given to targets whose own Tractor W3 flux shows a large on-star excess (Hephaistos-A, B, D and Hestia-1; Tractor χ = 10–44). The only "cause" is a soft flag such as `nb=2` or a RACS radio source at the star's position. The headline "a mundane cause was found" is therefore overstated (finding 3).
4. The freeze covers the criteria and the claim list. It does not cover the code, the photosphere table, or the control selections. There are several undisclosed departures from the frozen text (findings 4–6).
5. One fact in the launch text ("ELG-1's discoverer now calls it a warm debris disk") has no source anywhere in the repo.

No finding is FATAL for the data. There is no sign of a fabricated result, a hash mismatch, or a freeze made after the data. Several findings would make the public text wrong if it ships unchanged.

**What I did not complete.** My fresh re-queries are partial:

- **Done fresh:**
  - Tractor brick files for the 9 UNEXPLAINED claims plus chief-4, re-read with my own code (`a2`, `a5`).
  - SIMBAD (10"), NED (20") and VizieR radio (40") cones for 12 targets (`a4`, `a6`).
  - Fresh Gaia DR3 rows (`a3_gaia.csv`).
  - A fresh AllWISE cone and fresh Gaia DR3 rows for 20 of the 23 scored claims with a Gaia star (`a8`, finished after the first draft). Gaia PM and AllWISE designation, separation, W3, W4 and cc_flags match the authors' cache for every one of them (to 0.001 mag). The three not covered are CoRoT-102631100, ELG-2/3 and J1258, which have no Gaia star or were not queried.
- **Not completed:**
  - My independent photosphere calibration (`a1`, 8,090 Gaia stars fetched, IRSA join timed out).
  - A fresh 2MASS re-query (`a3`; IRSA was slow and the job did not finish). The Ks values are the authors' cached ones.
- **Substituted for the calibration:** I re-ran B0 from the authors' cached AllWISE/2MASS values with a W1 anchor instead of the Ks anchor, and with the 2MASS error propagated (`a7`). It agrees with theirs.
- **Not re-derived:** B5 (NEOWISE), because it is informational only, and the Legacy residual images (`06`), which are post hoc.

Treat every "agree" below as "reproduced from the authors' cached photometry plus fresh Tractor, SIMBAD, NED and radio", not as fully fresh end to end.

---

## 1. Pre-registration

- **Hashes verify.** `shasum -a 256` of `CRITERIA_FROZEN.md` is `76256abe…0ef3` and of `claims/claims_frozen.csv` is `a95e0694…adda44f21`. Both match `FREEZE.txt`.
- **Freeze order.** `git log` gives the freeze at `bbd20ee`, 2026-12-12 19:42:50 −0500 (= 2026-12-13T00:42:50Z, matching `FREEZE.txt`). Controls came at 20:02 (`d90f670`), A1 and D1–D4 at 20:05 (`e8c2051`), D4–D7 and the verdict script at 20:22 (`f889e84`). All claim results were first committed at 20:50 (`c191fdb`).
- **What git cannot show.** The claim caches were committed in one commit after D4–D7. So "D4 decided before any claim verdict was read" is asserted by the amendments file, not shown by history. The freeze commit contains no claim data, which is the property that matters.

The departures from `CRITERIA_FROZEN.md` that I found:

| # | Departure | Disclosed? |
|---|---|---|
| a | B0 dereddening changed to E(BP−RP) = 0 for d < 200 pc (D4) | Yes (D4) |
| b | Calibration sample capped at 50,000 rows (D1) | Yes |
| c | B5 control rule widened to "W3 S/N < 3 **or** W2−W3 < 0.5" (A1) | Yes |
| d | B2 N/A rules (D6); no-Gaia-star rule (D5); radio test redefined (D7) | Yes. D7 is post-outcome and labelled so |
| e | Tractor brick files used instead of Data Lab TAP (D2) | Yes (the freeze allows it) |
| f | **B7 radii.** Frozen: SIMBAD/NED within 10". Code (`05_verdict.py`): K-GAL within 3.0", K-YSO within 1.5" | **No** |
| g | **K-YSO type set.** Frozen: "YSO, Orion variable or T Tauri". Code adds `Y*?`, `Be*`, `pA*`, `pr*`, `Ae*`, `FU*` (`Y*?` is a SIMBAD candidate class, and `Be*` is not a YSO class) | **No** |
| h | **C4 not run as frozen.** Frozen: a NEOWISE pipeline test (a known variable SPICY/Marton YSO must be variable, a constant star must not). The repo's C4 is V1647 Ori through the whole battery, and its B5 has `n_ctrl = 0`, `variable = None` | **No** |
| i | B2-SECURE-BLEND star test uses `abs(χ) < 3`. Frozen text says "χ < 3". A strongly negative star flux fails it (ELG-5, χ = −9.2) | No (minor) |
| j | K-DISK counts only Cotten & Song. Marton, SPICY and VSX are queried but not carried to the scorecard | No (minor) |
| k | Gaia DR4 cross-check ("where served") never run. N-tier IDs labelled "Gaia DR4 …" were looked up as DR3 IDs | Not mentioned anywhere (`REPORT.md` covers only Subaru and SPHEREx) |

---

## 2. Findings

### MAJOR

**1. Hephaistos-C: "excess on the star itself" is untested (LAUNCH_FACTS #4).**
- Hephaistos-C's whole DR10 brick `0744m742` has zero WISE forced photometry for every source. I read it myself (`a2_tractor.py Hephaistos-C`): W1–W4 flux = 0.0, S/N = 0.0 for all four sources within 12". DR9 south does not cover the brick (HTTP 404).
- So B2 is N/A, and the only checks that ran were AllWISE B0 (χ_W3 = 9.8, W3 S/N 10.5, W4 S/N 5.0), SIMBAD/NED (nothing) and a visually "clean" residual in the optical.
- The star has G = 18.4, W1−W2 = 0.24 and W2−W3 = 2.9. That is a colour typical of a distant star-forming galaxy blended with an M dwarf, as much as of a dusty star. The battery cannot tell these apart here.
- `REPORT.md` says "untested by B2", which is correct. `LAUNCH_FACTS.md` item 4 groups C with ELG-1, ELG-4 and Hestia-2 as "excess on the star itself". That is wrong.
- **Fix:** "Hephaistos-C: no deblend test possible (no Legacy WISE forced photometry); excess reproduced in AllWISE only."

**2. chief-3 is UNEXPLAINED only because of the 12" cap, and the contaminant is real (and chief-1 is similar).**
- Fresh Tractor, my code (`a2`, `a5`):
  - A SER source at 12.30" has W3 = 1061 nmgy (S/N 25.9).
  - Another at 15.0" has W3 = 3543 nmgy (S/N 105).
  - The star's own forced W3 is 172 nmgy (S/N 5.6), and its photosphere is 243 nmgy (the authors' B2 gives star χ = −2.2).
- NED, fresh (`a6`): 2MASX J2310480+292722 at 11.5", and WISEA J231047.65+292731.8 classed `G` with z = 0.0646 at 14.7".
- Frozen B2-SECURE-BLEND fires when the star's own flux is consistent with its photosphere (χ < 3) and another source "within 12"" carries ≥ 3σ. Here the star is consistent (χ = −2.2), and the neighbours are 5–20× brighter in W3 than the star, at 12.3" and 15.0".
- In practice the AllWISE W3 profile-fit aperture and the W3 PSF (FWHM 6.5") reach well past 12". With a 15" radius the test fires.
- The AllWISE-versus-Tractor conflict is visible in the authors' own post-hoc table ("AllWISE χ 8.5 vs Tractor none"). They moved chief-3 into "contamination likely" in `REPORT.md` but left it in the frozen UNEXPLAINED count and the "9 of 24" line.
- chief-1 sits in a crowded W3 field. Tractor has W3-bright extended sources at 13.0" (1899 nmgy, S/N 36), 15.4" (5420 nmgy, S/N 76), 16.6" (3925 nmgy, S/N 61) and 13.9" (497 nmgy, S/N 13), against a photosphere of 577 nmgy and a star W3 of 718 nmgy (χ = 3.3, just above the χ < 3 cut). Two REX models at 12.5" and 13.0" have W3 fluxes of −994 and +1899 nmgy, which is a fit-degeneracy signature. "Excess on the star" cannot be asserted here either.
- **My verdicts:** chief-3 → natural explanation SECURE (extended-radius B2) or at minimum LIKELY. chief-1 → LIKELY or UNVERIFIED.
- **Fix:** state that the 12" radius is part of the frozen rule, report the result at 12" and also at 15–25" as a sensitivity row, and move chief-3 out of the headline 9.

**3. "natural explanation LIKELY" is used for targets whose own Tractor flux shows a large on-star excess, so "a mundane cause was found" is overstated (REPORT bottom line, LAUNCH_FACTS #3).**

The soft flags that trigger LIKELY do not explain an excess on the star. Authors' own Tractor numbers (`out/posthoc.csv`):

| target | LIKELY because | Tractor on-star χ_W3 (f_star) | what the flag shows |
|---|---|---|---|
| Hephaistos-A | RACS radio hit | 26.5 (1.00) | RACS source 3.6" from the star, 1.4σ of the 2.5" RACS error, so consistent with the star itself (my SIMBAD cone lists "RACS-DR1 J124512.7-265206, Rad, 3.6"") |
| Hephaistos-B | RACS radio + f_star 0.46 | 15.2 (0.46) | RACS source 0.4" from the star: a radio-emitting M dwarf or a chance match, not a demonstrated contaminant |
| Hephaistos-D | REX at 3.0" with r ≈ 22.2 | 10.3 (0.67) | faint galaxy near the beam, residual χ still 10 |
| Hestia-1 | AllWISE nb = 2 | 43.5 (0.65) | an AllWISE blend flag; the Tractor on-star excess is large |
| CoRoT-102631100 | nb = 2 | outside Legacy footprint | no deblend test possible |

- For A, B, D and Hestia-1 the data say "on-star excess, with a soft flag". They do not say "natural cause found".
- "Mostly a background galaxy or radio AGN" (LAUNCH_FACTS #3) is not supported. No tier-T star has a demonstrated radio AGN. ELG-2 and ELG-3 are galaxies by claim. J1258 has hot-DOG colours and a LoTSS match but no Gaia star.
- The strict reading of the frozen rules gives: SECURE 1 (chief-4) and LIKELY 9. Of the LIKELY nine, at most ELG-5, J1258 and ELG-2/3 involve a specific object other than the star.
- **Fix:** rename LIKELY to "flag raised, no contaminant shown", or add the on-star Tractor χ to the verdict row. State "mundane cause found" only for chief-4 and ELG-5 (compact galaxies at 1.6" and 2.1", star χ = −9). Drop "10 of 24".

**4. The freeze did not cover the code or the calibration table.**
- `FREEZE.txt` hashes only `CRITERIA_FROZEN.md` and `claims_frozen.csv`. `scripts/*.py` and `out/photcal.csv` were first committed after the freeze, and `battery.py` and `05_verdict.py` were edited after claim outputs existed (D6, D7).
- The criteria say the Ks−W3/W4 table "is derived in the freeze". It is not in the freeze commit.
- Departures f, g, h, i, j and k in section 1 exist only in the code. Only D1–D7 and A1 are disclosed.
- **Fix:** hash the code and the table at the point the controls were run. Add amendments for f–h. Re-state the claim counts under the frozen 10" radii (see finding 6).

**5. A launch "fact" with no source: "ELG-1's own discoverer now calls it a warm debris disk" (`LAUNCH_FACTS.md` #4, `REPORT.md` section 2).**
- `claims_frozen.csv` says only that ELG-1's finding text "cites technosignature waste-heat models as not distinguishable". No file in the repo contains the "warm debris disk" statement.
- `LAUNCH_FACTS.md` states "Each fact is checkable in the repo". This one is not, and it attributes a position to a named person.
- **Fix:** cite the source (URL and timestamp) or delete.

**6. "We checked every claim" and "24 objects" are not demonstrated.**
- Inclusion rests on three feeds. The chief-1…4 and J1258 rows are "coordinates relayed by orchestrator… post wording not read by this lane" (`claims_frozen.csv`).
- Whether those five were framed as technosignature or waste-heat cannot be seen from the repo. They are scored in the headline tier T.
- Hestia-1 ("natural dust favoured by finder") and Lehmann ("finder's own verdict: false positive") are in tier T because their projects are framed that way, which is allowed. But then the headline should not call all 24 "technosignature-framed claims" without saying so.
- **Fix:** headline as "24 claims from three public feeds", keep the claim-source column in the public table, and mark the five relayed rows as "framing not verified".

### MINOR

**7. B7 radii and the YSO set are code-only departures and change the controls.** K-YSO within 1.5" and `Y*?` accepted make ID8 and TYC 8241-2652-1 (both known debris disks) "SECURE (young star)" rather than the frozen C1 expectation "UNEXPLAINED + K-DISK". The REPORT presents this as expected. The stop rule does not test it (it tests only B0). It also makes the label inconsistent: a SIMBAD "Y*?" tag is treated as a decisive natural explanation, while a Cotten & Song hit (K-DISK) is not.

**8. D4 was tuned after seeing C3, so C3 is not a hold-out.**
- D4's text says the dereddening rule was set by looking at the C3 M dwarfs' GSP-Phot reddening.
- A 0/20 false-excess result (max χ_W3 = 1.5) is then a result that was selected for. D1 says "C3 validates the table as used".
- C3 only tests W3. `chi_w4` is NaN for 19 of the 20 stars. One N-tier claim (N-2010421002384153472) and C1's TYC 8241 are W4-only. The W4 false-excess rate is untested.
- C3 covers 70–200 pc M0–M4 and K dwarfs. The Hephaistos stars are 145–290 pc (parallax 3.4–6.9 mas), M dwarfs with G = 16–18.4.

**9. Hephaistos F–J "NO EXCESS (not reproduced)" is a threshold result, not an absence of excess.** My B0 (`a7_b0_alt.py`, W1- and Ks-anchored, 2MASS error propagated):

| | χ_W3 (Ks / W1) | W3 S/N | χ_W4 | W4 S/N | W4/phot ratio | combined √(χ3²+χ4²) |
|---|---|---|---|---|---|---|
| F | 3.1 / 2.9 | 5.7 | 4.4 | 4.5 | 44× | 5.4 |
| G | 3.3 / 3.3 | 5.0 | 3.4 | 3.5 | – | 4.7 |
| H | 1.7 | 2.4 | 3.2 | 3.3 | – | 3.6 |
| I | 1.3 | 2.4 | 3.3 | 3.3 | – | 3.5 |
| J | 0.8 | 2.2 | 2.8 | 2.8 | 47× | 2.9 |

- The photosphere model is not the cause (Ks and W1 anchors agree to 0.2σ). All five are positive in both bands.
- H, I and J have W3 S/N ≈ 2, ph_qual C. They are fine as "not detected".
- F and G are marginal W3 and W4 detections. The wording "NO EXCESS: the excess is not reproduced" is too strong. "Below the 5σ threshold; low S/N" is what the data say. F and G do have independent natural explanations (Tractor deblend for F, with a SER galaxy at 8.1" of S/N 14, and published VLBI for G), but the battery does not use them. B8 counts only when B1–B7 reproduce the contaminant.

**10. D7 (post-outcome) is defensible but nearly disables RAD-SECURE.**
- For a RACS match (≤ 10") and a 2.5" 1σ error, RAD-SECURE needs the star more than 7.5" away and the IR/non-PSF source within 5". That window is 7.5–10".
- For NVSS (≤ 15" match, 3σ = 15"), the star must be more than 15" away while a hit is also within 15" of the IR source, which is within 3" of the star. That is essentially unreachable.
- The earlier SECURE for Hephaistos-A really was an epoch artefact (my cone: RACS 3.6" from the 2016 star position). Moving it to LIKELY is correct. Disclose that RAD-SECURE can now fire only for FIRST, VLASS or LoTSS, or via a literature VLBI entry.
- The diff of `scorecard_v0_before_D6D7.csv` against `scorecard.csv` confirms "no other verdict changes". Hephaistos-A is the only change.

**11. C4 and B5.**
- C4 as frozen was not run (departure h).
- B5's "variable" test with `n_ctrl = 1` (N-1768914166695591296) is meaningless. The threshold is a single control's value.
- The false-flag rate on plain stars is 3 of 40 band tests (7.5%), against a ≈ 3% design. The report states this honestly.

**12. ELG-5 and the abs() rule.** The star's own Tractor W3 is far below its photosphere (χ = −9.2, f_star = 0.17), with compact galaxies at 1.6" and 2.1". That is a stronger statement than "χ < 3" asks for, but `abs(χ) < 3` makes the SECURE test fail. LIKELY is the safe label. Note the asymmetry in the rule.

**13. Saturated stars.** The residual check says nothing for G ≲ 14.5 (ELG-4, Hestia-2, chief-1 and four tier-N stars), as the report states. For ELG-4 and Hestia-2 the Tractor on-star W3 is S/N 109 and 117, so the deblend itself is fine.

### Wording (see also section 5)

**14.** The headline, the LAUNCH_FACTS lines "10 of 24: a mundane cause was found" and "15 of 24 … mundane cause found" (REPORT), and the "radio AGN" phrase need the changes in findings 3, 5 and 6. "ELG-1 … 100th pct of matched field stars" rests on 19 controls, so the 100th percentile means "above all 19".

---

## 3. Re-derived verdicts (tier T)

"Agree" means I reproduced the deciding numbers. For SECURE and UNEXPLAINED rows the Tractor, SIMBAD, NED and radio parts are fresh and the AllWISE/2MASS parts come from the authors' cache cross-checked with my alternative anchor.

| claim | authors' verdict | referee | why |
|---|---|---|---|
| chief-4 | SECURE | **Agree, with a caveat** | Tractor (fresh): EXP galaxy at 9.1", r_e ≈ 12.5", W3 = 1918 nmgy (S/N 21.5), 5× the star's 383 nmgy. SIMBAD/NED empty. The AllWISE χ is only 5.7, and the star's own Tractor flux is still +35% above photosphere at 2.5σ. SECURE holds under the χ < 3 rule. A more careful label would be "most of the excess is the galaxy" |
| ELG-1 | UNEXPLAINED | Agree | Star alone within 14" in Tractor, W3 = 834 nmgy (S/N 50.6). SIMBAD empty at 10". NED galaxy at 19.7" (Tractor 177 nmgy) is outside the beam and 5× fainter. Excess ratio 5.4 |
| ELG-4 | UNEXPLAINED | Agree | Tractor star W3 = 2625 nmgy (S/N 109), neighbours S/N < 3. Saturated (G = 13.4), so the residual image is uninformative |
| Hestia-2 | UNEXPLAINED | Agree | Tractor star alone, W3 = 2997 nmgy (S/N 117). Saturated, G = 13.4 |
| Hephaistos-C | UNEXPLAINED | **Disagree with the "on the star" reading** | B2 N/A (all brick fluxes zero). See finding 1. Frozen label is fine; the claim that it is "on the star" is not |
| Hephaistos-E | UNEXPLAINED | Agree (frozen). Flag | Tractor star χ = 11.5 (f_star 0.69), W3 = 400 nmgy (S/N 12.8). Residual is HIDDEN-SOURCE? within 1" (resid_frac 0.037, about 8× the C3 maximum). SIMBAD/NED have nothing. Not clean |
| Lehmann-1376763865657488512 | UNEXPLAINED | Agree that the frozen battery says so. **Disagree** that it belongs among the 9 | The finder withdrew it as a background galaxy. NED has an SDSS `G` at 11.9" and a `*` at 0". Tractor has a REX at 12.09" with W3 S/N 4.2, just outside the cap. It was pre-declared as an expected blend, and `REPORT.md` is honest about this |
| chief-1 | UNEXPLAINED | **Disagree** | Crowded W3 field, star χ = 3.3 (just above the cut), degenerate REX pair. See finding 2. Should be LIKELY or UNVERIFIED |
| chief-2 | UNEXPLAINED | **Disagree** (should be UNVERIFIED) | Two PSF models at 0.0" with W3 fluxes of +6631 and −6117 nmgy and W4 of ±1.4e5 nmgy. Net W3 is about +515 against a photosphere of 273, but the degeneracy makes it unmeasurable. The residual image shows a compact source 3–4" S. B2 N/A here means "unverified", not "clear" |
| chief-3 | UNEXPLAINED | **Disagree** | See finding 2. Should be SECURE with an extended radius, or LIKELY |
| ELG-5 | LIKELY | Agree | Star W3 below photosphere, compact galaxies at 1.6" and 2.1". SECURE under a no-abs rule |
| Hephaistos-A | LIKELY | Agree on the D7 move. **Disagree on the label** | See finding 3 and finding 10. Star χ = 26.5, RACS source consistent with the star |
| Hephaistos-B | LIKELY | **Disagree on the label** | On-star χ = 15.2. RACS source 0.4" from the star |
| Hephaistos-D | LIKELY | **Disagree on the label** | On-star χ = 10.3. A faint REX at 3.0" does not explain it |
| Hestia-1 | LIKELY | **Disagree on the label** | On-star χ = 43.5 (f_star 0.65). nb = 2 is a flag only |
| CoRoT-102631100 | LIKELY | Agree (N/A) | Outside Legacy. nb = 2 flag. No deblend test possible |
| chief-J1258 | LIKELY | Agree | No Gaia star. LoTSS match and hot-DOG colours (W1−W2 = 1.62). Likely a background AGN, which the data support |
| ELG-2, ELG-3 | LIKELY | Agree (moot) | Galaxies by claim and withdrawn. LoTSS match |
| Hephaistos-F | NO EXCESS | Agree in direction, **disagree with the wording** | See finding 9. χ_W3 3.1 / χ_W4 4.4, combined 5.4. The independent Tractor deblend refutation is consistent (f_star = 0.10, SER galaxy at 8.1") |
| Hephaistos-G | NO EXCESS | Agree in direction, disagree with the wording | χ 3.3 / 3.4, combined 4.7. The literature VLBI refutation is consistent but is not what the battery used |
| Hephaistos-H | NO EXCESS | Agree | W3 S/N 2.4, ph_qual C |
| Hephaistos-I | NO EXCESS | Agree | W3 S/N 2.4, ph_qual C |
| Hephaistos-J | NO EXCESS | Agree | W3 S/N 2.2, ph_qual C; W4 S/N 2.8 |

NO EXCESS photosphere check: for F–J the model is reasonable. BP−RP is 2.2–2.8 (inside the calibration range), 2MASS quality is AAA, there is no saturation, and the W1 anchor gives the same χ within 0.2.

## 4. Controls against the stop rule (section 5 of the criteria)

- **C1.** 6/6 reproduce B0 (the stop rule allows 1 failure). Passes. Two (ID8 and TYC 8241-2652-1) come out SECURE (K-YSO) instead of the frozen expectation of UNEXPLAINED + K-DISK. The stop rule does not cover this, but it does show that SECURE can be reached by a SIMBAD "Y*?" tag (see finding 7). TYC 8241 is W4-only (χ_W3 = 2.2, χ_W4 = 7.9).
- **C2.** The hot DOG is flagged (B3-C, hotDOG = True, plus LoTSS and NVSS, SIMBAD QSO). Passes. The Lehmann expectation (declared B2 blend) **failed**. The report says so. The stop rule lists only the hot-DOG condition, so it is not a stop-rule failure.
- **C3.** 0/20 false excess (max χ_W3 = 1.5). Passes, but see finding 8 (tuned after the fact, W3 only, narrower distance range than the claims).
- **C4.** Not run as frozen (departure h). The report lists V1647 Ori as C4 and its B5 is N/A.

The stop rule is satisfied as written.

## 5. Wording in `REPORT.md` and `LAUNCH_FACTS.md`

- **Good:** "alien", "Dyson sphere" and "technosignature" are not used as conclusions. "It is not a finding of anything artificial" and "Do not claim … that any object is artificial" are appropriate. Nothing reads as a statement about a claimant's competence. The blind spots section (Lehmann, saturation, footprint, D7) is honest.
- **Needs change:**
  1. "10 of 24: a mundane cause was found" and "15 of 24 … mundane cause found". See finding 3. Use "flags raised" or restrict to SECURE.
  2. "mostly a background galaxy or radio AGN in the WISE beam". Not supported (finding 3).
  3. LAUNCH_FACTS #4: "That leaves ELG-1, ELG-4, Hestia-2 and Hephaistos-C with the excess on the star itself". Hephaistos-C is untested (finding 1). The sentence also reads as a shortlist ("leaves"), which sits badly with "Do not claim … that the UNEXPLAINED nine are 'candidates'". Rephrase as "four objects where the excess is on the star in the deblended data (three of them; C is untested)".
  4. "ELG-1's own discoverer now calls it a warm debris disk": unsourced (finding 5).
  5. "we checked every claim": scope (finding 6).
  6. "NO EXCESS: the infrared excess is not reproduced" for F and G: "not detected at ≥ 5σ" (finding 9).
  7. "UNEXPLAINED is where real debris disks land" is true for 4 of 6 controls. Say "4 of 6".
- **Numbers:** the tier-T counts in `REPORT.md` and `LAUNCH_FACTS.md` match `out/scorecard.csv` (5 NO EXCESS, 1 SECURE, 9 LIKELY, 9 UNEXPLAINED = 24). The counts will change if findings 2 and 3 are applied.

## 6. Conflict of interest (Skydex #113, Hephaistos A–J)

- **What I could check.** Every Hephaistos verdict follows from cached battery fields. The scorecard rows match `out/cache/Hephaistos-*.json`, the code applies the same rules to Hephaistos and non-Hephaistos targets, and the only change after seeing a Hephaistos outcome is D7 (A: SECURE → LIKELY), which is disclosed and correct on the physics (finding 10).
- **What I could not check.** #113 itself is not in the directory, so I cannot test whether its conclusions were carried in. Two places where prior knowledge enters:
  - `claims_frozen.csv` lists F as "refuted on Skydex (Tractor deblend)" and G as "refuted in literature (VLBI background AGN)". `claims/literature_vlbi.json` (G's VLBI entry) is wired into the RAD-SECURE branch of `05_verdict.py`. It never fires for G, because B0 returns NO EXCESS first.
  - The unfrozen code could in principle have been shaped by that earlier work. This is the strongest reason for finding 4.
- **Outcome.** The Hephaistos set is the one most exposed to the authors' prior work. The A/B/D label problem (finding 3) cuts toward the authors' prior reading ("natural") rather than away from it. That should be fixed before release so the COI cannot be argued either way.

## 7. Files

`_referee_audit/`:
- `a1_photcal.py`, `a1b_irsa.py`: my calibration attempt (Gaia part finished, IRSA join did not)
- `a2_tractor.py`: fresh Tractor brick reader
- `a3_fresh.py`, `a8_fresh_quick.py`: fresh AllWISE/2MASS re-query (did not finish)
- `a4_priors.py`, `a6_ned.py`: SIMBAD, NED and radio cones (`a4.log`, `a6.log`)
- `a5_radius.py`: B2 radius sensitivity
- `a7_b0_alt.py`: B0 with a W1 anchor and 2MASS error
