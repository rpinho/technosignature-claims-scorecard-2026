# LAUNCH_FACTS: technosignature claims scorecard (v1, Dec 2026)

Each fact is checkable in the repo. Any public text must use only these. Wording rules:
- Never use "alien", "Dyson sphere" or "technosignature" as a conclusion. "Technosignature-framed claim" describes
  how the claim was framed, and that use is fine.
- Never call any object a "candidate" on our authority.
- Headline: **we checked every claim we found in three public feeds.**

1. **Scope.**
   - 24 objects put forward in public (Dec 1–13, 2026) as infrared-excess technosignature / Dyson-style
     candidates went through one battery, frozen before any claim was looked at.
   - The objects came from three public feeds: Skydex, pharaouk's ELG discoveries, and five objects relayed from
     posts on X.
   - The framing of those five was not verified by us.
   - Sources: `CRITERIA_FROZEN.md`, `FREEZE.txt`, `claims/claims_frozen.csv`.
2. **Controls** (`REPORT.md` section 1):
   - all 6 known debris disks reproduced, and 5 of the 6 get our UNEXPLAINED verdict;
   - 0/20 plain stars gave a false excess;
   - the hot dust-obscured galaxy was flagged.
3. **Frozen verdicts:**
   - 5 of 24 below the excess threshold;
   - 1 with a natural explanation shown;
   - 9 with a soft warning flag but no contaminant shown;
   - 9 UNEXPLAINED by contamination.
4. **What the deblended data show** (Legacy Surveys forced photometry; post hoc, labelled):
   - for 2 claims Tractor puts no excess on the star, and bright W3 sources lie nearby (chief-4 at 9", chief-3 at
     12–15");
   - for 3 there is no star or the object is a galaxy;
   - for 5 a deblend was impossible or unreliable;
   - for 9 the excess sits on the star, 3 of them sharing flux with a neighbour within 7".
5. **Group E.** In 3 of those 9 (ELG-1, ELG-4, Hestia-2) nothing we ran found a contaminant. Warm circumstellar
   dust is the default explanation. Their discoverer now calls ELG-1 a "warm debris-disk candidate". For ELG-4,
   the discoverer's README calls a warm circumstellar debris disk "the leading natural interpretation"
   (`claims/source_notes.md`).
6. **A failed prediction.** We predicted the Lehmann object would show as a galaxy blend. It did not, because its
   galaxy is missing from the Legacy catalogue. A residual-image check finds it. This is reported as a blind spot.
7. **Amendments and review.**
   - Every change after the freeze is listed with before/after verdicts. One change (a proper-motion epoch fix to
     the radio test) came after seeing a verdict.
   - Two blind referee rounds: REVISE, then MINOR REVISION. The responses are in `AMENDMENTS.md` rounds 2 and 3.
8. **Conflict of interest.** The author wrote one of the Skydex vetting notes (#113) for the Hephaistos list.
9. **Data.** Public data only: AllWISE, NEOWISE, Legacy Surveys DR10, Gaia DR3, 2MASS, FIRST/NVSS/VLASS/LoTSS/RACS,
   SIMBAD, NED. No sign-in.

**Do not claim:**
- that any object is artificial or a candidate on our authority;
- that "a mundane cause was found" for anything beyond items 3–4 as worded;
- that the battery is complete (no SPHEREx photometry, no Subaru HSC, no Gaia DR4; B2 needs Legacy coverage);
- any number not in `out/scorecard.csv` or `out/posthoc.csv`.
