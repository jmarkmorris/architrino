// Independent direct-summation residual for a supplied whole-periodic FCC waveform.
// The spatial Gaussian acts on the actual retarded age, never on the anchor distance.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

struct Sample { double z,v,acc; };
struct Wave {
    double omega,period,dt,amp=0,speed=0;
    std::vector<Sample> nodes;
    Wave(std::string filename) {
        std::ifstream in(filename);if(!(in>>omega)||omega<=0)throw std::runtime_error("missing frequency");
        period=2*std::acos(-1.)/omega;Sample p{};
        while(in>>p.z>>p.v>>p.acc){nodes.push_back(p);amp=std::max(amp,std::abs(p.z));speed=std::max(speed,std::abs(p.v));}
        if(nodes.size()<16||speed>=.6)throw std::runtime_error("periodic trajectory must be sampled and subwake");
        dt=period/nodes.size();
    }
    Sample at(double t)const{
        double x=t/dt;long long i=static_cast<long long>(std::floor(x));double h=x-i;
        int m=int(nodes.size());int j=int(i%m);if(j<0)j+=m;
        const auto &l=nodes[j],&r=nodes[(j+1)%m];
        double d=(r.z-l.z)/dt,c=3*d-2*l.v-r.v,b=l.v+r.v-2*d;
        return {l.z+dt*h*(l.v+h*(c+h*b)),l.v+h*(2*c+3*h*b),l.acc+h*(r.acc-l.acc)};
    }
};
struct Site{double x,rho2,dist;int multiplicity;};
struct Result{double r,acc;};
Result receive(const Wave &wave,double t,double z,const Site &site,int p) {
    // Bounded fixed-point iterates do not use the reception Jacobian. All ages
    // obey |R-|anchor|| <= 2*max|z|. The age derivative uses the final velocity.
    double age=site.dist;Sample src{};double dx=0;
    for(int j=0;j<56;++j){
        src=wave.at(t-age);dx=z-site.x-p*src.z;
        double next=std::sqrt(dx*dx+site.rho2);
        if(std::abs(next-age)<1e-13*(1+age)){age=next;break;}
        if(j==55)throw std::runtime_error("fixed point failed");
        age=next;
    }
    double J=age>0?1-p*src.v*dx/age:1;
    double w=1+age*age;
    return{age,site.multiplicity*p*dx/(w*std::sqrt(w)*J)};
}
int main(int argc,char**argv){
    if(argc<7){std::cerr<<"spacing waveform nphase gaussian-tail-sigmas output cut1 [cut2 ...]\n";return 2;}
    double a=std::stod(argv[1]);Wave wave(argv[2]);int phases=std::stoi(argv[3]);double sigmas=std::stod(argv[4]);
    std::vector<double> cuts;for(int j=6;j<argc;++j)cuts.push_back(std::stod(argv[j]));
    double R=sigmas**std::max_element(cuts.begin(),cuts.end())+2*wave.amp+.001;
    int m=std::ceil(R/a);std::vector<int> yz(m*m+1);
    for(int y=-m;y<=m;++y)for(int z=-m;z<=m;++z)if(y*y+z*z<=m*m)++yz[y*y+z*z];
    std::vector<Site> sites;
    for(int x=-m;x<=m;++x)for(int n=std::abs(x)%2;n+x*x<=m*m;n+=2)
        if(yz[n] && a*a*(x*x+n)<=R*R)sites.push_back({a*x,a*a*n,a*std::sqrt(double(x*x+n)),yz[n]});
    std::ofstream out(argv[5]);out<<std::setprecision(17)<<"phase,z,accel";
    for(double c:cuts)out<<",R"<<c;out<<'\n';
    for(int i=0;i<phases;++i){
        double t=i*wave.period/phases;auto tar=wave.at(t);std::vector<long double> total(cuts.size());
        for(auto site:sites)for(int p:{-1,1}){
            if(p>0&&site.dist==0)continue;
            auto row=receive(wave,t,tar.z,site,p);
            for(std::size_t j=0;j<cuts.size();++j){double u=row.r/cuts[j];if(u<=sigmas)total[j]+=row.acc*std::exp(-u*u);}
        }
        out<<i*wave.omega*wave.period/phases<<','<<tar.z<<','<<tar.acc;
        for(auto s:total)out<<','<<double(s);out<<'\n';
        if(i%32==0){out.flush();std::cout<<"phase "<<i<<'/'<<phases<<std::endl;}
    }
}
