"""Evaluate the canonical law and the selected smooth law on one identical five-member history."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb,ctx

ctx.prec=144
mod=runpy.run_path(str(Path(__file__).with_name('smooth-periodic-ensemble-check.py')))


def magnitude(delay,smooth):
    if smooth:
        denom=1+delay**2
        return delay/(denom*denom.sqrt())
    return 1/delay**2


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--waveform',type=Path);p.add_argument('--receipts',type=Path)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:
        assert magnitude(arb(2),False).contains(arb(1)/4)
        assert magnitude(arb(2),True).overlaps(2/(arb(5)*arb(5).sqrt()))
        print('Unit-coupling inverse-square and smooth stationary rows at distance two passed');return
    c,w=mod['load'](a.waveform)
    data=list(map(json.loads,a.receipts.read_text().splitlines()))
    mesh=max(row['mesh'] for row in data)
    with a.out.open('x') as out:
        for row in data:
            if row['mesh']!=mesh:continue
            theta=2*arb.pi()*row['phase']/row['phase_count']
            x,_,required=mod['harmonics'](c,w,theta)
            eps=2*arb(row['node_position_error_upper'])*arb('1.000000001')/(1-arb(row['uniform_speed_upper'])*arb('1.000000001'))
            sums=[[arb(0) for i in range(5)] for _ in range(2)]
            for i,j,lo,hi in row['ages']:
                age=(arb(float(lo))-eps).union(arb(float(hi))+eps)
                past,v,_=mod['harmonics'](c,w,theta-w*age)
                direction=1 if i>j else -1
                if not direction*(x[i]-past[j])>0:raise ArithmeticError('uncertain reception direction')
                jac=1-direction*v[j]
                for profile in [0,1]:
                    sums[profile][i]+=((-1)**(i+j))*direction*magnitude(age,profile)/jac
            def encode(values):return [[float(t.lower()),float(t.upper())] for t in values]
            print(json.dumps(dict(phase=row['phase'],required=encode(required),canonical=encode(sums[0]),
                smooth=encode(sums[1]))),file=out)


if __name__=='__main__':main()
