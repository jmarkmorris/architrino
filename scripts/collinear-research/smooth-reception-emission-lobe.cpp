// Independent emission-clock integration of a single subwake positive axial lobe.
// Unlike the reception-time instrument, there is no retarded-root Jacobian in its
// momentum equation. Parameter s is the partner emission time; t=s+D is reception.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

struct Pair { double d,b; };
struct Knot { double s,t,v,slope; };
struct Result { std::string status; double s,t,x,v,turn,energydrift,maxgap; };
double g(double d) { return d/std::pow(1+d*d,1.5); }
double G(double d) { return (d*d)/(std::hypot(1.,d)*(1+std::hypot(1.,d))); }
Pair shift(Pair y,Pair k,double h) {return {y.d+h*k.d,y.b+h*k.b};}
double interp(double t,double t0,double t1,double y0,double y1,double a0,double a1) {
    if (t1==t0) return y1;
    double u=(t-t0)/(t1-t0), d=y1-y0, m0=(t1-t0)*a0,m1=(t1-t0)*a1;
    return y0+u*(m0+u*((3*d-2*m0-m1)+u*(m0+m1-2*d)));
}

class Lobe {
    double p, ds, horizon, area=0, maxGap=0;
    bool ballistic;
    std::vector<Knot> knots;
public:
    Lobe(double speed,double step,double end,bool freeControl=false):p(speed),ds(step),horizon(end),ballistic(freeControl) {
        knots.push_back({0,0,p,0});
    }
    // Interpolate v(s) as a function of RECEIVER time on the computed branch.
    // A provisional short interval is required at startup and close to contact.
    double velocity(double target, double trialT,double trialV,double trialSlope) const {
        if (target<=0) return p;
        if (target>=knots.back().t) {
            const auto& a=knots.back();
            if (target>=trialT || trialT<=a.t) return trialV;
            return interp(target,a.t,trialT,a.v,trialV,a.slope,trialSlope);
        }
        auto hi=std::upper_bound(knots.begin(),knots.end(),target,
                                [](double value,const Knot& k){return value<k.t;});
        const auto& l=*(hi-1); const auto& r=*hi;
        return interp(target,l.t,r.t,l.v,r.v,l.slope,r.slope);
    }
    Pair rhs(double s,Pair y,double* sourceV=nullptr) const {
        const double q=std::sqrt(y.b), v=1-q, t=s+y.d;
        // If D is slightly negative in intermediate trial stages, continue
        // the smooth one-sided source germ just to locate its zero.
        const double prev=knots.back().v;
        const double kernel=ballistic?0:g(y.d);
        const double provisional=-kernel/(1+prev);
        const double vs=velocity(s,t,v,provisional);
        if (sourceV) *sourceV=vs;
        return {(1+vs)/q-1,2*kernel};
    }
    Pair stepFrom(double s,Pair y,double h) const {
        const auto k1=rhs(s,y);
        const auto k2=rhs(s+h/2,shift(y,k1,h/2));
        const auto k3=rhs(s+h/2,shift(y,k2,h/2));
        const auto k4=rhs(s+h,shift(y,k3,h));
        return {y.d+(h/6)*(k1.d+2*k2.d+2*k3.d+k4.d),
                y.b+(h/6)*(k1.b+2*k2.b+2*k3.b+k4.b)};
    }
    Result run(bool classifyOutgoing=false) {
        double s=0, t=0, x=0, turn=0, v=p;
        Pair y{0,(1-p)*(1-p)};
        std::string status="horizon";
        // x(t)=(W(t)-U(t))/2; evolve x independently through quadrature
        // in s using the D'=dt/ds-1 identity and measure the Lyapunov balance.
        while (t<horizon) {
            // Logarithmic large-time step is useful near the outward escape boundary.
            // Its maximum relative size ds is set by the caller's refinement.
            double h=ds*std::max(1.0,std::min(1e6,std::abs(y.d)/12));
            // In a monotone accelerating return b=(1-v)^2 rises to four at wake speed.
            auto next=stepFrom(s,y,h);
            auto refine=[&](bool contact,double upper) {
                double lo=0,hi=upper;
                for(int j=0;j<48;++j) {
                    const double m=(lo+hi)/2;
                    const Pair z=stepFrom(s,y,m);
                    if (contact ? z.d>0 : z.b<4) lo=m; else hi=m;
                }
                return (lo+hi)/2;
            };
            const bool contact=next.d<=0 && s>0;
            const double hc=contact?refine(true,h):std::numeric_limits<double>::infinity();
            const double end=contact ? hc : h;
            // b' has its first zero at contact. Check its one-sided maximum even
            // when the trial endpoint already lies past the contact.
            const bool sonic=(contact?stepFrom(s,y,hc).b:next.b)>=4;
            if (contact||sonic) {
                double hs=sonic?refine(false,end):std::numeric_limits<double>::infinity();
                h=std::min(hc,hs); next=stepFrom(s,y,h);
                status=hc<=hs?"first_return":"subwake_boundary";
            }
            const double tnew=s+h+next.d, vnew=1-std::sqrt(next.b);
            if (tnew<t-1e-10) throw std::runtime_error("receiver clock reversed");
            // Use the independent source velocity difference identity to audit
            // the complete lobe's work. Near the limiting endpoint use the
            // algebraically cancelled ds form, not a source Jacobian.
            const auto integrand=[&](double eta,Pair z) {
                double vs; rhs(eta,z,&vs);
                const double vcur=1-std::sqrt(z.b);
                return (ballistic?0:g(z.d))*(vs-vcur)/(2*std::sqrt(z.b));
            };
            const auto mid=stepFrom(s,y,h/2);
            const double diff=integrand(s,y)+4*integrand(s+h/2,mid)+integrand(s+h,next);
            area+=h*diff/6;
            // Reconstruct receiver x with Simpson quadrature of dx/ds = v dt/ds.
            const auto dx=[&](double eta,Pair z) {return (1-std::sqrt(z.b))*(1+rhs(eta,z).d);};
            const double xnew=x+h*(dx(s,y)+4*dx(s+h/2,mid)+dx(s+h,next))/6;
            if (v>0 && vnew<=0) {
                double lo=0,hi=h;
                for(int j=0;j<42;++j) {
                    double m=(lo+hi)/2;
                    if (stepFrom(s,y,m).b<1) lo=m; else hi=m;
                }
                double ht=(lo+hi)/2;
                auto z=stepFrom(s,y,ht), m=stepFrom(s,y,ht/2);
                turn=x+ht*(dx(s,y)+4*dx(s+ht/2,m)+dx(s+ht,z))/6;
            }
            maxGap=std::max(maxGap,std::abs((vnew*vnew+(ballistic?0:G(next.d))-p*p)/2-area));
            double vs; rhs(s+h,next,&vs);
            const double a=!ballistic && 1+vs>1e-14?-g(next.d)/(1+vs):0;
            knots.push_back({s+h,tnew,vnew,a});
            x=xnew; t=tnew; v=vnew; s+=h; y=next;
            if(status!="horizon") break;
            if(classifyOutgoing && v<=0) {status="outward_turn";break;}
            if(classifyOutgoing && v>0 && x>1/std::sqrt(2.) &&
               1/((1+vs)*std::hypot(1.,2*x))-v*v>1e-9) {
                status="outward_turn_bound";break;
            }
            const double escape=v*v-1/std::hypot(1.,y.d);
            if(!ballistic && v>0 && escape>(classifyOutgoing?1e-9:1e-5)) {status="outward_escape_lyapunov";break;}
            if (knots.size()>20000000) {status="step_budget";break;}
        }
        return {status,s,t,x,v,turn,area,maxGap};
    }
};
int main(int argc,char** argv) {
    std::cout<<std::setprecision(16);
    if(argc==2 && std::string(argv[1])=="--controls") {
        const double linear=interp(.3,0,.8,1,1.4,.5,.5)-1.15;
        if(std::abs(linear)>1e-15) throw std::runtime_error("linear velocity interpolant");
        Lobe probe(.5,1./128,1);
        // At exact outgoing contact, D'=2p/(1-p)=2, and b'=0.
        const auto v=probe.rhs(0,{0,.25});
        if(v.d!=2 || v.b!=0) throw std::runtime_error("contact derivatives");
        const auto z=probe.rhs(.1,{.2,.25});
        if(std::abs(z.b-2*g(.2))>1e-15)
            throw std::runtime_error("emission momentum");
        const auto ballistic=Lobe(.25,1./256,5,true).run();
        const double freeError=std::max(std::abs(ballistic.t-(5./3)*ballistic.s),
                                        std::abs(ballistic.x-.25*ballistic.t));
        if(freeError>5e-12 || ballistic.v!=.25) throw std::runtime_error("complete affine source clock");
        std::cout<<"linear_velocity_error "<<linear<<" contact_Dprime "<<v.d<<" contact_bprime "<<v.b
                 <<" affine_integration_error "<<freeError<<"\n";
        return 0;
    }
    if(argc!=4 && !(argc==5 && std::string(argv[4])=="--outgoing")) {
        std::cerr<<"usage: emission-lobe p ds horizon [--outgoing]\n";return 2;
    }
    double p=std::stod(argv[1]),ds=std::stod(argv[2]), horizon=std::stod(argv[3]);
    if(!(p>0 && p<1 && ds>0 && horizon>0)) return 2;
    auto r=Lobe(p,ds,horizon).run(argc==5);
    std::cout<<p<<','<<ds<<','<<r.status<<','<<r.s<<','<<r.t<<','<<r.x<<','<<r.v<<','
             <<r.turn<<','<<r.energydrift<<','<<r.maxgap<<'\n';
}
