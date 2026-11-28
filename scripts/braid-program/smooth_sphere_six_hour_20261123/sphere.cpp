// Research integrator for the sharp, smooth-short-range row and an optional fixed sphere.
// Delay Newton iterations use an infinite analytic prehistory, with a bisection bracket.
// A cubic Hermite extension on the current RK stage includes positive within-step hits.
#include <algorithm>
#include <array>
#include <cmath>
#include <limits>
#include <functional>
#include <vector>

namespace {
constexpr int MAXN = 6;
struct V {
    double x{},y{},z{};
    V operator+(V b) const {return {x+b.x,y+b.y,z+b.z};}
    V operator-(V b) const {return {x-b.x,y-b.y,z-b.z};}
    V operator*(double a) const {return {x*a,y*a,z*a};}
};
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
double norm(V a){return std::sqrt(dot(a,a));}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
struct S {V x,v;S operator+(S b)const{return {x+b.x,v+b.v};}S operator*(double a)const{return {x*a,v*a};}};
using Row=std::array<S,MAXN>;
using VRow=std::array<V,MAXN>;
S cubic(S a,S b,double h,double f){
    const double g=1-f;
    V d=b.x-a.x;
    return {a.x+d*(f*f*(3-2*f))+a.v*(h*f*g*g)-b.v*(h*f*f*g),
            d*(6*f*g/h)+a.v*(g*(1-3*f))+b.v*(f*(3*f-2))};
}
struct Solve {
    int n,mode,k=0;
    double radius,h,swivel,phase,speed_limit;
    const double* q;
    std::vector<Row> ys;
    Row initial{};
    VRow radial{},direction{},side{};
    std::array<double,MAXN> speed{};
    double delays[MAXN][MAXN]{};
    double min_jac=1e12,max_gap_error=0,max_velocity=0,radial_error=0;
    double min_gap=1e12,min_delay=1e12,analytic_speed_bound=0;
    long long roots=0,overlaps=0;
    std::function<S(int,double)> alternate_past;
    int capacity=0;
    int support_until=-1;
    const Row& stored(int t)const{
        if(capacity&&t<std::max(0,k-capacity+1))throw 6;
        return ys[capacity?t%capacity:t];
    }
    void append(int t,const Row& y){
        if(capacity&&t>=capacity)ys[t%capacity]=y;
        else ys.push_back(y);
    }
    void setup(const double* x,const double* v) {
        for(int i=0;i<n;++i){
            const int j=3*i;
            initial[i]={{x[j],x[j+1],x[j+2]},{v[j],v[j+1],v[j+2]}};
            speed[i]=norm(initial[i].v);
            radial[i]=initial[i].x*(1/radius);
            direction[i]=speed[i]>0?initial[i].v*(1/speed[i]):V{};
            side[i]=cross(radial[i],direction[i]);
            // All winding and basis angles use the dimensionless time t*speed/R.
            analytic_speed_bound=std::max(analytic_speed_bound,speed[i]*(1+std::abs(phase)+std::abs(swivel)));
        }
    }
    S past(int i,double t)const{
        if(alternate_past)return alternate_past(i,t);
        if(speed[i]==0)return initial[i];
        double u=t*speed[i]/radius;
        double alpha=u,beta=0,da=1,db=0;
        if(phase!=0){alpha+=phase*(1-std::cos(u));da+=phase*std::sin(u);}
        if(swivel!=0){beta=swivel*std::sin(u);db=swivel*std::cos(u);}
        double ca=std::cos(alpha),sa=std::sin(alpha);
        V e=direction[i],f=side[i];
        if(swivel!=0){
            double cb=std::cos(beta),sb=std::sin(beta);
            e=direction[i]*cb+side[i]*sb;f=side[i]*cb-direction[i]*sb;
        }
        return {(radial[i]*ca+e*sa)*radius,((e*ca-radial[i]*sa)*da+f*(sa*db))*speed[i]};
    }
    S sample(int i,double delay,double hh,const Row& y)const{
        if(delay<hh)return cubic(stored(k)[i],y[i],hh,1-delay/hh);
        double age=delay-hh;
        if(age>=k*h)return past(i,k*h-age);
        double cells=age/h;
        int back=int(cells);
        double frac=cells-back;
        int newer=k-back;
        if(frac==0)return stored(newer)[i];
        return cubic(stored(newer-1)[i],stored(newer)[i],h,1-frac);
    }
    int field(const Row& y,double hh,Row& out,VRow& support,VRow& net){
        for(int i=0;i<n;++i){
            const S& a=stored(k)[i]; const S& b=y[i];
            double speed_check=std::max(norm(a.v),norm(b.v));
            if(hh>0)speed_check=std::max(speed_check,norm((b.x-a.x)*(3/hh)-a.v-b.v));
            max_velocity=std::max(max_velocity,speed_check);
            if(!(speed_check<speed_limit))return 1;
        }
        for(int i=0;i<n;++i){
            V interaction{};
            double sphere_chord_sum=0;
            for(int j=0;j<n;++j){
                if(i==j)continue;
                double now=norm(y[i].x-y[j].x);
                min_gap=std::min(min_gap,now);
                if(now==0)continue;
                double lo=0, hi=std::max(2*now,delays[i][j]*1.2);
                double age=delays[i][j]>0?std::min(delays[i][j],hi):now;
                auto calc=[&](double tau,V& r,double& d,double& jac){
                    const S s=sample(j,tau,hh,y);r=y[i].x-s.x;d=norm(r);
                    jac=d>0 ? 1-dot(r,s.v)/d : 1;
                };
                V r{};double d,jac;
                calc(hi,r,d,jac);
                while(hi<d){
                    hi*=2;calc(hi,r,d,jac);
                    if(!std::isfinite(hi))return 2;
                }
                for(int attempt=0;;++attempt){
                    calc(age,r,d,jac);
                    if(!(jac>0.))return 2;
                    double res=age-d;
                    if(d>0&&std::abs(res)<4e-14*std::max(1.,now))break;
                    if(attempt>80)return 2;
                    if(res>0)hi=age;else lo=age;
                    double next=age-res/jac;
                    age=next>lo&&next<hi?next:(lo+hi)/2;
                }
                delays[i][j]=age;
                min_jac=std::min(jac,min_jac);
                max_gap_error=std::max(std::abs(d-age),max_gap_error);
                min_delay=std::min(d,min_delay);
                ++roots;if(age<hh)++overlaps;
                double z=1+d*d;
                double weight=q[i]*q[j]/(z*std::sqrt(z)*jac);
                interaction=interaction+r*weight;
                sphere_chord_sum+=weight*d*d/(2*radius);
            }
            net[i]=interaction;
            support[i]={};
            if(mode){
                V u=y[i].x*(1/norm(y[i].x));
                const double requested=-(dot(y[i].v,y[i].v)/radius+dot(u,interaction));
                support[i]=u*requested;
                if(hh==0)radial_error=std::max(radial_error,std::abs(dot(u,interaction)-sphere_chord_sum));
            }
            out[i]={y[i].v,interaction+support[i]};
        }
        return 0;
    }
    Row stage(const Row& d,double amt){
        Row z{};
        for(int i=0;i<n;++i)z[i]=stored(k)[i]+d[i]*amt;
        return z;
    }
};
void write(double* buf,int& p,V v){buf[p++]=v.x;buf[p++]=v.y;buf[p++]=v.z;}
} // namespace

