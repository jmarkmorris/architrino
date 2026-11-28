// Repeat a freely moving even-length supercell along x and both transverse
// parity classes throughout 3D space. Images are distinct physical emitters.
#define main original_bulk_cli
#include "smooth-bulk-retarded-release.cpp"
#undef main
#include <complex>
#include <sstream>
using Frame=std::vector<P>;
struct Supercell {
    int M,mode;double a,h,T0,eps,phase,kick,refh,L=.25;bool optical;
    std::vector<P> ref;
    std::vector<Frame> frames;
    Solver core;
    std::vector<double> shape;
    Supercell(int m,double a,double h,double T0,double T,double eps,double phase,bool optical,std::string refFile,std::string coeff,double startKick,int mode=1):
      M(m),mode(mode),a(a),h(h),T0(T0),eps(eps),phase(phase),kick(startKick),optical(optical),core(a,h,T,startKick,coeff){
        if(m%2 || m<2)throw std::runtime_error("period must be a positive even number");
        std::ifstream in(refFile);std::string line;std::getline(in,line);
        while(std::getline(in,line)){std::replace(line.begin(),line.end(),',',' ');std::istringstream s(line);P p;double acc;
            if(s>>p.t>>p.x>>p.v>>acc && p.t<=T0+1e-9)ref.push_back(p);}
        if(ref.size()<2 || std::abs(ref.back().t-T0)>1e-8)throw std::runtime_error("missing prehistory");
        refh=ref[1].t-ref[0].t;
        for(int i=0;i<2*M;++i)shape.push_back(std::cos(2*std::acos(-1.)*mode*(i/2)/M+phase)*(optical?sign(i):1));
        Frame f;for(int i=0;i<2*M;++i)f.push_back(prepared(T0,i));frames.push_back(f);
    }
    int sign(int i)const{return ((i/2+i%2)%2)?-1:1;}
    P prepared(double t,int i)const{
        P p;
        if(t<=-L)p={t,0,0};
        else if(t<=0){double q=1+t/L;p={t,kick*t*q*q,kick*q*(1+3*t/L)};}
        else if(t>=T0)p=ref.back();
        else{
            auto j=std::min(std::size_t(t/refh),ref.size()-2);
            p=hermite(ref[j],ref[j+1],t);
        }
        p.x*=sign(i);p.v*=sign(i);double z=t-T0;
        if(z>=-L){double q=1+z/L;p.x+=eps*shape[i]*z*q*q;p.v+=eps*shape[i]*q*(1+3*z/L);}
        return p;
    }
    P lookup(double t,int i,const Frame& trial)const{
        if(t<=T0)return prepared(t,i);
        if(t>=frames.back()[i].t)return hermite(frames.back()[i],trial[i],t);
        auto j=std::min(std::size_t((t-T0)/h),frames.size()-2);
        return hermite(frames[j][i],frames[j+1][i],t);
    }
    Frame rates(const Frame& trial)const{
        Frame out(trial.size());for(int i=0;i<2*M;++i){
            P now=trial[i];double acc=core.frozen(now.x),front=now.t+L;
            for(const Row& row:core.rows){
                if(row.length>front+std::abs(now.x))break;
                double dx=now.x-row.x,r0=std::sqrt(dx*dx+row.rho2);
                if(r0>=front)continue;
                double g=1+r0*r0,old=dx/(g*std::sqrt(g));
                if(row.self){acc-=old;continue;}
                int mx=std::lround(row.x/a);
                int sp=sign(i)*row.sign;
                int jx=((i/2+mx)%M+M)%M;
                int j=2*jx+((jx+(sp<0))%2);
                double R=r0,r=0,J=1;
                for(int it=0;it<35;++it){
                    P src=lookup(now.t-R,j,trial);dx=now.x-row.x-src.x;r=std::sqrt(dx*dx+row.rho2);
                    J=r==0?1:1-src.v*dx/r;double error=R-r;
                    if(J<=0)throw std::runtime_error("nonpositive denominator");
                    if(std::abs(error)<4e-13*(1+r))break;
                    if(it==34)throw std::runtime_error("root iteration");
                    R=std::max(0.,R-error/J);
                }
                double z=1+r*r;acc+=row.sign*row.count*(dx/(J*z*std::sqrt(z))-old);
            }
            out[i]={0,now.v,acc};
        }return out;
    }
    Frame add(const Frame& k,double dt)const{auto x=frames.back();for(int i=0;i<2*M;++i){x[i].t+=dt;x[i].x+=dt*k[i].x;x[i].v+=dt*k[i].v;}return x;}
    bool advance(){
        auto k1=rates(frames.back()),k2=rates(add(k1,h/2)),k3=rates(add(k2,h/2)),k4=rates(add(k3,h));
        auto next=frames.back();for(int i=0;i<2*M;++i){
            next[i].t+=h;next[i].x+=h/6*(k1[i].x+2*k2[i].x+2*k3[i].x+k4[i].x);
            next[i].v+=h/6*(k1[i].v+2*k2[i].v+2*k3[i].v+k4[i].v);
            auto old=frames.back()[i];double c=3*(next[i].x-old.x)/h-old.v-next[i].v;
            if(std::max(std::abs(c),std::abs(next[i].v))>=.96)return false;
        }
        frames.push_back(next);return true;
    }
};
int main(int argc,char**argv){
    if(argc!=11 && argc!=12){std::cerr<<"period a h T0 T epsilon optical|acoustic reference coeff out [harmonic]\n";return 2;}
    int M=std::stoi(argv[1]);double a=std::stod(argv[2]),h=std::stod(argv[3]),T0=std::stod(argv[4]),T=std::stod(argv[5]);
    Supercell s(M,a,h,T0,T,std::stod(argv[6]),0,std::string(argv[7])=="optical",argv[8],argv[9],.01,argc==12?std::stoi(argv[11]):1);
    std::ofstream out(argv[10]);out<<std::setprecision(16)<<"t,mean_staggered,optical_position,optical_velocity,acoustic_position,acoustic_velocity,min_pair,max_pair\n";
    int steps=std::llround((T-T0)/h),stride=std::max(1,int(std::lround(.125/h)));
    for(int k=0;k<=steps;++k){
        auto&f=s.frames.back();if(k%stride==0 || k==steps){
            double avg=0,minD=1e20,maxD=-1;std::complex<double> yp{},vp{},ya{},va{};
            for(int i=0;i<2*M;++i){
                auto phase=std::polar(1.,-2*std::acos(-1.)*s.mode*(i/2)/M);int p=s.sign(i);
                avg+=p*f[i].x;yp+=double(p)*f[i].x*phase;vp+=double(p)*f[i].v*phase;
                ya+=f[i].x*phase;va+=f[i].v*phase;
                if(p>0){int j=2*((i/2+1)%M)+i%2;double gap=std::abs(a+f[j].x-f[i].x);
                    minD=std::min(minD,gap);maxD=std::max(maxD,gap);}
            }
            out<<f[0].t<<','<<avg/(2*M)<<','<<std::abs(yp)/M<<','<<std::abs(vp)/M<<','<<std::abs(ya)/M<<','<<std::abs(va)/M<<','<<minD<<','<<maxD<<'\n';out.flush();
        }
        if(k==steps)break;
        if(k>0 && k%64==0)std::cout<<"progress "<<f[0].t<<'/'<<T<<std::endl;
        if(!s.advance()){std::cout<<"subwake stop "<<f[0].t<<std::endl;break;}
    }
    std::cout<<"complete through "<<s.frames.back()[0].t<<std::endl;
}
