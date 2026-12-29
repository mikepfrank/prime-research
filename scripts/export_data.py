import math, json, csv, sys
import numpy as np
from pathlib import Path
base=Path(__file__).resolve().parents[1]
site=base/'site'
out=base/'checks'
out.mkdir(exist_ok=True)
sys.path.insert(0,str(site/'files'))
import prime_sampling as m
cdf=m.make_cdf(50000)
z=np.fromstring(m.ORDINATES,sep=' ')
ns=range(101,251)
data=dict(primes=[n for n in ns if m.is_prime(n)],series=[])
with open(out/'scores.csv','w', newline='',encoding='utf8') as file:
 w=csv.writer(file)
 w.writerow(['W','n','is_prime','survives_sieve','score','prediction_at_0.75','positive_zeros_used'])
 for W in (1,2,6,30,210):
    c=math.pi*len(m.units(W))/W+.2
    scores=[]; counts=[]
    for n in ns:
        eligible=math.gcd(n,W)==1
        v=round(float(m.score(n,W,.2,z,cdf)),12) if eligible else None
        count=int((z<=c*n).sum()) if eligible else 0
        scores.append(v); counts.append(count)
        w.writerow([W,n,int(m.is_prime(n)),int(eligible),v,int(eligible and v>.75),count])
    data['series'].append(dict(w=W,cap=int((z<=250*c).sum()),scores=scores,counts=counts))
with open(out/'data.js','w', newline='',encoding='utf8') as f:f.write('const sampleData = '+json.dumps(data,separators=(',',':'))+';\n')

def compare_csv():
    with (out/'scores.csv').open(newline='') as new, (site/'files'/'scores.csv').open(newline='') as old:
        a,b=list(csv.reader(new)),list(csv.reader(old))
        assert len(a)==len(b)==751 and a[0]==b[0]
        for x,y in zip(a[1:],b[1:]):
            assert x[:4]==y[:4] and x[5:]==y[5:], (x,y)
            if x[4] or y[4]:
                assert abs(float(x[4])-float(y[4])) < 1e-9, (x,y)
def compare_js():
    disk=json.loads((site/'assets'/'data.js').read_text().split('=',1)[1].strip().rstrip(';'))
    assert disk['primes']==data['primes'] and len(disk['series'])==5
    for a,b in zip(disk['series'],data['series']):
        for key in ['w','cap','counts']:
            assert a[key]==b[key]
        assert len(a['scores'])==len(b['scores'])==150
        for x,y in zip(a['scores'],b['scores']):
            assert x==y or abs(x-y)<1e-9, (x,y)
compare_csv()
compare_js()
print('Verified 750 rows against the packaged CSV and chart data with tolerance 1e-9.')
