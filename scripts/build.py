"""Build the numerical audit and portable site. Python 3.9+, standard library."""
from pathlib import Path
import csv, json, math, sys
R=Path(__file__).resolve().parents[1]
data=R/'data'
refs=json.loads((data/'sources.json').read_text(encoding='utf8'))
rows=list(csv.DictReader((data/'observations.csv').open(encoding='utf8')))
ids={r[0] for r in refs}
assert len(ids)==len(refs) and all(set(r['source'].split('+'))<=ids for r in rows)
d={r['key']:float(r['value']) for r in rows}
assert len(d)==len(rows) and all(math.isfinite(v) for v in d.values())
a,b,q,u,v,h=(d[k] for k in ['above','whole','extra','area','laterArea','height'])
factor=43560/1e6
restored=d['town']+d['available']
assert restored==d['design'] and restored-a==q
assert d['gate']-d['credit']==d['masonry']
assert d['outlay']-d['credit']==d['works']
assert sum(d[x] for x in ['works','staff','tools','suspense'])==d['net']
def volume(area,height):return area*height*factor
m=dict(restored=restored,below=b-a,gain_pct=q/a*100,whole_ratio_pct=q/b*100,
 share_of_later_pct=q/restored*100,extra_Mm3=q*.028316846592,
 geometry=volume(u,h),shortcut_pct=100*volume(u,h)/b,required_mean_acres=q/(factor*h),
 depth_if_old_area_ft=q/(factor*u),depth_if_later_area_ft=q/(factor*v),
 trapezoid=volume((u+v)/2,h),gap_design_survey=restored-d['survey'],
 survey_shortfall_pct=100*(restored-d['survey'])/restored,
 diff_from_exact_quarter=q-a/4,old_reference_acres=u,late_reference_acres=v)
assert volume(u,h)>q and m['required_mean_acres']<u
assert math.isclose(volume(u,m['depth_if_old_area_ft']),q)
assert round(m['gain_pct'],2)==25.12 and round(m['whole_ratio_pct'],2)==16.17
def emit(path,text):
 if '--check' in sys.argv: assert path.read_bytes()==text.encode(),str(path)+' needs rebuilding'
 else:path.write_bytes(text.encode())
emit(data/'results.json',json.dumps(m,sort_keys=True,indent=2)+'\n')
grid=['height_ft,mean_area_acres,volume_million_ft3,residual_vs_report_million_ft3']
for tenth in range(0,101):
 for area in [2000,2278,2500,3000,3535,3644,3753,4000]:
  value=volume(area,tenth/10)
  grid.append(f'{tenth/10:.1f},{area},{value:.6f},{value-q:.6f}')
emit(data/'sensitivity.csv','\n'.join(grid)+'\n')
for file in ['index.html']:
 template=(R/'app'/file).read_text(encoding='utf8')
 emit(R/file,template.replace('/*__ARCHIVE__*/',json.dumps([d,m,refs,(data/'observations.csv').read_text(encoding='utf8')],ensure_ascii=False)))
print('13 references,',len(rows),'observations,',len(grid)-1,'scenarios. Storage and account checks passed.')
