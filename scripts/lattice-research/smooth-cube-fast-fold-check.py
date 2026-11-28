"""Check the all-receiver bound, the old front, and the actual first fold bracket."""
import argparse
import csv
import json
from pathlib import Path
from flint import arb,ctx

ctx.prec=160
DIR=Path('.local-data/smooth-fast-cube/folds')
def plus(x,y):return [a+b for a,b in zip(x,y)]
def minus(x,y):return [a-b for a,b in zip(x,y)]
def scale(x,v):return [a*v for a in x]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(x):return dot(x,x).sqrt()
def phi(r,v):
    U=norm(v);unit=scale(v,1/U);A=U*U-1
    z=dot(r,unit);radial=minus(r,scale(unit,z));rho=norm(radial)
    return (z+A.sqrt()*rho)/U,scale(plus(unit,scale(radial,A.sqrt()/rho)),1/U),rho
def test():
    v=[arb(2),arb(0),arb(0)];n=[arb(1)/2,arb(3).sqrt()/2,arb(0)]
    r=scale(minus(n,v),arb(1)/2)
    value,grad,_=phi(r,v)
    assert value.contains(0) and all(abs(x).upper()<arb('1e-40') for x in minus(grad,n))
    print('Manufactured exact cone-zero and unit normal verified.')
def check():
    with (DIR/'launch.csv').open() as f: sites=list(csv.DictReader(f))
    with (DIR/'true-prefix-rational.csv').open() as f: receipt=list(csv.DictReader(f))
    assert len(receipt)==1024 and all(int(r['receiver'])==i for i,r in enumerate(receipt))
    assert all(int(r['unresolved_discriminants'])==0 for r in receipt)
    assert [(int(r['receiver']),int(r['possible_old_endpoints'])) for r in receipt if int(r['possible_old_endpoints'])]==[(968,1)]
    assert max(arb(r['row_sum_upper']).upper() for r in receipt)<238000
    L=arb('.15');D=arb('.75');T=arb('1e-10');pad=arb('2e-10');M=900000
    def values(i,fields):return [arb(sites[i][k]) for k in fields]
    X=[values(i,'xyz') for i in range(len(sites))];V=[values(i,['vx','vy','vz']) for i in range(len(sites))]
    assert all(norm(v)>arb('1.0053') and norm(v)<5 for v in V)
    def displacement(i,j,image,t):return plus(minus(minus(X[i],X[j]),scale(image,L)),scale(minus(V[i],V[j]),t))
    def parked(i,j,image,t):
        return minus(plus(minus(X[i],X[j]),plus(scale(V[j],D),scale(V[i],t))),scale(image,L))
    i,j=968,613;image=[0,3,-2];mid=T/2
    ro=parked(i,j,image,mid);n=scale(ro,1/norm(ro))
    front0=norm(parked(i,j,image,arb(0)))-D
    # Across the tube the old sphere normal changes by < 2*6*T/(D-6*T).
    rate=dot(n,V[i])-1;ratepad=arb('.00200002')
    assert rate+ratepad<0 and front0+(rate-ratepad)*T>arb('1e-10')
    i,j=274,953;image=[0,-14,12]
    ts=[arb('7.2940e-11'),arb('7.2949e-11')];val=[]
    for t in ts:
        g,_,_=phi(displacement(i,j,image,t),V[j]);val.append(g)
    assert val[0]-M*ts[0]**2/2>0 and val[1]+M*ts[1]**2/2<0
    r=displacement(i,j,image,mid);g,n,rho=phi(r,V[j])
    projected=dot(n,minus(V[i],V[j]))
    # The normal's spatial derivative is <=1/rho. The absolute receiver
    # velocity perturbation is <.002 using the original tube.
    assert rho>arb('.4') and norm(minus(V[i],V[j]))<10
    assert projected+arb('.0020001')<-2
    A=dot(V[j],V[j])-1;age0=-dot(displacement(i,j,image,arb(0)),V[j])/A
    assert age0>arb('.57440') and age0<arb('.57442') and norm(V[j])/A<2
    # 1024 sources, at most 11^3 removed stationary rows per source.
    frozen_corrections=1024*11**3*2/(3*arb(3).sqrt())
    assert frozen_corrections+238000+1<900000
    # Shell sup-norm m has 24m^2+2 points and K1(k)<exp(-k) for k>41.
    x=arb(-41).exp();static=1024*4*arb.pi()/L**3*26*x*(1+x)/(1-x)**3
    assert static<arb('1e-9')
    # Actual proved lower bound by checking each pair with torus wrapping.
    # A Cartesian cell hash checks every pair whose coordinate gaps are
    # <1e-4. Its narrow threshold dwarfs a future displacement on this slab.
    import itertools
    from collections import defaultdict
    cells=defaultdict(list);bins=512
    for i,point in enumerate(X):
        cells[tuple(int(float(coord/L)*bins)%bins for coord in point)].append(i)
    for key,indices in cells.items():
        for step in itertools.product((-1,0,1),repeat=3):
            other=tuple((k+d)%bins for k,d in zip(key,step))
            for i in indices:
                for j in cells.get(other,()):
                    if i>=j:continue
                    delta=minus(X[i],X[j])
                    ds=[a-L*round(float(a/L)) for a in delta]
                    assert norm(ds)>arb('.0001')
    # No point resides so close to a bin boundary that its assigned cell could
    # change across the float conversion.
    assert min(abs(z*bins/L-round(float(z*bins/L))).lower() for p in X for z in p)>arb('1e-12')
    output=dict(time_bracket=[str(t) for t in ts],signed_distance_on_tangent=[str(y) for y in val],
                actual_receiver_displacement_upper=str(M*ts[1]**2/2),cone_crossing_slope=str(projected),
                other_finite_row_sum_bound=238000,stationary_correction_bound=str(frozen_corrections),
                exact_frozen_field_bound=str(static),possible_front_receiver=968,
                possible_front_initial_value=str(front0),possible_front_affine_rate=str(rate))
    (DIR/'interacting-crossing.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--known',action='store_true');args=p.parse_args()
    test() if args.known else check()
