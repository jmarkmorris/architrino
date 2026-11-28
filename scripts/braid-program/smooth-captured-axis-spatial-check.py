"""Direct Cartesian tests of the transverse twist and spatial binding of the captured pair."""
import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

lab = runpy.run_path(str(Path(__file__).with_name('smooth-captured-axis-transverse.py')))
W = np.array([3.75, 0., 0.])
energy = -.19029728530608437
period = 70.023977116977
outer = 7.547713538804554


def relative_energy(q, v):
    a = W@W-1
    u = -W@q
    h = np.sqrt(u*u-a*(q@q))
    ds, dl = (u-h)/a, (u+h)/a
    return v@v/2 + 1/np.hypot(1,dl)-1/np.hypot(1,ds)


def initial(y, v):
    p = np.r_[0., v]
    D = brentq(lambda d: relative_energy(np.r_[-d,y], p)-energy, 6, 8, xtol=2e-14)
    return np.r_[-D, y, p]


def one_turn(y,v):
    # On the outer section the x component of relative velocity changes from negative to positive.
    def section(t,z): return z[3]
    section.direction = 1
    sol = solve_ivp(lab['reference'], (0,period*1.1), initial([y,0],[v,0]),
                    method='DOP853', rtol=2.3e-14, atol=4e-16, events=section)
    assert sol.success and sol.t_events[0][-1] > period*.8
    return sol.y_events[0][-1][[1,4]]


def twist():
    # Odd reflection symmetry removes quadratic terms. Average the complex
    # angular drift on a small circle to isolate the resonant cubic.
    def linear(e):
        return np.array([one_turn(e,0),one_turn(0,e)]).T/e
    M = (4*linear(.0001)-linear(.0002))/3
    val = np.linalg.eigvals(M)
    lam = val[np.imag(val)>0][0]
    kappa = (lam-M[0,0])/M[1,0]
    estimates = []
    for eps in (.02,.01,.005):
        drifts = []
        for j in range(16):
            z = eps*np.exp(2j*np.pi*j/16)
            v = z.imag/kappa.imag
            y = z.real-kappa.real*v
            yf, vf = one_turn(y,v)
            drifts.append(np.angle((yf+kappa*vf)/(lam*z))/eps**2)
        estimates.append(float(np.mean(drifts)))
    return dict(trace=float(np.trace(M)), radii=[.02,.01,.005], twists=estimates)


def spatial():
    records = []
    for eps in (.001,.003,.01,.03):
        z = initial([eps,0],[.2*eps,.6*eps])
        t = np.linspace(0,period*150,150*96+1)
        sol = solve_ivp(lab['reference'],(0,t[-1]),z,t_eval=t,method='DOP853',rtol=7e-12,atol=3e-14)
        assert sol.success
        q, p = sol.y[:3].T, sol.y[3:].T
        radii = np.linalg.norm(q[:,1:],axis=1)
        m = q[:,1]*p[:,2]-q[:,2]*p[:,1]
        records.append(dict(perturbation=eps, periods=150, max_transverse=float(max(radii)),
                            lag_range=[float(min(-q[:,0])),float(max(-q[:,0]))],
                            axial_angular_momentum=float(m[0]), drift_L=float(max(abs(m-m[0]))),
                            drift_E=float(max(abs(relative_energy(qq,pp)-energy) for qq,pp in zip(q,p)))))
    return records


def controls():
    lab['controls']()
    assert abs(relative_energy(np.array([-outer,0.,0.]),np.zeros(3))-energy)<2e-15
    assert abs(initial([0,0],[0,0])[0]+outer)<5e-14
    sample = np.array([-4.,.1,-.2])
    delta = 1e-5
    grad = np.array([(relative_energy(sample+e,np.zeros(3))-relative_energy(sample-e,np.zeros(3)))/(2*delta) for e in np.eye(3)*delta])
    assert np.max(abs(grad+lab['reference'](0,np.r_[sample,np.zeros(3)])[3:])) < 8e-11
    # Single exact linear rotation plus the manufactured azimuthal drift b|z|².
    eps=.012; b=.73; lam=np.exp(.52j)
    z=eps*np.exp(2j*np.pi*np.arange(16)/16)
    out=lam*z*np.exp(1j*b*abs(z)**2)
    assert abs(np.mean(np.angle(out/(lam*z))/eps**2)-b)<1e-12
    print('Independent energy gradient, outer section and known cubic angular drift passed.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--mode', choices=['twist','spatial'])
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.controls:
        controls()
    else:
        result = twist() if args.mode=='twist' else spatial()
        args.out.write_text(json.dumps(result,indent=2)+'\n')
        print(result)
