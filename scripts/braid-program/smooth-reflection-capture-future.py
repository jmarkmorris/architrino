"""Compensated energy and outgoing confinement for a separated three-member capture."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path

from flint import arb as A, ctx

ctx.prec = 160
U = A(11) / 5
L = A(9) / 8
H0 = A(15) / 4
DEFAULT_SHELL = tuple(map(A, ("1.5", "16", ".045", ".92")))


def g(age):
    return 1 / (1 + age**2).sqrt()


def phi(lag, radius):
    cone = U**2 - 1
    height = (lag**2 - cone * radius**2).sqrt()
    long = (U * lag + height) / cone
    short = (lag**2 + radius**2) / (U * lag + height)
    return g(long) - g(short)


def f(age):
    return age / (1 + age**2)**A("1.5")


def accelB(lag):
    """Signed laboratory acceleration of the middle member."""
    return f(lag / (U - 1)) / (U - 1) - f(lag / (U + 1)) / (U + 1)


S = (-2 * phi(H0, A(0))).sqrt()
W = U - S


def speed_cap(lag):
    # |V_U(lag,0)| <= 2/lag by differentiating b/sqrt(b²+lag²) in b.
    return U - (S**2 - 4 / lag).sqrt()


def axial_acceleration_scaled(z, m2):
    """Axial attraction times X², with z=1/X and m²=radius²/X²."""
    cone = U**2 - 1
    height = (1 - cone * m2).sqrt()
    value = 0
    for sign in (-1, 1):
        d = (U + sign * height) / cone
        value -= ((U * d - 1) * d) / (height * (z*z + d*d)**A("1.5"))
    return value


def lateral_derivative(z, m2):
    """Derivative of the scaled axial attraction with respect to m²."""
    cone = U**2 - 1
    height = (1 - cone * m2).sqrt()
    value = 0
    for sign in (-1, 1):
        d = (U + sign * height) / cone
        derivative = -sign / (2 * height)
        denominator = z*z + d*d
        numerator = (U*d - 1) * d
        differentiated = (2*U*d - 1) * derivative
        value -= (differentiated + numerator*cone/(2 * height**2)
                  - 3*numerator*d*derivative/denominator) / (height * denominator**A("1.5"))
    return value


def static_check(lag, lag_cap, slope_cap):
    z = A(0).union(1 / lag)
    stack = [(A(0), (lag_cap * slope_cap / lag)**2)]
    checked = 0
    gradient_upper = -math.inf
    while stack:
        left, right = stack.pop()
        interval = left.union(right)
        derivative = lateral_derivative(z, interval)
        if derivative < 0:
            checked += 1
            gradient_upper = max(gradient_upper, float(derivative.upper()))
            continue
        if right - left < A("1e-12"):
            raise ArithmeticError(("exterior gradient", z, interval, derivative))
        mid = (left + right) / 2
        stack.extend([(left, mid), (mid, right)])

    # The axial attraction is F(1/X)/X² and decreases with X if 2F+zF' > 0.
    a, b = U + 1, U - 1
    field = a/(1 + (a*z)**2)**A("1.5") - b/(1 + (b*z)**2)**A("1.5")
    derivative = -3*z*(a**3/(1 + (a*z)**2)**A("2.5") - b**3/(1 + (b*z)**2)**A("2.5"))
    assert field > 0 and 2*field + z*derivative > 0
    return checked, gradient_upper


def state_shell(H, cut, angular_momentum=L, shell=DEFAULT_SHELL):
    """Exclude exits through each face and bound velocity on each admissible cell."""
    Dlo, Dhi, mlo, mhi = shell
    cells = [(Dlo, Dhi, mlo, mhi, 0)]
    speed_margin = math.inf
    checked = 0
    while cells:
        a, b, c, d, level = cells.pop()
        lag, slope = a.union(b), c.union(d)
        earliest_lag = H - S*b/(W - 1)
        if not earliest_lag > 4/S**2:
            raise ValueError(("too early for asymptotic speed bound", earliest_lag))
        max_speed = speed_cap(earliest_lag)
        speeds = W.union(max_speed)
        discriminant = 1 - (speeds**2 - 1)*slope**2
        if discriminant > 0:
            height = discriminant.sqrt()
            short = lag*(1 + slope**2)/(speeds + height)
            long_upper = lag*(W + (1 - (W**2 - 1)*slope**2).sqrt())/(W**2 - 1)
            effective = g(long_upper) - g(short) + angular_momentum**2/(2*(lag*slope)**2)
            if effective > cut:
                checked += 1
                continue
            # Compare each actual transmitter factor with that of its own mean-speed ray.
            jacobian_margin = height*(W**2 - 1)/(speeds + height) - (max_speed - W)
            on_face = a.overlaps(Dlo) or b.overlaps(Dhi) or c.overlaps(mlo) or d.overlaps(mhi)
            speed_squared = 2*(cut - effective)
            if jacobian_margin > 0 and not on_face and speed_squared < (W - 1)**2:
                checked += 1
                speed_margin = min(speed_margin, float((W - 1 - speed_squared.upper().sqrt()).lower()))
                continue
        if level == 30:
            raise ValueError(("unresolved outgoing shell", lag, slope, discriminant))
        if (b - a)/(Dhi - Dlo) > (d - c)/(mhi - mlo):
            mid = (a + b)/2
            cells.extend([(a, mid, c, d, level+1), (mid, b, c, d, level+1)])
        else:
            mid = (c + d)/2
            cells.extend([(a, b, c, mid, level+1), (a, b, mid, d, level+1)])
    return checked, speed_margin


def interval(pair):
    # Widen both serialized binary64 endpoints by one representable number.
    return A(math.nextafter(pair[0], -math.inf)).union(A(math.nextafter(pair[1], math.inf)))


def proof(prefix, T, cut, angular_momentum=L, shell=DEFAULT_SHELL):
    Dlo, Dhi, mlo, mhi = shell
    assert prefix["branch"] == "future" and Dlo > 0 and Dhi > Dlo and mlo > 0 and mhi > mlo
    initial = prefix["records"]["0"]
    Hstart, hstart, _, _, rstart, bstart = map(interval, initial["state"][:6])
    assert Hstart.overlaps(H0) and hstart.contains(0)
    transverse_speed = interval(initial["transverse_speed"])
    assert (bstart**2 + (angular_momentum/rstart)**2).overlaps(transverse_speed**2)
    if "launch" in prefix:
        launch = prefix["launch"]
        assert Fraction(launch["U"]) == Fraction(11,5) and Fraction(launch["H"]) == Fraction(15,4)
        momentum = Fraction(launch["L"])
        assert angular_momentum.overlaps(A(momentum.numerator)/momentum.denominator)

    record = prefix["records"][str(T)]
    H, _, D, p, radius, radial_speed = map(interval, record["state"][:6])
    short, long = map(interval, record["ages_B"])
    energy = (p*p + radial_speed**2 + (angular_momentum/radius)**2)/2 + g(long) - g(short)
    compensated = energy + phi(H+D, radius) - phi(H, A(0)) - accelB(H)*D
    # Only a negative-x short ray can add work. Its age is below Dhi/W,
    # |n_x|/J <= 1/(1+W), and max d*f(d) = 2/(3 sqrt(3)).
    earlier_lag = H - S*Dhi/W
    static_check(earlier_lag.lower(), A(0), A(0))
    upward_work = 2/(3*A(3).sqrt()*(1+W)) * (speed_cap(earlier_lag) - W)
    assert compensated + upward_work < cut, (T, energy, compensated, upward_work, cut)
    assert radius/D > mlo and radius/D < mhi and D > Dlo and D < Dhi
    exterior_cells, derivative = static_check(H.lower(), Dhi, mhi)
    boxes, margin = state_shell(H.lower(), cut, angular_momentum, shell)
    return dict(T=T, H=str(H), pair_energy=str(energy), compensated_energy=str(compensated),
                admitted_energy_upper=str(cut), remaining_upward_work=str(upward_work),
                exterior_cells=exterior_cells, scaled_lateral_derivative_upper=derivative,
                shell_cells=boxes, forward_speed_surplus=margin, L=str(angular_momentum),
                shell=[str(v) for v in shell], max_gap=str(Dhi*(1+mhi**2).sqrt()))


def controls():
    assert (axial_acceleration_scaled(A(0), A(0)) - 2).contains(0)
    d = A(9)
    assert (axial_acceleration_scaled(1/d, A(0)) + d*d*accelB(d)).contains(0)
    eps, z, k = A("1e-7"), A(".01"), A(".012")
    grad = (axial_acceleration_scaled(z,k+eps) - axial_acceleration_scaled(z,k-eps))/(2*eps)
    assert abs(grad - lateral_derivative(z,k)) < A("1e-8")
    assert (2/(3*A(3).sqrt()) - A(2).sqrt()*f(A(2).sqrt())).contains(0)
    print("Exact axial field, independent exterior derivative and maximum work weight passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--controls", action="store_true")
    parser.add_argument("--prefix", type=Path)
    parser.add_argument("--time", type=int)
    parser.add_argument("--cut", default="-.105")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--angular-momentum", default="1.125")
    parser.add_argument("--shell", nargs=4, metavar=("DMIN", "DMAX", "SLOPEMIN", "SLOPEMAX"),
                        default=("1.5", "16", ".045", ".92"))
    args = parser.parse_args()
    if args.controls:
        controls()
    else:
        result = proof(json.loads(args.prefix.read_text()), args.time, A(args.cut),
                       A(args.angular_momentum), tuple(map(A, args.shell)))
        args.out.write_text(json.dumps(result, indent=2) + "\n")
        print(result)
