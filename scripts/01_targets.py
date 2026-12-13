"""Build targets.csv: frozen claims + frozen controls, with Gaia DR3 astrometry.
Controls are resolved by name via the SIMBAD CfA TAP mirror (CDS is down); C3 plain stars by a fixed seed."""
import sys, warnings, csv, json
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, pyvo
from astroquery.gaia import Gaia

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
SIMBAD = pyvo.dal.TAPService('https://simbad.cfa.harvard.edu/simbad/sim-tap')
GCOLS = ("source_id, ra, dec, parallax, parallax_error, pmra, pmdec, ruwe, ipd_frac_multi_peak, "
         "phot_g_mean_mag, bp_rp, phot_variable_flag")

def gaia_by_id(ids):
    ids = [str(int(i)) for i in ids]
    q = f"SELECT {GCOLS} FROM gaiadr3.gaia_source WHERE source_id IN ({','.join(ids)})"
    return Gaia.launch_job(q).get_results().to_pandas()

def gaia_near(ra, dec, r=2.0):
    q = (f"SELECT {GCOLS}, DISTANCE(POINT({ra},{dec}),POINT(ra,dec))*3600 AS sep FROM gaiadr3.gaia_source "
         f"WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({ra},{dec},{r/3600})) ORDER BY phot_g_mean_mag")
    return Gaia.launch_job(q).get_results().to_pandas()

def simbad_gaia(name):
    """SIMBAD ident -> Gaia DR3 id and coords."""
    q = (f"SELECT b.ra, b.dec, i2.id FROM ident AS i1 JOIN basic AS b ON b.oid=i1.oidref "
         f"JOIN ident AS i2 ON i2.oidref=i1.oidref WHERE i1.id = '{name}'")
    t = SIMBAD.search(q).to_table()
    ra = dec = gid = None
    for r in t:
        ra, dec = float(r['ra']), float(r['dec'])
        s = str(r['id'])
        if s.startswith('Gaia DR3 '):
            gid = s.split()[-1]
    return ra, dec, gid

rows = []
claims = pd.read_csv(f'{ROOT}/claims/claims_frozen.csv', dtype=str)
for _, c in claims.iterrows():
    rows.append(dict(target=c.claim_id, role='claim', tier=c.tier, gaia_dr3_id=c.gaia_dr3_id if isinstance(c.gaia_dr3_id, str) else '',
                     ra_in=c.ra_deg if isinstance(c.ra_deg, str) else '', dec_in=c.dec_deg if isinstance(c.dec_deg, str) else '',
                     is_galaxy=c.claim_id in ('ELG-2', 'ELG-3')))

CONTROLS = [('C1-BD+20_307', 'BD+20 307', 'C1'), ('C1-HD_23514', 'HD 23514', 'C1'),
            ('C1-TYC_8241-2652-1', 'TYC 8241-2652-1', 'C1'), ('C1-ID8', '2MASS J08090250-4858172', 'C1'),
            ('C1-HD_15407A', 'HD 15407A', 'C1'), ('C1-V488_Per', 'V* V488 Per', 'C1'),
            ('C4-V1647_Ori', 'V* V1647 Ori', 'C4')]
for tid, name, role in CONTROLS:
    try:
        ra, dec, gid = simbad_gaia(name)
    except Exception as e:
        ra = dec = gid = None; print('SIMBAD fail', name, e)
    rows.append(dict(target=tid, role=role, tier='', gaia_dr3_id=gid or '', ra_in=ra or '', dec_in=dec or '', is_galaxy=False))
    print(tid, ra, dec, gid)
# C2 hot DOG (no Gaia counterpart expected)
rows.append(dict(target='C2-W1814+3412', role='C2', tier='', gaia_dr3_id='', ra_in=273.5720417, dec_in=34.2068889, is_galaxy=True))

# C3: 20 plain K/M dwarfs, 70-200 pc, |b|>20, AllWISE W3 S/N>3, fixed seed 2026
q = """SELECT g.source_id FROM gaiadr3.gaia_source AS g
JOIN gaiadr3.allwise_best_neighbour AS x ON x.source_id=g.source_id
JOIN gaiadr1.allwise_original_valid AS a ON a.allwise_oid=x.allwise_oid
WHERE g.parallax BETWEEN 5 AND 14.3 AND g.parallax_over_error>20 AND g.bp_rp BETWEEN 1.4 AND 3.2
AND ABS(g.b)>20 AND g.ruwe<1.4 AND a.w3mpro_error IS NOT NULL AND a.w3mpro_error < 0.33
AND g.random_index < 3000000"""
c3 = Gaia.launch_job_async(q).get_results().to_pandas()
rng = np.random.default_rng(2026)
pick = rng.choice(np.sort(c3['source_id'].values), size=20, replace=False)
print('C3 pool', len(c3))
for i, sid in enumerate(sorted(pick)):
    rows.append(dict(target=f'C3-{i+1:02d}', role='C3', tier='', gaia_dr3_id=str(sid), ra_in='', dec_in='', is_galaxy=False))

T = pd.DataFrame(rows)
# Gaia astrometry
ids = [i for i in T.gaia_dr3_id if i]
G = gaia_by_id(ids).set_index('source_id')
out = []
for _, r in T.iterrows():
    d = r.to_dict()
    if r.gaia_dr3_id and int(r.gaia_dr3_id) in G.index:
        g = G.loc[int(r.gaia_dr3_id)]
        d.update({k: g[k] for k in G.columns}); d['ra_gaia'] = g['ra']; d['dec_gaia'] = g['dec']
    elif not r.is_galaxy and r.ra_in != '':
        # stars given by coordinates only: nearest bright Gaia source within 2"
        n = gaia_near(float(r.ra_in), float(r.dec_in), 2.0)
        if len(n):
            g = n.iloc[0]; d['gaia_dr3_id'] = str(g['source_id'])
            d.update({k: g[k] for k in G.columns}); d['ra_gaia'] = g['ra']; d['dec_gaia'] = g['dec']
            d['gaia_match_note'] = f"nearest-brightest within 2\": sep {g['sep']:.2f}\""
    out.append(d)
O = pd.DataFrame(out)
O['ra'] = O['ra_gaia'].fillna(pd.to_numeric(O['ra_in'], errors='coerce'))
O['dec'] = O['dec_gaia'].fillna(pd.to_numeric(O['dec_in'], errors='coerce'))
O.to_csv(f'{ROOT}/out/targets.csv', index=False)
print(O[['target', 'role', 'gaia_dr3_id', 'ra', 'dec', 'parallax', 'bp_rp', 'phot_g_mean_mag']].to_string())
