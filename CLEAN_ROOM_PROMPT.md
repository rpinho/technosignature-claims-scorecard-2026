# Blind referee prompt (clean room)

You are an independent referee. You have only this directory. You have no identity, no prior context, and no stake in the outcome.

## What the authors claim
They ran one battery, frozen in advance (`CRITERIA_FROZEN.md`, hashes in `FREEZE.txt`, git history), over every
public infrared-excess claim from December 2026 that was framed as a technosignature or Dyson-sphere candidate
(tier T). They also ran it over natural-framed infrared-excess claims (tier N) and over controls (C1–C4). The output
is `out/scorecard.csv`, with deciding tests. Raw per-target results are in `out/cache/*.json` and
`out/neowise/*.json`. Code is in `scripts/`. Deviations are in `AMENDMENTS.md`.

## Your job
1. **Pre-registration.** Check that the freeze came before the results (git log, hashes). List every departure
   from `CRITERIA_FROZEN.md`, and say whether `AMENDMENTS.md` discloses it.
2. **SECURE verdicts.** Re-derive every SECURE verdict yourself, with your own code and fresh queries (IRSA,
   Gaia, Legacy Survey brick files on portal.nersc.gov, VizieR at vizier.cfa.harvard.edu, SIMBAD TAP at
   simbad.cfa.harvard.edu, NED). Does the deciding test really fire? Is it a real contaminant or a pipeline
   artefact (bad matches, proper motion, wrong epoch, Tractor mis-association)?
3. **UNEXPLAINED verdicts.** Re-derive every UNEXPLAINED verdict. Look hard for a contaminant the battery missed.
4. **NO EXCESS verdicts.** Re-derive each NO EXCESS verdict. Is the photosphere model reasonable for that star (colour,
   2MASS quality, saturation)?
5. **Controls.** Check them against the stop rule in section 5 of the criteria.
6. **Wording.** Check the wording in `REPORT.md` and `LAUNCH_FACTS.md`. Flag any overstatement, and anything that
   reads as a claim about alien life or about a claimant's competence.
7. **Conflict of interest.** The lane owner previously vetted Hephaistos A–J on Skydex (#113). Check that the
   Hephaistos verdicts follow from this battery and not from that earlier work.

## Output
Write `REFEREE_REPORT.md`. It must contain:
- an executive verdict: ACCEPT, MINOR REVISION, REVISE or REJECT;
- a numbered list of findings, each tagged FATAL, MAJOR or MINOR, with evidence (commands and numbers);
- a table of the per-claim verdicts you re-derived: agree or disagree, and why.

Keep your scripts in `_referee_audit/`. Do not contact anyone and do not post anything.