static int integrate(Solve& s,int steps,int stride,double* obs,double* telemetry,int* emitted,
                     double torus_b=0.,double torus_band=0.){
    int n=s.n,mode=s.mode;double h=s.h,radius=s.radius,speed_limit=s.speed_limit;
    s.ys.reserve(s.capacity?s.capacity:steps+1);s.append(0,s.initial);
    if(s.analytic_speed_bound>=speed_limit)return 3;
    int record=0,status=0;Row a{},b{},c{},d{};VRow support{},net{};
    for(s.k=0;s.k<=steps;++s.k){
        s.mode=mode&&(s.support_until<0||s.k<s.support_until);
        if((status=s.field(s.stored(s.k),0,a,support,net)))break;
        bool departed=false;
        if(torus_band>0)for(int i=0;i<n;++i){
            V pos=s.stored(s.k)[i].x;
            if(torus_b<0){
                if(std::abs(norm(pos)-radius)>=radius*torus_band)departed=true;
            }else{
                const double tube=std::hypot(std::hypot(pos.x,pos.y)-radius,pos.z);
                if(std::abs(tube-radius*torus_b)>=radius*torus_b*torus_band)departed=true;
            }
        }
        if(s.k%stride==0||s.k==steps||departed){
            int at=record++*(1+12*n);obs[at++]=s.k*h;
            for(int i=0;i<n;++i){write(obs,at,s.stored(s.k)[i].x);write(obs,at,s.stored(s.k)[i].v);write(obs,at,net[i]);write(obs,at,support[i]);}
        }
        if(departed){status=5;break;}
        if(s.k==steps)break;
        Row y=s.stage(a,.5*h);
        if((status=s.field(y,.5*h,b,support,net)))break;
        y=s.stage(b,.5*h);
        if((status=s.field(y,.5*h,c,support,net)))break;
        y=s.stage(c,h);
        if((status=s.field(y,h,d,support,net)))break;
        for(int i=0;i<n;++i){
            y[i]=s.stored(s.k)[i]+(a[i]+b[i]*2+c[i]*2+d[i])*(h/6);
            if(s.mode){
                V u=y[i].x*(1/norm(y[i].x));y[i].x=u*radius;
                y[i].v=y[i].v-u*dot(y[i].v,u);
            }
            // The next accepted-history cubic will be sampled independently of the RK stages.
            double bound=std::max(norm(y[i].v),norm((y[i].x-s.stored(s.k)[i].x)*(3/h)-s.stored(s.k)[i].v-y[i].v));
            s.max_velocity=std::max(s.max_velocity,bound);
            if(!(bound<speed_limit)){status=1;break;}
        }
        if(status)break;
        s.append(s.k+1,y);
    }
    *emitted=record;
    double values[]={double(s.k)*h,s.min_jac,s.max_gap_error,s.max_velocity,s.radial_error,s.min_gap,s.min_delay,double(s.roots),double(s.overlaps),s.analytic_speed_bound};
    std::copy(std::begin(values),std::end(values),telemetry);
    return status;
}

