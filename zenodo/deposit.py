"""Deposit the release zip on Zenodo and publish it (token read from ~/.config/zenodo/token, never printed)."""
import json, sys, requests
from pathlib import Path
ZIP = Path(sys.argv[1]); OUTJ = Path(sys.argv[2])
S = requests.Session(); S.headers["Authorization"] = "Bearer " + (Path.home() / ".config/zenodo/token").read_text().strip()
B = "https://zenodo.org/api"
REPO = "https://github.com/rpinho/technosignature-claims-scorecard-2026"
desc = f"""<p>Between 1 and 13 December 2026, 24 objects were posted publicly as infrared-excess technosignature, Dyson-sphere or
waste-heat candidates. This scorecard runs every one found in three public feeds through one test battery frozen before any
claim was looked at. The feeds are: Skydex (including the literature Hephaistos A-J list, Suazo et al. 2024), pharaouk's ELG
discoveries, and five objects relayed from posts on X. The battery: AllWISE photosphere excess, Legacy Surveys DR10 Tractor
deblend, WISE AGN and hot-DOG colours, Gaia astrometry, NEOWISE variability against brightness-matched field stars,
FIRST/NVSS/VLASS/LoTSS/RACS radio, and SIMBAD/NED/debris-disk catalogues. Eight natural-dust infrared-excess claims are
scored separately. The technosignature framing of the five X-relayed objects (chief-1 to chief-4, WISE J1258+2725) was not
verified; the original posts were not read.</p>
<p>Controls were run first. All 6 known extreme debris disks reproduce, and 5 of 6 receive UNEXPLAINED; 0 of 20 plain stars
show a false excess; the hot dust-obscured galaxy is flagged; a pre-declared galaxy-blend expectation (the Lehmann case)
failed and is reported as a blind spot.</p>
<p>Frozen verdicts for the 24 claims: 5 show no excess at the 5-sigma threshold (Hephaistos F-J); 1 has a natural explanation
SECURE (chief-4); 9 are LIKELY (a soft flag fired, no contaminant shown); 9 are UNEXPLAINED by contamination.</p>
<p>Post hoc, the deblended photometry puts no excess on the star for 2 claims and finds no star or a galaxy for 3. For 5 the
deblend is impossible or unreliable. For 9 the excess sits on the star, 3 of them sharing flux with a neighbour within 7
arcsec. For ELG-1, ELG-4 and Hestia-2 nothing in the battery found a contaminant; warm circumstellar dust is the default
explanation. UNEXPLAINED is not a claim of anything artificial.</p>
<p>Every post-freeze change is disclosed with before/after verdicts in AMENDMENTS.md, including one change made after a
verdict was seen and the fact that the freeze did not cover the code.</p>
<p>Credit: Farouk Elghamry (pharaouk), Paul Barbaste, Suazo et al. 2024, Tim Lehmann, Sahin Torlakcik / Dyson Atlas,
chiefofautism; natural-dust claims by David Jimenez Alba, Rhys Sullivan, Hendrik, Adam Betka, Marce Coll and parker-spec.</p>
<p>How this was made: Ricardo Pinho directed the work; AI agents (Claude) wrote the code and ran the analysis; a separate
blind AI referee re-derived the numbers in two rounds (REVISE, then MINOR REVISION; both addressed). Conflict of interest: the
author wrote one of the Skydex vetting notes (#113) for the Hephaistos list. Not peer-reviewed.
Code and data: {REPO}</p>"""
meta = dict(title="Technosignature claims scorecard, December 2026: one frozen battery over every infrared-excess technosignature claim found in three public feeds",
            upload_type="publication", publication_type="report", description=desc, access_right="open", license="cc-by-4.0",
            creators=[dict(name="Pinho, Ricardo", orcid="0009-0006-2744-2599")],
            keywords=["technosignatures", "infrared excess", "WISE", "NEOWISE", "Legacy Surveys", "debris disks",
                      "Skydex", "pre-registration", "audit", "reproducibility"],
            related_identifiers=[dict(identifier=REPO, relation="isSupplementedBy", resource_type="software")],
            version="1.0", language="eng")
r = S.post(f"{B}/deposit/depositions", json={}); r.raise_for_status(); d = r.json()
with open(ZIP, "rb") as fh:
    u = S.put(f"{d['links']['bucket']}/{ZIP.name}", data=fh); u.raise_for_status()
m = S.put(f"{B}/deposit/depositions/{d['id']}", json={"metadata": meta})
if not m.ok: print(m.status_code, m.text[:800]); sys.exit(1)
p = S.post(f"{B}/deposit/depositions/{d['id']}/actions/publish")
if not p.ok: print(p.status_code, p.text[:800]); sys.exit(1)
pj = p.json(); res = dict(id=pj["id"], doi=pj.get("doi"), conceptdoi=pj.get("conceptdoi"), url=pj["links"].get("record_html") or pj["links"].get("html"))
OUTJ.write_text(json.dumps(res, indent=2)); print(json.dumps(res))
