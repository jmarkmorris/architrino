// Finite, all-subwake free collinear evolutions of the selected smooth sharp-root law.
// Compile with c++ -std=c++20 -O3. All dimensional quantities use K = ell = c_f = 1.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Values = std::array<double, 24>;
struct State { Values x{}, v{}; };
struct Archive { double t; State y; };
struct Boundary : std::runtime_error { using std::runtime_error::runtime_error; };

struct Cubic {
    double x0,v0,c2,c3,h;
    Cubic(double a,double va,double b,double vb,double dt):x0(a),v0(va),h(dt) {
        double slope=(b-a)/h;
        c2=3*slope-2*va-vb;
        c3=va+vb-2*slope;
    }
    double x(double u) const { return x0+h*u*(v0+u*(c2+u*c3)); }
    double v(double u) const { return v0+u*(2*c2+3*u*c3); }
    double speed() const {
        double peak=std::max(std::abs(v(0)),std::abs(v(1)));
        if(c3!=0) {
            double u=-c2/(3*c3);
            if(u>0 && u<1) peak=std::max(peak,std::abs(v(u)));
        }
        return peak;
    }
};
struct Evolution {
    int n;
    Values charges;
    std::vector<Archive> rows;
    struct Hit { double age,v; };
    Hit hit(int i,int j,double t,const State& now) const {
        double diff=now.x[i]-now.x[j];
        if(diff==0) return {0,0};
        double normal=diff>0?1.:-1.;
        const auto& first=rows.front();
        const auto& last=rows.back();
        const double goal=t-normal*now.x[i];
        auto nulltime=[&](const Archive& a){return a.t-normal*a.y.x[j];};
        if(goal<=nulltime(first)) {
            double s=(goal+normal*first.y.x[j])/(1-normal*first.y.v[j]);
            return {t-s,first.y.v[j]};
        }
        const Archive* left;
        double tb,xb,vb;
        if(goal>nulltime(last)) {
            if(t<=last.t) throw std::logic_error("unbracketed trial event");
            left=&last; tb=t; xb=now.x[j]; vb=now.v[j];
        } else {
            auto found=std::lower_bound(rows.begin()+1,rows.end(),goal,
                    [&](const Archive& a,double g){return nulltime(a)<g;});
            if(found==rows.end()) throw std::logic_error("missing history interval");
            left=&*(found-1); tb=found->t; xb=found->y.x[j]; vb=found->y.v[j];
        }
        double h=tb-left->t;
        Cubic curve(left->y.x[j],left->y.v[j],xb,vb,h);
        if(!(curve.speed()<1)) throw Boundary("subwake-interpolation");
        const double local=(goal-nulltime(*left))/h;
        double lo=0,hi=1,u=std::clamp(local/(1-normal*(xb-left->y.x[j])/h),0.,1.);
        for(int it=0;it<55;it++) {
            double f=u*(1-normal*(curve.v0+u*(curve.c2+u*curve.c3)))-local;
            if(std::abs(f)<1e-13 || hi-lo<2e-14) break;
            if(f>0) hi=u; else lo=u;
            double next=u-f/(1-normal*curve.v(u));
            u=(next>lo && next<hi)?next:(lo+hi)/2;
        }
        return {(t-left->t)-h*u,curve.v(u)};
    }
    State rhs(double t,const State& y) const {
        State result;
        for(int i=0;i<n;i++) {
            if(!(std::abs(y.v[i])<1)) throw Boundary("subwake-stage");
            result.x[i]=y.v[i];
            for(int j=0;j<n;j++) if(i!=j && y.x[i]!=y.x[j]) {
                double normal=y.x[i]>y.x[j]?1.:-1.;
                auto a=hit(i,j,t,y);
                double den=1+a.age*a.age;
                result.v[i]+=charges[i]*charges[j]*normal*a.age/(den*std::sqrt(den)*(1-normal*a.v));
            }
        }
        return result;
    }
    State shifted(const State& base,const State& deriv,double h) const {
        State out=base;
        for(int i=0;i<n;i++) {out.x[i]+=h*deriv.x[i]; out.v[i]+=h*deriv.v[i];}
        return out;
    }
    void step(double h) {
        auto [t,y]=rows.back();
        const auto a=rhs(t,y);
        const auto b=rhs(t+h/2,shifted(y,a,h/2));
        const auto c=rhs(t+h/2,shifted(y,b,h/2));
        const auto d=rhs(t+h,shifted(y,c,h));
        State next=y;
        for(int i=0;i<n;i++) {
            next.x[i]+=h/6*(a.x[i]+2*b.x[i]+2*c.x[i]+d.x[i]);
            next.v[i]+=h/6*(a.v[i]+2*b.v[i]+2*c.v[i]+d.v[i]);
            if(!(Cubic(y.x[i],y.v[i],next.x[i],next.v[i],h).speed()<1)) throw Boundary("subwake-endpoint");
        }
        rows.push_back({t+h,next});
    }
};
void check(bool pass,const std::string& label){if(!pass) throw std::runtime_error(label);}
double triple_radius(){return std::sqrt((std::cbrt(4.)-1)/(4-std::cbrt(4.)));}
void controls(){
    State y; y.x[0]=1; y.x[1]=-1; y.v[1]=.25;
    Evolution e{2,{1,-1},{{0,y}}};
    auto h=e.hit(0,1,0,y);
    check(std::abs(h.age-8./3)<1e-14 && h.v==.25,"affine past");
    State end=y; end.x[1]+=.25*4; e.rows.push_back({4,end});
    h=e.hit(0,1,4,end);
    check(std::abs(h.age-4./3)<3e-14,"retained affine");
    State trial=end; trial.x[0]=.3; trial.x[1]=.25;
    h=e.hit(0,1,5,trial);
    check(std::abs(h.age-1./15)<2e-14,"trial affine");
    double r=triple_radius();
    State eq; eq.x={-r,0,r};
    Evolution triple{3,{1,-1,1},{{0,eq}}};
    for(int i=0;i<128;i++) triple.step(1./64);
    check(std::abs(triple.rows.back().y.x[0]+r)<1e-13,"exact stationary triple");
    check(Cubic(0,0,2,0,2).speed()==1.5,"interior speed maximum");
    std::cout<<"Analytic affine root on past, retained and trial segments, stationary triple, and interior speed maximum passed\n";
}
std::vector<double> numbers(const char* in){
    std::stringstream is(in);
    std::vector<double> result;
    std::string token;
    while(std::getline(is,token,',')) result.push_back(std::stod(token));
    return result;
}
int main(int argc,char** argv){
    std::cout<<std::setprecision(16);
    if(argc==2 && std::string(argv[1])=="--controls"){controls();return 0;}
    if(argc!=7){std::cerr<<"Usage: smooth-free-line charges x v dt end output-stride\n";return 2;}
    auto q=numbers(argv[1]),x=numbers(argv[2]),v=numbers(argv[3]);
    if(q.size()!=x.size() || q.size()!=v.size() || q.size()<2 || q.size()>24) return 2;
    State init; std::copy(x.begin(),x.end(),init.x.begin()); std::copy(v.begin(),v.end(),init.v.begin());
    Evolution e{int(q.size()),{},{{0,init}}};
    std::copy(q.begin(),q.end(),e.charges.begin());
    double dt=std::stod(argv[4]),tend=std::stod(argv[5]);
    int stride=std::stoi(argv[6]);
    if(!(dt>0 && tend>0 && stride>0)) return 2;
    auto write=[&](){
        auto& row=e.rows.back();std::cout<<row.t;
        for(int i=0;i<e.n;i++) std::cout<<","<<row.y.x[i]<<","<<row.y.v[i];
        std::cout<<"\n";
    };
    std::cout<<"t";for(int i=0;i<e.n;i++)std::cout<<",x"<<i<<",v"<<i;std::cout<<"\n";
    write();
    size_t it=0;
    try {
        for(; e.rows.back().t<tend-1e-11*dt;it++) {
            double h=std::min(dt,tend-e.rows.back().t);
            if(h<dt*1e-8) break;
            e.step(h);
            if((it+1)%stride==0)write();
        }
        std::cerr<<"end-time "<<e.rows.back().t<<"\n";
    }catch(const Boundary& stop){std::cerr<<stop.what()<<" "<<e.rows.back().t<<"\n";}
    if(it%stride)write();
    return 0;
}
