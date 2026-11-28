// Research approximation to the time integral of the sharp reception law.
// On each affine source/receiver segment pair, split at all simple-root births,
// deaths and source endpoints. Integrate the inverse-square-root fold by a
// change of reception-time variable; no finite wake width or cap is introduced.
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <complex>
#include <exception>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numbers>
#include <sstream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
#include <boost/math/special_functions/bessel.hpp>
namespace prior {
#include "smooth-periodic-cube.cpp"
}
using prior::Vec;
using prior::Frame;
using prior::dot;
using prior::norm;
constexpr double pi_value=std::numbers::pi;

// Roots of A*x^2+2*B*x+C; fma reduces cancellation for adjacent branches.
struct Roots {int count=0;std::array<double,2> x{};};
static Roots roots(double a,double b,double c){
    if(a==0)return b==0?Roots{}:Roots{1,{-c/(2*b),0}};
    double disc=std::fma(-a,c,b*b);
    if(disc<0)return {};
    if(disc==0)return {1,{-b/a,0}};
    double q=-b-std::copysign(std::sqrt(disc),b);
    return {2,{q/a,c/q}};
}
struct Breaks{
    std::array<double,12> times{};
    int size=0;
    double width;
    explicit Breaks(double h):width(h){times[size++]=0;times[size++]=h;}
    void add(double t){if(t>0 && t<width)times[size++]=t;}
    void quadratic(double a,double b,double c){
        Roots r=roots(a,b,c);
        for(int i=0;i<r.count;i++)add(r.x[i]);
    }
    void sphere(Vec d,Vec vr,double age){
        quadratic(dot(vr,vr)-1,dot(d,vr)-age,dot(d,d)-age*age);
    }
};

struct Quad{double u,w;};
static std::vector<Quad> quadrature(int n){
    std::vector<Quad> nodes;
    // Gauss-Legendre in z, t=a+(b-a) sin^2(pi*z/2).
    for(int i=0;i<n;i++){
        double x=std::cos(pi_value*(i+.75)/(n+.5)),derivative=0;
        for(int iter=0;iter<16;iter++){
            double p=1,q=0;
            for(int k=1;k<=n;k++){double old=q;q=p;p=((2*k-1)*x*q-(k-1)*old)/k;}
            derivative=n*(x*p-q)/(x*x-1);
            double next=x-p/derivative;
            if(std::abs(next-x)<2e-16)break;
            x=next;
        }
        double z=(x+1)/2;
        double w=1/((1-x*x)*derivative*derivative);
        nodes.push_back({std::pow(std::sin(pi_value*z/2),2),w*pi_value/2*std::sin(pi_value*z)});
    }
    return nodes;
}
struct SlabPair{
    Vec d,vr,vs; // receiver minus extrapolated source at start of receiver slab
    double oldAge,youngAge; // reception start minus source start and end
    Vec wave(double u,double evaluatedDisc=std::numeric_limits<double>::quiet_NaN())const{
        Vec du=d+u*(vr-vs);
        double b=dot(du,vs),k=dot(vs,vs)-1,c=dot(du,du);
        double disc=std::isnan(evaluatedDisc)?std::fma(-k,c,b*b):evaluatedDisc;
        if(disc<=0)return {};
        double gap=std::sqrt(disc);
        double q=-b-std::copysign(gap,b);
        Roots r=k==0?roots(k,b,c):Roots{2,{q/k,c/q}};Vec a{};
        for(int i=0;i<r.count;i++){
            double age=r.x[i];
            if(!(age>0 && age>youngAge+u && age<=oldAge+u))continue;
            Vec chord=du+age*vs;
            double jac=std::sqrt(disc)/age;
            a=a+(1/((1+age*age)*std::sqrt(1+age*age)*jac))*chord;
        }
        return a;
    }
    Vec integrate(double h,const std::vector<Quad>& nodes)const{
        Vec relative=vr-vs;
        double k=dot(vs,vs)-1,b=dot(d,vs),slope=dot(relative,vs);
        double a=slope*slope-k*dot(relative,relative),b1=b*slope-k*dot(d,relative);
        Breaks split(h);
        double c=std::fma(-k,dot(d,d),b*b);
        Roots cone=roots(a,b1,c);
        auto eligibleTangent=[&](double u){
            if(k<=0)return false;
            double age=-(b+u*slope)/k;
            return age>0 && age>youngAge+u && age<=oldAge+u;
        };
        if(a>0 && cone.count==1 && cone.x[0]>=0 && cone.x[0]<=h && eligibleTangent(cone.x[0]))
            throw std::runtime_error("nonintegrable tangential contact on affine trial");
        for(int i=0;i<cone.count;i++)split.add(cone.x[i]);
        // Reconstruct the discriminant from its *same* slab roots in the
        // transformed integral. Direct subtraction at a near-fold Gauss node
        // loses relative accuracy precisely where the row is largest.
        auto discriminant=[&](double u){
            if(a!=0 && cone.count==2)return a*(u-cone.x[0])*(u-cone.x[1]);
            if(a==0 && cone.count==1)return 2*b1*(u-cone.x[0]);
            return std::fma(std::fma(a,u,2*b1),u,c);
        };
        if(a!=0)split.add(-b1/a); // resolve interior near-tangencies
        split.sphere(d+oldAge*vs,vr,oldAge);
        split.sphere(d+youngAge*vs,vr,youngAge);
        std::sort(split.times.begin(),split.times.begin()+split.size);
        Vec integral{};
        for(int j=1;j<split.size;j++){
            double top=split.times[j],bottom=split.times[j-1],span=top-bottom;
            if(span<=0)continue;
            double midpoint=(bottom+top)/2;
            if(a==0 && b1==0 && c==0 && eligibleTangent(midpoint))
                throw std::runtime_error("persistent singular ray on affine trial");
            Vec sample=wave(midpoint,discriminant(midpoint));
            if(dot(sample,sample)==0)continue;
            for(auto q:nodes){
                double u=bottom+q.u*span;
                integral=integral+(span*q.w)*wave(u,discriminant(u));
            }
        }
        return integral;
    }
};

