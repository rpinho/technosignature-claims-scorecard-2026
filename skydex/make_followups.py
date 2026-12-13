"""Write Skydex follow-ups for every scorecard object that already has a Skydex entry.
Text uses only the released scorecard (REPORT.md, out/scorecard.csv, out/posthoc.csv; DOI 10.5281/zenodo.25147066)."""
import csv, sys
from pathlib import Path

LANE = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1])  # skydex clone root
REPO = "https://github.com/rpinho/technosignature-claims-scorecard-2026"
DOI = "10.5281/zenodo.25147066"
SC = {r["target"]: r for r in csv.DictReader(open(LANE / "out/scorecard.csv"))}
PH = {r["target"]: r for r in csv.DictReader(open(LANE / "out/posthoc.csv"))}

# target -> (parent, file suffix or "", display name, post-hoc group note from REPORT.md 2b / 3, NEOWISE note from 2c)
T = {
 "ELG-1": ("elg-1-j155337", "", "ELG-1 (WISEA J155337.86+402844.9)", "Group E1, excess on the star with no W3 neighbour within 7\" (on-star chi 38). Nothing the battery ran found a contaminant. The discoverer now describes it as a warm debris-disk candidate.", "Variable in NEOWISE, at the top of its brightness-matched field stars (dW1 0.28 / dW2 0.47 mag, above all 19 controls). Known debris disks vary strongly too, so this fits warm dust and singles nothing out."),
 "ELG-2": ("elg-2-j141627", "", "ELG-2 (SDSS J141627.18+355511.0)", "Group B, no star or a galaxy by claim: a galaxy, withdrawn by its discoverer; LoTSS radio.", ""),
 "ELG-3": ("elg-3-j115942", "", "ELG-3 (SDSS J115942.61+674249.7)", "Group B, no star or a galaxy by claim: a galaxy, withdrawn by its discoverer; LoTSS radio.", ""),
 "ELG-4": ("elg-4-j141635", "", "ELG-4 (WISEA J141635.61+135935.0)", "Group E1, excess on the star with no W3 neighbour within 7\" (on-star chi 36). Nothing the battery ran found a contaminant, but the star saturates in Legacy optical, so the residual-image check is uninformative. The discoverer's README calls a warm circumstellar debris disk the leading natural interpretation.", "Small NEOWISE variability (dW1 0.06 / dW2 0.07 mag)."),
 "ELG-5": ("elg-5-j120432", "", "ELG-5 (WISEA J120432.28+763304.8)", "Group D, deblend impossible or unreliable: the star comes out 65% below its photosphere next to compact galaxies 1.6\" and 2.1\" away; the sum is fixed, the split is degenerate.", ""),
 "Hestia-1": ("hestia-anomalous-ir-excess-k-dwarfs", "-hestia-1", "Hestia-1 (Gaia DR3 3185534744745265536)", "Group E2, excess on the star but shared with a W3 neighbour within 7\" (on-star chi 44, f_star 0.65; the neighbour 5.4\" away is the brighter star TYC 5314-1934-1, W3 S/N 47). Saturated in Legacy optical. Its finder favours natural dust.", "Too few matched NEOWISE visits for a light curve."),
 "Hestia-2": ("hestia-anomalous-ir-excess-k-dwarfs", "-hestia-2", "Hestia-2 (Gaia DR3 5628404318169472)", "Group E1, excess on the star with no W3 neighbour within 7\" (on-star chi 83). Nothing the battery ran found a contaminant, but the star saturates in Legacy optical, so the residual-image check is uninformative.", "Variable in NEOWISE, at the top of its brightness-matched field stars (dW1 0.22 / dW2 0.38 mag). Known debris disks vary strongly too."),
 "Hephaistos-A": ("spherex-hephaistos", "-a", "Hephaistos A (Gaia DR3 3496509309189181184)", "Group E1, excess on the star with no W3 neighbour within 7\" (on-star chi 27). The LIKELY flag is a RACS radio source consistent with the star's own position, which is not a demonstrated contaminant. This verdict moved from SECURE to LIKELY with the radio epoch fix (D7), made after seeing it.", ""),
 "Hephaistos-B": ("spherex-hephaistos", "-b", "Hephaistos B (Gaia DR3 4843191593270342656)", "Group E2, excess on the star but shared with a W3 neighbour within 7\" (on-star chi 15, f_star 0.46; REX 6.8\" away, S/N 14). It also has a RACS radio source consistent with the star's position, not a demonstrated contaminant.", ""),
 "Hephaistos-C": ("spherex-hephaistos", "-c", "Hephaistos C (Gaia DR3 4649396037451459712)", "Group D, deblend impossible: the whole Legacy brick has no WISE forced photometry, so the excess is seen in AllWISE only.", ""),
 "Hephaistos-D": ("spherex-hephaistos", "-d", "Hephaistos D (Gaia DR3 2660349163149053824)", "Group E2, excess on the star but shared with a W3 neighbour within 7\" (on-star chi 10; faint galaxy 3.0\" away, S/N 5).", ""),
 "Hephaistos-E": ("spherex-hephaistos", "-e", "Hephaistos E (Gaia DR3 3190232820489766656)", "Group E1, excess on the star with no W3 neighbour within 7\" (on-star chi 11.5), with a possible compact residual within about 1\" of the star.", ""),
 "Hephaistos-F": ("spherex-hephaistos", "-f", "Hephaistos F (Gaia DR3 2956570141274256512)", "Group A, excess not detected at the frozen threshold. Marginal (combined chi 5.4, both bands positive); a W3-bright galaxy 8.1\" away (Tractor W3 S/N 14).", ""),
 "Hephaistos-G": ("spherex-hephaistos", "-g", "Hephaistos G (Gaia DR3 2644370304260053376)", "Group A, excess not detected at the frozen threshold. Marginal (combined chi 4.7, both bands positive); a published VLBI radio AGN (arXiv:2501.05152).", ""),
 "Hephaistos-H": ("spherex-hephaistos", "-h", "Hephaistos H (Gaia DR3 2437221214075471744)", "Group A, excess not detected at the frozen threshold (W3 S/N about 2).", ""),
 "Hephaistos-I": ("spherex-hephaistos", "-i", "Hephaistos I (Gaia DR3 3854090071297359616)", "Group A, excess not detected at the frozen threshold (W3 S/N about 2).", ""),
 "Hephaistos-J": ("spherex-hephaistos", "-j", "Hephaistos J (Gaia DR3 651765552072217216)", "Group A, excess not detected at the frozen threshold (W3 S/N about 2).", ""),
 "Lehmann-1376763865657488512": ("gaia-dr3-1376763865657488512", "", "Gaia DR3 1376763865657488512", "Group E1 by the deblended numbers (on-star chi 18), but the Legacy residual image shows an unmodelled extended source 2-3\" NE, which matches the galaxy its finder reported. Our pre-declared prediction that the battery would flag it as a blend failed, because that galaxy is not in the Legacy catalogue. Its finder's own verdict is false positive.", ""),
 "CoRoT-102631100": ("corot-102631100-infrared-excess", "", "CoRoT 102631100", "Group D, deblend impossible: outside the Legacy footprint; AllWISE nb = 2.", "Variable in NEOWISE, at the top of its brightness-matched field stars (dW1 0.27 / dW2 0.53 mag). Known debris disks vary strongly too."),
}
T["Hephaistos-F2"] = ("hz-hosts-300k-hephaistos-f", "", "Hephaistos F (Gaia DR3 2956570141274256512)", T["Hephaistos-F"][3], "")
N = {
 "N-1768914166695591296": ("gaia-dr4-1768914166695591296", "Gaia DR3 1768914166695591296", "LIKELY: a galaxy 2.8\" away."),
 "N-6308812594204740352": ("gaia-dr4-6308812594204740352", "Gaia DR3 6308812594204740352", "UNEXPLAINED by contamination. Saturated in Legacy optical, so the residual-image check is uninformative."),
 "N-4404112795931977984": ("gaia-dr4-4404112795931977984", "Gaia DR3 4404112795931977984", "UNEXPLAINED by contamination. Saturated in Legacy optical, so the residual-image check is uninformative."),
 "N-2010421002384153472": ("gaia-dr4-disk-collapse-4153472", "Gaia DR3 2010421002384153472", "UNEXPLAINED by contamination, on W4 only; the W4 false-excess rate was not tested."),
 "N-TYC1924-1119-1": ("tyc-1924-1119-1", "TYC 1924-1119-1", "UNEXPLAINED by contamination. Saturated in Legacy optical (over-subtracted bright star), so the residual-image check is uninformative."),
 "N-WISEJ052821": ("wise-warm-dust-sun-like-stars", "WISEA J052821.18+781027.1", "UNEXPLAINED by contamination."),
 "N-WISEJ195159": ("wise-j195159-ir-excess-fade-hendrik", "WISEA J195159.13+265418.1", "LIKELY: extended in AllWISE."),
 "N-CWISEJ061548": ("cwise-j061548-vanishing-midir-source", "CWISE J061548.83+163513.3", "NO EXCESS: no AllWISE source within 3\"."),
}
MEANING = ("- What the verdicts mean: NO EXCESS = no excess at the frozen 5-sigma threshold. SECURE or LIKELY = a contaminant test "
           "fired (LIKELY is a soft flag only; it does not mean a contaminant was shown). UNEXPLAINED by contamination = the excess "
           "is real and on the star as far as these data can tell; for a star, warm dust is the default explanation, and 5 of 6 known "
           "debris disks run as controls land there too. Unexplained is not debunked, and neither is artificial.")

