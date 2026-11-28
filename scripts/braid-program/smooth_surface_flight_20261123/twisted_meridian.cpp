// Free full-vector relative-periodic polygon of phase-shifted paired members.
#include <algorithm>
#include <cmath>
#include <cstring>
#include <vector>
struct V {double a[3];};
static V add(V u,V v){return {{u.a[0]+v.a[0],u.a[1]+v.a[1],u.a[2]+v.a[2]}};}
static V scale(V u,double z){return {{u.a[0]*z,u.a[1]*z,u.a[2]*z}};}
static V diff(V u,V v){return add(u,scale(v,-1));}
static V crossz(V u){return {{-u.a[1],u.a[0],0}};}
static V frame(V u,double c,double s,double f){return {{c*u.a[0]-s*u.a[1],s*u.a[0]+c*u.a[1],f*u.a[2]}};}
static double dot(V u,V v){return u.a[0]*v.a[0]+u.a[1]*v.a[1]+u.a[2]*v.a[2];}
constexpr int maxH=80;
struct Profile{V x{},u{},v{};double b[2*maxH+1]{},bp[2*maxH+1]{},bpp[2*maxH+1]{};};
static void profile(const double* a,int H,double phase,Profile& f){
    double cp=std::cos(phase),sp=std::sin(phase),c=1,s=0;int n=2*H+1;f.b[0]=1;
    for(int k=1;k<=H;++k){
        double c1=cp*c-sp*s;s=sp*c+cp*s;c=c1;int j=2*k-1;
        f.b[j]=c;f.b[j+1]=s;f.bp[j]=-k*s;f.bp[j+1]=k*c;f.bpp[j]=-k*k*c;f.bpp[j+1]=-k*k*s;
    }
    for(int i=0;i<3;++i){f.x.a[i]=f.u.a[i]=f.v.a[i]=0;for(int k=0;k<n;++k){f.x.a[i]+=a[i*n+k]*f.b[k];f.u.a[i]+=a[i*n+k]*f.bp[k];f.v.a[i]+=a[i*n+k]*f.bpp[k];}}
}
static V velocity(const Profile& f,double w,double spin){return add(scale(f.u,w),scale(crossz(f.x),spin));}
static V accel(const Profile& f,double w,double spin){return add(scale(f.v,w*w),add(scale(crossz(f.u),2*w*spin),scale(crossz(crossz(f.x)),spin*spin)));}
extern "C" int twisted_field(int m,int twist,int flip,int offset,int H,const double* coef,double w,double spin,int Q,const double* phase,int jac,double* residual,double* der,double* diag){
    if(H<1||H>maxH||m<1)return 1;constexpr double pi=3.14159265358979323846;
    const int n=2*H+1,cols=3*n+2;double bound=0;
    for(int i=0;i<3;++i){double bound_i=std::abs(coef[i*n]);for(int j=1;j<n;j+=2)bound_i+=std::hypot(coef[i*n+j],coef[i*n+j+1]);bound+=bound_i*bound_i;}
    double upper=2*std::sqrt(bound)+1e-9,mind=1e99,minD=1,maxerr=0;
    for(int jt=0;jt<Q;++jt){
        Profile rx;profile(coef,H,phase[jt],rx);V ar=accel(rx,w,spin),field{};double* row=der+jt*3*cols;
        if(jac)std::fill(row,row+3*cols,0.);
        for(int j=1;j<2*m;++j){
            int plane=j/2,sheet=j%2,vertical=(plane%2?flip:1),pol=(plane%2?twist:1)*(sheet?-1:1);
            double ang=2*pi*plane/m,base=phase[jt]+ang*offset+pi*sheet;
            Profile src;profile(coef,H,base,src);V now=frame(src.x,std::cos(ang),std::sin(ang),vertical);V r=diff(rx.x,now);
            double d=std::sqrt(dot(r,r)),lo=0,hi=upper,D=0,gap=0,ca=0,sa=0;V ev{},ea{},norm{};
            mind=std::min(mind,d);if(d<1e-11)return 2;
            for(int it=0;;++it){
                profile(coef,H,base-w*d,src);ca=std::cos(ang-spin*d);sa=std::sin(ang-spin*d);
                r=diff(rx.x,frame(src.x,ca,sa,vertical));double l=std::sqrt(dot(r,r));if(l<1e-13)return 2;norm=scale(r,1/l);
                ev=frame(velocity(src,w,spin),ca,sa,vertical);D=1-dot(norm,ev);gap=d-l;
                if(D<1e-6||it>65)return 3;if(std::abs(gap)<4e-15*std::max(1.,d))break;
                if(gap>0)hi=d;else lo=d;double next=d-gap/D;d=lo<next&&next<hi?next:.5*(lo+hi);
            }
            minD=std::min(minD,D);maxerr=std::max(maxerr,std::abs(gap));double den=1+d*d,g=pol/(den*std::sqrt(den)*D);
            field=add(field,scale(r,g));if(!jac)continue;
            ea=frame(accel(src,w,spin),ca,sa,vertical);double nv=dot(norm,ev);V pv=diff(ev,scale(norm,nv));
            double extra=(dot(pv,ev)/d-dot(norm,ea))/D;V vec=add(scale(pv,1/d),scale(norm,extra));
            V Uf=frame(src.u,ca,sa,vertical),Jp=frame(crossz(src.x),ca,sa,vertical);
            V wv=frame(add(scale(src.v,w),scale(crossz(src.u),spin)),ca,sa,vertical);
            for(int i=0;i<3;++i){V h{},ww{};
                for(int k=0;k<3;++k){h.a[k]=g*((i==k)-3*r.a[i]*r.a[k]/den+(ev.a[i]-3*d*nv*r.a[i]/den)*norm.a[k]/D+r.a[i]*vec.a[k]/D);ww.a[k]=g*r.a[i]*norm.a[k]/D;}
                double* col=row+i*cols;
                for(int k=0;k<3;++k){V axis{};axis.a[k]=1;V eje=frame(axis,ca,sa,vertical),je=frame(crossz(axis),ca,sa,vertical);
                    double hs=dot(h,eje),ws=dot(ww,eje),wt=dot(ww,je);
                    for(int p=0;p<n;++p)col[k*n+p]+=h.a[k]*rx.b[p]-hs*src.b[p]+ws*w*src.bp[p]+wt*spin*src.b[p];
                }
                col[3*n]+=d*dot(h,Uf)+dot(ww,diff(Uf,scale(wv,d)));
                col[3*n+1]+=d*dot(h,Jp)+dot(ww,diff(Jp,scale(crossz(ev),d)));
            }
        }
        V rr=diff(field,ar);for(int i=0;i<3;++i){residual[jt*3+i]=rr.a[i];if(!jac)continue;
            double* col=row+i*cols;for(int k=0;k<3;++k){V axis{};axis.a[k]=1;V J=crossz(axis),J2=crossz(J);
                for(int p=0;p<n;++p)col[k*n+p]-=w*w*axis.a[i]*rx.bpp[p]+2*w*spin*J.a[i]*rx.bp[p]+spin*spin*J2.a[i]*rx.b[p];
            }
            col[3*n]-=2*w*rx.v.a[i]+2*spin*crossz(rx.u).a[i];
            col[3*n+1]-=2*w*crossz(rx.u).a[i]+2*spin*crossz(crossz(rx.x)).a[i];
        }
    }
    diag[0]=mind;diag[1]=minD;diag[2]=maxerr;return 0;
}
