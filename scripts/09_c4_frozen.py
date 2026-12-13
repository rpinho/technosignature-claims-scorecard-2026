"""C4 as frozen (referee departure h), run after the referee report: NEOWISE pipeline test.
Variable YSOs: rule fixed before running = SPICY (Kuhn+2021, J/ApJS/254/33/table1) with var=3 (the most variable
ZTF class), 10 < [4.5] < 12, an AllWISE designation; the three lowest SPICY ids: 68271, 68917, 69088.
Pass if >= 2/3 come out variable in W1 or W2. Constant star: C3-01 (first plain star by seed) must not be variable."""
import json, sys
sys.path.insert(0, 'scripts')
import pyvo, neowise
irsa = pyvo.dal.TAPService('https://irsa.ipac.caltech.edu/TAP')
for sid, ra0, de0 in [(68271, 268.531666, -23.294419), (68917, 268.968673, -22.626059), (69088, 269.104424, -26.818527)]:
    a = irsa.run_sync(f"SELECT ra, dec, w2mpro FROM allwise_p3as_psd WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra0},{de0},{2/3600}))=1").to_table()
    res = neowise.run(f'C4-SPICY{sid}', float(a['ra'][0]), float(a['dec'][0]), float(a['w2mpro'][0]))
    json.dump(res, open(f'out/neowise/C4-SPICY{sid}.json', 'w'), indent=1, default=str)
    print(sid, {b: {k: res[b].get(k) for k in ['ptp', 'controls_n', 'threshold', 'variable']} for b in ['w1', 'w2']}, flush=True)
c = json.load(open('out/neowise/C3-01.json'))
print('C3-01', {b: c[b].get('variable') for b in ['w1', 'w2']})