import re
def deciding(d):
    out = []
    for part in d.split("; "):
        if part.startswith("RAD("): out.append("radio source in " + ", ".join(re.findall(r"'([^']+)'", part)))
        elif part.startswith("B1-Q"): out.append("AllWISE quality flags " + part[4:])
        elif part.startswith("B2-SECURE-BLEND"): out.append("Legacy deblend puts the W3 excess on neighbouring galaxies " + part[len("B2-SECURE-BLEND"):])
        elif part.startswith("B2-SOFT"): out.append("Legacy deblend soft flag " + part[len("B2-SOFT"):])
        elif part.startswith("B3-C"): out.append("hot-DOG colours " + part[4:])
        else: out.append(part)
    return "; ".join(out).replace("[[", "[").replace("]]", "]")

def fit(a, b):
    return a + " " + b if len(a) + 1 + len(b) <= 280 else a

def q(s): return "'" + s.replace("'", "''") + "'"

def write(parent, fid, title, summary, evidence, body):
    d = OUT / "findings/followups" / parent; d.mkdir(parents=True, exist_ok=True)
    ev = "".join(f"- label: {k}\n  value: {q(v)}\n" for k, v in evidence)
    (d / f"{fid}.md").write_text(f"---\nparent: {parent}\nid: {fid}\ntitle: {q(title)}\nkind: audit\nauthor: Ricardo Pinho (@rpinho)\n"
        f"date: '2026-12-13'\nsummary: {q(summary)}\nrepo: {REPO}\nevidence:\n{ev}---\n\n## Findings\n{body}\n")

