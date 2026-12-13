# REFEREE_REPORT (round 2): technosignature-claim scorecard

Scripts and logs are in `_referee_audit/`. Nothing was posted and nobody was contacted. The only network reads were public: Legacy Surveys brick files on portal.nersc.gov, SIMBAD TAP and NED, and `raw.githubusercontent.com/pharaouk/elg-discoveries` at the cited commit.

## Executive verdict: **MINOR REVISION**

The round-1 response resolves, or adequately discloses, every round-1 finding that was about process: the unfrozen code, the undisclosed departures, the unsourced claimant statement, the "mundane cause found" headline, Hephaistos-C's "on the star" claim, and the scope wording. I found no hash mismatch, no fabricated number, and no verdict that the cached data do not support. Every number I could trace in `REPORT.md` section 2b matches `out/posthoc.csv`, `out/scorecard.csv` and the cache.

The new regrouping in section 2b and `LAUNCH_FACTS.md` item 4 still contains one classification I think is wrong and a few phrasings that say more than the data show:

1. **ELG-5** is filed in group C ("excess not on the star; a galaxy carries it"). Its deblend is degenerate and belongs in group D (finding 1).
2. `LAUNCH_FACTS.md` item 4 says "a nearby galaxy carries it". That is an inference for chief-3, where Tractor and AllWISE disagree (finding 2).
3. B2 was run on saturated or optically masked stars, where the frozen text says N/A. This is not disclosed (finding 3).

None changes a frozen verdict. All are fixable by editing text.

**What I did not do.** I did not rebuild the photosphere table or re-query AllWISE and 2MASS this round. Round 1 cross-checked 20 targets' AllWISE rows against fresh queries, and I did not repeat that. For B0 numbers I relied on the cached values and on round 1's alternative-anchor check. I did not run `05_verdict.py` end to end, because `data_raw/` is gitignored and not shipped (finding 7). I did diff the verdict tables and read the code diff.

---

## 1. Round-1 findings: resolved?

