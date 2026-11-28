// Reduced translating-pair period and transverse variational equation.
// This is a research comparison, with c_f=K=ell=1 throughout.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>

using Matrix=std::array<double,5>; // Two transverse columns and elapsed time.
const double pi=std::acos(-1.0);
struct Orbit {
    double u,w,z,deq,emin,energy,low,high,amp,mid,kx,ky,relmax;
    Orbit(double speed,double fraction):u(speed),w(speed-1),z(speed+1) {
        if(!(u>1 && fraction>0 && fraction<1)) throw std::runtime_error("open cone parameters required");
        const double a=std::cbrt(w*w),b=std::cbrt(z*z);
        deq=std::sqrt(a*b*(a+b));emin=potential(deq);
        const double available=std::min(-emin,.5*w*w);
        energy=emin+fraction*available;
        relmax=std::sqrt(2*fraction*available);
        const double rw=std::hypot(w,deq),rz=std::hypot(z,deq);
        const double common=w/(rw*rw*rw);
        kx=3*deq*deq*common*(1/(rw*rw)-1/(rz*rz));
        ky=transverse(deq);
        double far=deq*2;
        while(potential(far)<energy) far*=2;
        low=root(0,deq,false);high=root(deq,far,true);
        amp=(high-low)/2;mid=(high+low)/2;
    }
    double potential(double d) const {
        return w/std::hypot(w,d)-z/std::hypot(z,d);
    }
    double force(double d) const {
        const double a=std::hypot(w,d),b=std::hypot(z,d);
        return d*(w/(a*a*a)-z/(b*b*b));
    }
    double transverse(double d) const {
        const double a=std::hypot(w,d),b=std::hypot(z,d);
        return w*w/(a*a*a)+z*z/(b*b*b);
    }
    double root(double l,double r,bool up) const {
        for(int i=0;i<75;++i) {
            const double m=(l+r)/2;
            if((potential(m)<energy)==up) l=m;
            else r=m;
        }
        return (l+r)/2;
    }
    std::array<double,2> weights(double theta) const {
        // Divide the turning-point energy difference by d²-d_endpoint²
        // analytically. The half-angle cancellation remains regular at each turn.
        const double c=std::cos(theta),d=mid-amp*c;
        const bool nearLow=c>=0;
        const double endpoint=nearLow?low:high;
        const double rw=std::hypot(w,d),ew=std::hypot(w,endpoint);
        const double rz=std::hypot(z,d),ez=std::hypot(z,endpoint);
        const double divided=w/(rw*ew*(rw+ew))-z/(rz*ez*(rz+ez));
        const double halfAngle=nearLow?std::cos(theta/2):std::sin(theta/2);
        const double dt=std::sqrt(amp)*halfAngle/std::sqrt((nearLow?1:-1)*(d+endpoint)*divided);
        return {dt,transverse(d)};
    }
    Matrix rhs(double theta,const Matrix& phi) const {
        const auto [dt,k]=weights(theta);
        return {dt*phi[1],-dt*k*phi[0],dt*phi[3],-dt*k*phi[2],dt};
    }
};
template<class F> Matrix integrate(F rhs,double end,int n) {
    Matrix x{1,0,0,1,0};
    const double h=end/n;
    const auto shift=[](Matrix x,const Matrix& k,double h) {
        for(size_t j=0;j<x.size();++j) x[j]+=h*k[j];
        return x;
    };
    for(int i=0;i<n;++i) {
        double theta=i*h;
        auto a=rhs(theta,x), b=rhs(theta+h/2,shift(x,a,h/2));
        auto c=rhs(theta+h/2,shift(x,b,h/2)), d=rhs(theta+h,shift(x,c,h));
        for(size_t j=0;j<x.size();++j) x[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6;
    }
    return x;
}
void check(const char* name,double error,double bound) {
    std::cout<<name<<','<<error<<','<<bound<<'\n';
    if(!(std::abs(error)<=bound)) throw std::runtime_error(name);
}
void one(double speed,double fraction,int n) {
    Orbit o(speed,fraction);
    auto half=integrate([&](double theta,const Matrix& m){return o.rhs(theta,m);},pi,n);
    const double det=half[0]*half[3]-half[1]*half[2];
    // The return half reverses a symmetric time-dependent stiffness.
    const double trace=2*(half[0]*half[3]+half[1]*half[2])/det;
    std::cout<<speed<<','<<fraction<<','<<n<<','<<o.deq<<','<<o.low<<','<<o.high<<','<<o.relmax<<','
      <<o.emin<<','<<o.energy<<','<<o.kx<<','<<o.ky<<','<<2*half[4]<<','<<trace<<','<<det-1<<'\n';
}
int main(int argc,char** argv) {
    std::cout<<std::setprecision(16);
    if(argc==2 && std::string(argv[1])=="--controls") {
        Orbit o(2,.3);
        check("equilibrium analytic equality",o.force(o.deq),1e-14);
        check("low turning energy",o.potential(o.low)-o.energy,4e-15);
        check("high turning energy",o.potential(o.high)-o.energy,4e-15);
        check("low-turn time limit",o.weights(0)[0]-std::sqrt(o.amp/o.force(o.low)),5e-14);
        check("high-turn time limit",o.weights(pi)[0]-std::sqrt(-o.amp/o.force(o.high)),5e-14);
        double frequency=.73,end=2.3;
        auto exact=integrate([&](double,const Matrix& p){return Matrix{p[1],-frequency*frequency*p[0],
                             p[3],-frequency*frequency*p[2],1};},end,1024);
        check("constant Hill fundamental",exact[0]-std::cos(frequency*end),1e-12);
        double det=exact[0]*exact[3]-exact[1]*exact[2];
        double trace=2*(exact[0]*exact[3]+exact[1]*exact[2])/det;
        check("time-reflected monodromy",trace-2*std::cos(2*frequency*end),5e-12);
        return 0;
    }
    if(argc==5 && std::string(argv[1])=="--row") {
        double speed=std::stod(argv[2]);int fractions=std::stoi(argv[3]),n=std::stoi(argv[4]);
        for(int i=1;i<=fractions;++i) one(speed,(double)i/(fractions+1),n);
        return 0;
    }
    if(argc!=4) {std::cerr<<"usage: floquet U energy_fraction half_steps\n";return 2;}
    one(std::stod(argv[1]),std::stod(argv[2]),std::stoi(argv[3]));
}
