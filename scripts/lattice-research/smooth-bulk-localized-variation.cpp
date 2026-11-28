// Single-site compact perturbation on the full three-dimensional infinite breathing array.
// Only the changed emission cone is finite. The unaltered stationary past is summed in Fourier space.
#define main background_history_cli
#include "smooth-bulk-retarded-release.cpp"
#undef main
#include <array>
#include <complex>
#include <sstream>

struct V3 {
    double x=0,y=0,z=0;
    V3 operator+(V3 q)const{return{x+q.x,y+q.y,z+q.z};}
    V3 operator-(V3 q)const{return{x-q.x,y-q.y,z-q.z};}
    V3 operator*(double k)const{return{x*k,y*k,z*k};}
    V3& operator+=(V3 q){x+=q.x;y+=q.y;z+=q.z;return *this;}
    double dot(V3 q)const{return x*q.x+y*q.y+z*q.z;}
};
struct UV{V3 u,v;};
using Grid=std::vector<UV>;
struct Site{int x,y,z,p;double length;};
struct Ref{double y,v,acc;};
struct Tail{int y,z;};

struct Local {
    double a,h,T0,L=.25,Y=0,rh,kick,disturbanceWidth=.25,terminal,guard;
    int radius,side,origin;
    V3 direction;
    Solver base;
    std::vector<double> transverse;
    std::vector<Ref> reference;
    std::vector<Site> sites;
    std::vector<int> index;
    std::vector<std::vector<Tail>> rings;
    std::vector<Grid> history;
    int address(int x,int y,int z)const{return ((x+radius)*side+y+radius)*side+z+radius;}
    Local(double a,double h,double T0,double T,V3 direction,std::string ref,std::string xcoeff,std::string ycoeff,double kick,double diamondGuard=-1):
        a(a),h(h),T0(T0),kick(kick),terminal(T),guard(diamondGuard),direction(direction),base(a,h,T,kick,xcoeff) {
        std::ifstream f(ref);std::string line;std::getline(f,line);std::vector<double> times;
        while(std::getline(f,line)){std::replace(line.begin(),line.end(),',',' ');std::istringstream r(line);double t;Ref s;
            if(r>>t>>s.y>>s.v>>s.acc){times.push_back(t);reference.push_back(s);if(t>=T0-L-.1)Y=std::max(Y,std::abs(s.y));}}
        if(times.size()<2 || times.back()<T-1e-6)throw std::runtime_error("baseline history missing");
        rh=times[1]-times[0];Y+=rh; // subwake interpolation margin over each supplied interval
        std::ifstream g(ycoeff);double k,w;while(g>>k>>w)transverse.push_back(w);
        if(transverse.size()!=base.wave.size())throw std::runtime_error("transverse reciprocal coefficients missing");
        double cone=T-T0+L+2*Y;
        int offsets=std::ceil(cone/a)+1;
        if(guard>=0)cone=std::min(cone,(T-T0+L+a+guard)/2+2*Y+2*h);
        radius=std::ceil(cone/a)+1;side=2*radius+1;
        index.assign(side*side*side,-1);rings.resize(offsets*offsets+1);
        for(int y=-offsets;y<=offsets;++y)for(int z=-offsets;z<=offsets;++z)if(y*y+z*z<=offsets*offsets)rings[y*y+z*z].push_back({y,z});
        for(int x=-radius;x<=radius;++x)for(int y=-radius;y<=radius;++y)for(int z=-radius;z<=radius;++z){
            double d=a*std::sqrt(double(x*x+y*y+z*z));if(d>cone+.01)continue;
            int p=(std::abs(x+y+z)%2)?-1:1;sites.push_back({x,y,z,p,d});
        }
        std::sort(sites.begin(),sites.end(),[](auto &l,auto&r){return l.length<r.length;});
        for(std::size_t j=0;j<sites.size();++j){auto s=sites[j];index[address(s.x,s.y,s.z)]=j;}
        origin=index[address(0,0,0)];Grid initial(sites.size());initial[origin].v=direction;history.push_back(std::move(initial));
    }
    Ref at(double t)const{
        if(t<=-L)return{};if(t<=0){double x=t/L;return {kick*t*(1+x)*(1+x),kick*(1+x)*(1+3*x),kick*(4+6*x)/L};}
        auto j=std::min(std::size_t(t/rh),reference.size()-2);double v=(t-j*rh)/rh;
        const auto &l=reference[j], &r=reference[j+1];double w=(r.y-l.y)/rh,c=3*w-2*l.v-r.v,d=l.v+r.v-2*w;
        return {l.y+rh*v*(l.v+v*(c+v*d)),l.v+v*(2*c+3*v*d),l.acc+v*(r.acc-l.acc)};
    }
    struct Segment{const Grid *l=nullptr,*r=nullptr;double f[4]{},d[4]{},t;};
    Segment segment(double t,double now,const Grid& trial)const{
        Segment s;s.t=t;if(t<=T0)return s;
        auto j=std::min(std::size_t((t-T0)/h),history.size()-1);
        s.l=&history[j];s.r=j+1<history.size()?&history[j+1]:&trial;
        double baseTime=T0+j*h,width=j+1<history.size()?h:now-baseTime;
        if(width<=0){s.f[0]=s.d[2]=1;return s;}
        double u=std::clamp((t-baseTime)/width,0.,1.),m=1-u;
        s.f[0]=(1+2*u)*m*m;s.f[1]=u*u*(3-2*u);s.f[2]=width*u*m*m;s.f[3]=-width*u*u*m;
        s.d[0]=-6*u*m/width;s.d[1]=-s.d[0];s.d[2]=m*(1-3*u);s.d[3]=u*(3*u-2);
        return s;
    }
    UV emit(const Segment&s,int j)const{
        if(s.l==nullptr){
            if(j!=origin || s.t<=T0-disturbanceWidth)return{};
            double t=s.t-T0,u=t/disturbanceWidth;return{direction*(t*(1+u)*(1+u)),direction*((1+u)*(1+3*u))};
        }
        const UV &l=(*s.l)[j],&r=(*s.r)[j];
        return{l.u*s.f[0]+r.u*s.f[1]+l.v*s.f[2]+r.v*s.f[3],
            (r.u-l.u)*s.d[1]+l.v*s.d[2]+r.v*s.d[3]};
    }
    Grid rates(double time,const Grid& trial)const{
        auto now=at(time);double front=time+L,holdx=0,holdy=0;
        for(std::size_t i=0;i<base.wave.size();++i){double c=std::cos(base.wave[i]*now.y);
            holdx+=c*base.wave[i]*base.weight[i];holdy+=c*transverse[i];}
        Grid out(sites.size());std::vector<char> needed;
        if(guard>=0){
            auto end=at(terminal);double R=terminal-time+guard;needed.resize(sites.size());
            for(std::size_t i=0;i<sites.size();++i){const auto&v=sites[i];double x=a*v.x+v.p*now.y;
                double d=std::min(std::abs(x-end.y),std::abs(x-a+end.y));
                needed[i]=d*d+a*a*(v.y*v.y+v.z*v.z)<=R*R;}
        }
        for(const auto &row:base.rows){
            if(row.length>front+std::abs(now.y))break;
            double dx=now.y-row.x,r0=std::sqrt(dx*dx+row.rho2);if(r0>=front)continue;
            double w=1+r0*r0,g=1/(w*std::sqrt(w)),p=row.sign,cnt=row.count;
            holdx-=p*cnt*g*(1-3*dx*dx/w);holdy-=p*cnt*g*(1-1.5*row.rho2/w);
            if(row.self)continue;
            double R=r0,r,nx=0,J=1;Ref src{};
            for(int it=0;it<32;++it){src=at(time-R);dx=now.y-row.x-p*src.y;r=std::sqrt(dx*dx+row.rho2);
                nx=r>0?dx/r:0;J=1-p*src.v*nx;double e=R-r;
                if(std::abs(e)<2e-13*(1+r))break;
                if(it==31 || J<=.1)throw std::runtime_error("reference root failed");R=std::max(0.,R-e/J);}
            R=r;double V=p*src.v,A=p*src.acc,J2=J*J;g=p/std::pow(1+r*r,1.5);
            double iso=g/J,cross=g*V/J2,rad=g*(V*V-nx*V-r*nx*A-3*r*r*J/(1+r*r))/(J2*J);
            double vel=g*r/J2;
            holdx+=cnt*(iso+2*cross*nx+rad*nx*nx);
            holdy+=cnt*(iso+rad*(r>0?row.rho2/(2*r*r):0));
            double st=time-R;if(st<T0-L)continue;
            double cone=st-(T0-L)+2*Y;int ix=std::lround(row.x/a),q=std::lround(row.rho2/(a*a));
            if(q>=int(rings.size()))throw std::runtime_error("angular coverage");
            auto s=segment(st,time,trial);
            for(std::size_t j=0;j<sites.size();++j){
                auto emitter=sites[j];if(emitter.length>cone)break;
                if(st<=T0 && j!=std::size_t(origin))break;
                UV z=emit(s,j);int receiverPolarity=emitter.p*row.sign;
                int i=emitter.x-receiverPolarity*ix;
                if(std::abs(i)>radius)continue;
                for(const auto &m:rings[q]){
                    int b=emitter.y-receiverPolarity*m.y,c=emitter.z-receiverPolarity*m.z;
                    if(std::abs(b)>radius || std::abs(c)>radius)continue;int target=index[address(i,b,c)];if(target<0 || (guard>=0&&!needed[target]))continue;
                    V3 n{nx,r>0?-a*m.y/r:0,r>0?-a*m.z/r:0};
                    double nu=n.dot(z.u),nv=n.dot(z.v);
                    V3 acc=z.u*(-iso)+n*(-cross*z.u.x-rad*nu+vel*nv);acc.x-=cross*nu;
                    out[target].v+=acc;
                }
            }
        }
        for(std::size_t j=0;j<sites.size();++j){if(guard>=0&&!needed[j])continue;const auto&x=trial[j];out[j].u=x.v;out[j].v+=V3{holdx*x.u.x,holdy*x.u.y,holdy*x.u.z};}
        return out;
    }
    Grid add(const Grid& k,double dt)const{Grid z=history.back();for(std::size_t i=0;i<z.size();++i){z[i].u+=k[i].u*dt;z[i].v+=k[i].v*dt;}return z;}
    void step(double t){
        auto k1=rates(t,history.back()),k2=rates(t+h/2,add(k1,h/2)),k3=rates(t+h/2,add(k2,h/2)),k4=rates(t+h,add(k3,h));
        Grid z=history.back();for(std::size_t i=0;i<z.size();++i){z[i].u+=(k1[i].u+k2[i].u*2+k3[i].u*2+k4[i].u)*(h/6);
            z[i].v+=(k1[i].v+k2[i].v*2+k3[i].v*2+k4[i].v)*(h/6);}history.push_back(std::move(z));
    }
};
#ifndef LOCAL_IMPULSE_LIBRARY
int main(int argc,char**argv){
    if(argc!=13 && argc!=14){std::cerr<<"a h T0 T baseline xcoeff ycoeff output direction_x direction_y direction_z baseline_initial_speed [pulse_width]\n";return 2;}
    double a=std::stod(argv[1]),h=std::stod(argv[2]),T0=std::stod(argv[3]),T=std::stod(argv[4]);
    V3 b{std::stod(argv[9]),std::stod(argv[10]),std::stod(argv[11])};Local m(a,h,T0,T,b,argv[5],argv[6],argv[7],std::stod(argv[12]));
    if(argc==14){m.disturbanceWidth=std::stod(argv[13]);if(m.disturbanceWidth<=0||m.disturbanceWidth>m.L)throw std::runtime_error("unsupported pulse width");}
    std::string path=argv[8];std::ofstream out(path);out<<std::setprecision(17)<<"t,norm,position_norm,velocity_norm,peak,peak_i,peak_j,peak_k,origin_x,origin_y,origin_z,origin_vx,origin_vy,origin_vz,outer_r,gain_q3pi4\n";
    int nt=std::llround((T-T0)/h),stride=std::max(1,int(std::llround(.125/h)));double pi=std::acos(-1.);
    for(int k=0;k<=nt;++k){
        double t=T0+k*h;if(k%stride==0 || k==nt){const auto &z=m.history.back();double su=0,sv=0,mx=0,outer=0;int im=m.origin;
            std::complex<double>qu{},qv{};
            for(std::size_t j=0;j<z.size();++j){auto s=m.sites[j];double uu=z[j].u.dot(z[j].u),vv=z[j].v.dot(z[j].v);
                su+=uu;sv+=vv;if(uu+vv>mx){mx=uu+vv;im=int(j);}if(uu+vv>1e-26)outer=std::max(outer,s.length);
                auto phase=double(s.p)*std::polar(1.,-s.p*(3*pi/4)*s.x);qu+=phase*z[j].u.x;qv+=phase*z[j].v.x;}
            auto peak=m.sites[im];const auto &c=z[m.origin];
            out<<t<<','<<std::sqrt(su+sv)<<','<<std::sqrt(su)<<','<<std::sqrt(sv)<<','<<std::sqrt(mx)<<','<<peak.x<<','<<peak.y<<','<<peak.z<<','
                <<c.u.x<<','<<c.u.y<<','<<c.u.z<<','<<c.v.x<<','<<c.v.y<<','<<c.v.z<<','<<outer<<','<<std::sqrt(std::norm(qu)+std::norm(qv))<<'\n';out.flush();}
        if(k==nt)break;if(k && k%64==0)std::cout<<"progress "<<t<<'/'<<T<<" sites="<<m.sites.size()<<std::endl;m.step(t);
    }
    std::ofstream last(path+".sites.csv");last<<std::setprecision(16)<<"i,j,k,ux,uy,uz,vx,vy,vz\n";const auto&z=m.history.back();
    for(std::size_t j=0;j<z.size();++j){auto s=m.sites[j];auto v=z[j];last<<s.x<<','<<s.y<<','<<s.z<<','<<v.u.x<<','<<v.u.y<<','<<v.u.z<<','<<v.v.x<<','<<v.v.y<<','<<v.v.z<<'\n';}
}
#endif
