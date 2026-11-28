// Independent release-field audit using the unsquared distance residual on each monotone branch.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Vec=std::array<double,3>;
Vec sum(Vec a,Vec b){return {a[0]+b[0],a[1]+b[1],a[2]+b[2]};}
Vec scaled(double c,Vec x){return {c*x[0],c*x[1],c*x[2]};}
double inner(Vec a,Vec b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
double mag(Vec a){return std::sqrt(inner(a,a));}
Vec segment(Vec r,Vec v,double d){return {std::fma(d,v[0],r[0]),std::fma(d,v[1],r[1]),std::fma(d,v[2],r[2])};}
struct Sum{
    Vec s{},err{};
    void add(Vec x){
        for(int j=0;j<3;j++){double y=x[j]-err[j],next=s[j]+y;err[j]=(next-s[j])-y;s[j]=next;}
    }
};
struct Ray{double age,jac,residual;Vec field;};
struct Pair{std::array<Ray,2> rows{};int size=0;double minimum=INFINITY;};
Pair affine(Vec r,Vec v,double speed,double D){
    if(!(speed>1.))throw std::runtime_error("strict superwake source required");
    const Vec unit=scaled(1/speed,v);
    const double longitudinal=inner(r,unit);
    const double perp=mag(segment(r,unit,-longitudinal));
    const double star=std::clamp((perp/std::sqrt((speed-1)*(speed+1))-longitudinal)/speed,0.,D);
    auto f=[&](double t){return mag(segment(r,v,t))-t;};
    const double low=f(0),bottom=f(star),end=f(D);
    Pair result;
    if(star>0&&star<D){
        result.minimum=std::abs(bottom);
        if(std::abs(bottom)<2.e-14)throw std::runtime_error("unresolved near-tangent cone");
    }
    if(!(bottom<0))return result;
    auto add_root=[&](double left,double right,bool descending){
        for(int it=0;it<54;it++){
            double mid=left+.5*(right-left);
            if(mid==left||mid==right)break;
            if((f(mid)>0)==descending)left=mid;else right=mid;
        }
        const double d=.5*(left+right);
        Vec chord=segment(r,v,d);const double len=mag(chord);
        const double J=1-inner(v,chord)/len;
        if(d<=0||d>=D||J==0||((J>0)!=descending))throw std::runtime_error("branch census error");
        double u=1+len*len;
        result.rows[result.size++]={d,J,std::abs(len-d),scaled(1/(u*std::sqrt(u)*std::abs(J)),chord)};
    };
    if(low>0&&star>0)add_root(0,star,true);
    if(end>0&&star<D)add_root(star,D,false);
    return result;
}
void check(){
    Vec r{-1,0,0},v{2,0,0};auto rays=affine(r,v,2,1.5);
    auto need=[](bool passed){if(!passed)throw std::runtime_error("analytical control failed");};
    need(rays.size==2);
    need(std::abs(rays.rows[0].age-1./3)<1e-15 && std::abs(rays.rows[0].jac-3)<1e-14);
    need(std::abs(rays.rows[1].age-1)<1e-15 && std::abs(rays.rows[1].jac+1)<1e-14);
    need(std::abs(rays.rows[0].field[0]+3/std::pow(10.,1.5))<2e-15);
    need(std::abs(rays.rows[1].field[0]-1/std::pow(2.,1.5))<2e-15);
    need(affine(r,v,2,.5).size==1);
    need(affine({0,0,0},v,2,.75).size==0 && mag(segment({0,0,0},v,.75))>.75);
    need(affine({1,0,0},v,2,1.5).size==0);
    auto angled=affine({-1,.2,0},v,2,1.5);need(angled.size==2);
    double h=std::sqrt(3.52);
    need(std::abs(angled.rows[0].age-(4-h)/6)<1e-15&&std::abs(angled.rows[1].age-(4+h)/6)<1e-15);
    std::cout<<"Known analytical two-ray ages, signed slopes, softened row amplitudes, truncated first branch, off-axis pair, no-hit and central old self cases passed.\n";
}
struct Site{int q;Vec x,v;};
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="--control"){check();return 0;}
    if(argc!=6)throw std::runtime_error("usage: DATA L D RECEIVER OUTPUT");
    std::ifstream input(argv[1]);std::string line;std::getline(input,line);std::vector<Site> sites;
    while(std::getline(input,line)){
        std::replace(line.begin(),line.end(),',',' ');std::istringstream row(line);Site s;
        if(!(row>>s.q>>s.x[0]>>s.x[1]>>s.x[2]>>s.v[0]>>s.v[1]>>s.v[2]))throw std::runtime_error("bad CSV row");
        sites.push_back(s);
    }
    const double L=std::stod(argv[2]),D=std::stod(argv[3]);const int i=std::stoi(argv[4]);
    const Site receiver=sites.at(i);Sum removed,moving,positive,negative,self;
    std::uint64_t old=0,ownOld=0,roots=0,own=0,winding=0,one=0,two=0,plus=0,minus=0;
    double minJ=INFINITY,minInterior=INFINITY,err=0,nearStart=INFINITY;
    for(int j=0;j<int(sites.size());j++){
        const Site s=sites[j];const double speed=mag(s.v);const int sign=s.q*receiver.q;
        const Vec r=sum(receiver.x,scaled(-1,s.x)),rend=segment(r,s.v,D);
        int floor[3],ceil[3];
        for(int d=0;d<3;d++){
            floor[d]=int(std::ceil((std::min(r[d],rend[d])-D)/L))-1;
            ceil[d]=int(std::floor((std::max(r[d],rend[d])+D)/L))+1;
        }
        for(int k=floor[0];k<=ceil[0];k++)for(int l=floor[1];l<=ceil[1];l++)for(int m=floor[2];m<=ceil[2];m++){
            const Vec off{L*k,L*l,L*m},b=sum(r,scaled(-1,off)),anc=segment(b,s.v,D);
            const double a=mag(anc);nearStart=std::min(nearStart,std::abs(a-D));
            if(a<D){double w=1+a*a;removed.add(scaled(sign/(w*std::sqrt(w)),anc));old++;ownOld+=j==i;}
            const double nearest=std::clamp(-inner(b,s.v)/(speed*speed),0.,D);
            if(mag(segment(b,s.v,nearest))>D+1e-13)continue;
            auto rays=affine(b,s.v,speed,D);
            minInterior=std::min(minInterior,rays.minimum);
            one+=rays.size==1;two+=rays.size==2;
            for(int z=0;z<rays.size;z++){
                auto ray=rays.rows[z];Vec contribution=scaled(sign,ray.field);
                moving.add(contribution);
                if(ray.jac>0){plus++;positive.add(contribution);}else{minus++;negative.add(contribution);}
                if(i==j){own++;self.add(contribution);}
                winding+=(k!=0||l!=0||m!=0);roots++;err=std::max(err,ray.residual);minJ=std::min(minJ,std::abs(ray.jac));
            }
        }
    }
    std::ofstream out(argv[5]);out<<std::setprecision(17);
    auto vec=[&](Vec p){out<<"["<<p[0]<<","<<p[1]<<","<<p[2]<<"]";};
    out<<"{\"label\":"<<i<<",\"roots\":"<<roots<<",\"positive_J\":"<<plus<<",\"negative_J\":"<<minus<<",\"own_winding_hits\":"<<own<<",\"noncentral_image_hits\":"<<winding<<",\"one_root_images\":"<<one<<",\"two_root_images\":"<<two<<",\"removed_static_rows\":"<<old<<",\"removed_self_image_static\":"<<ownOld<<",\"min_abs_J\":"<<minJ<<",\"max_ray_residual\":"<<err<<",\"closest_interior_arrival_minimum_to_zero\":"<<minInterior<<",\"closest_anchor_age_to_D\":"<<nearStart<<",\"subtracted_old\":";vec(removed.s);out<<",\"moving\":";vec(moving.s);out<<",\"positive_J_field\":";vec(positive.s);out<<",\"negative_J_field\":";vec(negative.s);out<<",\"moving_self_windings_field\":";vec(self.s);out<<"}\n";
    std::cout<<"receiver "<<i<<": "<<roots<<" affine hits\n";
}
