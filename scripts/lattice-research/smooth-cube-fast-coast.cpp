// Finite affine prehistory and whole-past rest in the periodic smooth-reception cube.
// Evaluates all positive-age affine emissions before release. A postrelease prefix
// using this field requires a separate exclusion of new emissions and folds.
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <complex>
#include <cstdlib>
#include <exception>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numbers>
#include <sstream>
#include <stdexcept>
#include <thread>
#include <vector>
#include <boost/math/special_functions/bessel.hpp>
namespace periodic {
#include "smooth-periodic-cube.cpp"
}
using periodic::Vec;
using periodic::Frame;
using periodic::dot;
using periodic::norm;

struct Census {
    Vec acceleration{};
    long long roots=0, negativeJ=0, doubles=0, self=0, removedRest=0;
    double minJ=std::numeric_limits<double>::infinity(), maxRow=0;
};

static void accumulate(Vec d,Vec v,double lo,double hi,int sign,bool self,Census& result){
    // d is receiver minus image of the affine line extrapolated to reception time.
    const double k=dot(v,v)-1, b=dot(d,v), d2=dot(d,d);
    if(k<0)throw std::runtime_error("supplied velocity below field speed");
    if(b>=0 || d2==0)return; // At exactly field speed, a co-moving on-line
    // coincidence can be a continuum, and is rejected in the input policy below.
    const double disc=std::fma(-k,d2,b*b);
    if(disc<0)return;
    const double gap=std::sqrt(disc);
    const double ages[]={d2/(-b+gap),k>0?(-b+gap)/k:INFINITY};
    int hits=0;
    for(double age:ages){
        if(!(lo<age && age<=hi))continue;
        if(gap==0)throw std::runtime_error("non-simple reception in prehistory");
        Vec r=d+age*v;
        double jac=gap/age;
        double factor=1/(jac*(1+age*age)*std::sqrt(1+age*age));
        result.acceleration=result.acceleration+(sign*factor)*r;
        ++hits; ++result.roots;
        result.negativeJ+=b+k*age>0;
        result.self+=self;
        result.minJ=std::min(jac,result.minJ);
        result.maxRow=std::max(factor*age,result.maxRow);
    }
    result.doubles+=hits==2;
}

#include "smooth-cube-fast-image-range.hpp"

struct Problem{
    Frame release;
    std::vector<int> signs;
    double L,D;
    periodic::StaticField ancient;
    Problem(Frame z,std::vector<int> p,double side,double duration):
        release(z),signs(p),L(side),D(duration),ancient(L,120,periodic::Cube::restAnchors(z,D),p){}
    Census field(int i,double t,Vec receiver) const{
        Census out;
        out.acceleration=signs[i]*ancient(receiver);
        Ages all{t,t+D};
        for(size_t j=0;j<release.size();++j){
            Vec v=release[j].v;
            Vec base=(receiver-release[j].x)-t*v;
            auto ix=images(base.x,v.x,all,L);
            int polarity=signs[j]*signs[i];
            for(int nx=ix.first;nx<=ix.last;++nx){
                double dx=base.x-nx*L;
                Ages ax=all;
                clip(dx,v.x,ax);
                if(ax.hi<ax.lo)continue;
                auto iy=images(base.y,v.y,ax,L);
                for(int ny=iy.first;ny<=iy.last;++ny){
                    double dy=base.y-ny*L;
                    Ages ay=ax;
                    clip(dy,v.y,ay);
                    if(ay.hi<ay.lo)continue;
                    auto iz=images(base.z,v.z,ay,L);
                    for(int nz=iz.first;nz<=iz.last;++nz){
                        Vec d{dx,dy,base.z-nz*L};
                        Vec old=d+all.hi*v;
                        double r2=dot(old,old);
                        if(r2<=all.hi*all.hi){
                            out.acceleration=out.acceleration-(polarity/((1+r2)*std::sqrt(1+r2)))*old;
                            ++out.removedRest;
                        }
                        accumulate(d,v,all.lo,all.hi,polarity,size_t(i)==j,out);
                    }
                }
            }
        }
        return out;
    }
};

