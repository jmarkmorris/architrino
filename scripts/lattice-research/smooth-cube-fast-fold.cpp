// Finite-age folds on prescribed receiver tangents and a finite affine source coast.
// Usage: executable sites.csv side coast horizon result.csv
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <vector>

using Real=long double;
template<class T> struct Vec {
    T x,y,z;
    Vec operator+(Vec b)const{return {x+b.x,y+b.y,z+b.z};}
    Vec operator-(Vec b)const{return {x-b.x,y-b.y,z-b.z};}
    Vec operator*(T k)const{return {k*x,k*y,k*z};}
    T dot(Vec b)const{return x*b.x+y*b.y+z*b.z;}
    template<class S> Vec<S> as()const{return {S(x),S(y),S(z)};}
};
struct Member {int p;Vec<Real> x,v;};
struct Hit {Real t=std::numeric_limits<Real>::infinity(),s=0,age=0,ds=0,res=0,jac=0;int emitter=-1;int ix=0,iy=0,iz=0;};

std::vector<Real> roots(Real a,Real b,Real c) {
    if (a==0) return b==0?std::vector<Real>{}:std::vector<Real>{-c/(2*b)};
    Real discriminant=std::fma(-a,c,b*b);
    if (discriminant<0)return {};
    Real q=-b-std::copysign(std::sqrt(discriminant),b);
    if(q==0)return {-b/a};
    return {q/a,c/q};
}
void candidates(Vec<Real> r, Vec<Real> v, Vec<Real> w,Real D,Real H,
                int emitter,int ix,int iy,int iz,Hit& best,unsigned long long& total) {
    Real A=v.dot(v)-1, b=v.dot(r), c=v.dot(w);
    Real aa=c*c-A*w.dot(w),bb=b*c-A*r.dot(w),cc=b*b-A*r.dot(r);
    for(Real t:roots(aa,bb,cc)){
        if(!(t>0 && t<=H))continue;
        auto R=r+w*t;
        Real age=-v.dot(R)/A,s=t-age;
        if(!(s<0 && s>-D))continue;
        ++total;
        if(t>=best.t)continue;
        auto n=(R+v*age)*(1/age);
        best={t,s,age,2*(aa*t+bb),std::abs(std::sqrt(n.dot(n))-1),std::abs(1-v.dot(n)),emitter,ix,iy,iz};
    }
}
int main(int argc,char**argv){
    if(argc!=6)throw std::runtime_error("sites.csv side D H result.csv");
    std::ifstream in(argv[1]);std::string line;std::getline(in,line);std::vector<Member> m;
    while(std::getline(in,line)){
        std::replace(line.begin(),line.end(),',',' ');std::istringstream stream(line);Member a;
        if(!(stream>>a.p>>a.x.x>>a.x.y>>a.x.z>>a.v.x>>a.v.y>>a.v.z))throw std::runtime_error("invalid input");
        m.push_back(a);
    }
    const Real L=std::stold(argv[2]),D=std::stold(argv[3]),H=std::stold(argv[4]);std::vector<Hit> first(m.size());
    std::vector<unsigned long long> count(m.size());
    Vec<Real> low=m.at(0).x,high=low;Real maxV=0;
    for(auto a:m){
        low={std::min(low.x,a.x.x),std::min(low.y,a.x.y),std::min(low.z,a.x.z)};
        high={std::max(high.x,a.x.x),std::max(high.y,a.x.y),std::max(high.z,a.x.z)};
        maxV=std::max(maxV,std::sqrt(a.v.dot(a.v)));
    }
    const auto center=(low+high)*.5L, half=(high-low)*.5L;
    // The bounding box includes all t in [0,H], n in S^2 and s in [-D,0].
    for(size_t j=0;j<m.size();j++){
        auto e=m[j];Real U=std::sqrt(e.v.dot(e.v));if(U<=1)continue;
        auto axial=e.v*(1/U), offset=center-e.x;
        Real expand=D+H+maxV*H+1e-11L;
        Vec<Real> boxLow=low-e.x,boxHigh=high-e.x;
        auto interval=[&](Real a,Real b,Real v){
            return std::array<int,2>{int(std::ceil((a+std::min(0.L,D*v)-expand)/L)),int(std::floor((b+std::max(0.L,D*v)+expand)/L))};
        };
        auto bx=interval(boxLow.x,boxHigh.x,e.v.x),by=interval(boxLow.y,boxHigh.y,e.v.y),bz=interval(boxLow.z,boxHigh.z,e.v.z);
        Real A=U*U-1, slope=std::sqrt(A), range=std::sqrt(half.dot(half))+(maxV+U)*H+1e-10L;
        struct Receiver {Vec<double> r,w;double ax,move;};
        std::vector<Receiver> rr;rr.reserve(m.size());
        for(auto a:m){auto r=a.x-e.x,w=a.v-e.v;rr.push_back({r.as<double>(),w.as<double>(),double(r.dot(axial)),double(std::sqrt(w.dot(w))*H+1e-10L)});}
        auto axis=axial.as<double>();
        for(int ix=bx[0];ix<=bx[1];ix++)for(int iy=by[0];iy<=by[1];iy++)for(int iz=bz[0];iz<=bz[1];iz++){
            Vec<Real> image={L*ix,L*iy,L*iz};auto rcenter=offset-image;
            Real a=rcenter.dot(axial);auto perp=rcenter-axial*a;
            if(std::abs(a+slope*std::sqrt(perp.dot(perp)))>U*range)continue;
            if(a>range||a<-(D+H)*A/U-range)continue;
            // The signed Euclidean cone function is 1-Lipschitz. The
            // equivalent rationalized expression below avoids a sqrt for most pairs.
            auto shift=image.as<double>();double own=axis.dot(shift),uf=U,Af=A;
            for(size_t i=0;i<m.size();i++){
                if(i==j)continue;  // constant relative tangent gives no isolated fold
                auto rx=rr[i];auto r=rx.r-shift;
                double z=rx.ax-own,delta=uf*rx.move;
                if(z>delta)continue;
                double rho2=std::max(0.,r.dot(r)-z*z);
                double top=-z+delta,bottom=std::max(0.,-z-delta);
                // Guard squared comparisons against double cancellation for near-axial inputs.
                if(Af*rho2>top*top+1e-11||Af*rho2<bottom*bottom-1e-11)continue;
                candidates(m[i].x-e.x-image,e.v,m[i].v-e.v,D,H,int(j),ix,iy,iz,first[i],count[i]);
            }
        }
    }
    std::ofstream out(argv[5]);out<<std::setprecision(18)<<"receiver,emitter,kx,ky,kz,t,s,age,discriminant_slope,norm_residual,jacobian_residual,fold_count\n";
    for(size_t i=0;i<m.size();i++){auto h=first[i];out<<i<<','<<h.emitter<<','<<h.ix<<','<<h.iy<<','<<h.iz<<','<<h.t<<','<<h.s<<','<<h.age<<','<<h.ds<<','<<h.res<<','<<h.jac<<','<<count[i]<<'\n';}
    return 0;
}
