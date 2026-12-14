from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[1]
names=['index.html','README.md','LICENSE','.gitignore','.github/workflows/pages.yml','app/index.html','paper/khadakwasla.tex','paper/khadakwasla.pdf','scripts/build.py','scripts/manifest.py','research/evidence.md','research/scan-checksums.txt','data/results.json','data/sources.json','data/observations.csv','data/sensitivity.csv']
(root/'SHA256SUMS.txt').write_text(''.join(hashlib.sha256((root/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in sorted(names)))
