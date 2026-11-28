// Full linearized reception rows along an independently supplied temporal baseline.
// A Bloch wave along x has separate x and y polarizations; all physical images remain.
#define main original_bulk_cli
#include "smooth-bulk-retarded-release.cpp"
#undef main
#include <complex>
#include <sstream>
using Z=std::complex<double>;
struct S{double x,v,a;};
struct Mode{Z u{},v{};};
using Modes=std::vector<Mode>;
struct Var{
 double a,h,T0,L=.25,kick=.01,rh;int nk;
 std::vector<S> ref; std::vector<std::vector<Mode>> knots;std::vector<double> q,ky;
 Solver base;
 Var(double a,double h,double T0,double T,std::string refpath,std::string coeff,std::string perp):
     a(a),h(h),T0(T0),q{0.,std::acos(-1.)/4,std::acos(-1.)/2,std::acos(-1.)*3/4,std::acos(-1.)},base(a,h,T,kick,coeff){
   nk=q.size();std::ifstream in(refpath);std::string line;std::getline(in,line);std::vector<double> times;
   while(std::getline(in,line)){std::replace(line.begin(),line.end(),',',' ');std::istringstream inp(line);double t,x,v,acc;
     if(inp>>t>>x>>v>>acc){times.push_back(t);ref.push_back({x,v,acc});}}
   if(times.size()<2 || times.back()<T-1e-8)throw std::runtime_error("baseline coverage");rh=times[1]-times[0];
   std::ifstream py(perp);double k,v;while(py>>k>>v)ky.push_back(v);
   if(ky.size()!=base.wave.size())throw std::runtime_error("transverse static coefficients");
   knots.push_back(Modes(2*nk,Mode{{0,0},{1,0}}));
 }
 S nominal(double t)const{
   if(t<=-L)return{};if(t<=0){double u=t/L;return {kick*t*(1+u)*(1+u),kick*(1+u)*(1+3*u),kick*(4+6*u)/L};}
   auto j=std::min(std::size_t(t/rh),ref.size()-2);double u=(t-j*rh)/rh;auto s=ref[j],r=ref[j+1];
   double w=(r.x-s.x)/rh,c=3*w-2*s.v-r.v,d=s.v+r.v-2*w;
   // Use separately evaluated nominal acceleration for the source acceleration coefficient.
   return{s.x+rh*u*(s.v+u*(c+u*d)),s.v+u*(2*c+3*u*d),s.a+u*(r.a-s.a)};
 }
 Mode sampled(int j,double t,double trialTime,const Modes& trial)const{
   if(t<=T0-L)return{};if(t<=T0){double u=(t-T0)/L;return {(t-T0)*(1+u)*(1+u),(1+u)*(1+3*u)};}
   auto idx=std::min(std::size_t((t-T0)/h),knots.size()-1);double t0=T0+idx*h;
   Mode l=knots[idx][j];if(t<=t0)return l;
   Mode r=idx+1==knots.size()?trial[j]:knots[idx+1][j];double width=idx+1==knots.size()?trialTime-t0:h;
   if(width<=0)return l;double u=(t-t0)/width;Z w=(r.u-l.u)/width,c=3.*w-2.*l.v-r.v,d=l.v+r.v-2.*w;
   return {l.u+width*u*(l.v+u*(c+u*d)),l.v+u*(2.*c+3.*u*d)};
 }
 Modes rates(double time,const Modes& trial)const{
   auto t=nominal(time);double hold[2]={0,0},front=time+L;
   for(std::size_t i=0;i<base.wave.size();++i){double cs=std::cos(base.wave[i]*t.x);hold[0]+=base.weight[i]*base.wave[i]*cs;hold[1]+=ky[i]*cs;}
   Modes out(2*nk);
   for(auto row:base.rows){
     if(row.length>front+std::abs(t.x))break;
     double dx=t.x-row.x,r0=std::sqrt(dx*dx+row.rho2);if(r0>=front)continue;
     double zz=1+r0*r0,gg=1/(zz*std::sqrt(zz)),p=row.sign,cnt=row.count;
     hold[0]-=p*cnt*gg*(1-3*dx*dx/zz);hold[1]-=p*cnt*gg*(1-1.5*row.rho2/zz);
     if(row.self)continue;
     double R=r0,r=0,nx=0,J=1;S src{};
     for(int it=0;it<30;++it){src=nominal(time-R);dx=t.x-row.x-p*src.x;r=std::sqrt(dx*dx+row.rho2);
       nx=r==0?0:dx/r;J=1-p*src.v*nx;
       if(std::abs(R-r)<3e-13*(1+r))break;if(it==29 || J<=0)throw std::runtime_error("baseline root failed");R-=(R-r)/J;}
     double g=1/std::pow(1+r*r,1.5),V=p*src.v,A=p*src.a,ns=nx*V;
     double m[2],n[2];
     for(int pol=0;pol<2;++pol){
       double n2=pol==0?nx*nx:(r==0?0:row.rho2/(2*r*r));
       m[pol]=p*cnt*g*(1/J+(pol==0?2*V*nx/(J*J):0)+n2/(J*J*J)*(V*V-ns-r*nx*A-3*r*r*J/(1+r*r)));
       n[pol]=p*cnt*g*r*n2/(J*J);hold[pol]+=m[pol];
     }
     if(time-R<=T0-L)continue;
     int mx=std::lround(row.x/a);
     for(int j=0;j<nk;++j){
       Z phase=std::polar(1.,mx*q[j]);
       for(int pol=0;pol<2;++pol){int k=pol*nk+j;Mode z=sampled(k,time-R,time,trial);
         if(p<0){z.u=-std::conj(z.u);z.v=-std::conj(z.v);}
         out[k].v+=phase*(-m[pol]*z.u+n[pol]*z.v);
       }
     }
   }
   for(int pol=0;pol<2;++pol)for(int j=0;j<nk;++j){int k=pol*nk+j;out[k].u=trial[k].v;out[k].v+=hold[pol]*trial[k].u;}
   return out;
 }
 Modes add(Modes k,double dt)const{auto l=knots.back();for(std::size_t i=0;i<l.size();++i){l[i].u+=dt*k[i].u;l[i].v+=dt*k[i].v;}return l;}
 void step(double t){
   auto k1=rates(t,knots.back()),k2=rates(t+h/2,add(k1,h/2)),k3=rates(t+h/2,add(k2,h/2)),k4=rates(t+h,add(k3,h));
   auto z=knots.back();for(std::size_t i=0;i<z.size();++i){z[i].u+=(h/6)*(k1[i].u+2.*k2[i].u+2.*k3[i].u+k4[i].u);
     z[i].v+=(h/6)*(k1[i].v+2.*k2[i].v+2.*k3[i].v+k4[i].v);}
   knots.push_back(z);
 }
};
int main(int argc,char**argv){
 if(argc!=9){std::cerr<<"a h T0 T baseline xcoeff ycoeff output\n";return 2;}
 double a=std::stod(argv[1]),h=std::stod(argv[2]),T0=std::stod(argv[3]),T=std::stod(argv[4]);
 Var s(a,h,T0,T,argv[5],argv[6],argv[7]);int nt=std::llround((T-T0)/h),stride=std::max(1,int(std::llround(.125/h)));
 std::ofstream out(argv[8]);out<<std::setprecision(17)<<"t,polarization,q_over_pi,optical_position,optical_velocity,acoustic_position,acoustic_velocity\n";
 for(int j=0;j<=nt;++j){
  double t=T0+j*h;if(j%stride==0 || j==nt){for(int pol=0;pol<2;++pol)for(int i=0;i<s.nk;++i){Mode z=s.knots.back()[pol*s.nk+i];
    out<<t<<','<<pol<<','<<s.q[i]/std::acos(-1.)<<','<<z.u.real()<<','<<z.v.real()<<','<<z.u.imag()<<','<<z.v.imag()<<'\n';}out.flush();}
  if(j==nt)break;if(j && j%128==0)std::cout<<"progress "<<t<<'/'<<T<<std::endl;s.step(t);
 }
}
