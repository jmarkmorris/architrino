"""Preserve actual six-path cubics through the first measured 1% departure for every free seed."""
import concurrent.futures
import gzip
import json
from prepare import DATA,draw
from superwake import paths_for
from eom_runs import run_paths


def one(f):
    folder=DATA/'superwake'/'prefix'
    d=json.loads(f.read_text())
    dest=folder/(f.stem+'.json.gz')
    if dest.exists():return
    x,v,q=draw('random',d['r'],d['w'],d['seed']);p=paths_for(x,v,q,d['r'],d['phase_step'])
    out,xx,vv,_,_=run_paths(f.stem+'-prefix',d['r'],p,False,d['exit1'],d['step'])
    assert out['status']=='completed' and max(abs((xx[-1]**2).sum(axis=1)**.5/d['r']-1))>=.01
    with gzip.open(dest,'wt')as g:
        json.dump(dict(r=d['r'],w=d['w'],seed=d['seed'],h=d['step'],exit1=d['exit1'],preparation=p,
                       extensions=out['publishedExtensions'],build=out['resolvedModel']['build']),g,separators=(',',':'))


if __name__=='__main__':
    folder=DATA/'superwake';(folder/'prefix').mkdir(exist_ok=True)
    files=sorted(folder.glob('*-m0-h0.0125-p0.1.json'))
    assert len(files)==72
    with concurrent.futures.ProcessPoolExecutor(3)as pool:list(pool.map(one,files))
    print(len(files),'free release prefixes retained.',flush=True)
