// Retarded-row integration independent of the reduced potential, period quadrature,
// and transverse variational instrument. For each receiver stage find the Euclidean
// emission ages by bracketing; apply both vector accelerations with absolute weights.
// Both x projections must stay superwake, with the leader ahead, so projection
// excludes every self hit and every reception by the leader on the entire history.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>

struct Vec { double x=0,y=0,z=0; };
Vec operator+(Vec a,Vec b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
Vec operator-(Vec a,Vec b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
Vec operator*(double a,Vec b){return {a*b.x,a*b.y,a*b.z};}
double norm(Vec a){return std::sqrt(a.x*a.x+a.y*a.y+a.z*a.z);}
struct State { Vec r,v; }; // Position and velocity relative to the coasting leader.
struct Receptions { Vec a; double young,old,jy,jo; };

class Field {
    double u;
    static double radial(double age) {return age/std::pow(1+age*age,1.5);}
public:
    explicit Field(double speed):u(speed){}
    Receptions rows(Vec r) const {
        const double gap=-r.x, transverse=std::hypot(r.y,r.z);
        if (!(gap>0 && u>1)) throw std::runtime_error("leader ordering or speed failed");
        // F(age)=age-|R+u*age*ex| is concave. Its unique maximum and a
        // triangle-inequality outer bracket partition all positive roots.
        const double peak=(gap+transverse/std::sqrt(u*u-1))/u;
        auto residual=[&](double age) {return age-norm(r+Vec{u*age,0,0});};
        if (!(residual(peak)>0)) throw std::runtime_error("left simple two-root cone");
        auto root=[&](double left,double right,bool rising) {
            double age=(left+right)/2;
            for(int n=0;n<60;++n) {
                const Vec separation=r+Vec{u*age,0,0};
                const double radius=norm(separation);
                const double defect=age-radius;
                if (std::abs(defect)<2.5e-15*std::max(1.,age)) return age;
                if((defect<0)==rising) left=age; else right=age;
                const double derivative=1-u*separation.x/radius;
                const double proposed=age-defect/derivative;
                age=proposed>left && proposed<right ? proposed:(left+right)/2;
            }
            return (left+right)/2;
        };
        const double old=root(peak,2*(gap+transverse)/(u-1),false);
        const double young=root(0,peak,true);
        auto term=[&](double age) {
            const Vec sep=r+Vec{u*age,0,0};
            const double radius=norm(sep);
            const double jac=std::abs(1-u*sep.x/radius);
            return std::pair<Vec,double>{(-radial(radius)/(radius*jac))*sep,jac};
        };
        auto [a1,j1]=term(young);auto [a2,j2]=term(old);
        return {a1+a2,young,old,j1,j2};
    }
    double energy(State s) const {
        // Diagnostics only. No potential or reduced radial formula contributes
        // to the evolution of the position, velocity, or reception intervals.
        auto r=rows(s.r);
        return .5*norm(s.v)*norm(s.v)+1/std::hypot(1.,r.old)-1/std::hypot(1.,r.young);
    }
    State step(State s,double h) const {
        const double h1=h/(2-std::cbrt(2.)),h0=h-2*h1;
        // Fourth-order symmetric composition of kick/drift symplectic steps.
        s.r=s.r+(.5*h1)*s.v;
        s.v=s.v+h1*rows(s.r).a;
        s.r=s.r+(.5*(h1+h0))*s.v;
        s.v=s.v+h0*rows(s.r).a;
        s.r=s.r+(.5*(h0+h1))*s.v;
        s.v=s.v+h1*rows(s.r).a;
        s.r=s.r+(.5*h1)*s.v;
        return s;
    }
};
void check(const char* label,double val,double tol) {
    std::cout<<label<<','<<val<<','<<tol<<'\n';
    if(!(std::abs(val)<=tol)) throw std::runtime_error(label);
}
int main(int argc,char** argv) {
    std::cout<<std::setprecision(16);
    if(argc==2 && std::string(argv[1])=="--controls") {
        Field field(2);
        auto o=field.rows({-2,1,0});
        check("oblique younger age",o.young-1,3e-14);
        check("oblique older age",o.old-5./3,3e-14);
        check("oblique younger Jacobian",o.jy-1,3e-14);
        check("oblique older Jacobian",o.jo-.6,3e-14);
        const double scale=1/(.6*std::pow(1+25./9,1.5));
        check("oblique x acceleration",o.a.x+4*scale/3,3e-14);
        check("oblique y acceleration",o.a.y+1/std::pow(2.,1.5)+scale,3e-14);
        State full{{-2.3,.1,.03},{.04,-.02,.01}};
        auto returned=field.step(field.step(full,.17),-.17);
        check("reversible direct step",norm(returned.r-full.r)+norm(returned.v-full.v),2e-14);
        return 0;
    }
    if(argc!=13 && argc!=14) {
        std::cerr<<"usage: direct U D y z rel_vx vy vz reference_period cycles steps_per_cycle samples.csv summary.csv [trace_stride]\n";
        return 2;
    }
    const double u=std::stod(argv[1]),d=std::stod(argv[2]);
    State s{{-d,std::stod(argv[3]),std::stod(argv[4])},
            {std::stod(argv[5]),std::stod(argv[6]),std::stod(argv[7])}};
    const double period=std::stod(argv[8]);
    const unsigned cycles=std::stoul(argv[9]),steps=std::stoul(argv[10]);
    const unsigned traceStride=argc==14?std::stoul(argv[13]):0;
    if(!(u>1 && period>0 && cycles>0 && steps>=16)) return 2;
    const double h=period/steps;
    std::ofstream samples(argv[11]),summary(argv[12]);
    if(!samples||!summary) throw std::runtime_error("missing output files");
    samples<<std::setprecision(16)<<"cycle,t,D,y,z,vx_relative,vy,vz,E\n";
    Field f(u);
    const double initialE=f.energy(s);
    double minD=d,maxD=d,maxTrans=std::hypot(s.r.y,s.r.z),minProj=u+s.v.x,maxProj=minProj;
    double minJac=std::numeric_limits<double>::infinity(),maxE=0,lastInner=0,firstPeriod=0,lastPeriod=0;
    double minInner=std::numeric_limits<double>::infinity(),maxInner=0,minOuter=minInner,maxOuter=0;
    unsigned nInner=0,nOuter=0;
    auto sample=[&](unsigned c,double t) {
        samples<<c<<','<<t<<','<<-s.r.x<<','<<s.r.y<<','<<s.r.z<<','<<s.v.x<<','<<s.v.y<<','<<s.v.z<<','<<f.energy(s)<<'\n';
    };
    sample(0,0);
    for(unsigned c=0;c<cycles;++c) {
        for(unsigned j=0;j<steps;++j) {
            State old=s;
            s=f.step(s,h);
            const double D=-s.r.x;
            if(D<=0||u+s.v.x<=1) throw std::runtime_error("causal coverage left validated chart");
            auto rec=f.rows(s.r);
            minJac=std::min({minJac,rec.jy,rec.jo});
            maxTrans=std::max(maxTrans,std::hypot(s.r.y,s.r.z));
            minProj=std::min(minProj,u+s.v.x);maxProj=std::max(maxProj,u+s.v.x);
            minD=std::min(minD,D);maxD=std::max(maxD,D);
            maxE=std::max(maxE,std::abs(.5*norm(s.v)*norm(s.v)+1/std::hypot(1.,rec.old)-1/std::hypot(1.,rec.young)-initialE));
            if(old.v.x!=0 && std::signbit(old.v.x)!=std::signbit(s.v.x)) {
                double lo=0,hi=h;
                for(int k=0;k<34;++k) {
                    const double mid=(lo+hi)/2;
                    if(std::signbit(f.step(old,mid).v.x)==std::signbit(old.v.x)) lo=mid;
                    else hi=mid;
                }
                const double delta=(lo+hi)/2,t=(c*steps+j)*h+delta;
                const double turn=-f.step(old,delta).r.x;
                if(old.v.x>0) {
                    ++nInner;lastPeriod=t-lastInner;lastInner=t;
                    if(!firstPeriod) firstPeriod=lastPeriod;
                    minInner=std::min(minInner,turn);maxInner=std::max(maxInner,turn);
                } else {
                    ++nOuter;minOuter=std::min(minOuter,turn);maxOuter=std::max(maxOuter,turn);
                }
            }
            if(traceStride>0 && j+1<steps && (j+1)%traceStride==0)
                sample(c,(static_cast<double>(c)*steps+j+1)*h);
        }
        sample(c+1,(c+1)*period);
    }
    summary<<std::setprecision(16)<<"U,initial_D,initial_E,reference_period,cycles,steps_per_cycle,min_D,max_D,max_transverse,min_projected_speed,max_projected_speed,min_source_jacobian,max_energy_error,inner_turns,outer_turns,first_period,last_period,min_inner,max_inner,min_outer,max_outer\n";
    summary<<u<<','<<d<<','<<initialE<<','<<period<<','<<cycles<<','<<steps<<','<<minD<<','<<maxD<<','<<maxTrans<<','
           <<minProj<<','<<maxProj<<','<<minJac<<','<<maxE<<','<<nInner<<','<<nOuter<<','<<firstPeriod<<','<<lastPeriod<<','
           <<minInner<<','<<maxInner<<','<<minOuter<<','<<maxOuter<<'\n';
}