for key, (parent, suf, name, group, neo) in T.items():
    tgt = "Hephaistos-F" if key == "Hephaistos-F2" else key
    r, p = SC[tgt], PH.get(tgt, {})
    v = r["verdict"].replace(" (claim not reproduced)", "")
    chi = f"AllWISE chi W3 = {r['chi_w3'][:5]}, W4 = {r['chi_w4'][:5]}" if r["chi_w3"] else (r["deciding"] or "no AllWISE excess bands")
    ev = [("Data checked", "AllWISE photometry against a photosphere model; Legacy Surveys DR10 Tractor forced WISE photometry and residual images; AGN and hot-DOG colours; Gaia astrometry; NEOWISE; radio (NVSS, FIRST, VLASS, LoTSS-DR2, RACS); SIMBAD and catalogues"),
          ("Frozen verdict", v + (f" (deciding test: {deciding(r['deciding'])})" if r["deciding"] and not v.startswith("NO EXCESS") else "")),
          ("Excess", chi), ("Post-hoc deblend", group)]
    if neo: ev.append(("NEOWISE (informational)", neo))
    body = (f"- This is one row of a scorecard of the 24 infrared-excess technosignature-framed claims found in public feeds, 1-13 December 2026, "
            f"run through one battery frozen before any claim was looked at, with known debris disks, a hot dust-obscured galaxy and 20 plain stars as controls run first. "
            f"Full table, code, amendments and two blind referee reports: {REPO} (DOI {DOI}).\n"
            f"- Frozen verdict: **{v}**.\n- Post hoc (reported next to the frozen verdict, not replacing it): {group}\n{MEANING}\n"
            f"- Not peer-reviewed. Ricardo Pinho directed the work; AI agents (Claude) did the analysis; a blind AI referee re-derived the numbers.")
    write(parent, "technosignature-claims-scorecard" + suf, f"Technosignature claims scorecard: {v} ({name})",
          fit(f"{name}: {v} in a frozen-battery scorecard of the 24 infrared-excess technosignature-framed claims of December 2026.", group.split(". ")[0].split(":")[0] + "."), ev, body)

for key, (parent, name, note) in N.items():
    r = SC[key]; v = r["verdict"]
    chi = f"AllWISE chi W3 = {r['chi_w3'][:5]}, W4 = {r['chi_w4'][:5]}" if r["chi_w3"] else "no AllWISE source within 3\""
    ev = [("Data checked", "AllWISE photometry against a photosphere model; Legacy Surveys DR10 Tractor forced WISE photometry and residual images; AGN and hot-DOG colours; Gaia astrometry; radio; SIMBAD and catalogues"),
          ("Frozen verdict", v), ("Excess", chi), ("Note", note)]
    body = (f"- This is one of eight infrared-excess claims framed as natural dust that ran through the same frozen battery as the December 2026 technosignature-framed claims, "
            f"scored separately as calibration (tier N). Full table and code: {REPO} (DOI {DOI}).\n- Frozen verdict: **{v}**. {note}\n{MEANING}\n"
            f"- Not peer-reviewed. Ricardo Pinho directed the work; AI agents (Claude) did the analysis; a blind AI referee re-derived the numbers.")
    write(parent, "technosignature-claims-scorecard", f"Technosignature claims scorecard (natural-dust calibration set): {v} ({name})",
          fit(f"{name}: {v} under the frozen battery of the December 2026 technosignature claims scorecard (natural-dust calibration case).", note.split(". ")[0].rstrip(".") + "."), ev, body)
print("ok")
