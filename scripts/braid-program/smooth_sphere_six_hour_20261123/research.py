"""Subwake-only Cartesian dense RK4, with analytic unbounded sphere histories."""
import argparse
import ctypes
import json
import time
import numpy as np
from prepare import DATA, draw, history
from measure import summary
PTR=np.ctypeslib.ndpointer(dtype=np.float64,flags=('C_CONTIGUOUS','ALIGNED'))
LIB=None


def integrate(x,v,q,radius,surface,h,t,stride=1,phase=0.,swivel=0.,speed_limit=.98,free_band=None):
    global LIB
    if LIB is None:
        LIB=ctypes.CDLL(str(DATA/'sphere.dylib'))
        LIB.evolve_sphere.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_double,
            ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_double,
            PTR,PTR,PTR,PTR,PTR,ctypes.POINTER(ctypes.c_int)]
        LIB.evolve_free_until_band.argtypes=[ctypes.c_int,ctypes.c_double,ctypes.c_double,
            ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_double,
            PTR,PTR,PTR,PTR,PTR,ctypes.POINTER(ctypes.c_int),ctypes.c_double]
    n=len(q);steps=round(t/h)
    a=np.empty((steps//stride+2,1+12*n)); telemetry=np.full(10,np.nan)
    number=ctypes.c_int(0)
    q,x,v=(np.ascontiguousarray(z,dtype=float) for z in (q,x,v))
    args=(radius,h,steps,stride,phase,swivel,speed_limit,q,x,v,a,telemetry,ctypes.byref(number))
    if free_band is None:status=LIB.evolve_sphere(n,int(surface),*args)
    else:
        assert not surface
        status=LIB.evolve_free_until_band(n,*args,free_band)
    a=a[:number.value]
    y=a[:,1:].reshape(-1,n,4,3)
    return a[:,0],y[:,:,0],y[:,:,1],y[:,:,2],y[:,:,3],dict(
        status=['completed','speed_ceiling','root_failure','prehistory_speed','invalid','sphere_exit','history_capacity'][status],last_accepted=telemetry[0],
        min_j=telemetry[1],max_root_residual=telemetry[2],max_speed_bound=telemetry[3],
        radial_identity_error=telemetry[4],min_gap=telemetry[5],min_age=telemetry[6],
        roots=telemetry[7],within_step=telemetry[8],analytic_speed_bound=telemetry[9])


def controls():
    rows=[]
    for kind,r,s,t,h,surf in [('one',1,.2,3.,.05,False),('one',1,.2,3.,.05,True),
                              ('antipodes',1,0.,.02,.001,True),('antipodes',1,0.,.02,.001,False)]:
        x0,v0,q=draw(kind,r,s,1);tt,x,v,net,sup,info=integrate(x0,v0,q,r,surf,h,t)
        assert info['status']=='completed',info
        if kind=='one':
            target=history(tt,x0,v0,r)[0] if surf else x0+tt[:,None,None]*v0
            assert np.max(abs(x-target))<4e-10
            assert np.max(abs(net))==0
            if surf: assert abs(sup[0,0,0]+s*s/r)<1e-12
        else:
            assert abs(net[0,0,0]+2/5**1.5)<1e-13
            if surf: assert np.max(abs(x-x0))<1e-13
        rows.append(dict(kind=kind,surface=surf,**info))
    # Certified free six-member hexagon is a known case with all 30 distinct receptions.
    r=1.2138489833703026;s=.4545431340634045
    x0,v0,q=draw('hex',r,s,1,'rotation')
    for surf in [False,True]:
        tt,x,v,net,sup,info=integrate(x0,v0,q,r,surf,.01,3.)
        err=float(np.max(abs(x-history(tt,x0,v0,r)[0])))
        assert err<2e-8,(surf,err)
        assert abs(info['roots']-30*(1+4*300))<1
        rows.append(dict(kind='hexagon',surface=surf,max_error=err,**info))
    (DATA/'independent-controls.json').write_text(json.dumps(rows,indent=2))
    print('Passed single path geodesic/line, static antipodes, and exact rotating alternating hexagon all-component controls.',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    a=p.parse_args()
    if a.controls:controls()