// The rest-history row in the stationary sum is replaced only after its
// own first new emission sphere reaches the receiver.
static Vec removed(Vec d,Vec vr,double t,double h,const std::vector<Quad>& nodes){
    Breaks split(h);split.sphere(d,vr,t);
    std::sort(split.times.begin(),split.times.begin()+split.size);
    Vec total{};
    for(int j=1;j<split.size;j++){
        double a=split.times[j-1],w=split.times[j]-a,u=a+w/2;
        if(w<=0 || norm(d+u*vr)>=t+u)continue;
        for(auto q:nodes){
            Vec r=d+(a+w*q.u)*vr;
            double f=1+dot(r,r);
            total=total+(w*q.w/(f*std::sqrt(f)))*r;
        }
    }
    return total;
}

struct Segment{Vec mid,v;double reach;};
using Segments=std::vector<Segment>;
template<class F> static void imageSum(Vec d,double radius,double L,F consider){
    // Enumerate all periodic images of a midpoint ball, including returning self wakes.
    double x0=std::nearbyint(d.x/L)*L,y0=std::nearbyint(d.y/L)*L,z0=std::nearbyint(d.z/L)*L;
    d=d-Vec{x0,y0,z0};
    if(radius<L/2){
        if(dot(d,d)<=radius*radius)consider(d);
        return;
    }
    for(int nx=std::ceil((d.x-radius)/L);nx<=std::floor((d.x+radius)/L);nx++)
    for(int ny=std::ceil((d.y-radius)/L);ny<=std::floor((d.y+radius)/L);ny++)
    for(int nz=std::ceil((d.z-radius)/L);nz<=std::floor((d.z+radius)/L);nz++){
        Vec r=d-L*Vec{double(nx),double(ny),double(nz)};
        if(dot(r,r)<=radius*radius)consider(r);
    }
}
#include "smooth-cube-fast-image-range.hpp"

// A sphere endpoint cannot change its inclusion on this slab if its squared
// residual at the midpoint exceeds the bound on its change to either side.
static bool nearFront(Vec mid,Vec velocity,double age,double half){
    double delta=half*(2*std::abs(dot(mid,velocity)-age)+half*std::abs(dot(velocity,velocity)-1));
    return std::abs(dot(mid,mid)-age*age)<=delta+2e-15;
}