int main(int argc,char**argv) try {
    if(argc==2 && std::string(argv[1])=="--control"){
        // Speed three, separation one. The two emissions have ages 1/4 and 1/2,
        // opposite arrival directions, and absolute Jacobians four and two.
        Census c;
        accumulate({-1,0,0},{3,0,0},0,.75,1,false,c);
        double expected=.5/(2*std::pow(1.25,1.5))-.25/(4*std::pow(1.0625,1.5));
        if(c.roots!=2 || c.negativeJ!=1 || c.doubles!=1 || std::abs(c.acceleration.x-expected)>1e-14)
            throw std::runtime_error("two-arrival failure");
        Census empty;
        accumulate({1,0,0},{3,0,0},0,.75,1,false,empty);
        if(empty.roots)throw std::runtime_error("forward noncausal row");
        std::cout<<"Axial two-arrival, reversed-J weight, and ahead-of-source zero controls passed\n";
        return 0;
    }
    if(argc!=6 && argc!=9)throw std::runtime_error("initial.csv L coast output.csv threads [receiver prefix-time steps]");
    Frame z;std::vector<int> signs;std::string line;std::ifstream input(argv[1]);
    std::getline(input,line);
    while(std::getline(input,line)){
        std::replace(line.begin(),line.end(),',',' ');std::istringstream parse(line);
        Vec x,v;int p;
        if(!(parse>>p>>x.x>>x.y>>x.z>>v.x>>v.y>>v.z)||std::abs(p)!=1||!(dot(v,v)>1))
            throw std::runtime_error("expected finite strictly superwake sampled launch");
        z.push_back({x,v});signs.push_back(p);
    }
    int net=0;for(int p:signs)net+=p;
    if(z.empty()||net)throw std::runtime_error("expected neutral nonempty launch");
    Problem problem(z,signs,std::stod(argv[2]),std::stod(argv[3]));
    std::ofstream out(argv[4]);out<<std::setprecision(17);
    if(!out)throw std::runtime_error("cannot create output");
    if(argc==9){
        int i=std::stoi(argv[6]),steps=std::stoi(argv[8]);
        if(i<0||size_t(i)>=z.size()||steps<1)throw std::runtime_error("invalid selected prefix");
        double h=std::stod(argv[7])/steps;
        // Integrate changes relative to free motion so a sub-ulp curvature
        // in position does not disappear when reporting this short prefix.
        Vec dx{},dv{};
        out<<"time,dx,dy,dz,dvx,dvy,dvz,ax,ay,az,roots,minJ\n";
        for(int k=0;k<=steps;k++){
            double t=k*h;
            Vec x=z[i].x+t*z[i].v+dx;
            Census start=problem.field(i,t,x);
            out<<t<<','<<dx.x<<','<<dx.y<<','<<dx.z<<','<<dv.x<<','<<dv.y<<','<<dv.z<<','<<start.acceleration.x<<','<<start.acceleration.y<<','<<start.acceleration.z<<','<<start.roots<<','<<start.minJ<<'\n';
            if(k==steps)break;
            Vec midx=z[i].x+(t+h/2)*z[i].v+dx+(h/2)*dv+(h*h/8)*start.acceleration;
            Vec mida=problem.field(i,t+h/2,midx).acceleration;
            dx=dx+h*dv+(h*h/2)*start.acceleration; dv=dv+h*mida;
        }
    }else{
        int threads=std::stoi(argv[5]);
        if(threads<1)throw std::runtime_error("positive thread count required");
        std::vector<Census> results(z.size());std::atomic<size_t> next{};std::vector<std::thread> workers;
        std::vector<std::exception_ptr> failures(threads);
        for(int thread=0;thread<threads;thread++)workers.emplace_back([&,thread]{
            try {
            for(size_t i;(i=next.fetch_add(1))<z.size();){
                results[i]=problem.field(i,0,z[i].x);
                if(i%128==0)std::cerr<<"receiver "<<i<<" / "<<z.size()<<std::endl;
            }
            } catch(...) {failures[thread]=std::current_exception();}
        });
        for(auto& worker:workers)worker.join();
        for(auto& failure:failures)if(failure)std::rethrow_exception(failure);
        out<<"id,ax,ay,az,roots,negativeJ,doubleImages,selfMoving,removedRest,minJ,maxRow\n";
        for(size_t i=0;i<z.size();i++){
            const auto&r=results[i];Vec a=r.acceleration;
            out<<i<<','<<a.x<<','<<a.y<<','<<a.z<<','<<r.roots<<','<<r.negativeJ<<','<<r.doubles<<','<<r.self<<','<<r.removedRest<<','<<r.minJ<<','<<r.maxRow<<'\n';
        }
    }
} catch(const std::exception& e){
    std::cerr<<e.what()<<std::endl;return 2;
}
