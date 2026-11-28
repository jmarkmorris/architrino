// Research-only mirror-axis reduction of the smooth spatial response with exact wake arrivals.
// Units c_f = K = ell = 1. Stop at the end of the strictly subwake chart.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

struct State {
    double x;
    double v;
};
struct Row {
    double acceleration;
    double delay;
    double jacobian;
};

double radial(double r) {
    const double q = 1.0 + r * r;
    return r / (q * std::sqrt(q));
}

// Cubic Hermite position and its own derivative, including the current provisional stage interval.
State hermite(State left, State right, double h, double u) {
    const double dx = right.x - left.x;
    const double m0 = h * left.v;
    const double m1 = h * right.v;
    const double b = 3.0 * dx - 2.0 * m0 - m1;
    const double c = m0 + m1 - 2.0 * dx;
    return {left.x + u * (m0 + u * (b + u * c)), (m0 + u * (2.0 * b + 3.0 * u * c)) / h};
}

State advance(State y, State slope, double dt) {
    return {y.x + dt * slope.x, y.v + dt * slope.v};
}

class Axial {
public:
    Axial(double h, double amplitude, double omega = 0.0, double phase = 0.0, double contactSpeed = 0.0)
        : h(h), amplitude(amplitude), omega(omega), phase(phase), contactSpeed(contactSpeed) {
        if (!(h > 0 && amplitude >= 0 && omega >= 0 && amplitude * omega < 1)) {
            throw std::runtime_error("invalid grid or prehistory outside subwake chart");
        }
        knots.push_back(past(0));
    }

    State past(double s) const {
        if (contactSpeed != 0) return {contactSpeed * s,contactSpeed};
        return {amplitude * std::cos(omega * s + phase), -amplitude * omega * std::sin(omega * s + phase)};
    }
    double time() const { return (knots.size() - 1) * h; }
    State state() const { return knots.back(); }

    State sample(double s, double t, State trial) const {
        if (s <= 0) return past(s);
        const double last = time();
        if (s >= last) {
            if (s >= t || t == last) return trial;
            return hermite(knots.back(), trial, t - last, (s - last) / (t - last));
        }
        const auto i = std::min(static_cast<size_t>(s / h), knots.size() - 2);
        return hermite(knots[i], knots[i + 1], h, (s - i * h) / h);
    }

    Row row(double t, State trial) const {
        if (trial.x == 0) return {0, 0, 1};
        const double p = std::copysign(1.0, trial.x);
        if (omega == 0 && contactSpeed == 0) {
            const double staticDelay = p * (trial.x + knots.front().x);
            if (staticDelay >= t && staticDelay > 0) {
                return {-p * radial(staticDelay), staticDelay, 1};
            }
        }
        // In the subwake chart the positive partner root satisfies
        // d = p*(x(t)+x(t-d)). The null direction is fixed by instantaneous ordering.
        double lo = 0;
        double hi = std::max(t + std::abs(trial.x) + amplitude, 2.0 * std::abs(trial.x));
        double d = std::clamp(2.0 * std::abs(trial.x) / std::max(0.01, 1.0 + p * trial.v), lo, hi);
        const double tol = 12.0 * std::numeric_limits<double>::epsilon()
                         * std::max({1.0, t, hi});
        for (unsigned step = 0; step < 100; ++step) {
            const State source = sample(t - d, t, trial);
            const double gap = d - p * (trial.x + source.x);
            const double jacobian = 1.0 + p * source.v;
            if (std::abs(gap) <= tol) {
                if (!(jacobian > 0)) throw std::runtime_error("lost subwake source monotonicity");
                return {-p * radial(d) / jacobian, d, jacobian};
            }
            if (gap > 0) hi = d;
            else lo = d;
            const double proposal = d - gap / jacobian;
            d = (proposal > lo && proposal < hi) ? proposal : 0.5 * (lo + hi);
        }
        throw std::runtime_error("partner root failed to converge");
    }