static Vec coastImpulse(Vec receiver,Vec vr,const prior::State& src,double t,double h,
                         double L,double D,const std::vector<Quad>& nodes){
    double half=h*.5, tm=t+half;
    Vec vs=src.v, rel=vr-vs, base=(receiver-src.x)-t*vs;
    Vec mc=base+half*rel;
    Ages ages{t,t+h+D};
    Vec margin{half*std::abs(rel.x),half*std::abs(rel.y),half*std::abs(rel.z)};
    auto xs=images(mc.x,vs.x,ages,L,margin.x);
    Vec out{};
    double k=dot(vs,vs)-1, alpha=dot(rel,vs);
    double quad=alpha*alpha-k*dot(rel,rel);
    for(int i=xs.first;i<=xs.last;i++){
        Ages x=ages; double dx=mc.x-L*i;
        clip(dx,vs.x,x,margin.x); if(x.hi<x.lo)continue;
        auto ys=images(mc.y,vs.y,x,L,margin.y);
        for(int j=ys.first;j<=ys.last;j++){
            Ages y=x; double dy=mc.y-L*j;
            clip(dy,vs.y,y,margin.y); if(y.hi<y.lo)continue;
            auto zs=images(mc.z,vs.z,y,L,margin.z);
            for(int m=zs.first;m<=zs.last;m++){
                Vec d{dx,dy,mc.z-m*L};
                Vec start=d-half*rel,anchor=d+(tm+D)*vs;
                double old2=dot(anchor,anchor), age=tm+D;
                bool join=nearFront(anchor,vr,age,half);
                if(join)out=out-removed(anchor-half*vr,vr,t+D,h,nodes);
                else if(old2<age*age)out=out-(h/((1+old2)*std::sqrt(1+old2)))*anchor;
                double b=dot(d,vs), disc=std::fma(-k,dot(d,d),b*b);
                double excursion=half*(2*std::abs(b*alpha-k*dot(d,rel))+half*std::abs(quad))+2e-15;
                if(disc < -excursion)continue;
                SlabPair pair{start,vr,vs,t+D,t};
                // Smooth well-separated branches use midpoint time quadrature.
                // All possible folds, close branches and endpoint transitions
                // go through the full root-partitioned integral.
                if(disc>200*excursion && !join && !nearFront(d+tm*vs,vr,tm,half))
                    out=out+h*pair.wave(half);
                else
                    out=out+pair.integrate(h,nodes);
            }
        }
    }
    return out;
}

