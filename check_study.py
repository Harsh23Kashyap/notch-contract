"""Independent exact arithmetic oracle; does not import the runner."""
import json, sys
from fractions import Fraction
from pathlib import Path
folder=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
doc=json.loads((folder/'ciphertext-witness.json').read_text())
assert len(doc['rows'])==381 and doc['ciphertext_mask_multiplications']==762
seen=set()
for row in doc['rows']:
    n=row['D']; policy=row['mask'];seen.add((n,policy))
    if policy=='literal': removed=[] if n%2==0 else [n//2]
    elif policy=='single_dc':removed=[n//2]
    else:assert policy=='identity';removed=[]
    assert row['zero_bins']==removed
    assert row['contract_pass']==(removed==[n//2])
    assert row['dc_power']==(0 if n//2 in removed else 20)
    power=sum(Fraction(5*(k+1)**2,4*n*n) for k in range(n) if k!=n//2 and k not in removed)
    assert abs(row['non_dc_power']-float(power))<1e-10
    assert 0<=row['max_abs_ckks_error']<=1e-4
assert len(seen)==381
print('381 cases: independent integer masks and rational powers agree; CKKS errors within frozen tolerance.')
