"""Weak transversal cone entry with two persistent causal receptions and positive energy."""
import argparse
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

U = 5 / 3
ROOT_A = 4 / 3
A = ROOT_A**2


def observable(u, y):
    # Independent variable u = sqrt(D - 4 rho/3). Reconstruct D exactly in this chart.
    t, b, c, gap_speed, vy, vz = y
    rho = math.hypot(b,c)
    gap = u*u+ROOT_A*rho
    scaled_height = math.sqrt(gap+ROOT_A*rho)
    height = u*scaled_height
    ds = (U*gap-height)/A
    dl = (U*gap+height)/A
    normal_rate = gap_speed-ROOT_A*(b*vy+c*vz)/rho
    p = np.array([gap_speed,vy,vz])
    response = np.zeros(3)
    for age in (ds,dl):
        response += np.array([U*age-gap,-b,-c])*age/((1+age**2)**1.5*scaled_height)
    potential = 1/math.hypot(1,dl)-1/math.hypot(1,ds)
    E = (p@p)/2 + potential
    return dict(D=gap, n_rate=normal_rate, ages=[ds,dl], scaled_acceleration=response, energy=E)


def rhs(u,y):
    v = observable(u,y)
    factor = 2/v["n_rate"]
    return factor*np.r_[u,u*y[4:6], v["scaled_acceleration"]]


def controls():
    # Direct affine ages from the unsquared Euclidean arrival equation at U=5/3.
    # At D=8 on axis, the two signed rays have ages 3 and 12.
    for d in (3,12):
        assert abs(abs(U*d-8)-d)<1e-13
    # Independent regularized chart control at D=5,r=3, where age roots are 3 and 51/8.
    vals = observable(1,[0,3,0,1,0,0])
    for observed, exact in zip(vals["ages"], [3,51/8]):
        assert abs(observed-exact)<1e-12
    # The cusp-height and finite scaled acceleration obey the original root weights.
    force = np.zeros(3)
    for d in vals["ages"]:
        vec = np.array([U*d-5,-3,0])
        assert abs(np.linalg.norm(vec)-d)<1e-13
        jac = abs(1-U*(U*d-5)/d)
        force += vec/((1+d*d)**1.5*jac)
    assert np.linalg.norm(force-vals["scaled_acceleration"])<1e-13
    print("Two exact axial and two oblique source ages, unsquared Euclidean receipts and signed two-row acceleration passed.")


def run():
    # The first grazing emission has a finite age, with strict incidence across its front.
    R = 2048
    initial = np.array([0.,1536,0,1/3,0,1/24])
    v0 = observable(0.,initial)
    assert abs(v0["ages"][0]-1920)<1e-11 and abs(v0["ages"][1]-1920)<1e-11
    # All-time bound is an inequality involving rationals and a single square root.
    # With D' > 1/4 and n' > 1/8, impulse <= 80 sqrt(2)/(3R).
    assert Fraction(2*80**2,9*R**2) < Fraction(1,24**2)
    assert Fraction(1,4) - Fraction(4,3)*Fraction(1,12) > Fraction(1,8)
    times = np.linspace(0,32,1025)
    report = []
    for max_step in (2.,.5):
        sol = solve_ivp(rhs,(0,times[-1]),initial,t_eval=times,method="DOP853",
                        rtol=1e-12,atol=1e-14,max_step=max_step)
        assert sol.success
        rows = [observable(float(u),v) for u,v in zip(times,sol.y.T)]
        errors = []
        virials=[]
        for u,y,row in zip(times[1:],sol.y.T[1:],rows[1:]):
            q = np.r_[row["D"],y[1:3]]
            p = y[3:6]
            ages = np.array(row["ages"])
            for age in ages:
                errors.append(abs(np.linalg.norm(np.r_[U*age-q[0],-q[1:]])-age)/age)
            h = lambda d: (2 + d*d)/(1+d*d)**1.5
            virials.append(abs((p@p + q@row["scaled_acceleration"]/u)-
                               (2*row["energy"]+h(ages[0])-h(ages[1]))))
        report.append(dict(max_u_step=max_step,end_time_since_entry=float(sol.y[0,-1]),
                           final_lag=rows[-1]["D"],max_energy_error=float(max(abs(r["energy"]-65/1152) for r in rows)),
                           max_relative_receipt_residual=float(max(errors)),max_virial_identity_error=float(max(virials))))
    return dict(initial_energy=65/1152,fold_age=1920,impulse_upper=80*math.sqrt(2)/(3*R),runs=report)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--controls",action="store_true")
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    if args.controls:
        controls()
    else:
        result=run()
        with args.out.open("x") as out:json.dump(result,out,indent=2)
        print(json.dumps(result))
