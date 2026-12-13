"""D4: recompute B0 with E(BP-RP)=0 for d<200 pc, GSP-Phot value beyond (else 0). Keeps B0_raw."""
import os, json, glob, math, sys
import numpy as np, pandas as pd
ROOT = os.environ.get('TS_ROOT', '.')
sys.path.insert(0, f'{ROOT}/scripts')
from battery import phot_colour, mag2jy
T = pd.read_csv(f'{ROOT}/out/targets.csv', dtype={'gaia_dr3_id': str}).set_index('target')
for p in sorted(glob.glob(f'{ROOT}/out/cache/*.json')):
    name = os.path.basename(p)[:-5]; R = json.load(open(p))
    t = T.loc[name]; B0 = R.get('B0')
    if not isinstance(B0, dict) or B0.get('reproduced') is None or 'B0_raw' in R:
        continue
    plx = t.parallax; e = t.get('ebpminrp_gspphot')
    E = float(e) if (np.isfinite(plx) and plx < 5.0 and isinstance(e, float) and np.isfinite(e)) else 0.0
    R['B0_raw'] = dict(B0); B0['E_bprp'] = E
    if E == 0.0:
        json.dump(R, open(p, 'w'), indent=1, default=str); continue
    bprp = float(t.bp_rp) - E; ir = R['ir']
    if B0['base'] == 'Ks':
        c3, _ = phot_colour(bprp, 'ksw3'); c4, _ = phot_colour(bprp, 'ksw4'); base = R['tmass']['k_m']
    else:
        c3, _ = phot_colour(bprp, 'w1w3'); c4, _ = phot_colour(bprp, 'w1w4'); base = ir['w1mpro']
    B0['phot_w3'], B0['phot_w4'] = base - c3, base - c4
    for b in ['w3', 'w4']:
        m, sg = ir[f'{b}mpro'], ir[f'{b}sigmpro']
        if m is None or sg is None:
            B0[f'chi_{b}'] = None; continue
        fo, fp = mag2jy(m, b), mag2jy(B0[f'phot_{b}'], b)
        so = fo * sg * math.log(10) / 2.5
        B0[f'chi_{b}'] = (fo - fp) / math.sqrt(so ** 2 + (0.05 * fp) ** 2); B0[f'ratio_{b}'] = fo / fp
    q4 = ir['ph_qual'][3] in 'AB'
    B0['reproduced'] = bool((B0.get('chi_w3') or 0) >= 5 or ((B0.get('chi_w4') or 0) >= 5 and q4))
    B0['excess_bands'] = [b for b in ['w3', 'w4'] if (B0.get(f'chi_{b}') or 0) >= 5 and (b == 'w3' or q4)]
    json.dump(R, open(p, 'w'), indent=1, default=str)
    print(name, 'E', E, 'chi_w3 raw', round(R['B0_raw'].get('chi_w3') or 0, 1), '->', round(B0.get('chi_w3') or 0, 1),
          'reproduced', R['B0_raw']['reproduced'], '->', B0['reproduced'])
