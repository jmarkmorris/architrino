"""Periodic path arclength, coordinate excursions and winding on the registered torus."""
import argparse,json
from pathlib import Path
from flint import ctx
from meridian_certificate import R,Z,poly,jet,fourier,curve_bounds,length,top,lower,controls

def run(rec,Q,r,major,tube):
    c=fourier(rec['c']);p=poly(c);center=[z[0].real for z in c]
    cc=[[Z(0)]+z[1:] for z in c];B,U,V,T=curve_bounds(cc,R(0))
    mn=[R('1e10')]*4;mx=[R('-1e10')]*4;vmin=R('1e10');vsum=R(0);edge=R('1e10')
    for j in range(Q):
        z=Z(0,2*R.pi()*j/Q).exp();u=jet(p,z,0);v=length(jet(p,z,1));vmin=vmin.min(v);vsum+=v;rr=length([u[0]-major,u[1]]);edge=edge.min(rr)
        # This profile lies above or below a horizontal plane, so atan2 has one consistent branch.
        ang=R.atan2(u[1],u[0]-major)
        vals=[u[0],u[1],length([x-y for x,y in zip(u,center)]),ang]
        for k,val in enumerate(vals):mn[k]=mn[k].min(val);mx[k]=mx[k].max(val)
    h=2*R.pi()/Q;vlo=vmin-V*h/2;dlo=edge-U*h/2-2*r
    assert vlo>0 and dlo>0 and (mn[1]>U*h/2+2*r or mx[1]<-U*h/2-2*r)
    # Periodic trapezoidal composite error using sup | (|u'|)'' | <= |u'''| + |u''|² / |u'|.
    arc=2*R.pi()*vsum/Q;err=2*R.pi()*(T+V**2/vlo)*h**2/12+2*R.pi()*2*r
    bounds=lambda a,b:[lower(a),top(b)]
    out=dict(Q=Q,major=float(major),tube=float(tube),local_center=[float(x) for x in center],arclength=bounds(arc-err,arc+err),
             fraction_major_circumference=bounds((arc-err)/(2*R.pi()*major),(arc+err)/(2*R.pi()*major)),
             fraction_tube_circumference=bounds((arc-err)/(2*R.pi()*tube),(arc+err)/(2*R.pi()*tube)),
             max_radius_about_local_center=bounds(mx[2]-2*r,mx[2]+U*h/2+2*r))
    for k,key in [(0,'radial_span'),(1,'vertical_span'),(3,'poloidal_angle_span')]:
        bb=R(1) if k!=3 else 1/dlo
        out[key]=bounds(mx[k]-mn[k]-4*r*bb,mx[k]-mn[k]+(U*h+4*r)*bb)
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','measure']);p.add_argument('--wave',type=Path);p.add_argument('--geom',type=Path);p.add_argument('--radius');p.add_argument('--Q',type=int,default=4096);p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=160;controls()
    rec=dict(c=[[2.,.2,0],[1.,0,.2]])
    z=run(rec,256,R(0),R(2),R(1))
    assert z['arclength'][0]<float(2*R.pi()/5)<z['arclength'][1]+1e-15 and z['radial_span'][0]<=.4<=z['radial_span'][1]+1e-15
    print('Known arclength and radial span of the off-axis circular loop enclosed.',flush=True)
    if a.mode=='measure':
        data=json.loads(a.wave.read_text(),parse_float=str);g=json.loads(a.geom.read_text(),parse_float=str)
        z=run(data,a.Q,R(a.radius),R(g['fit_major']),R(g['fit_tube']));print(json.dumps(z),flush=True)
        if a.out:a.out.write_text(json.dumps(z,indent=2)+'\n')
if __name__=='__main__':main()
