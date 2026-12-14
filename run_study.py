"""Independent CKKS witness for the printed mmFHE mask, not author code."""
import json, math, platform, time
from pathlib import Path
import tenseal as ts


def run():
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192,
                         coeff_mod_bit_sizes=[60, 40, 40, 60])
    context.global_scale = 2**40
    rows = []
    started = time.perf_counter()
    for size in range(2, 129):
        center = size // 2
        real = [(d+1)/size if d != center else 4.0 for d in range(size)]
        imag = [(-1)**d*(d+1)/(2*size) if d != center else -2.0 for d in range(size)]
        encrypted = [ts.ckks_vector(context, component) for component in (real, imag)]
        masks = {
            'literal': [int(not (math.floor(size/2) <= d < math.ceil(size/2))) for d in range(size)],
            'single_dc': [int(d != center) for d in range(size)],
            'identity': [1]*size,
        }
        for name, mask in masks.items():
            decoded = [(component * mask).decrypt() for component in encrypted]
            expected = [[x*m for x,m in zip(component,mask)] for component in (real,imag)]
            error = max(abs(a-b) for aa,bb in zip(decoded,expected) for a,b in zip(aa,bb))
            if not math.isfinite(error) or error > 1e-4:
                raise RuntimeError(f'First arithmetic failure D={size} mask={name} error={error}')
            rows.append({'D':size,'mask':name,'zero_bins':[i for i,m in enumerate(mask) if m==0],
                         'contract_pass':mask[center]==0 and all(m==1 for i,m in enumerate(mask) if i!=center),
                         'dc_power':sum(component[center]**2 for component in expected),
                         'non_dc_power':sum(x*x for component in expected for i,x in enumerate(component) if i!=center),
                         'max_abs_ckks_error':error})
    result = {'study':'notch-contract','dimensions':127,'rows':rows,'ciphertext_mask_multiplications':len(rows)*2,
              'tenseal':ts.__version__,'python':platform.python_version(),'platform':platform.platform(),
              'elapsed_seconds':time.perf_counter()-started,
              'tolerance':1e-4,'max_abs_ckks_error':max(r['max_abs_ckks_error'] for r in rows)}
    out=Path(__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'results')
    out.mkdir(exist_ok=True)
    (out/'ciphertext-witness.json').write_text(json.dumps(result,indent=2)+'\n')
    projection={'dimensions':127,'policies':{name:{'contract_pass':sum(r['contract_pass'] for r in rows if r['mask']==name),
                            'contract_fail':sum(not r['contract_pass'] for r in rows if r['mask']==name)} for name in masks},
                'cases':[{k:v for k,v in row.items() if k!='max_abs_ckks_error'} for row in rows]}
    (out/'semantic-census.json').write_text(json.dumps(projection,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}))

if __name__=='__main__':run()