    enum class Stop { none, chart };
    Stop step() {
        const double t = time();
        const State y = state();
        const auto derivative = [&](double stageTime, State z) {
            return State{z.v, row(stageTime, z).acceleration};
        };
        const State k1 = derivative(t, y);
        const State y2 = advance(y, k1, 0.5 * h);
        if (std::abs(y2.v) >= 1) return Stop::chart;
        const State k2 = derivative(t + 0.5 * h, y2);
        const State y3 = advance(y, k2, 0.5 * h);
        if (std::abs(y3.v) >= 1) return Stop::chart;
        const State k3 = derivative(t + 0.5 * h, y3);
        const State y4 = advance(y, k3, h);
        if (std::abs(y4.v) >= 1) return Stop::chart;
        const State k4 = derivative(t + h, y4);
        State next{y.x + h * (k1.x + 2*k2.x + 2*k3.x + k4.x) / 6,
                   y.v + h * (k1.v + 2*k2.v + 2*k3.v + k4.v) / 6};
        if (std::abs(next.v) >= 1) return Stop::chart;
        // A cubic history can attain its velocity maximum inside an interval.
        const double m0 = h*y.v, m1 = h*next.v, dx = next.x-y.x;
        const double b = 3*dx-2*m0-m1, c = m0+m1-2*dx;
        if (c != 0) {
            const double u = -b/(3*c);
            if (u>0 && u<1 && std::abs(hermite(y,next,h,u).v)>=1) return Stop::chart;
        }
        knots.push_back(next);
        return Stop::none;
    }

    void appendControlPoint(State y) { knots.push_back(y); }
private:
    double h, amplitude, omega, phase, contactSpeed;
    std::vector<State> knots;
};

double eventFraction(State left, State right, double h, bool position) {
    double lo = 0, hi = 1;
    const double start = position ? left.x : left.v;
    for (unsigned j = 0; j < 48; ++j) {
        const double mid = 0.5 * (lo + hi);
        const auto y = hermite(left, right, h, mid);
        if (std::signbit(position ? y.x : y.v) == std::signbit(start)) lo = mid;
        else hi = mid;
    }
    return 0.5 * (lo + hi);
}

void check(const std::string& label, double error, double tolerance) {
    std::cout << label << "\t" << error << "\t" << tolerance << "\n";
    if (!(std::abs(error) <= tolerance)) throw std::runtime_error("control failed: " + label);
}

void controls() {
    // Exact cubic interpolant, signed opposite-polarity acceleration and contact endpoint.
    const auto cubic = [](double t) { return State{2*t*t*t-t*t+0.5*t-0.2, 6*t*t-2*t+0.5}; };
    const auto z = hermite(cubic(0.4), cubic(0.9), 0.5, 0.24);
    check("cubic_position",z.x-cubic(0.52).x,1e-14);
    check("cubic_velocity",z.v-cubic(0.52).v,1e-14);
    Axial test(0.125,0.25);
    Axial contact(0.125,0,0,0,0.5);
    check("transverse_initial_speed",contact.state().v-0.5,0);
    const auto contactRow=contact.row(0.125,{0.0625,0.5});
    check("contact_affine_lobe_delay",contactRow.delay-1.0/12.0,1e-13);
    check("contact_affine_lobe_acceleration",contactRow.acceleration+radial(1.0/12.0)/1.5,1e-13);
    check("rest_release",test.row(0,test.state()).acceleration + 0.5/std::pow(1.25,1.5),1e-14);
    check("coincidence",test.row(0,{0,0.4}).acceleration,0);
    // Build an affine trajectory after t=0 and place the analytic retarded root inside it.
    for (double v : {-0.75,-0.25,0.125,0.65}) {
        Axial line(0.125,0.25);
        for (int n=1;n<=80;++n) line.appendControlPoint({0.25+v*0.125*n,v});
        const double p=std::copysign(1.0,line.state().x);
        const double d=2*std::abs(line.state().x)/(1+p*v);
        const auto r=line.row(10,line.state());
        check("affine_delay",r.delay-d,2e-13);
        check("affine_acceleration",r.acceleration+p*radial(d)/(1+p*v),2e-13);
    }
    // Independent first integral while partner emission still belongs to stationary prehistory.
    Axial rest(1.0/512,0.75);
    for (int n=0;n<512;++n) {
        if (rest.step()!=Axial::Stop::none) throw std::runtime_error("early chart exit");
    }
    const auto f=rest.state();
    const double expected=2*(1/std::hypot(1.0,f.x+0.75)-1/std::hypot(1.0,1.5));
    check("stationary_emitter_first_integral",f.v*f.v-expected,2e-12);
    const State a{0.125,-0.5}, b{-0.125,-0.5};
    check("transverse_crossing_locator",eventFraction(a,b,0.5,true)-0.5,1e-13);
    const State c{0.25,0.5}, e{0.25,-0.5};
    check("turn_locator",eventFraction(c,e,0.5,false)-0.5,1e-13);
}

