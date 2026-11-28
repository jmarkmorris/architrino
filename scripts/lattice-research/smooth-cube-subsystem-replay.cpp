// Research intervention on selected worldlines. The source history is retained
// for each selected label; sources outside the chosen block are removed.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <complex>
#include <numbers>
#include <sstream>
#include <map>
#include <set>

#include <boost/math/special_functions/bessel.hpp>
namespace cube_research {
#include "smooth-periodic-cube.cpp"
}
using namespace cube_research;

struct Data {
    std::vector<double> times;std::vector<Frame> frames;std::vector<int> signs;
    Frame at(double t) const{
        if(t==times.back())return frames.back();
        size_t i=std::upper_bound(times.begin(),times.end(),t)-times.begin()-1;
        if(i+1>=times.size())throw std::runtime_error("history too short");
        double h=times[i+1]-times[i];Frame z=frames[i];
        for(size_t j=0;j<z.size();j++)z[j]=eval(coefficients(frames[i][j],frames[i+1][j],h),h,(t-times[i])/h);
        return z;
    }
};
Data load(const std::string&path,const std::vector<int>&ids,double cut){
    Data d;std::ifstream in(path);std::string line;std::getline(in,line);std::map<int,int> map;
    for(size_t i=0;i<ids.size();i++)map[ids[i]]=i;
    d.signs.assign(ids.size(),0);double last=-1;size_t seen=0;
    while(std::getline(in,line)){
        std::replace(line.begin(),line.end(),',',' ');std::istringstream s(line);
        double t;int id,p;State site;s>>t>>id>>p;
        if(t>cut+1e-10)break;
        if(!map.count(id))continue;
        if(t!=last){if(last>=0&&seen!=ids.size())throw std::runtime_error("missing sample");d.times.push_back(t);d.frames.emplace_back(ids.size());seen=0;last=t;}
        if(!(s>>site.x.x>>site.x.y>>site.x.z>>site.v.x>>site.v.y>>site.v.z))throw std::runtime_error("bad sample");
        d.frames.back()[map[id]]=site;d.signs[map[id]]=p;++seen;
    }
    if(d.times.empty() || d.times.front()!=0 || std::abs(d.times.back()-cut)>1e-9 || seen!=ids.size())throw std::runtime_error("branch time needs a saved full frame");
    return d;
}
Frame openRates(Cube& c,double t,const Frame& trial){
    Frame result(trial.size());std::vector<Coeff> partial;double b=c.history.size()*c.h;
    if(t>b)for(size_t j=0;j<trial.size();j++){
        double vmax=c.spanBound(c.now[j],trial[j],t-b);if(vmax>=.997)throw Guard{vmax};
        partial.push_back(coefficients(c.now[j],trial[j],t-b));
    }
    for(size_t i=0;i<trial.size();i++){
        Vec x=trial[i].x;result[i].x=trial[i].v;
        for(size_t j=0;j<trial.size();j++)if(i!=j){
            Vec old=x-c.ancient[j].x,term;
            if(norm(old)>=t+c.coast)term=row(old);
            else if(norm(x-c.initial[j].x)>=t)term=c.affineRow(j,x,t);
            else term=c.solve(j,x,t,trial,partial);
            result[i].v=result[i].v+(c.signs[i]*c.signs[j])*term;
        }
    }
    return result;
}
void openAdvance(Cube& c){
    double h=c.h,t=c.history.size()*h;
    auto shift=[&](const Frame& k,double dt){Frame r=c.now;for(size_t i=0;i<r.size();i++){r[i].x=r[i].x+dt*k[i].x;r[i].v=r[i].v+dt*k[i].v;}return r;};
    auto a=openRates(c,t,c.now),b=openRates(c,t+h/2,shift(a,h/2)),z=openRates(c,t+h/2,shift(b,h/2)),d=openRates(c,t+h,shift(z,h));
    Frame next=c.now;std::vector<Coeff> span;
    for(size_t i=0;i<next.size();i++){
        next[i].x=next[i].x+(h/6)*(a[i].x+2*b[i].x+2*z[i].x+d[i].x);
        next[i].v=next[i].v+(h/6)*(a[i].v+2*b[i].v+2*z[i].v+d[i].v);
        auto v=c.spanBound(c.now[i],next[i],h);if(v>=c.guard)throw Guard{v};
        c.maxSpeed=std::max(c.maxSpeed,v);span.push_back(coefficients(c.now[i],next[i],h));
    }
    c.now=next;c.history.push_back(std::move(span));
}
void known(){
    Frame init={{{-.5,0,0},{}},{{.5,0,0},{}}};Cube c(4,.03125,0,init,{1,-1},.75);
    Frame f=openRates(c,0,init);double exact=1/(2*std::sqrt(2.));
    if(std::abs(f[0].v.x-exact)>1e-14||std::abs(f[1].v.x+exact)>1e-14)throw std::runtime_error("two-root signed calibration");
    Frame lone={{{.7,.2,-.3},{.2,-.1,.3}}};Cube free(4,.03125,0,lone,{1},.75);
    for(int k=0;k<64;k++)openAdvance(free);
    if(norm(free.now[0].x-(lone[0].x+2*lone[0].v))>1e-13)throw std::runtime_error("isolated ballistic path");
    Cube symmetric(4,.03125,24,{{{3,2,2},{}},{{1,2,2},{}}},{1,-1},.75);
    for(int k=0;k<64;k++)symmetric.advance();if(norm(symmetric.now[0].v)>1e-12)throw std::runtime_error("symmetric periodic motion");
    std::cout<<"Open signed binary acceleration, exact isolated ballistic path and balanced periodic output passed.\n";
}
int main(int argc,char**argv){
    if(argc==2 && std::string(argv[1])=="--controls"){known();return 0;}
    if(argc!=11){std::cerr<<"trajectory L coast h cut end output_dt ids open|periodic output.csv\n";return 2;}
    double L=std::stod(argv[2]),D=std::stod(argv[3]),h=std::stod(argv[4]),cut=std::stod(argv[5]),end=std::stod(argv[6]),stride=std::stod(argv[7]);
    std::string idList=argv[8];std::replace(idList.begin(),idList.end(),',',' ');std::istringstream input(idList);std::vector<int> ids;for(int j;input>>j;)ids.push_back(j);
    if(ids.empty()||std::set<int>(ids.begin(),ids.end()).size()!=ids.size())return 3;
    std::string mode=argv[9];bool field=mode.ends_with("-field");bool open=mode=="open"||mode=="open-field";if(!open&&mode!="periodic"&&mode!="periodic-field")return 3;
    auto data=load(argv[1],ids,field?end:cut);
    if(open){auto branch=data.at(cut);auto pos=branch[0].x;for(size_t j=1;j<ids.size();j++){
        auto diff=branch[j].x-pos;Vec shift{L*std::round(diff.x/L),L*std::round(diff.y/L),L*std::round(diff.z/L)};
        for(auto& f:data.frames)f[j].x=f[j].x-shift;
    }}
    const double cutoff=std::getenv("ARCHITRINO_SUBSYSTEM_CUTOFF")?std::stod(std::getenv("ARCHITRINO_SUBSYSTEM_CUTOFF")):32;
    Cube sim(L,h,open?0:cutoff,data.frames[0],data.signs,D);
    int steps=std::lround(cut/h),last=std::lround(end/h),sample=std::max(1,int(std::lround(stride/h)));
    if(std::abs(steps*h-cut)>1e-10||last<steps)return 3;
    auto addPrescribed=[&](const Frame& next){
        std::vector<Coeff> spans;
        for(size_t j=0;j<ids.size();j++){
            double limit=sim.spanBound(sim.now[j],next[j],h);if(limit>=1)throw std::runtime_error("supplied history ceases to be subwake");
            spans.push_back(coefficients(sim.now[j],next[j],h));
        }
        sim.history.push_back(spans);sim.now=next;
    };
    for(int k=0;k<steps;k++)addPrescribed(data.at((k+1)*h));
    std::ofstream out(argv[10]);out<<std::setprecision(16)<<"t,site,p,x,y,z,vx,vy,vz,ax,ay,az\n";
    for(int k=steps;k<=last;k++){
        if((k-steps)%sample==0||k==last){auto r=open?openRates(sim,k*h,sim.now):sim.rates(k*h,sim.now);
            for(size_t j=0;j<ids.size();j++){auto s=sim.now[j];auto a=r[j].v;out<<k*h<<','<<ids[j]<<','<<sim.signs[j]<<','<<s.x.x<<','<<s.x.y<<','<<s.x.z<<','<<s.v.x<<','<<s.v.y<<','<<s.v.z<<','<<a.x<<','<<a.y<<','<<a.z<<'\n';}}
        if(k==last)break;
        try{if(field)addPrescribed(data.at((k+1)*h));else if(open)openAdvance(sim);else sim.advance();}catch(const Guard& g){std::cout<<"speed guard t="<<k*h<<" attempted="<<g.speed<<"\n";return 0;}
    }
    std::cout<<"reached "<<end<<"\n";
}