struct Experiment{
    Frame now,initial;std::vector<int> signs;
    double h,L,coast;
    prior::StaticField frozen;
    std::vector<Segments> spans;
    std::vector<Quad> nodes;
    int threads;
    Experiment(Frame z,std::vector<int> p,double side,double dt,int q,int workers,double D):
        now(z),initial(z),signs(p),h(dt),L(side),coast(D),frozen(side,120,prior::Cube::restAnchors(z,D),p),nodes(quadrature(q)),threads(workers){}
    Vec impulse(int i,Vec vr)const{
        int step=int(spans.size())-1;
        double t=step*h,spanR=h/2*norm(vr);
        Vec xr=now[i].x,mid=xr+(h/2)*vr;
        Vec total=(signs[i]*h)*frozen(mid);
        for(int j=0;j<int(now.size());j++){
            int pol=signs[i]*signs[j];
            if(coast>0){
                total=total+pol*coastImpulse(xr,vr,initial[j],t,h,L,coast,nodes);
                continue;
            }
            imageSum(mid-initial[j].x,t+h+spanR,L,[&](Vec diff){
                total=total-pol*removed(diff-(h/2)*vr,vr,t,h,nodes);
            });
        }
        for(int k=0;k<=step;k++){
            double old=(step-k)*h,young=old-h;
            for(size_t j=0;j<now.size();j++){
                const auto&s=spans[k][j];
                Vec diff=mid-s.mid;
                imageSum(diff,old+h+spanR+s.reach,L,[&](Vec delta){
                    Vec d=delta-(h/2)*vr-(old-h/2)*s.v;
                    // A constant-velocity segment cannot receive its own emissions
                    // along the same central segment unless its speed is exactly one.
                    if(k==step && size_t(i)==j && dot(delta,delta)==0){
                        if(dot(s.v,s.v)==1)throw std::runtime_error("affine self segment lies at field speed");
                        return;
                    }
                    SlabPair pair{d,vr,s.v,old,young};
                    total=total+(signs[i]*signs[j])*pair.integrate(h,nodes);
                });
            }
        }
        return total;
    }
    double advance(){
        std::vector<Vec> velocity,delta(now.size());
        for(const auto& state:now)velocity.push_back(state.v);
        spans.emplace_back(now.size());
        for(int iter=0;iter<30;iter++){
            for(size_t j=0;j<now.size();j++)spans.back()[j]={now[j].x+(h/2)*velocity[j],velocity[j],h/2*norm(velocity[j])};
            std::atomic<size_t> next{};std::vector<std::thread> workers;
            std::vector<std::exception_ptr> failures(threads);
            for(int w=0;w<threads;w++)workers.emplace_back([&,w]{
                try {
                    for(size_t i;(i=next.fetch_add(1))<now.size();)delta[i]=impulse(int(i),velocity[i]);
                } catch(...) {failures[w]=std::current_exception();}
            });
            for(auto& worker:workers)worker.join();
            for(auto& failure:failures)if(failure)std::rethrow_exception(failure);
            double error=0;
            for(size_t j=0;j<now.size();j++){
                Vec target=now[j].v+.5*delta[j];
                error=std::max(error,norm(target-velocity[j]));
                if(!std::isfinite(norm(target)))throw std::runtime_error("nonfinite velocity");
            }
            if(error<(coast>0?2e-8:2e-10)){
                for(size_t j=0;j<now.size();j++){
                    now[j].x=now[j].x+h*velocity[j];now[j].v=now[j].v+delta[j];
                }
                return error;
            }
            if(iter>=16)std::cerr<<"iteration "<<iter<<" residual "<<error<<std::endl;
            for(size_t j=0;j<now.size();j++){
                Vec target=now[j].v+.5*delta[j];
                velocity[j]=iter<8?target:.5*(target+velocity[j]);
            }
        }
        spans.pop_back();
        throw std::runtime_error("self-consistent step iteration failed");
    }
};
int main(int argc,char**argv) try {
    if(argc==2 && std::string(argv[1])=="--control"){
        // Stationary receiver at (0,1/5,0). Integrate in emitter time by hand,
        // independently of receiver-time fold quadrature and its root weights.
        double t0=.16,t1=.19,y=.2,speed=2;
        SlabPair pair{{-speed*t0,y,0},{},{speed,0,0},t0+1,t0};
        double disc=std::sqrt(t1*t1+(speed*speed-1)*(t1*t1-y*y));
        double left=(-t1-disc)/3,right=(-t1+disc)/3;
        auto primitive=[&](double s){
            double q=1+y*y,r=std::sqrt(q+speed*speed*s*s);
            return Vec{1/(speed*r),y*s/(q*r),0};
        };
        Vec exact=primitive(right)-primitive(left);
        Vec got=pair.integrate(t1-t0,quadrature(12));
        std::cout<<std::setprecision(15)<<"single crossing analytic impulse error "<<norm(got-exact)<<" impulse "<<norm(exact)<<'\n';
        if(norm(got-exact)>2e-10)throw std::runtime_error("analytic fold impulse failed");
        Vec coast=coastImpulse({0,y,0},{},{{0,0,0},{speed,0,0}},t0,t1-t0,20.,1.,quadrature(12));
        // At t0 the receiver is fixed, the old source anchor is 2 units away,
        // and every other image is outside the entire finite coast.
        if(norm(coast-exact)>2e-10)throw std::runtime_error("coast enumeration lost the fold");
        // This shorter coast ends before the parabola's minimum emission age.
        Vec none=coastImpulse({0,y,0},{},{{0,0,0},{speed,0,0}},.0,.001,20.,.01,quadrature(8));
        if(norm(none)>1e-15)throw std::runtime_error("coast admitted unsupported rows");
        std::cout<<"Wrapped coasting calculation versus analytic crossing error "<<norm(coast-exact)<<'\n';
        return 0;
    }
    if(argc!=8 && argc!=9)throw std::runtime_error("initial.csv side h steps quadrature threads output.csv [coast]");
    std::ifstream in(argv[1]);std::string line;std::getline(in,line);Frame z;std::vector<int> p;
    while(std::getline(in,line)){
        std::replace(line.begin(),line.end(),',',' ');std::istringstream s(line);int sign;Vec x,v;
        if(!(s>>sign>>x.x>>x.y>>x.z>>v.x>>v.y>>v.z)||std::abs(sign)!=1)throw std::runtime_error("bad launch");
        z.push_back({x,v});p.push_back(sign);
    }
    int sum=0;for(int sign:p)sum+=sign;
    if(z.empty() || sum)throw std::runtime_error("need neutral launch");
    double L=std::stod(argv[2]),h=std::stod(argv[3]);
    int steps=std::stoi(argv[4]),q=std::stoi(argv[5]),threads=std::stoi(argv[6]);
    if(h<=0||L<=0||steps<1||q<2||threads<1)throw std::runtime_error("invalid configuration");
    double coast=argc==9?std::stod(argv[8]):0;
    if(coast<0)throw std::runtime_error("negative coast duration");
    Experiment sim(z,p,L,h,q,threads,coast);std::ofstream out(argv[7]);
    if(!out)throw std::runtime_error("cannot open output");
    out<<std::setprecision(17)<<"t,site,p,x,y,z,vx,vy,vz\n";
    for(int k=0;k<=steps;k++){
        for(size_t j=0;j<z.size();j++){
            auto [x,v]=sim.now[j];
            out<<k*h<<','<<j<<','<<p[j]<<','<<x.x<<','<<x.y<<','<<x.z<<','<<v.x<<','<<v.y<<','<<v.z<<'\n';
        }
        out.flush();if(k==steps)break;
        double residual=sim.advance();
        std::cerr<<"step "<<k+1<<" of "<<steps<<" midpoint residual "<<residual<<std::endl;
    }
} catch(const std::exception& e){
    std::cerr<<e.what()<<std::endl;return 2;
}
