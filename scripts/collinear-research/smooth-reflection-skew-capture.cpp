// Free axial reflecting pair with a three-dimensional, angular-momentum bearing receiver.
#include <array>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <string>
#include <stdexcept>
#include <vector>
using S=std::array<double,8>; // A-frame lag and speed, two Cartesian transverse positions/speeds, B ages.
double profile(double d){const double b=1+d*d;return 1/(b*std::sqrt(b));}
double f(double d){return d*profile(d);}
double axial(double u,double x){return f(x/(u-1))/(u-1)-f(x/(u+1))/(u+1);}
double V(double u,double x,double r){
 double a=u*u-1,b=x*x-a*r*r;if(b<0||x<0)return NAN;double disc=std::sqrt(b);
 return 1/std::hypot(1.,(u*x+disc)/a)-1/std::hypot(1.,(u*x-disc)/a);
}
struct Orbit{
 double u,H,dt,asymptote;
 double stageJac=1e100,stageAge=1e100,stageSpeed=1e100,stageNorm=1e100;
 bool requireAxialWake=true;
 bool sparseFarTrack=false;
 std::vector<std::array<double,2>> farTrack;
 std::vector<std::array<double,2>> track;
 Orbit(double u_,double H_,double dt_=.03125):u(u_),H(H_),dt(dt_),asymptote(std::sqrt(-2*V(u,H,0))),track{{H,0}}{
  if(axial(u,H)>=0||u-asymptote<=1.00001)throw std::runtime_error("inadmissible reflection");
 }
 std::array<double,2> at(double t){
  double elapsed=std::abs(t);
  if(!std::isfinite(t)||elapsed>1e7)throw 7;
  double origin=0,dt=this->dt;
  std::vector<std::array<double,2>>* active=&track;
  if(sparseFarTrack && elapsed>2048){
   if(farTrack.empty())farTrack.push_back(at(2048));
   active=&farTrack;origin=2048;dt=16;
  }
  auto& tab=*active;
  size_t i=size_t((elapsed-origin)/dt);
  while(tab.size()<=i+1){
   auto [x,h]=tab.back();double a=-axial(u,x),hb=h+dt*a/2,b=-axial(u,x+dt*h/2),hc=h+dt*b/2,c=-axial(u,x+dt*hb/2),d=-axial(u,x+dt*hc);
   tab.push_back({x+dt*(h+2*hb+2*hc+h+dt*c)/6,h+dt*(a+2*b+2*c+d)/6});
  }
  auto [x,v]=tab[i];auto [end,w]=tab[i+1];double e=(elapsed-origin-i*dt)/dt;
  const double slope=(end-x)/dt,b=3*slope-2*v-w,c=v+w-2*slope;
  return {x+dt*e*(v+e*(b+c*e)),(t<0?-1:1)*(v+e*(2*b+3*c*e))};
 }
 double axialDisplacement(double t,double R,double d){return u*d+at(t-d)[0]-R;}
 double residual(double t,double R,double perp,double d){return std::hypot(axialDisplacement(t,R,d),perp)-d;}
 S init(double t,double gap,double rho,double p,double vr,double vt){
  auto [H0,h0]=at(t);double R=H0+gap;
  double lo=0,hi=gap/(u-asymptote);
  for(int k=0;k<45;k++){double d=(lo+hi)/2;if(axialDisplacement(t,R,d)>0)hi=d;else lo=d;}
  const double axialZero=(lo+hi)/2;
  const double far=(gap+rho)/(u-asymptote-1)+1;
  double middle=axialZero;
  if(middle<=rho){
   // On x>=0, the squared cone residual is strictly convex: its
   // second derivative is 2(v_B²-1-x a_B)>0 throughout the reflection.
   lo=axialZero;hi=far;
   for(int j=0;j<45;j++){double d=(lo+hi)/2;auto q=at(t-d);
    if((u*d+q[0]-R)*(u-q[1])>d)hi=d;else lo=d;}
   middle=(lo+hi)/2;
   if(residual(t,R,rho,middle)>=0)throw 1;
  }
  S s{R,p+h0,rho,vr,0,vt,0,0};
  for(int id=0;id<2;id++){
   lo=id?middle:0;hi=id?far:middle;
   if(residual(t,R,rho,hi)*(id?1:-1)<=0)throw 1;
   for(int k=0;k<45;k++){double d=(lo+hi)/2;if((residual(t,R,rho,d)>0)==bool(id))hi=d;else lo=d;}
   s[6+id]=(lo+hi)/2;
  }return s;
 }
 S rhs(double t,const S& s){
  S q{s[1],0,s[3],0,s[5],0,0,0};double rho2=s[2]*s[2]+s[4]*s[4];
  double a=u*u-1,delta=s[0]*s[0]-a*rho2;
  stageSpeed=std::min(stageSpeed,u-s[1]);
  double norm=std::hypot(u-s[1],std::hypot(s[3],s[5]));stageNorm=std::min(stageNorm,norm);
  if(delta<=0||s[0]<=0||(requireAxialWake && u-s[1]<=1.0001))throw 2;
  if(!requireAxialWake && norm<=1.00002)throw 6;
  for(int j=0;j<2;j++)for(int i=0;i<2;i++){
   double d,dx,v;
   if(j==0){d=(u*s[0]+(i?1:-1)*std::sqrt(delta))/a;dx=u*d-s[0];v=u;}
   else {d=s[6+i];auto b=at(t-d);dx=u*d+b[0]-s[0];v=u-b[1];}
   double h=1-dx*v/d;
   stageJac=std::min(stageJac,i?-h:h);stageAge=std::min(stageAge,d);
   if(d<=0||(i?-h:h)<.005)throw 3;
   double K=profile(d)/std::abs(h);
   q[1]+=K*dx;q[3]-=K*s[2];q[5]-=K*s[4];
   if(j)q[6+i]=(dx*(u-s[1]-v)+s[2]*s[3]+s[4]*s[5])/(d*h);
  }
  return q;
 }
 void project(double t,S& s){
  if(s[6]>=s[7])throw 3;
  for(int i:{6,7}){
   double d=s[i],r=std::hypot(s[2],s[4]);
   for(int j=0;j<3;j++){
    auto [Q,P]=at(t-d);double x=u*d+Q-s[0],dist=std::hypot(x,r),h=1-x*(u-P)/dist;
    if((i==7?-h:h)<.005)throw 3;
    double correction=(dist-d)/h;d+=correction;
    if(std::abs(correction)<1e-10)break;
    if(std::abs(correction)>.05*(1+d))throw 4;
   }
   if(d<=0||std::abs(residual(t,s[0],r,d))>1e-8*(1+d))throw 4;
   s[i]=d;
  }
 }
 void step(double t,S& s,double h){
  auto shift=[&](const S& k,double v){S b=s;for(int i=0;i<8;i++)b[i]+=v*k[i];return b;};
  S a=rhs(t,s),b=rhs(t+h/2,shift(a,h/2)),c=rhs(t+h/2,shift(b,h/2)),d=rhs(t+h,shift(c,h));
  for(int i=0;i<8;i++)s[i]+=h*(a[i]+2*b[i]+2*c[i]+d[i])/6;
  project(t+h,s);
 }
};
struct Result {double T=0,g=0,p=0,rho=0,E=0,min=1e10,Lerror=0,axialVelocity=0,transverseSpeed=0,radialVelocity=0,pairEnergy=0,stageJac=0,stageAge=0,stageSpeed=0,stageNorm=0;int flag=0;};
Result run(Orbit& orbit,S s,double t0,double end,double dt){
 Result r;orbit.stageJac=orbit.stageAge=orbit.stageSpeed=orbit.stageNorm=1e100;
 double L=s[2]*s[5]-s[4]*s[3];double t=t0;
 for(int i=0;i<=std::lround(std::abs(end-t0)/dt);i++){
  auto [H,P]=orbit.at(t);r.T=t;r.g=s[0]-H;r.p=s[1]-P;r.rho=std::hypot(s[2],s[4]);r.min=std::min(r.min,r.g);
  r.E=(r.p*r.p+s[3]*s[3]+s[5]*s[5])/2+V(orbit.u-P,r.g,r.rho);
  r.pairEnergy=(r.p*r.p+s[3]*s[3]+s[5]*s[5])/2+1/std::hypot(1.,s[7])-1/std::hypot(1.,s[6]);
  r.axialVelocity=orbit.u-s[1];r.transverseSpeed=std::hypot(s[3],s[5]);r.radialVelocity=r.rho?(s[2]*s[3]+s[4]*s[5])/r.rho:0;
  r.Lerror=std::max(r.Lerror,std::abs(s[2]*s[5]-s[4]*s[3]-L));
  r.stageJac=orbit.stageJac;r.stageAge=orbit.stageAge;r.stageSpeed=orbit.stageSpeed;r.stageNorm=orbit.stageNorm;
  if(r.g<=0){r.flag=5;return r;}
  try{orbit.step(t,s,end>t0?dt:-dt);}catch(int code){r.flag=code;return r;}
  t+=end>t0?dt:-dt;
 }return r;
}
void controls(){
 Orbit b(3,6);auto z=b.init(0,6,0,.2,0,0);auto q=b.rhs(0,z);
 const double expected=axial(3,12)+f(z[7])/(2-b.at(-z[7])[1])-f(z[6])/(4-b.at(-z[6])[1]);
 if(std::abs(q[1]-expected)>1e-12||q[3]!=0)throw std::runtime_error("axial limit");
 auto a=b.init(0,6,1,.1,.02,.25);auto y=run(b,a,0,3,.03125);
 if(y.flag||y.Lerror>1e-9)throw std::runtime_error("angular conservation");
 auto fwd=a;for(int i=0;i<32;i++)b.step(i/32.,fwd,1/32.);
 for(int i=32;i>0;i--)b.step(i/32.,fwd,-1/32.);
 for(int i=0;i<8;i++)if(std::abs(a[i]-fwd[i])>1e-9)throw std::runtime_error("reversibility");
 Orbit nearlyAffine(3,300);auto grazing=nearlyAffine.init(0,3.6,1.24,0,0,.1);
 for(int i:{6,7}){double d=grazing[i],R=grazing[0];auto z=nearlyAffine.at(-d);
  double x=nearlyAffine.u*d+z[0]-R;
  if(x<=0||std::abs(nearlyAffine.residual(0,R,1.24,d))>2e-12 ||
     ((1-x*(3-z[1])/d)>0)!=(i==6))throw std::runtime_error("two forward-pointing simple rays");}
 Orbit sparse(2.2,3.75),dense(2.2,3.75);sparse.sparseFarTrack=true;
 for(double t:{2048.001,2091.33,3001.25,8192.25}){
  auto z=sparse.at(t),ref=dense.at(t);
  double invariant=z[1]*z[1]/2-V(2.2,z[0],0)+V(2.2,3.75,0);
  if(std::abs(z[0]-ref[0])>3.e-6 || std::abs(z[1]-ref[1])>2.e-8 || std::abs(invariant)>2.e-8)throw std::runtime_error("coarse remote leader history");
 }
 std::puts("Axial moving-source reduction, exactly conserved nonzero angular momentum, two same-side ordinary emission directions, and forward/backward recovery passed.");
}
void finish(const Result& b){std::printf(",%d,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.4g",b.flag,b.T,b.g,b.p,b.rho,b.E,b.min,b.Lerror);}
void trace(double step,double end,double u=2.2,double H0=3.75,double D0=7,double r0=2.25,double p0=-.1,double b0=0,double tangential=.5,double t0=0,bool axialGuard=true){
 Orbit orbit(u,H0);orbit.requireAxialWake=axialGuard;auto start=orbit.init(t0,D0,r0,p0,b0,tangential);
 std::puts("time,H,h,D,p,y,vy,z,vz,shortAge,longAge,energy");
 for(int dir:{-1,1}){
  auto s=start;
  for(int i=0;i<=std::lround(std::abs(end-dir*t0)/step);i++){
   double t=t0+dir*i*step;auto [H,h]=orbit.at(t);double D=s[0]-H,p=s[1]-h;
   double E=(p*p+s[3]*s[3]+s[5]*s[5])/2+1/std::hypot(1.,s[7])-1/std::hypot(1.,s[6]);
   if((dir<0 || i>0) && i%std::max(1,int(std::lround(.125/step)))==0)
    std::printf("%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g,%.14g\n",t,H,h,D,p,s[2],s[3],s[4],s[5],s[6],s[7],E);
   orbit.step(t,s,dir*step);
  }
 }
}
// Follow the physical distance to its first maximum after a specified late gate.
// Large receiver steps are confined to large lag well outside the encounter.
void outerPassage(Orbit& orbit,S s,double t,double end,double baseStep,double gate){
 auto values=[&](double now,const S& z){
  auto [H,h]=orbit.at(now);double D=z[0]-H,p=z[1]-h;
  double r=std::hypot(z[2],z[4]),R=std::hypot(D,r),speed=(D*p+z[2]*z[3]+z[4]*z[5])/R;
  double E=(p*p+z[3]*z[3]+z[5]*z[5])/2+1/std::hypot(1.,z[7])-1/std::hypot(1.,z[6]);
  return std::array<double,6>{R,speed,D,r,E,p};
 };
 auto report=[&](const char* label,double time,const std::array<double,6>& q){
  std::printf("%s,%.14g",label,time);for(double a:q)std::printf(",%.14g",a);
  std::printf(",%.12g,%.12g\n",orbit.stageSpeed,orbit.stageJac);
 };
 std::puts("event,time,R,Rprime,D,r,E_B,Dprime,minVx,minTransmitter");
 double outer=0;int levels=0;bool passed=false;int cells=0;
 while(t<end){
  auto q=values(t,s);double h=baseStep;
  if(t>1024)h*=std::clamp(q[2]/12.,1.,1024.);
  h=std::min(h,end-t);
  if(!passed && t<gate)h=std::min(h,gate-t);
  try{orbit.step(t,s,h);}catch(int failure){report("left_valid_sector",t,q);std::printf("failure_code,%d\n",failure);return;}
  ++cells;double n=t+h;auto next=values(n,s);
  if(!passed && n>=gate){passed=true;report("late_gate",n,next);}
  if(passed && !outer && q[1]>0 && next[1]<=0){report("outer_before",t,q);report("outer_after",n,next);outer=std::max(q[0],next[0]);}
  if(outer && levels<2 && next[0]<outer*(levels==0?.9:.5)){report(levels==0?"contracted_10pct":"contracted_50pct",n,next);++levels;}
  if(outer && q[1]<0 && next[1]>=0){report("inner_before",t,q);report("inner_after",n,next);return;}
  if(n>=end){report("end",n,next);return;}t=n;
  if(cells>12000000)throw std::runtime_error("outer passage work limit");
 }
}
int main(int argc,char**argv){
 if(argc==13 && std::string(argv[1])=="--outer"){
  Orbit o(std::stod(argv[4]),std::stod(argv[5]));o.sparseFarTrack=true;
  double t=std::stod(argv[11]);auto s=o.init(t,std::stod(argv[6]),std::stod(argv[7]),std::stod(argv[8]),std::stod(argv[9]),std::stod(argv[10]));
  outerPassage(o,s,t,std::stod(argv[3]),std::stod(argv[2]),std::stod(argv[12]));return 0;
 }
 if(argc==13 && std::string(argv[1])=="--trace"){trace(std::stod(argv[2]),std::stod(argv[3]),std::stod(argv[4]),std::stod(argv[5]),std::stod(argv[6]),std::stod(argv[7]),std::stod(argv[8]),std::stod(argv[9]),std::stod(argv[10]),std::stod(argv[11]),std::stoi(argv[12])==1);return 0;}
 if(argc==11 && std::string(argv[1])=="--trace"){trace(std::stod(argv[2]),std::stod(argv[3]),std::stod(argv[4]),std::stod(argv[5]),std::stod(argv[6]),std::stod(argv[7]),std::stod(argv[8]),std::stod(argv[9]),std::stod(argv[10]));return 0;}
 if(argc==4 && std::string(argv[1])=="--trace"){trace(std::stod(argv[2]),std::stod(argv[3]));return 0;}
 if(argc==2){controls();return 0;}
 if(argc<8)return 2;
 double u=std::stod(argv[1]),H=std::stod(argv[2]),dt=std::stod(argv[3]),T=std::stod(argv[4]);
 int count=std::stoi(argv[5]),mode=std::stoi(argv[6]);std::mt19937_64 rng(std::stoull(argv[7]));
 std::uniform_real_distribution<double> draw(0,1);Orbit o(u,H);o.requireAxialWake=mode!=5;
 std::puts("u,H,t0,g0,rho,p0,vr,vt,inFlag,inT,inGap,inP,inR,inE,inMin,inLerr,outFlag,outT,outGap,outP,outR,outE,outMin,outLerr,inVx,inVt,outVx,outVt,inStageJac,inStageAge,inStageVx,outStageJac,outStageAge,outStageVx,inRadialVelocity,outRadialVelocity,inStageNorm,outStageNorm,inPairEnergy,outPairEnergy");
 for(int i=0;i<count;i++){
  double g,r,p,vr,vt,t0;
  if(mode==3||mode==5){
   if(std::scanf("%lf%lf%lf%lf%lf%lf",&t0,&g,&r,&p,&vr,&vt)!=6)return 3;
  } else if(mode==2){t0=std::stod(argv[8]);g=std::stod(argv[9]);r=std::stod(argv[10]);p=std::stod(argv[11]);vr=std::stod(argv[12]);vt=std::stod(argv[13]);}
  else if(mode==0){t0=0;g=u*std::exp(-2+draw(rng)*6);r=g/u*(.03+.91*draw(rng));p=1.8*(draw(rng)-.55);
    vr=.9*(draw(rng)-.5);vt=.01+.65*draw(rng);}
  else {t0=-T/2;auto [h,hp]=o.at(t0);double v=u-hp;
   g=u*(.2+20*draw(rng));r=g/v*(.02+.94*draw(rng));double e=.001+.32*draw(rng)*draw(rng);
   double speed=std::sqrt(2*(e-V(v,g,r)));double trans=speed*std::min(.82,1/v)*draw(rng),theta=6.283185307179586*draw(rng);
   p=-std::sqrt(speed*speed-trans*trans);vr=trans*std::cos(theta);vt=trans*std::sin(theta);}
  Result b,e;try{auto z=o.init(t0,g,r,p,vr,vt);e=run(o,z,t0,T,dt);b=run(o,z,t0,-T,dt);}catch(int code){b.flag=e.flag=code;}
  std::printf("%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g",u,H,t0,g,r,p,vr,vt);finish(b);finish(e);std::printf(",%.12g,%.12g,%.12g,%.12g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.12g,%.12g\n",b.axialVelocity,b.transverseSpeed,e.axialVelocity,e.transverseSpeed,b.stageJac,b.stageAge,b.stageSpeed,e.stageJac,e.stageAge,e.stageSpeed,b.radialVelocity,e.radialVelocity,b.stageNorm,e.stageNorm,b.pairEnergy,e.pairEnergy);
 }
}
