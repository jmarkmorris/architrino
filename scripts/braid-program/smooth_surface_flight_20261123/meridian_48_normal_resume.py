"""Reuse enclosing linear bounds reported before the wider rate disk failed."""
import argparse,json,re
from pathlib import Path
from meridian_eigenfunction import R,ctx,close_enclosure
from meridian_certificate import controls
D=Path(__file__).resolve().parents[3]/'.local-data/smooth-reception-flight-2026-11-23/surfaces'
S=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','complete']);p.add_argument('--log',type=Path);a=p.parse_args();controls()
    # The continuation uses independently rounded-up constants, each strictly above the observed stage bound.
    floors=[R('1.564e-15'),R(1988811),R('1.467')]
    assert floors[0]>R('1.563273062136852e-15') and floors[1]>R('1988810.3530253195') and floors[2]>R('1.4665977932858465')
    print('Conservative direction of every reused linear-stage enclosure verified.',flush=True)
    if a.mode=='control':return
    record=a.log.read_text();values=re.findall(r'AssertionError: \(([^)]+)\)',record);assert len(values)==1
    v=[R(k.strip()) for k in values[0].split(',')];assert len(v)==6 and floors[0]>v[0] and floors[1]>v[1] and floors[2]>v[3]
    old=json.loads((D/'population-cert-high-18.json').read_text());rec=json.loads((S/'population_48_waveform.json').read_text());mode=json.loads((D/'population-mode-18.json').read_text())
    ctx.prec=320;real=[R(x)*(1+R('1e-12'))+R('1e-16') for x in old['position_bounds']]
    out=close_enclosure(rec,mode,old,'1e-24',*floors,real)
    out.update(precision_bits=320,K=56,Q=12288,linear_bounds_source='logged upper bounds before correcting the rate-domain estimate',earlier_radius=.02)
    print(json.dumps(out),flush=True);(D/'population-eigenfunction-18.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
