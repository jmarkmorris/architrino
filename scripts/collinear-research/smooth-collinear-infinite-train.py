"""Quarter-turn transverse instability of a free infinite checkerboard train at U=2."""
import argparse
import json
from pathlib import Path
from flint import acb, arb as A, ctx

ctx.prec=192
ONE=A(1)
I=acb(0,1)
PHASES=(acb(1),-I,acb(-1),I)
ROOT=A("2.94626").union(A("2.94628"))
CENTER=acb(A(".15745"),A(".30382"))
RADIUS=A(".0001")


def as_bounds(x):
    return [float(x.lower()),float(x.upper())]


def f(x):
    b=1+x*x
    return x/(b*b.sqrt())


def fp(x):
    b=1+x*x
    return (1-2*x*x)/(b*b*b.sqrt())


def equilibrium(a,N,derivative=False):
    def series(alpha):
        res=A(0)
        for n in range(1,N+1):
            z=n*a/alpha
            term=n*fp(z)/alpha**2 if derivative else f(z)/alpha
            res+=term if n%2==0 else -term
        if derivative:
            # All residual terms sum absolutely; |f'(d)|<=2/d^3.
            err=2*alpha/(a**3*N)
            return res+(-err).union(err)
        # f decreases above 1/sqrt(2); both sign-alternating tails are bounded.
        assert (N+1)*a/alpha>1
        first=f((N+1)*a/alpha)/alpha
        return res+((A(0).union(first)) if N%2 else ((-first).union(A(0))))
    return series(ONE)-series(A(3))


def k(age,alpha):
    x=1+age*age
    return 1/(alpha*x*x.sqrt())


def complex_error(z,bound):
    return z+acb(A(0,bound),A(0,bound))


def compute(a,z,r,N):
    c0=A(0);G=acb(0);Gp=acb(0);M2=A(2);phase_slope=A(0)
    low=z.real-r
    assert low>0 and a>0
    for n in range(1,N+1):
        for alpha in (ONE,A(3)):
            d=a*n/alpha;coef=k(d,alpha)
            c0+=coef if n%2==0 else -coef
            term=PHASES[n%4]*coef*(-z*d).exp()
            G+=term;Gp-=d*term
            M2+=coef*d*d*(-low*d).exp()
            phase_slope+=n*coef*(-low*d).exp()
    # K_n decreases; all remaining delay-dependent sums are exponential.
    nextK=sum(k((N+1)*a/alpha,alpha) for alpha in (ONE,A(3)))
    c0+=((-nextK).union(A(0))) if N%2==0 else A(0).union(nextK)
    factor=(-low*a*(N+1)/3).exp()/(1-(-low*a/3).exp())
    def tail(m):
        return 10*a**(m-3)*(A(N+1)**(m-3))*factor
    H=complex_error(z*z-c0+G,tail(0))
    dH=complex_error(2*z+Gp,tail(1))
    return H,dH,M2+tail(2),c0,phase_slope+3*tail(1)/a


def resonance(a,static_sum):
    frequency=(-static_sum).sqrt()
    phasor=sum(k(a/alpha,alpha)*(-I*frequency*a/alpha).exp() for alpha in (ONE,A(3)))
    return frequency,abs(phasor)/(2*frequency)


def rouche(H,dH,M2,r):
    return (abs(dH)*r).lower()-(abs(H)+M2*r*r/2).upper()


def controls():
    x=A(1)/3
    actual=sum(PHASES[n%4]*x**n for n in range(1,33))
    exact=(-I*x)/(1+I*x)
    assert complex_error(actual,x**33/(1-x)).contains(exact)
    ctr=acb(A(".99"),A(".995"));H=ctr*ctr-2*I
    assert rouche(H,2*ctr,A(2),A(".03"))>0 and rouche(H,2*ctr,A(2),A(".001"))<0
    # Direct displacement and normal Jacobian for an affine emitter 3 ahead.
    # At U=2 forward and backward roots have ages 3 and 1 respectively.
    assert k(ONE,A(3)).overlaps(1/(6*A(2).sqrt())) and k(A(3),ONE).overlaps(1/(10*A(10).sqrt()))
    # At zero age the two sources add in phase; the unit-frequency resonant
    # oscillator has secular displacement equal to half the drive amplitude.
    frequency,slope=resonance(A(0),-ONE)
    assert frequency==1 and slope.overlaps(2*A(1)/3)
    print("Quarter-turn series, complex-disk positive/negative controls, separated transverse row weights, and resonant oscillator slope passed.")


def run():
    lo,hi=A("2.94626"),A("2.94628")
    first,last=equilibrium(lo,4096),equilibrium(hi,4096)
    derivative=equilibrium(ROOT,2048,True)
    assert first<0 and last>0 and derivative>0
    H,dH,M2,c0,phase_slope=compute(ROOT,CENTER,RADIUS,256)
    margin=rouche(H,dH,M2,RADIUS)
    arc=A(".0001")
    assert margin>arc*phase_slope and c0<0
    frequency,slope=resonance(ROOT,c0)
    assert slope>0
    return dict(spacing=[str(lo),str(hi)],lower_balance=str(first),upper_balance=str(last),
                balance_slope=str(derivative),bloch_phase="pi/2",center=str(CENTER),disc_radius=str(RADIUS),
                center_residual=str(abs(H)),center_derivative=str(abs(dH)),second_derivative_cap=str(M2),
                rouche_margin=str(margin),positive_growth_lower=str(CENTER.real-RADIUS),
                angular_half_width=str(arc),phase_derivative_cap=str(phase_slope),
                static_sum=str(c0),isolated_site_frequency=str(frequency),first_neighbour_secular_slope=str(slope))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--controls",action="store_true");p.add_argument("--out",type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        rec=run()
        with a.out.open("x") as out:json.dump(rec,out,indent=2)
        print(json.dumps(rec))
