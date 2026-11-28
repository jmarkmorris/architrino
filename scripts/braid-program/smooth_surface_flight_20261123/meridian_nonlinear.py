"""Scalar nonlinear bounds for the reflected-meridian a posteriori certificate."""
import argparse
import json
from pathlib import Path
from flint import arb
from meridian_certificate import top,lower,controls
R=arb
def nonlinear(z,rad):
    w=R(z['omega']);pos,U,V,T=map(R,z['position_bounds']);gap=R(z['gap_lower'])
    e=R(rad);d=2*(pos+2*e);wp=w+e
    # Safe arithmetic margins absorb decimal conversion of the rounded JSON bounds.
    pos+=R('1e-13');U+=R('1e-13');V+=R('1e-13');T+=R('1e-13');w+=R('1e-13');gap-=R('1e-13')
    d=2*(pos+2*e);wp=w+e;assert 1<w-R('1e-12') and wp<R('1.501')
    Ub=U+2*e;q=wp*Ub;assert q<R('.12')
    L=1/(1-q);cc=((1+q)/(1-q)).sqrt()
    da=(4+d*U)*L
    ds=d+wp*da
    dr=4+U*ds
    assert dr*e<gap/2
    N=2*dr/gap
    dv=Ub+wp*(2+V*ds)
    nu=dv+q*N
    pp=dv+2*q*N
    # Composed physical acceleration change in normalized L2.
    acc=wp*wp*V
    dacc=wp*wp*(cc+T*ds)+2*wp*V
    # H = g0 sum C_j L^j, with L=1/D. All coefficient differences in L2.
    # ||C_j-C_j0||/e by the product rule. Nominal coefficients bound products
    # involving a varying L, so the perturbed acceleration is only needed in L2.
    alpha=R(3); dalpha=2*da
    C1=1+alpha; C2=5*q; C3=q*q+d*acc
    dc1=dalpha+2*alpha*N
    dc2=dv+dalpha*q+alpha*nu+alpha*q*N+4*q*N+q*N+pp
    dc3=2*q*pp+da*acc+d*(N*acc+dacc)+2*N*C3
    dH=da*(C1*L+C2*L**2+C3*L**3)+dc1*L+dc2*L**2+dc3*L**3+nu*(C1*L**2+2*C2*L**3+3*C3*L**4)
    # d*g0 <=.39, |(d*g0)'|<=1.
    dW=(da+R('.78')*N)*L**2+R('.78')*L**3*nu
    H0=C1*L+C2*L**2+C3*L**3;W0=R('.39')*L**2
    # C=h_i-h_j(S)+d U_j eta, B=w h'_j(S)+(U_j-w d V_j)eta.
    C=4+d*Ub
    B=2*wp+Ub+wp*d*(V+cc*e)
    dU=2+V*ds;dV=cc+T*ds
    dC=2*ds+da*Ub+d*dU
    dB=2+wp*cc*ds+dU+(d+wp*da)*V+wp*d*dV
    deltaField=dH*C+H0*dC+dW*B+W0*dB
    fieldJac0=H0*C+W0*B
    # F=x''-A/w². Varying the two frequency prefactors contributes
    # 2 fieldJac0 and 2 ||A-A0||/e + 6||A0||, as both frequencies exceed one.
    fieldLip=(H0+dH*e)*C+(W0+dW*e)*B
    total=(2*z['m']-1)*(deltaField+2*fieldJac0+2*fieldLip+6*R('.39')*L)
    Binv=R(z['full_inverse'])*(1+R('1e-12'));Y=R(z['newton_displacement'])*(1+R('1e-12'))
    k=Binv*total*e;assert k<1 and Y+k*e<e
    return dict(radius=rad,derivative_lipschitz=top(total),contraction=top(k),selfmap=top(Y+k*e),
                exact_position_error_upper=top(2*e),exact_frequency_error_upper=top(e),minimum_delay=lower(gap-da*e),
                maximum_speed=top(q),delta_chord_per_unit=top(dr),normal_lipschitz=top(N),d_delay=top(da),d_phase=top(ds),H0=top(H0),W0=top(W0),composition=top(cc),dH_lipschitz=top(dH),dW_lipschitz=top(dW))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','bound']);p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);p.add_argument('--radius');a=p.parse_args();controls()
    # Scalar test for the composition-translation factor on uniform phase shifts.
    small=R('0.001');assert 2*(small/2).sin()<small
    print('Known translation and response controls passed.',flush=True)
    if a.mode=='bound':
        rec=json.loads(a.input.read_text());ans=nonlinear(rec,a.radius);print(json.dumps(ans),flush=True)
        if a.out:a.out.write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