| r1 # | r1 finding | Resolved? | Evidence |
|---|---|---|---|
| 1 | Hephaistos-C "on the star" is untested | **Resolved** | `REPORT.md` puts C in group D ("no WISE forced photometry"). `LAUNCH_FACTS.md` item 4 says "for 4 a deblend was impossible or unreliable". I re-read brick `0744m742` (`b2_fresh.py Hephaistos-C`): W1–W4 flux = 0.0, S/N = 0.0 for all four sources within 12". Confirmed. |
| 2 | chief-3 (and chief-1) hinge on the 12" cap | **Mostly resolved** | The frozen count stays (right, it is frozen). chief-3 is shown in group C with the 12.3"/15.0" galaxies. A sensitivity file (`out/b2_radius_sensitivity.csv`) shows the test fires for chief-3 at 15". I re-derived this: the SER at 12.30" has W3 = 1061 nmgy, S/N 25.9; star χ = −2.2, W3 = 172 nmgy. Chance rate: I summed C3 rows: a_12 = 6/20, a_15 = 9/20, a_20 = 11/20. This matches the text. chief-1 is moved to D. But see findings 2 and 4 on remaining wording. |
| 3 | "LIKELY" read as "mundane cause found" | **Resolved** | The 2a table says "a soft flag fired; this does **not** mean a contaminant was shown". A, B, D and Hestia-1 now sit in group E with on-star χ. "Mundane cause found" is gone from both files (grep). Group E's Hestia-1/B still has a caveat (finding 4). |
| 4 | Freeze did not cover code or table | **Adequately resolved** | `FREEZE_CODE.txt` hashes verify (`shasum -c`: all 13 OK). The amendments file says plainly that the code was not frozen (round 2, first section). The hashes post-date the results, which cannot be fixed now. Git history is the only evidence of ordering (finding 7). Departures f–k are now D8–D12 (below). |
| 5 | Unsourced "warm debris disk" statement | **Resolved** | I fetched commit `e7979cab…` from the public repo. The `paper/manuscript.md` line 3 erratum reads: "ELG-1 … retained as a ~550-600 K warm debris-disk candidate (not a Dyson sphere)". The ELG-4 README reads: "A warm circumstellar debris disk is the leading natural interpretation." Both match `claims/source_notes.md`. The Lehmann and chief notes are consistent with the claims file. Minor wording on ELG-4 (finding 9). |
| 6 | "Every claim" / 24 / framing not verified | **Mostly resolved** | `REPORT.md` and `LAUNCH_FACTS.md` item 1 now say "three public feeds" and that the framing of the five relayed objects is "not verified here". The LAUNCH_FACTS headline line still reads "we checked every claim" (finding 9). |
| 7 | B7 radii and YSO set undisclosed; changes C1 | **Resolved** | D8 restores `{Y*O, YSO, Or*, TT*}`. I diffed `scorecard_v1_before_D8.csv` against `scorecard.csv`: exactly one row changes (C1-TYC_8241, SECURE → UNEXPLAINED + K-DISK). D9 discloses the 3.0"/1.5" radii. I checked its 10" claim with SIMBAD (10" cone, all claims, `simbad10.log`) and NED (12", `ned10.py`): the only galaxy-typed neighbours are as D9 says (SDSS galaxy ~9" from Hephaistos-H; ELG-3's galaxies; COMAi galaxies near J1258 with no redshift). |
| 8 | C3 is not a hold-out; W3 only | **Resolved (disclosed)** | "Disclosure: D4 was set after seeing C3 photometry" in the amendments. The controls table says "not a clean hold-out". I confirm C3 max χ_W3 = 1.5 and `chi_w4` is NaN for all 20 (parsed from `scorecard.csv`). |
| 9 | F–J "not reproduced" is a threshold result | **Resolved** | 2a labels the group "below the frozen 5σ threshold". Group A says "F and G are marginal (combined χ 5.4 and 4.7, both bands positive)". "Combined χ" is not a frozen quantity (the frozen B0 uses χ3 ≥ 5 or χ4 ≥ 5 only), but it is used descriptively. The `scorecard.csv` label still reads "claim not reproduced". |
| 10 | D7 nearly disables RAD-SECURE | **Not addressed** | No sentence in the amendments, report, or launch facts. Minor (finding 8). |
| 11 | C4 not run as frozen; B5 with n_ctrl = 1 | **Resolved** | D12 and `scripts/09_c4_frozen.py`. I read the three C4 JSONs: SPICY 69088 W1 ptp 0.95 vs threshold 0.245 and W2 0.47 vs 0.18, so variable. The other two are N/A. The result is 1 of 1 measurable, reported as such. The frozen C4 was run late (post-referee), which is disclosed. The report keeps B5 informational. |
| 12 | `abs(χ) < 3` vs frozen `χ < 3` | **Resolved** | D10 discloses it and says ELG-5 would be SECURE under the literal text. See finding 1: I think the stricter reading was right, for a reason D10 does not give. |
| 13 | Saturated stars | **Resolved** | `REPORT.md` section 4, item 3. But see finding 3 on B2. |
| 14 | Wording | **Resolved** except the points in findings 2 and 9. "4 of 6" has become "5 of 6" after D8, and that matches the table. |

---

## 2. New and remaining findings

### MAJOR

**1. ELG-5 is in group C, but its deblend is degenerate. It should be in group D, and the "3 claims" count in LAUNCH_FACTS item 4 should be 2.**
- Group C is defined as "deblended photometry puts no excess on the star", and `LAUNCH_FACTS.md` item 4 turns this into "the infrared excess is not on the star (a nearby galaxy carries it)".
- Fresh Tractor (`b2_fresh.py ELG-5`): the star's forced W3 is 137 nmgy (S/N 6.8) against a photosphere of 397 nmgy (cache `B2.w3.phot_nmgy`). That is χ = −9.2, so the star would be 65% *below* its own photosphere. Two sources sit within 2.1": a REX at 1.55" with W3 = 524 (S/N 25.5) and an EXP at 2.08" with W3 = 155. The W3 PSF FWHM is about 6.5". The star W4 flux is −1602 nmgy (S/N −8.8) while the neighbours carry +998 and +2084.
- The sum of the positive W3 flux within 6.5" is 815 nmgy. That is about 397 (photosphere) + 418 (excess). So the data fix the sum, not how it splits between star and galaxies. A negative star flux alongside positive neighbour flux is the signature of a degenerate deblend. The authors treat the same signature as "unreliable" for chief-2 (two PSF models at 0.0") and put it in D.
- ELG-5 can still be LIKELY (the frozen soft flags fire). But "a galaxy carries it" is not shown.
- The ELG-5 discoverer's erratum (same commit) mentions "W4 broadening" and "a UV source 1.87" away". This is in line with a blend, and does not show the excess is off the star.
- **Fix:** move ELG-5 to D (5 objects), say "2 claims (chief-3, chief-4) where Tractor puts no excess on the star", and keep D10.