extern "C" int evolve_sphere(int n,int mode,double radius,double h,int steps,int stride,double phase,double swivel,
                            double speed_limit,const double* q,const double* x,const double* v,
                            double* obs,double* telemetry,int* emitted){
    if(n<1||n>MAXN||!(h>0)||stride<1)return 4;
    Solve s{n,mode,0,radius,h,swivel,phase,speed_limit,q,{}};
    s.setup(x,v);
    return integrate(s,steps,stride,obs,telemetry,emitted);
}

extern "C" int evolve_quartet(int n,double radius,double aspect,double omega,int harmonic,double h,int steps,int stride,
                             double band,const double* q,const double* waves,double* obs,double* telemetry,int* emitted){
    if(n<1||n>MAXN||!(h>0)||stride<1)return 4;
    Solve s{n,0,0,radius,h,0,0,.98,q,{}};
    const int width=3+2*harmonic;
    s.alternate_past=[=](int i,double time){
        const double* c=waves+i*width;
        double theta=c[2]+c[1]*omega*time,rate=c[1];
        for(int k=1;k<=harmonic;++k){
            const double sn=std::sin(k*omega*time),cs=std::cos(k*omega*time);
            theta+=c[1+2*k]*sn+c[2+2*k]*(cs-1);
            rate+=k*(c[1+2*k]*cs-c[2+2*k]*sn);
        }
        const double sn=std::sin(theta),cs=std::cos(theta),a=std::sqrt(1-aspect*aspect);
        return S{{radius*a*cs,radius*(c[0]*aspect+sn),radius*aspect*cs},
                  {-radius*a*sn*rate*omega,radius*cs*rate*omega,-radius*aspect*sn*rate*omega}};
    };
    for(int i=0;i<n;++i){
        s.initial[i]=s.alternate_past(i,0);
        const double* c=waves+i*width;
        double bound=std::abs(c[1]);
        for(int k=1;k<=harmonic;++k)bound+=k*std::hypot(c[1+2*k],c[2+2*k]);
        s.analytic_speed_bound=std::max(s.analytic_speed_bound,radius*omega*bound);
    }
    if(band>0)s.capacity=32+int(std::ceil(12*radius/h));
    try{return integrate(s,steps,stride,obs,telemetry,emitted,aspect,band);}
    catch(int status){return status;}
}

extern "C" int evolve_free_until_band(int n,double radius,double h,int steps,int stride,double phase,double swivel,
                                     double speed_limit,const double* q,const double* x,const double* v,
                                     double* obs,double* telemetry,int* emitted,double band){
    if(n<1||n>MAXN||!(h>0)||stride<1||!(band>0))return 4;
    Solve s{n,0,0,radius,h,swivel,phase,speed_limit,q,{}};
    s.setup(x,v);
    s.capacity=32+int(std::ceil(12*radius*(1+band)/h));
    try{return integrate(s,steps,stride,obs,telemetry,emitted,-1.,band);}
    catch(int status){return status;}
}

extern "C" int release_warmed_sphere(int n,double radius,double h,int steps,int stride,int warm_steps,
                                     double speed_limit,const double* q,const double* x,const double* v,
                                     double* obs,double* telemetry,int* emitted,double band){
    if(n<1||n>MAXN||!(h>0)||stride<1||warm_steps<0||!(band>0))return 4;
    Solve s{n,1,0,radius,h,0,0,speed_limit,q,{}};
    s.setup(x,v);s.support_until=warm_steps;
    s.capacity=32+int(std::ceil(12*radius*(1+band)/h));
    try{return integrate(s,steps,stride,obs,telemetry,emitted,-1.,band);}
    catch(int status){return status;}
}
