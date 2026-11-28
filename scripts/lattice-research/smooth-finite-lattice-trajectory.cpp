// Freely evolving finite checkerboards. The single-root chart is valid only while
// every historical emitting velocity is strictly subwake. Stored spans are cubic Hermite.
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

struct Vec { double x{},y{},z{}; };
Vec operator+(Vec a,Vec b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
Vec operator-(Vec a,Vec b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
Vec operator*(double c,Vec a){return {c*a.x,c*a.y,c*a.z};}
double dot(Vec a,Vec b){return a.x*b.x+a.y*b.y+a.z*b.z;}
double norm(Vec a){return std::sqrt(dot(a,a));}
struct State {Vec x,v;};
using Frame=std::vector<State>;
struct Coeff {Vec x,v,c,d;};
static Coeff coefficients(State l,State r,double h) {
    Vec b=(1/h)*(r.x-l.x);
    return {l.x,l.v,3*b-2*l.v-r.v,l.v+r.v-2*b};
}
static State eval(Coeff p,double h,double u) {
    return {p.x+(h*u)*(p.v+u*(p.c+u*p.d)),p.v+u*(2*p.c+3*u*p.d)};
}
struct Field {
    int n,dimension;
    double spacing,step,pulse,width;
    std::string kind;
    Frame base,now;
    std::vector<int> polarity;
    std::vector<Vec> pastVelocity;
    std::vector<std::vector<Coeff>> spans;
    std::vector<double> ages;
    double maxSampledSpeed{},maxResidual{},maxCurveBound{};
    Field(int n,int d,double a,double h,std::string kind,double kick,double width):
        n(n),dimension(d),spacing(a),step(h),pulse(kick),width(width),kind(kind) {
        for(int i=0;i<n;++i)for(int j=0;j<(d>=2?n:1);++j)for(int k=0;k<(d==3?n:1);++k) {
            base.push_back({{a*(i-(n-1)*.5),d>=2?a*(j-(n-1)*.5):0,d==3?a*(k-(n-1)*.5):0},{}});
            polarity.push_back((i+j+k)%2 ? -1:1);
        }
        std::size_t site=0; double nearest=norm(base.front().x);
        for(std::size_t j=1;j<base.size();++j) if(norm(base[j].x)<nearest){nearest=norm(base[j].x);site=j;}
        pastVelocity.resize(base.size());
        if(kind!="rest" && kind!="affine" && kind!="compact" && kind!="uniform" && kind!="dipole")
            throw std::runtime_error("unknown preparation");
        for(std::size_t i=0;i<base.size();++i) {
            if(kind=="dipole"){
                if(n!=2 || d<2)throw std::runtime_error("dipole control needs a square or cube");
                if(d==2)base[i].x.z+=kick*polarity[i];
                else base[i].x.x+=kick*polarity[i];
            }else if(kind=="uniform" || (kind!="rest" && i==site))pastVelocity[i]=(kick/std::sqrt(14.))*Vec{1,2,3};
            base[i].v=pastVelocity[i];
        }
        now=base; ages.resize(now.size()*now.size());
        for(std::size_t i=0;i<now.size();++i) for(std::size_t j=0;j<now.size();++j)
            ages[i*now.size()+j]=norm(now[i].x-now[j].x);
    }
    State prepared(std::size_t j,double t) const {
        double p=t,dp=1.;
        if(kind=="compact"){
            if(t<=-width){p=0;dp=0;}
            else {double u=t/width;p=t*(1+u)*(1+u);dp=(1+u)*(1+3*u);}
        }
        return {base[j].x+p*pastVelocity[j],dp*pastVelocity[j]};
    }
    State sample(std::size_t j,double t,double time,const Frame& trial,const std::vector<Coeff>& current) const {
        if(t<=0) return prepared(j,t);
        double tb=spans.size()*step;
        if(t>=tb) {
            if(t>=time || time==tb)return trial[j];
            return eval(current[j],time-tb,(t-tb)/(time-tb));
        }
        std::size_t index=std::min<std::size_t>(std::size_t(t/step),spans.size()-1);
        return eval(spans[index][j],step,(t-index*step)/step);
    }
    Frame rates(double t,const Frame& trial) {
        std::size_t N=trial.size(); double tb=spans.size()*step;
        std::vector<Coeff> current;
        if(t>tb) {current.reserve(N);for(std::size_t j=0;j<N;++j)current.push_back(coefficients(now[j],trial[j],t-tb));}
        Frame result(N);
        for(std::size_t i=0;i<N;++i){
            result[i].x=trial[i].v;
            Vec acc{};
            for(std::size_t j=0;j<N;++j){
                if(i==j)continue;
                double &cache=ages[i*N+j], age=cache; Vec dr{}; double jac=1,r=0;
                for(int it=0;it<40;++it) {
                    State src=sample(j,t-age,t,trial,current);
                    dr=trial[i].x-src.x; r=norm(dr);
                    jac=r==0?1:1-dot(dr,src.v)/r;
                    if(jac<=0)throw std::runtime_error("nonpositive subwake denominator");
                    double defect=age-r;
                    if(std::abs(defect)<=3e-13*(1+r)) {maxResidual=std::max(maxResidual,std::abs(defect));break;}
                    if(it==39)throw std::runtime_error("retarded root failed to converge");
                    age=std::max(0.,age-defect/jac);
                }
                cache=age;
                double g=1+r*r;
                acc=acc+(double(polarity[i]*polarity[j])/(g*std::sqrt(g)*jac))*dr;
            }
            result[i].v=acc;
        }
        return result;
    }
    Frame add(const Frame& k,double h) const {
        Frame z=now;
        for(std::size_t j=0;j<now.size();++j){z[j].x=z[j].x+h*k[j].x;z[j].v=z[j].v+h*k[j].v;}
        return z;
    }
    double advance() {
        double h=step,t=spans.size()*h;
        Frame k1=rates(t,now),k2=rates(t+h/2,add(k1,h/2)),k3=rates(t+h/2,add(k2,h/2)),k4=rates(t+h,add(k3,h));
        Frame z=now;std::vector<Coeff> curve;curve.reserve(now.size());
        double speed=0;
        for(std::size_t j=0;j<now.size();++j){
            z[j].x=z[j].x+(h/6)*(k1[j].x+2*k2[j].x+2*k3[j].x+k4[j].x);
            z[j].v=z[j].v+(h/6)*(k1[j].v+2*k2[j].v+2*k3[j].v+k4[j].v);
            Coeff c=coefficients(now[j],z[j],h);
            // The derivative polynomial has these three quadratic Bezier controls.
            double bound=std::max({norm(now[j].v),norm(c.v+c.c),norm(z[j].v)});
            speed=std::max(speed,bound);curve.push_back(c);
        }
        if(speed>=.97)return speed;
        maxCurveBound=std::max(maxCurveBound,speed); spans.push_back(std::move(curve));now=std::move(z);
        return speed;
    }
};
int main(int argc,char**argv){
    if(argc!=11){std::cerr<<"N dimension spacing prep speed width step stop stride file\n";return 2;}
    int n=std::atoi(argv[1]),dim=std::atoi(argv[2]);double h=std::atof(argv[7]),tEnd=std::atof(argv[8]);
    Field f(n,dim,std::atof(argv[3]),h,argv[4],std::atof(argv[5]),std::atof(argv[6]));
    int frames=std::lround(tEnd/h),stride=std::max<long>(1,std::lround(std::atof(argv[9])/h));
    std::ofstream out(argv[10]);out<<std::setprecision(17)<<"t,site,p,x,y,z,vx,vy,vz\n";
    for(int i=0;i<=frames;++i){
        if(i%stride==0 || i==frames){
          for(std::size_t j=0;j<f.now.size();++j){State z=f.now[j];out<<i*h<<','<<j<<','<<f.polarity[j]<<','<<z.x.x<<','<<z.x.y<<','<<z.x.z<<','<<z.v.x<<','<<z.v.y<<','<<z.v.z<<'\n';}
          out.flush();
        }
        if(i==frames)break;
        if(i>0 && i%512==0)std::cerr<<"progress "<<i*h<<'/'<<tEnd<<'\n';
        double v=f.advance();
        if(v>=.97){std::cerr<<"STOP at t="<<i*h<<" attempted subwake bound "<<v<<'\n';break;}
    }
    std::cout<<"reached "<<f.spans.size()*h<<" requested "<<tEnd<<" maximum historical speed bound "<<f.maxCurveBound
             <<" maximum root residual "<<f.maxResidual<<'\n';
}
