// Free Cartesian relative evolution from a finite superwake preparation.
// The old stationary self and partner rows are evaluated separately.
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

using Vec = std::array<double,3>;
struct State { Vec q,v; };
struct Circle { double D,rho,omega,J; };
constexpr double U=2;

double g(double r){return 1/std::hypot(1.,r);}
double spatial(double r){double d=1+r*r;return 1/(d*std::sqrt(d));}
double scalar_row(double r){return r*spatial(r);}
double norm(const Vec& a){return std::hypot(a[0],a[1],a[2]);}
double norm_sq(const Vec& a){return a[0]*a[0]+a[1]*a[1]+a[2]*a[2];}
Circle circle(double speed,double s){
    double A=speed*speed-1,k=A/(2*speed),b=(A+2)/(2*speed),d=k*(1+s);
    double Q=s*(b*s-k)/(k*s-b),p=std::pow(Q,2./3),age=std::sqrt((p-1)/(s*s-p));
    double rho=age*std::sqrt(A*s-d*d);
    double omega=std::sqrt(2*speed/(A*(b*s-k)*std::pow(1+age*age,1.5)));
    return {age*d,rho,omega,rho*rho*omega};
}
Circle circle_at_J(double speed,double J){
    double A=speed*speed-1,lo=(speed*speed+std::sqrt(2*speed*speed-1))/A;
    double hi=(speed+1)/(speed-1);
    for(int i=0;i<65;++i){double mid=(lo+hi)/2;if(circle(speed,mid).J>J)lo=mid;else hi=mid;}
    return circle(speed,(lo+hi)/2);
}
struct LeaderPoint { double shift,extra; };
struct Leader {
    double coast,oldgap,h,terminal,anchor; std::vector<LeaderPoint> grid;
    Leader(double length,double original_gap,double step,double end):coast(length),oldgap(original_gap),h(step),anchor(U*(length+.5)){
        terminal=std::sqrt(U*U + 2*(g(anchor)-g(anchor+oldgap)));
        const auto n=static_cast<size_t>(std::ceil(end/h))+4;
        grid.reserve(n); grid.push_back({0,0});
        for(size_t i=1;i<n;++i){
            double t=(i-1)*h,x=grid.back().shift,k1=extra(t,x),k2=extra(t+h/2,x+h*k1/2);
            double k3=extra(t+h/2,x+h*k2/2),k4=extra(t+h,x+h*k3);
            double next=x+h*(k1+2*k2+2*k3+k4)/6;
            grid.push_back({next,extra(t+h,next)});
        }
    }
    double extra(double t,double shift)const{
        double z=anchor+U*t+shift;
        // Difference of squares gives the small excess without U-sized cancellation.
        double numerator=2*(g(anchor)-g(anchor+oldgap)-g(z)+g(z+oldgap));
        return numerator/(std::sqrt(U*U+numerator)+U);
    }
    LeaderPoint at(double t)const{
        if(t<0){if(t < -coast)throw std::runtime_error("recent age exits the coast");return {0,0};}
        auto i=static_cast<size_t>(std::floor(t/h));double z=t/h-i;
        const auto a=grid.at(i),b=grid.at(i+1);double sec=(b.shift-a.shift)/h;
        double c2=3*sec-2*a.extra-b.extra,c3=a.extra+b.extra-2*sec;
        return {a.shift+h*z*(a.extra+z*(c2+z*c3)),a.extra+z*(2*c2+3*z*c3)};
    }
};
struct Audit {
    double min_transmitter=1e30,max_root_defect=0,min_transition_margin=1e30;
    double min_old_age_margin=1e30,min_convexity=1e30,min_forward_speed=1e30;
    unsigned long long rhs_calls=0,old_roots=0,recent_roots=0;
};
struct Recent {double age,rx,weight;};
struct Dynamics {
    const Leader& lead; double launch_gap; Audit audit;
    Recent recent(double t,double D,double rho2,LeaderPoint current,double lo,double hi,double initial){
        double d=std::clamp(initial,lo,hi),rx=0,source_speed=0,residual=0;
        for(int iteration=0;iteration<55;++iteration){
            auto past=lead.at(t-d);rx=U*d+current.shift-past.shift-D;source_speed=U+past.extra;
            residual=rx*rx+rho2-d*d;
            if(std::abs(residual)<=4e-14*(1+d*d)){break;}
            // F is strictly convex, so the sign on each side of its negative midpoint is known.
            bool short_root=initial<(U+current.extra)*D/(std::pow(U+current.extra,2)-1);
            if((short_root && residual>0)||(!short_root && residual<0))lo=d;else hi=d;
            double proposal=d-residual/(2*(rx*source_speed-d));
            d=(proposal>lo && proposal<hi)?proposal:(lo+hi)/2;
            if(iteration==54)throw std::runtime_error("simple root did not converge");
        }
        double weight=std::abs(1-source_speed*rx/d);
        audit.min_transmitter=std::min(audit.min_transmitter,weight);
        audit.max_root_defect=std::max(audit.max_root_defect,std::abs(std::sqrt(rx*rx+rho2)-d));
        ++audit.recent_roots;return {d,rx,weight};
    }
    State rhs(double t,const State& state){
        ++audit.rhs_calls;const auto& q=state.q; auto now=lead.at(t); double speed=U+now.extra;
        double D=-q[0],rho2=q[1]*q[1]+q[2]*q[2],z=lead.anchor+U*t+now.shift;
        double receiver_speed=speed+state.v[0];audit.min_forward_speed=std::min(audit.min_forward_speed,receiver_speed);
        if(D<=0||receiver_speed<=1||speed<1.999999999)throw std::runtime_error("forward exclusion fails");
        // Both old fixed sites lie on the x axis. Position the two receivers relative to each.
        Vec lead_old={},trailer_old={};
        for(int j=0;j<2;++j){
            double offset=j?lead.oldgap:0;double radiusL=z+offset;
            Vec vectorT={z+offset+q[0],q[1],q[2]};double radiusT=norm(vectorT);
            double minage=std::min(radiusL,radiusT)-t-(lead.coast+1);
            audit.min_old_age_margin=std::min(audit.min_old_age_margin,minage);
            if(minage<=0)throw std::runtime_error("stationary emission outside its past");
            double signL=j?-1:1,signT=-signL;
            lead_old[0]+=signL*scalar_row(radiusL);
            double factor=signT*spatial(radiusT);for(int k=0;k<3;++k)trailer_old[k]+=factor*vectorT[k];
            audit.old_roots+=2;
        }
        // Throughout the prescribed ramp both source x coordinates are below this conservative bound.
        double largest_ramp=-U*lead.coast+launch_gap+lead.oldgap+2;
        double ramp_margin=(U*t+now.shift+q[0])-largest_ramp-(t+lead.coast+1);
        audit.min_transition_margin=std::min(audit.min_transition_margin,ramp_margin);
        if(ramp_margin<=0)throw std::runtime_error("ramp front can reach a receiver");
        double A=speed*speed-1,disc=D*D-A*rho2;
        if(disc<=0)throw std::runtime_error("affine trial leaves cone");
        double mid=speed*D/A,max_age=D/(U-1),delta=std::sqrt(disc)/A;
        auto sq_equation=[&](double d){double rx=U*d+now.shift-lead.at(t-d).shift-D;return rx*rx+rho2-d*d;};
        if(sq_equation(mid)>=0||sq_equation(max_age)<-1e-12)throw std::runtime_error("root bracket lost");
        double accel_bound=2*lead.oldgap/std::pow(lead.anchor,3);
        double bound=2*(U*U-1-(D+max_age*lead.terminal)*accel_bound);
        audit.min_convexity=std::min(audit.min_convexity,bound);if(bound<=0)throw std::runtime_error("root convexity lost");
        for(int j=0;j<2;++j){
            auto row=recent(t,D,rho2,now,j?mid:0,j?max_age:mid,j?mid+delta:mid-delta);
            Vec displacement={row.rx,q[1],q[2]};double multiplier=-spatial(row.age)/row.weight;
            for(int k=0;k<3;++k)trailer_old[k]+=multiplier*displacement[k];
        }
        for(int k=0;k<3;++k)trailer_old[k]-=lead_old[k];
        return {state.v,trailer_old};
    }
};
State add_derivative(const State& state,const State& rate,double h){
    State v=state;for(int k=0;k<3;++k){v.q[k]+=h*rate.q[k];v.v[k]+=h*rate.v[k];}return v;
}
void step(Dynamics& dyn,double t,State& state,double h){
    auto a=dyn.rhs(t,state),b=dyn.rhs(t+h/2,add_derivative(state,a,h/2));
    auto c=dyn.rhs(t+h/2,add_derivative(state,b,h/2)),d=dyn.rhs(t+h,add_derivative(state,c,h));
    for(int k=0;k<3;++k){state.q[k]+=h*(a.q[k]+2*b.q[k]+2*c.q[k]+d.q[k])/6;
                          state.v[k]+=h*(a.v[k]+2*b.v[k]+2*c.v[k]+d.v[k])/6;}
}
double potential(double speed,double D,double rho){
    double A=speed*speed-1,root=std::sqrt(D*D-A*rho*rho);
    return g((speed*D+root)/A)-g((speed*D-root)/A);
}
struct Extrema {
    double minD=1e30,maxD=0,minrho=1e30,maxrho=0,minE=1e30,maxE=-1e30;
    double max_meridional=0,max_radial_speed=0,max_angular_error=0,max_sphere_error=0;
    void sample(const State& s,double speed,const Circle& c,double J){
        double D=-s.q[0],rho=std::hypot(s.q[1],s.q[2]);
        double rho_dot=(s.q[1]*s.v[1]+s.q[2]*s.v[2])/rho;
        double actualJ=s.q[1]*s.v[2]-s.q[2]*s.v[1];double E=norm_sq(s.v)/2+potential(speed,D,rho);
        minD=std::min(minD,D);maxD=std::max(maxD,D);minrho=std::min(minrho,rho);maxrho=std::max(maxrho,rho);
        minE=std::min(minE,E);maxE=std::max(maxE,E);
        max_meridional=std::max(max_meridional,std::hypot(D-c.D,rho-c.rho));
        max_radial_speed=std::max(max_radial_speed,std::hypot(s.v[0],rho_dot));
        max_angular_error=std::max(max_angular_error,std::abs(actualJ-J));
        double center=(c.D*c.D+c.rho*c.rho)/(2*c.D);
        max_sphere_error=std::max(max_sphere_error,std::abs(std::hypot(D-center,rho)-center));
    }
    void write(std::ostream& o) const{
        o<<"{\"gap\":["<<minD<<","<<maxD<<"],\"radius\":["<<minrho<<","<<maxrho<<"],\"energy\":["<<minE<<","<<maxE
         <<"],\"max_meridional_distance\":"<<max_meridional<<",\"max_meridional_speed\":"<<max_radial_speed
         <<",\"max_abs_J_defect\":"<<max_angular_error<<",\"max_sphere_distance\":"<<max_sphere_error<<"}";
    }
};
void known(const std::string& output){
    // Coincident stationary sites cancel self and partner separately. The current circle is then exact.
    Circle c=circle(U,2.7);Leader lead(32,0,.01,32.);Dynamics dyn{lead,c.D,{}};
    State state{{-c.D,c.rho,0},{0,0,c.rho*c.omega}};auto first=dyn.rhs(0,state);
    if(std::abs(first.v[0])>1e-13||std::abs(first.v[1]+c.rho*c.omega*c.omega)>1e-13)
        throw std::runtime_error("circular release acceleration mismatch");
    double exactJ=c.J,max_error=0;for(int i=0;i<3200;++i){double t=(i+1)*.01;step(dyn,i*.01,state,.01);
        Vec exact={-c.D,c.rho*std::cos(c.omega*t),c.rho*std::sin(c.omega*t)};
        Vec residual;for(int k=0;k<3;++k)residual[k]=state.q[k]-exact[k];max_error=std::max(max_error,norm(residual));}
    if(max_error>2e-9||dyn.audit.old_roots!=4*dyn.audit.rhs_calls||dyn.audit.recent_roots!=2*dyn.audit.rhs_calls)
        throw std::runtime_error("six-row circular control failed");
    // Independently check a noncancelling stationary row combination and two affine axial root ages.
    Leader other(8,1,.01,1);Dynamics raw{other,1,{}};State axial{{-1,0,0},{0,0,0}};
    auto aa=raw.rhs(0,axial);double expected=(scalar_row(17)-scalar_row(16))-(scalar_row(17)-scalar_row(18))
                        -scalar_row(1)+scalar_row(1./3)/3;
    if(std::abs(aa.v[0]-expected)>1e-13)throw std::runtime_error("independent axial row sum failed");
    std::ofstream o(output);o<<std::setprecision(17)<<"{\"control\":\"passed\",\"max_circle_error\":"<<max_error
      <<",\"J\":"<<exactJ<<",\"independent_axial_sum\":"<<expected<<",\"old_rows\":"<<dyn.audit.old_roots
      <<",\"recent_rows\":"<<dyn.audit.recent_roots<<"}\n";
}
int main(int argc,char** argv){
    try{
        if(argc==3&&std::string(argv[1])=="known"){known(argv[2]);return 0;}
        if(argc!=10)throw std::runtime_error("expected known output or run case coast s h end perturb oldgap-mode output");
        std::string name=argv[2];double length=std::stod(argv[3]),s=std::stod(argv[4]),h=std::stod(argv[5]);
        double end=std::stod(argv[6]),perturb=std::stod(argv[7]);bool cancel=std::string(argv[8])=="coincident";
        Circle c=circle(U,s);double initial_D=c.D+.3*perturb;Leader leader(length,cancel?0:initial_D,h,end);
        Dynamics dyn{leader,initial_D,{}};State state{{-initial_D,c.rho-.17*perturb,0},{.15*perturb,.22*perturb,c.rho*c.omega+.11*perturb}};
        double J=state.q[1]*state.v[2];Circle asymptotic=circle_at_J(leader.terminal,J);
        const auto n=static_cast<long long>(std::llround(end/h));Extrema all,late;
        double phase=0,prevangle=0;auto record=[&](long long i){double t=i*h;double angle=std::atan2(state.q[2],state.q[1]);
            phase+=std::remainder(angle-prevangle,2*std::acos(-1.));prevangle=angle;
            all.sample(state,U+leader.at(t).extra,asymptotic,J);if(i>=4*n/5)late.sample(state,U+leader.at(t).extra,asymptotic,J);};
        record(0);for(long long i=0;i<n;++i){step(dyn,i*h,state,h);record(i+1);}
        std::ofstream o(argv[9]);o<<std::setprecision(17)<<"{\"case\":\""<<name<<"\",\"coast\":"<<length<<",\"s\":"<<s<<",\"old_gap\":"<<leader.oldgap
          <<",\"h\":"<<h<<",\"end\":"<<end<<",\"J\":"<<J<<",\"U_infty\":"<<leader.terminal<<",\"turns\":"<<phase/(2*std::acos(-1.))
          <<",\"limiting_circle\":["<<asymptotic.D<<","<<asymptotic.rho<<"],\"all\":";all.write(o);o<<",\"late\":";late.write(o);
        const auto& a=dyn.audit;o<<",\"ledger\":{\"rhs_calls\":"<<a.rhs_calls<<",\"old_roots\":"<<a.old_roots<<",\"recent_roots\":"<<a.recent_roots
          <<",\"min_abs_transmitter\":"<<a.min_transmitter<<",\"max_root_defect\":"<<a.max_root_defect<<",\"min_ramp_margin\":"<<a.min_transition_margin
          <<",\"min_old_margin\":"<<a.min_old_age_margin<<",\"min_root_convexity\":"<<a.min_convexity<<",\"min_trailer_forward\":"<<a.min_forward_speed<<"}}\n";
        std::cout<<name<<" completed "<<n<<" steps\n";return 0;
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