### MINOR

**2. chief-3 and chief-4: "a nearby galaxy carries it" (LAUNCH_FACTS item 4) is an inference.**
- chief-4 is sound. A galaxy at 9.1" (EXP, r_e = 12.5") has W3 = 1918 nmgy (S/N 21.5). The star's own forced W3 is 383 nmgy and its photosphere 284 (χ = 2.5), so AllWISE's profile fit plausibly picks up the galaxy.
- chief-3 is different. AllWISE W3 = 10.41 mag, about 586 nmgy, against a photosphere of 243. That is an excess of about 340 nmgy. Tractor puts 172 nmgy on the star. The summed forced W3 flux of all sources within 12" is about 184 nmgy. The nearest bright galaxy is at 12.3" (SER, r = 16.7, shape_r = 5", W3 = 1061 nmgy). So the data say "AllWISE and Tractor disagree, and two large W3-bright galaxies lie 12–15" away", not "the galaxy carries the excess". The report's group C row for chief-3 is worded correctly. The launch sentence is not.
- **Fix:** item 4 should read "for 2 claims Tractor puts no excess on the star, and bright W3 sources lie nearby (chief-4 at 9", chief-3 at 12–15")".

**3. B2 was run on saturated or optically masked stars. The frozen text says N/A. This is not disclosed.**
- `CRITERIA_FROZEN.md` line 91: "N/A outside the Legacy footprint, or if the star is saturated or not in Tractor." `battery.py` has no saturation check (grep for `satur` finds nothing).
- Fresh Tractor shows the effect:
  - chief-1 (G = 14.4): the star's Tractor `flux_r` = 0.0, meaning it is optically masked.
  - ELG-4 and Hestia-2 (G = 13.4): `flux_r` ≈ 4600 nmgy, which saturates.
  - B2 reports "OK" and numbers for all three.
- The WISE forced flux does not depend on optical saturation, so the on-star χ values (36, 83, 3.3) are probably usable. Under the frozen text B2 would be N/A and these three would still be UNEXPLAINED, because no other flag fires. So no verdict changes. The departure should be listed (D13) and the group E claim for ELG-4 and Hestia-2 stated as "Tractor forced photometry, optical saturated".

**4. chief-1: a W3-bright source inside the 12" radius is not mentioned. Hestia-1 and Hephaistos-B sit in group E though their deblends are partly covariant.**
- chief-1's group D row cites sources "13–17" away". The cache and my brick read (`b2_fresh.py chief-1`) also show a PSF at 4.68" with W3 = 318 nmgy (S/N 10.1) and another at 10.47" (S/N 4.1). Both are within 12". Star χ = 3.3 misses the `χ < 3` SECURE test by 0.3σ. The row should name the 4.7" source. The conclusion (D, not a clean on-star excess) stands, and it strengthens the case that chief-1 is not "excess on the star".
- Hestia-1: the neighbour at 5.45" is a bright star (SIMBAD TYC 5314-1934-1, r = 11.5) with W1 = 12861 nmgy, twice the target's W1, and W3 = 1480 nmgy (S/N 46.8). Forced W3 at a 5.5" separation, with a neighbour brighter in W1, is partly degenerate. The "on-star χ = 44" is therefore not independent. The report shows the neighbour, but still files Hestia-1 under "excess on the star". `posthoc.csv` also contains `resid_frac = −16.35` for Hestia-1, an obvious residual-image artefact; it is not used.
- Hephaistos-B: a REX at 6.76" with W3 = 205 (S/N 13.8), star f_star = 0.46. Same caveat.
- **Fix:** keep them in E but label "neighbour within 7"; star/neighbour split partly degenerate", or move Hestia-1 to D.

**5. Hephaistos-F: the Tractor W4 on-star χ of 11.3 is in `posthoc.csv` but not discussed.**
- Group A calls F "marginal" and points to the 8.1" SER (W3 = 426 nmgy, S/N 14.0; confirmed).
- Tractor W4 in this field is not usable. The star's forced W4 is +5411 (S/N 11.3), while neighbours swing between −6185 (S/N −12.9) and +9632 (S/N +19.6). A short note ("Tractor W4 is noise-dominated in crowded fields") would avoid a reader seeing F as an on-star W4 excess.

**6. Controls table and role labels.**
- `REPORT.md` section 1 says "5 UNEXPLAINED + K-DISK". `scorecard.csv` shows K-DISK for four of them (BD+20 307, HD 15407A, HD 23514, TYC 8241). V488 Per has no K-DISK entry, because only Cotten & Song is used (D11). Say "5 UNEXPLAINED, 4 with K-DISK".
- `scorecard.csv` still labels V1647 Ori as role `C4`. The report calls it "extra". Relabel it.
- Stop rule: C1 B0 6/6, C2 hot DOG flagged, C3 0/20 (max χ_W3 = 1.5). It passes as written. The Lehmann C2 expectation failed, and the report says so.

**7. Reproducibility.**
- `data_raw/` (the Tractor bricks that `05_verdict.py` reads) is in `.gitignore` and absent. The report says "Python env via `uv`", but there is no `pyproject.toml`, lockfile or `requirements.txt` in the tree.
- `FREEZE_CODE.txt` is dated after the results by construction, and says so. It still guarantees that today's scripts are the ones that produced today's tables (hashes verify; `05_verdict.py`'s only diff since the verdict run is the D8 line).
- **Fix:** ship a requirements file and a one-line fetch step for the bricks.

**8. D7's practical effect (r1 #10) is not stated.** With the survey errors in D7, RAD-SECURE can essentially fire only for FIRST, VLASS, LoTSS, or via the literature VLBI entry. A sentence in D7 would close this.

**9. Wording.**
- `LAUNCH_FACTS.md` line 8: "Headline: **we checked every claim.**" Item 1 limits scope to three feeds, but the headline is the sentence that will be quoted. Suggest "every claim we found in three public feeds".
- Item 5: "ELG-1's and ELG-4's own discoverer now describes them as warm debris-disk candidates". ELG-1 matches ("warm debris-disk candidate"). For ELG-4 the README says "A warm circumstellar debris disk is the leading natural interpretation", which is not the word "candidate". Quote the README text. (The rule in item 0 against calling things "candidate" on the authors' authority is respected, since the word is attributed.)
- Item 5 says "nothing we ran found a contaminant" for ELG-1, ELG-4 and Hestia-2. That is correct. ELG-1's NEOWISE variability (ΔW1 0.28, ΔW2 0.47, above all 19 controls; I checked the JSON) is consistent. For ELG-4 the "variable" flag rests on 6 controls with a W2 threshold of 0.056 against ptp 0.066, which is marginal. Section 2c says "small", which is fair.
- No sentence reads as a claim about alien life or about a claimant's competence. I looked specifically for both.

---

## 3. Re-checked numbers in `REPORT.md` section 2b and `LAUNCH_FACTS.md`

| Claim in text | Source I checked | Result |
|---|---|---|
| Group counts 5 / 3 / 3 / 4 / 9 = 24 | `scorecard.csv`, `posthoc.csv` | Counts match the listed members. Finding 1 moves ELG-5 (C → D). |
| Frozen counts 5 / 1 / 9 / 9 (tier T) | `scorecard.csv` groupby | **Match.** |
| Tier N: 1 / 2 / 5 | same | **Match.** |
| On-star χ: ELG-1 38, ELG-4 36, Hestia-2 83, Hestia-1 44, A 27, B 15, D 10, E 11.5, Lehmann 18 | `posthoc.csv` `tractor_chi_w3` | **Match.** |
| chief-4 on-star χ 2.5; ELG-5 −9.2; chief-3 −2.2; chief-1 3.3 | `posthoc.csv`; fresh bricks | **Match.** |
| chief-4 galaxy at 9.1", W3 S/N 21.5 | `b2_fresh.py` | **Match** (1918 nmgy). |
| chief-3 galaxies 12.3" and 15.0", S/N 26 and 105 | `b2_fresh.py` (12.30", 25.9); `b2_radius_sensitivity.csv` (15.0", 104.9) | **Match.** |
| chief-2: degenerate pair, +6631 / −6117 nmgy | `b2_fresh.py` (6631.0, −6116.8; second source at 0.04") | **Match.** A compact W3 source at 6.5" (REX, S/N 5.8) is also present. |
| Hephaistos-C: no WISE forced photometry | `b2_fresh.py` | **Match.** |
| F: SER galaxy 8.1" | `b2_fresh.py` | **Match** (426 nmgy, S/N 14.0). |
| F, G combined χ 5.4 and 4.7 | r1 audit (`a7_b0_alt.py`); `scorecard.csv` has χ 3.3/4.4 and 3.4/3.4 | Consistent. √(3.3²+4.4²) = 5.5, √(3.4²+3.4²) = 4.8. The 5.4 and 4.7 come from r1's W1/Ks-anchored values. |
| G has a published VLBI AGN (arXiv:2501.05152) | `claims/literature_vlbi.json`; SIMBAD shows NVSS J233532-000425 at 6.4" from G | Plausible. I did not open the arXiv paper. |
| J1258: no Gaia star within 2"; W1−W2 = 1.62; COMAi galaxies | `scorecard.csv`; NED 12" cone | **Match.** NED lists COMAi sources typed `G` at the position, with no redshift. |
| ELG-2/3 galaxies; withdrawn | claimant erratum | **Match.** SDSS `G` at 0" in SIMBAD for both. |
| Hephaistos-E: possible compact residual within ~1" | `posthoc.csv` (`HIDDEN-SOURCE?`, resid_frac 0.037) | **Match.** |
| NEOWISE: ELG-1 0.28/0.47, Hestia-2 0.22/0.38, CoRoT 0.27/0.53, ELG-4 0.06/0.07 | `out/neowise/*.json` | **Match** (0.283/0.466, 0.218/0.380, 0.271/0.532, 0.064/0.066). |
| V488 Per ΔW1 1.25 mag | `out/neowise/C1-V488_Per.json` | **Match** (1.249). |
| Plain stars: 3 single-band flags in 40 tests | `posthoc.csv` C3 rows | **Match.** C3-10 (W1), C3-05 and C3-06 (W2). |
| Radius test: 6/20 within 12", 11/20 within 20" | `b2_radius_sensitivity.csv` | **Match.** Note a_12 requires |χ| < 3, which every C3 star meets, so this is the unconditional neighbour rate. |
| C4: SPICY 69088 variable; two N/A; C3-01 not variable | `out/neowise/C4-*.json`, `AMENDMENTS.md` D12 | **Match.** |
| LAUNCH_FACTS items 2 and 3 (controls, frozen verdicts) | `scorecard.csv` | **Match.** |
| LAUNCH_FACTS item 4 | see findings 1 and 2 | Needs the edits above. |
| LAUNCH_FACTS item 8 (COI) | see section 5 | Consistent. |

---

## 4. Per-claim verdicts (round 2)

"Agree" means my fresh read of the Tractor brick, SIMBAD and NED reproduces the deciding facts. B0 inputs (AllWISE, 2MASS, photosphere) are the authors' cache, cross-checked in round 1.

| claim | frozen verdict | round 2 | why |
|---|---|---|---|
| chief-4 | SECURE | **Agree** | EXP galaxy at 9.1" with W3 S/N 21.5; star's own flux χ = 2.5; SIMBAD empty. |
| ELG-1 | UNEXPLAINED | Agree | Star alone in the 14" brick read; SIMBAD empty at 10". |
| ELG-4 | UNEXPLAINED | Agree | Star alone; B2 ran on a saturated star (finding 3). |
| Hestia-2 | UNEXPLAINED | Agree | Same as ELG-4. |
| Hephaistos-C | UNEXPLAINED | Agree on label; B2 N/A | Brick has zero WISE forced flux. Group D wording is right. |
| Hephaistos-E | UNEXPLAINED | Agree | Star W3 S/N 12.8; no neighbour with S/N ≥ 3.5 inside 10.6". |
| Lehmann | UNEXPLAINED | Agree | Pre-declared expectation failed; reported. |
| chief-1 | UNEXPLAINED | Agree it is not "clean"; group D is right | 4.7" W3 S/N 10.1 source inside 12" (finding 4). |
| chief-2 | UNEXPLAINED | Agree with group D | Degenerate pair at 0.04". |
| chief-3 | UNEXPLAINED | Agree (frozen); group C label "no excess on star" is data-accurate | Finding 2 on the launch wording. |
| ELG-5 | LIKELY | Agree on LIKELY; **disagree with group C** | Degenerate deblend (finding 1). |
| Hephaistos-A, B, D | LIKELY | Agree | On-star χ 27, 15, 10; caveats in the report. |
| Hestia-1 | LIKELY | Agree with label; group E partly degenerate | Finding 4. |
| CoRoT-102631100 | LIKELY | Agree | Outside the footprint. |
| J1258 | LIKELY | Agree | No Gaia star; COMAi galaxies in NED. |
| ELG-2, ELG-3 | LIKELY | Agree | Galaxies; withdrawn. |
| Hephaistos-F, G | NO EXCESS | Agree | Below 5σ in each band; χ 3.3/4.4 and 3.4/3.4. The group A wording is right. |
| Hephaistos-H, I, J | NO EXCESS | Agree | W3 S/N ≈ 2. |

---

## 5. Pre-registration and conflict of interest

- `CRITERIA_FROZEN.md` and `claims_frozen.csv` hashes still match `FREEZE.txt`. The freeze commit `bbd20ee` (19:42 −0500, 00:42Z) precedes the controls (20:02) and all claim results (20:50). Round 2 adds `FREEZE_CODE.txt`; all 13 hashes verify.
- Departures from the frozen text, with disclosure status:

  | departure | disclosed |
  |---|---|
  | D1–D7, A1 | Yes (round 1) |
  | B7 radii; YSO set; `|χ| < 3`; K-DISK source; Gaia DR4 not run; C4 run late | Yes, D8–D12 |
  | B2 run on saturated or masked stars | **No** (finding 3) |

- Conflict of interest. D8 changes only a control, and the author's earlier Skydex work enters no claim verdict (F and G are NO EXCESS by B0 before any other test). The Hephaistos verdicts follow from the cached B0 and B2 fields. I re-read the Tractor bricks for Hephaistos-B, C, E and F, and SIMBAD cones for all of A–J, this round. I did not re-read the A, D, G, H, I and J bricks. None of the facts I re-derived depends on #113.

## 6. Files in `_referee_audit/`

- `b2_fresh.py`: fresh Tractor brick reader (adapted from `referee_r1_audit/a2_tractor.py`; run for F, chief-1/2/3/4, ELG-5, Hestia-1, Hephaistos-B/C/E)
- `simbad10.py` and `simbad10.log`: SIMBAD 10" cones for every claim
- `ned10.py`: NED 12" cones
- `t.py`, `chk.py`: table and JSON checks
