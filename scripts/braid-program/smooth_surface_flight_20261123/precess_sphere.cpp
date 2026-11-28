// Complete, strictly subwake, retarded acceleration for a rigidly precessing pattern.
#include <algorithm>
#include <cmath>
#include <vector>
struct V {double x,y,z;};
static V plus(V a,V b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
static V sub(V a,V b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
static V times(double d,V a){return {d*a.x,d*a.y,d*a.z};}
static double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static double norm(V a){return std::sqrt(dot(a,a));}
static V crossz(V a){return {-a.y,a.x,0.};}
static V rz(V a,double t){double c=std::cos(t),s=std::sin(t);return {c*a.x-s*a.y,s*a.x+c*a.y,a.z};}
static V ry(V a,double c,double s){return {c*a.x+s*a.z,a.y,-s*a.x+c*a.z};}
struct Move { V x,v,b; };
static Move curve(V p,double outer,double inner,double cb,double sb,double k,double l){
    V body=rz(p,inner);V y=ry(body,cb,sb);V dy=ry(crossz(body),cb,sb);V d2y=ry(crossz(crossz(body)),cb,sb);
    V vel=plus(times(k,crossz(y)),times(l,dy));
    V acc=plus(plus(times(k*k,crossz(crossz(y))),times(2*k*l,crossz(dy))),times(l*l,d2y));
    return {rz(y,outer),rz(vel,outer),rz(acc,outer)};
}
extern "C" int precess_eval(int n,const double* xyz,const double* q,int nr,const int* reps,int nt,
                           const double* phases,double R,double k,double l,double beta,double* out,
                           double* acc,double* field,double* diag){
    double cb=std::cos(beta),sb=std::sin(beta),mind=1.e6,minD=1.e6,maxerr=0.;
    std::vector<V> points;for(int j=0;j<n;++j)points.push_back({xyz[3*j],xyz[3*j+1],xyz[3*j+2]});
    if(std::abs(k)+std::abs(l)>=.999 || R<=0.)return 1;
    for(int t=0;t<nt;++t){
        double u=phases[t];
        for(int a=0;a<nr;++a){
            int i=reps[a];auto rec=curve(points[i],0.,u,cb,sb,k,l);V sum{};
            for(int j=0;j<n;++j){
                if(i==j)continue;
                double lo=0.,hi=2.00000001,d=norm(sub(points[i],points[j]));mind=std::min(d,mind);
                if(d<1e-9)return 2;
                V r{};double D=1.,g=0.;
                for(int z=0;;++z){
                    auto em=curve(points[j],-k*d,u-l*d,cb,sb,k,l);
                    r=sub(rec.x,em.x);double dist=norm(r);g=d-dist;D=1.-dot(r,em.v)/dist;
                    if(D<=0)return 3;
                    if(std::abs(g)<4.e-15)break;
                    if(z>=64)return 4;
                    if(g>0)hi=d;else lo=d;
                    double trial=d-g/D;d=(lo<trial && trial<hi)?trial:(lo+hi)/2.;
                }
                double den=1.+R*R*d*d;
                sum=plus(sum,times(q[i]*q[j]*R*R/(den*std::sqrt(den)*D),r));
                minD=std::min(D,minD);maxerr=std::max(maxerr,std::abs(g));
            }
            size_t p=(static_cast<size_t>(t)*nr+a)*3;
            for(int h=0;h<3;++h){double x=h==0?sum.x:(h==1?sum.y:sum.z);
                double b=h==0?rec.b.x:(h==1?rec.b.y:rec.b.z);
                field[p+h]=x;acc[p+h]=b;out[p+h]=x-b;}
        }
    }
    diag[0]=mind;diag[1]=minD;diag[2]=maxerr;return 0;
}
