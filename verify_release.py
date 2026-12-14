import hashlib,json,subprocess,tempfile,sys
from pathlib import Path
for manifest in ['SCIENTIFIC_SEAL.json','WEBSITE_RELEASE.json']:
 for name,digest in json.loads(Path(manifest).read_text()).items():
  assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
subprocess.run([sys.executable,'check_study.py'],check=True)
with tempfile.TemporaryDirectory() as tmp:
 subprocess.run([sys.executable,'run_study.py',tmp],check=True)
 subprocess.run([sys.executable,'check_study.py',tmp],check=True)
 assert Path(tmp,'semantic-census.json').read_bytes()==Path('results/semantic-census.json').read_bytes()
assert Path('site/study.json').read_bytes()==Path('results/ciphertext-witness.json').read_bytes()
subprocess.run(['node','check_browser_math.mjs'],check=True)
subprocess.run(['node','--check','site/app.mjs'],check=True)
print('Scientific seals, fresh encrypted witness, deterministic census, browser calculations and release hashes checked.')
