// Independent central shooting of three ordered superwake members (++-).
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <stdexcept>
#include <string>
#include <vector>

using State=std::array<double,8>;
constexpr std::array<int,2> normals{1,-1};
double f(double x){return x/std::pow(1+x*x,1.5);}
double F(double u,double x){return f(x/(u-1))/(u-1)-f(x/(u+1))/(u+1);}
double V(double u,double x){return 1/std::hypot(1.,x/(u-1))-1/std::hypot(1.,x/(u+1));}
struct Source {
 double u,H,dt=.03125;
 std::vector<std::array<double,2>> track{{H,0}};
 std::array<double,2> past(double d) {
  auto add=[this](std::array<double,2> z,double h){
   auto fun=[this](std::array<double,2> t){return std::array<double,2>{t[1],-F(u,t[0])};};
   auto shift=[](auto a,auto b,double h){return std::array<double,2>{a[0]+h*b[0],a[1]+h*b[1]};};
   auto k1=fun(z),k2=fun(shift(z,k1,h/2)),k3=fun(shift(z,k2,h/2)),k4=fun(shift(z,k3,h));
   for(int j=0;j<2;j++)z[j]+=h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6;
   return z;};
  size_t idx=static_cast<size_t>(d/dt);
  while(track.size()<=idx)track.push_back(add(track.back(),dt));
  auto z=add(track[idx],d-idx*dt);z[1]*=-1;return z;
 }
 State init(double gap,double p) {
  State s{H,0,H+gap,p,0,0,0,0};
  for(int i=0;i<2;i++) {
   double lo=0,hi=gap/(u-normals[i]);
   for(int j=0;j<45;j++){double d=(lo+hi)/2;
    if((u-normals[i])*d+past(d)[0]>s[2])hi=d;else lo=d;}
   double d=(lo+hi)/2;s[4+2*i]=d;s[5+2*i]=past(d)[1];
  }
  return s;
 }
};
State rhs(const State& z,double u){
 State out{z[1],-F(u,z[0]),z[3],F(u,z[2]),0,0,0,0};
 for(int i=0;i<2;i++){
  int idx=4+2*i,n=normals[i];double d=z[idx],hp=z[idx+1],b=u-n,den=b-hp;
  out[idx]=(z[3]-hp)/den;
  out[idx+1]=-F(u,z[2]-b*d)*(1-out[idx]);
  out[3]+=n*f(d)/den;
 } return out;
}
State shifted(const State& s,const State& k,double h){State out=s;for(int i=0;i<8;i++)out[i]+=h*k[i];return out;}
void step(State& s,double u,double h){
 auto a=rhs(s,u),b=rhs(shifted(s,a,h/2),u),c=rhs(shifted(s,b,h/2),u),d=rhs(shifted(s,c,h),u);
 for(int j=0;j<8;j++)s[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6;
}
struct Result{double gap=0,p=0,E=0,minGap=1e10,time=0;int flag=0;};
Result run(State z,double u,double h,double T,bool interior=true){
 Result y;
 for(int iter=0;iter<=std::lround(T/std::abs(h));iter++){
  y.gap=z[2]-z[0];y.p=z[3]-z[1];y.E=y.p*y.p/2+V(u-z[1],y.gap);
  y.minGap=std::min(y.minGap,y.gap);y.time=iter*h;
  if(y.gap<=0){y.flag=1;return y;}
  if(u-std::max({z[1],z[3],z[5],z[7]})<=1.001){y.flag=2;return y;}
  if(z[4]<=0||z[6]<=0){y.flag=3;return y;}
  if(!std::isfinite(y.E))throw std::runtime_error("nonfinite trajectory");
  step(z,u,h);
 }
 return y;
}
void controls(){
 Source s{3,10};auto z=s.init(3,0);
 for(int i=0;i<2;i++){
  double d=z[4+2*i],b=3-normals[i];
  if(std::abs(s.past(d)[0]+b*d-13)>1e-12)throw std::runtime_error("source impulse clock");
 }
 if(std::abs(V(3,4)-(1/std::sqrt(5.)-1/std::sqrt(2.)))>1e-14)throw std::runtime_error("two affine ages");
 auto z0=z;
 for(int i=0;i<100;i++)step(z,3,.0125);
 if(std::abs(.5*z[1]*z[1]-V(3,z[0])+V(3,10))>1e-12)throw std::runtime_error("two leading bodies reflection energy");
 for(int i=0;i<100;i++)step(z,3,-.0125);
 for(int i=0;i<8;i++)if(std::abs(z[i]-z0[i])>1e-10)throw std::runtime_error("reversal");
 std::puts("Affine two-age potential, delayed-clock identity, conserved repulsive two-member energy and reversible central trajectory passed.");
}
int main(int argc,char**argv){
 if(argc==2 && std::string(argv[1])=="--controls"){controls();return 0;}
 if(argc<7)return 2;
 double u=std::stod(argv[1]),H=std::stod(argv[2]),h=std::stod(argv[3]),T=std::stod(argv[4]);
 int ng=std::stoi(argv[5]),np=std::stoi(argv[6]);
 if(F(u,H)>=0||u-std::sqrt(-2*V(u,H))<=1.001)throw std::runtime_error("leading reflection sector");
 Source src{u,H};
 std::puts("u,H,gap0,p0,inFlag,outFlag,inGap,inP,inE,outGap,outP,outE,minGapIn,minGapOut,inTime,outTime");
 for(int i=0;i<ng;i++){
  double gap=ng==1?std::stod(argv[7]):std::exp(std::log(.03*u)+i*std::log(1250.)/(ng-1));
  for(int j=0;j<np;j++){
   double p=np==1?std::stod(argv[8]):-1.3+j*(1.3+std::min(1.3,u-1.02))/(np-1);
   auto z=src.init(gap,p);auto b=run(z,u,-h,T);auto e=run(z,u,h,T);
   std::printf("%.14g,%.14g,%.14g,%.14g,%d,%d,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g\n",u,H,gap,p,b.flag,e.flag,b.gap,b.p,b.E,e.gap,e.p,e.E,b.minGap,e.minGap,b.time,e.time);
  }
 }
}
