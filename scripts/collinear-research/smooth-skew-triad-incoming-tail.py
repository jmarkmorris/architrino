"""Interval scattering prefixes for the incoming three-body and isolated control orbits."""
import argparse
import importlib.util
import json
from pathlib import Path
from flint import arb as A, ctx

path=Path(__file__).with_name("smooth-skew-winding-enclosure.py")
spec=importlib.util.spec_from_file_location("integrator",path)
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
iv=base.integration


def fields(t,s):
    D,y,z=s[:3]
    r2=iv.square(y)+iv.square(z)
    h=(iv.square(D)-8*r2).sqrt()
    ds=(iv.square(D)+r2)/(3*D+h)
    dl=(3*D+h)*(A(1)/8)
    def weight(d):
        v=1+d*d
        return d/(h*v*v.sqrt())
    a,b=weight(ds),weight(dl)
    return [*s[3:],(3*ds-D)*a+(3*dl-D)*b,-y*(a+b),-z*(a+b)]


def control():
    q=[A(4),A(0),A(0),A(0),A(0),A(0)]
    v=fields(0,q)
    assert v[3].overlaps(-1/(4*A(2)**A("1.5"))+1/(5*A(5).sqrt()))
    assert v[4]==v[5]==0
    iv.known()
    print("Analytic U=3 axial ages 1,2 and both signed row contributions, harmonic interval flow passed.")


def initial(args):
    if args.branch in ("incoming","absent"):
        if not args.entry:
            raise ValueError("the first-fold interval receipt is required")
        raw=json.loads(args.entry.read_text())["state"]
        time,*a=map(A,raw)
        sign=1 if args.branch=="incoming" else -1
        return time,[-a[0],a[1],a[2],sign*a[3],-sign*a[4],-sign*a[5]]
    record=json.loads(args.release.read_text())
    time,*a=(list(map(A,record["release_ball"])) if "release_ball" in record else
             [A(str(x[0])).union(A(str(x[1]))) for x in record["release"]])
    return time,[-a[0],a[1],a[2],-a[3],a[4],a[5]]


def solve(args):
    event,state=initial(args);start=state.copy();t=A(0)
    cone_margin=A(100);vx_margin=A(100)
    # Geometrically coarsen only where the analytic field varies slowly.
    slabs=[(9,512 if args.branch=="incoming" else 1024),(12,128),(32,32),(100,8),(256,2),(1024,1),(4096,.25),(12288,.125)]
    for end,div in slabs:
        count=round((end-float(t.mid()))*div)
        h=A(1)/A(div)
        for _ in range(count):
            state,box,_,_=iv.validated_step(fields,t,state,h,args.order,pad_floor=A(".000001"))
            cone_margin=min(cone_margin,(box[0]**2-8*(iv.square(box[1])+iv.square(box[2]))).lower())
            vx_margin=min(vx_margin,(2+(1 if args.branch=="incoming" else -1)*box[3]).lower())
            if not (box[0]>0 and cone_margin>0 and vx_margin>0):
                raise ArithmeticError("two-root geometry lost at "+str(t))
            t+=h
        slope=A(".23");u=A(".14") if args.branch=="isolated" else A(".17")
        D,y,z,p,v,w=state
        impulse=6/((1-8*slope**2).sqrt()*u*D)
        margins=[slope*D-iv.norm([y,z]),p-impulse-u,
                 slope*u-iv.norm([v,w])-impulse,(2-abs(p)-impulse)]
        print("elapsed",end,"D",iv.bounds(D),"bootstrap",*[float(x.lower()) for x in margins],flush=True)
        if all(x>0 for x in margins):break
    else:raise AssertionError("all-time comparison inconclusive")
    return dict(initial_time=iv.bounds(event),initial_state=[iv.bounds(v) for v in start],elapsed=iv.bounds(t),
                lower_discriminant=iv.bounds(cone_margin),lower_forward_speed_excess=iv.bounds(vx_margin),
                endpoint=[iv.bounds(v) for v in state],future_impulse_upper=iv.bounds(impulse),margins=[iv.bounds(v) for v in margins])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--controls",action="store_true");p.add_argument("--branch",choices=["incoming","isolated","absent"])
    p.add_argument("--entry",type=Path);p.add_argument("--release",type=Path)
    p.add_argument("--order",type=int,default=11);p.add_argument("--out",type=Path)
    a=p.parse_args();ctx.prec=192;ctx.cap=a.order+2
    if a.controls:control()
    else:
        r=solve(a)
        with a.out.open("x") as f:json.dump(r,f,indent=2)
        print(json.dumps(r))
