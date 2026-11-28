// Free evolution with a stationary remote past and a finite smooth launch. K=ell=c_f=1.
// Each receiver gets two old stationary rows. The trailer also gets both recent leader rows.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct State { double l,w,D,p; }; // leader drift beyond U*t, drift rate, lag, lag rate
struct Knot { long long index=-1; double l=0,w=0; };
struct Model {
    double U,L,D0,h,inf,max_lag;
    long long index=0;
    std::vector<Knot> knots;
    static double g(double r){double a=1+r*r;return r/(a*std::sqrt(a));}
    static double phi(double r){return 1/std::hypot(1.,r);}
    Model(double speed,double coast,double launch_gap,double step,double limit):
        U(speed),L(coast),D0(launch_gap),h(step),max_lag(limit){
        if(U<=1 || h<=0 || D0<=0 || L<=0 || max_lag<=D0)throw std::runtime_error("invalid domain");
        double z=U*(L+.5);
        if((U-1)*L <= max_lag+1+U)throw std::runtime_error("launch interval not cleared by bootstrap");
        inf=std::sqrt(U*U+2*(phi(z)-phi(z+D0)));
        knots.resize(static_cast<size_t>(std::ceil(max_lag/((U-1)*h)))+6);
        knots[0]={0,0,0};
    }
    std::array<double,2> past(double s)const{
        if(s<=0)return {0,0};
        auto k=static_cast<long long>(std::floor(s/h));
        if(k>=index){
            if(std::abs(s-index*h)>1e-10*h)throw std::runtime_error("root in trial segment");
            const auto& a=knots[index%knots.size()];return {a.l,a.w};
        }
        const auto& a=knots[k%knots.size()];const auto& b=knots[(k+1)%knots.size()];
        if(a.index!=k || b.index!=k+1) throw std::runtime_error("past outside retained window");
        double u=(s-k*h)/h, sec=(b.l-a.l)/h;
        double c2=3*sec-2*a.w-b.w,c3=a.w+b.w-2*sec;
        return {a.l+h*u*(a.w+u*(c2+u*c3)),a.w+u*(2*c2+3*u*c3)};
    }
    std::array<double,2> recent(double t,const State& y,int sign)const{
        double a=U-sign;
        double tau=y.D/(a+y.w);
        for(int it=0;it<9;it++){
            auto [dl,dw]=past(t-tau);
            double residual=a*tau+y.l-dl-y.D;
            if(std::abs(residual)<2e-13*(1+y.D))return {tau,a+dw};
            tau-=residual/(a+dw);
        }
        throw std::runtime_error("causal root did not converge");
    }
    State rhs(double t,const State& y)const{
        if(y.D<=0 || y.D>=max_lag || U+y.w-y.p<=1)throw std::runtime_error("root chart boundary");
        double z=U*(t+L+.5)+y.l;
        double lead_a=g(z)-g(z+D0);
        double trailer_old=-g(z-y.D)+g(z-y.D+D0);
        auto [longage,longweight]=recent(t,y,1);
        auto [shortage,shortweight]=recent(t,y,-1);
        return {y.w,lead_a,y.p,lead_a-trailer_old+g(longage)/longweight-g(shortage)/shortweight};
    }
    static State shifted(State x,State d,double h){
        return {x.l+h*d.l,x.w+h*d.w,x.D+h*d.D,x.p+h*d.p};
    }
    void step(State& y){
        double t=index*h;
        State a=rhs(t,y),b=rhs(t+h/2,shifted(y,a,h/2)),c=rhs(t+h/2,shifted(y,b,h/2)),d=rhs(t+h,shifted(y,c,h));
        State sum={a.l+2*b.l+2*c.l+d.l,a.w+2*b.w+2*c.w+d.w,
                   a.D+2*b.D+2*c.D+d.D,a.p+2*b.p+2*c.p+d.p};
        y=shifted(y,sum,h/6);index++;
        knots[index%knots.size()]={index,y.l,y.w};
    }
    static double V(double u,double d){return phi(d/(u-1))-phi(d/(u+1));}
};
void control(){
    Model m(2.,8.,1.,1./64,3.);
    State y={0,0,1,0};
    auto a=m.rhs(0,y);
    // Ancient stationary positions are -17 and -18. The near emissions
    // occur at ages 1 and 1/3. All terms below follow directly from these ages.
    auto closed=[](double d){return d/std::pow(1+d*d,1.5);};
    double leader=closed(17)-closed(18),trailer=-closed(16)+closed(17)-closed(1)+closed(1./3)/3;
    if(std::abs(a.w-leader)>1e-15 || std::abs(a.p-leader+trailer)>2e-15)
        throw std::runtime_error("release ledger control failed");
    for(int i=0;i<96;i++)m.step(y);
    double z=2*(8.5+m.index*m.h)+y.l;
    double energy=.5*std::pow(2+y.w,2)+Model::phi(z)-Model::phi(z+1);
    if(std::abs(energy-.5*m.inf*m.inf)>2e-12)throw std::runtime_error("leader first integral");
    std::cout<<"Six known affine/stationary emission ages and signed vector sum, independent leader first integral passed\n";
}
int main(int argc,char** argv){
    if(argc==2 && std::string(argv[1])=="--controls"){control();return 0;}
    if(argc!=8){std::cerr<<"Usage: U coast initial-gap step end max-lag stride\n";return 2;}
    Model m(std::stod(argv[1]),std::stod(argv[2]),std::stod(argv[3]),std::stod(argv[4]),std::stod(argv[6]));
    long long steps=std::llround(std::stod(argv[5])/m.h),stride=std::stoll(argv[7]);
    if(steps<=0 || stride<=0)return 2;
    State y={0,0,m.D0,0},old=y;
    double dmin=y.D,dmax=y.D,minspeed=m.U,last_min=0,last_max=0,last_min_t=0,last_max_t=0,min_period=0,max_period=0;
    int cycles=0;
    auto write=[&](){
        double t=m.index*m.h,z=m.U*(t+m.L+.5)+y.l;
        double el=.5*std::pow(m.U+y.w,2)+Model::phi(z)-Model::phi(z+m.D0)-.5*m.inf*m.inf;
        std::cout<<t<<","<<y.D<<","<<y.p<<","<<m.U+y.w<<","<<.5*y.p*y.p+Model::V(m.U+y.w,y.D)
                 <<","<<el<<","<<dmin<<","<<dmax<<","<<minspeed<<","<<cycles<<","<<last_min<<","<<last_max
                 <<","<<min_period<<","<<max_period<<"\n";
    };
    std::cout<<std::setprecision(16)<<"t,gap,gap_rate,leader_speed,relative_energy,leader_integral_defect,min_gap,max_gap,min_trailer_speed,cycles,last_min,last_max,min_to_min_period,max_to_max_period\n";
    write();
    for(long long i=0;i<steps;i++){
        old=y;
        try {m.step(y);}catch(const std::runtime_error& err){std::cerr<<err.what()<<" at t="<<i*m.h<<"\n";return 3;}
        dmin=std::min(dmin,y.D);dmax=std::max(dmax,y.D);minspeed=std::min(minspeed,m.U+y.w-y.p);
        if(old.p*y.p<0){
            double u=old.p/(old.p-y.p),turn_t=(i+u)*m.h;
            double turn_D=old.D+m.h*u*(old.p+.5*u*(y.p-old.p));
            if(y.p>0){min_period=turn_t-last_min_t;last_min_t=turn_t;last_min=turn_D;cycles++;}
            else{max_period=turn_t-last_max_t;last_max_t=turn_t;last_max=turn_D;}
        }
        if(m.index%stride==0 || m.index==steps)write();
    }
}