int main(int argc, char** argv) {
    std::cout << std::setprecision(16);
    if (argc==2 && std::string(argv[1])=="--controls") { controls(); return 0; }
    std::ofstream path;
    if (argc>=3 && std::string(argv[argc-2])=="--path") {
        path.open(argv[argc-1],std::ios::binary);
        if (!path) throw std::runtime_error("cannot create path evidence");
        argc-=2;
    }
    const bool contact = argc==6 && std::string(argv[1])=="--contact";
    if (argc!=7 && !contact) {
        std::cerr << "usage: smooth-reception-axial A omega phase h horizon event-file\n"
                  << "       smooth-reception-axial --contact speed h horizon event-file\n";
        return 2;
    }
    const double A=contact ? 0 : std::stod(argv[1]);
    const double omega=contact ? 0 : std::stod(argv[2]), phase=contact ? 0 : std::stod(argv[3]);
    const double speed=contact ? std::stod(argv[2]) : 0;
    if (contact && !(speed>0 && speed<1)) throw std::runtime_error("contact speed must lie in (0,1)");
    const double h=std::stod(argv[contact ? 3 : 4]), horizon=std::stod(argv[contact ? 4 : 5]);
    Axial run(h,A,omega,phase,speed);
    const auto save=[&]() {
        if (!path.is_open()) return;
        const double record[3]{run.time(),run.state().x,run.state().v};
        path.write(reinterpret_cast<const char*>(record),sizeof(record));
        if (!path) throw std::runtime_error("cannot write path evidence");
    };
    save();
    std::ofstream events(argv[contact ? 5 : 6]);
    if (!events) throw std::runtime_error("cannot create events table");
    events << "kind,t,x,v\n" << std::setprecision(16);
    unsigned crossings=0, turns=0;
    bool outwardSincePassage=contact;
    double maxSpeed=std::abs(run.state().v), lastTurn=0, lastCross=0, firstTurn=0;
    std::string stop="horizon";
    const size_t count=static_cast<size_t>(std::ceil(horizon/h));
    for (size_t n=0;n<count;++n) {
        const auto old=run.state();
        if (run.step()!=Axial::Stop::none) { stop="subwake_boundary"; break; }
        save();
        const auto y=run.state();
        maxSpeed=std::max(maxSpeed,std::abs(y.v));
        const auto event=[&](bool position) {
            const double u=eventFraction(old,y,h,position);
            const auto z=hermite(old,y,h,u);
            const double t=(n+u)*h;
            if (position) { ++crossings; lastCross=std::abs(z.v); outwardSincePassage=true; }
            else { ++turns; lastTurn=std::abs(z.x); if (turns==1) firstTurn=lastTurn; outwardSincePassage=false; }
            events << (position ? "passage" : "turn") << ',' << t << ',' << z.x << ',' << z.v << '\n';
        };
        if (old.x!=0 && ((old.x>0) != (y.x>0) || y.x==0)) event(true);
        if (old.v!=0 && ((old.v>0) != (y.v>0) || y.v==0)) event(false);
        if (contact && crossings>0) { stop="first_return"; break; }
        // While the entire outgoing lobe is monotone, its retarded source lies on this
        // lobe, d >= |x| and the source Jacobian >= 1. Hence |a| <= 1/x^2.
        // Leave a 1% margin on this sufficient, directional escape inequality.
        if (outwardSincePassage && y.v*y.x>0 && y.v*y.v*std::abs(y.x)>2.02) {
            stop="outward_escape_bound"; break;
        }
        if (outwardSincePassage && y.v*y.x>0 && n%8==0) {
            const auto received=run.row(run.time(),y);
            if(y.v*y.v-1/std::hypot(1.,received.delay)>1e-5) {
                stop="outward_escape_lyapunov"; break;
            }
        }
    }
    const auto y=run.state();
    std::cout << (contact ? speed : A) << ',' << omega << ',' << phase << ',' << h << ',' << horizon << ',' << stop << ','
              << run.time() << ',' << y.x << ',' << y.v << ',' << maxSpeed << ',' << crossings << ','
              << turns << ',' << firstTurn << ',' << lastTurn << ',' << lastCross << '\n';
}
