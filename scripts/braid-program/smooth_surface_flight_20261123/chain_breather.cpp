// 1D periodic, midpoint-inverted chains. The whole waveform and period are unknown.
#include <algorithm>
#include <array>
#include <cmath>
#include <vector>
constexpr int harmonic_max=96;
struct Point {
    double x=0.,v=0.,a=0.;
    std::array<double,2*harmonic_max+1> b{},d{},dd{};
};
static void curve(const double* coefficients,int H,double phase,Point& p) {
    p.x=coefficients[0];p.v=0.;p.a=0.;p.b[0]=1.;
    double c=1.,s=0.,basecos=std::cos(phase),basesin=std::sin(phase);
    for(int k=1;k<=H;++k) {
        double next=c*basecos-s*basesin;
        s=s*basecos+c*basesin;c=next;int j=2*k-1;
        p.b[j]=c;p.b[j+1]=s;p.d[j]=-k*s;p.d[j+1]=k*c;
        p.dd[j]=-k*k*c;p.dd[j+1]=-k*k*s;
        double h=coefficients[j]*c+coefficients[j+1]*s;
        p.x+=h;p.v+=k*(-coefficients[j]*s+coefficients[j+1]*c);p.a-=k*k*h;
    }
}
extern "C" int chain_periodic(int m,int H,const double* coeff,double w,int nt,const double* phases,
                             int want_derivative,double* residual,double* jac,double* diag) {
    if(m<1||H<1||H>harmonic_max||w<=0.)return 1;
    int width=2*H+1,npar=m*width+1;
    double radial_bound=0.,mind=1e60,minD=1.,maxg=0.,maxv=0.;
    std::vector<Point> present(m);
    for(int k=0;k<m;++k){
        double bound=std::abs(coeff[k*width]);
        for(int h=1;h<=H;++h)bound+=std::hypot(coeff[k*width+2*h-1],coeff[k*width+2*h]);
        radial_bound=std::max(radial_bound,bound);
    }
    for(int t=0;t<nt;++t){
        for(int k=0;k<m;++k)curve(coeff+k*width,H,phases[t],present[k]);
        for(int i=1;i<=m;++i){
            auto& target=present[i-1];
            double sum=0.;int row=t*m+i-1;double* J=jac+static_cast<size_t>(row)*npar;
            if(want_derivative)std::fill(J,J+npar,0.);
            maxv=std::max(maxv,std::abs(w*target.v));
            for(int j=-m;j<=m;++j){
                if(j==i)continue;
                int k=std::abs(j)-1,side=j>0?1:(j<0?-1:0);
                const bool fixed=j==0;
                const double sigma=(i+std::abs(j))%2?-1.:1.;
                double now=target.x-(fixed?0.:side*present[k].x);
                mind=std::min(mind,std::abs(now));
                if(now==0.)return 2;
                double n=now>0?1.:-1.,tau=std::abs(now),lo=0.,hi=2*radial_bound+1e-9;
                double r=now,v=0.,acc=0.,D=1.,g=0.;
                Point source;
                if(!fixed){
                    for(int it=0;;++it){
                        curve(coeff+k*width,H,phases[t]-w*tau,source);
                        r=target.x-side*source.x;v=side*w*source.v;acc=side*w*w*source.a;
                        D=1.-n*v;g=tau-n*r;
                        if(D<=0.)return 1;
                        if(std::abs(g)<7e-15*std::max(1.,radial_bound))break;
                        if(it==70)return 3;
                        if(g>0)hi=tau;else lo=tau;
                        double step=tau-g/D;
                        tau=(step>lo && step<hi)?step:(lo+hi)/2;
                    }
                }
                double den=1+r*r,base=sigma/(den*std::sqrt(den));
                sum+=base*r/D;
                minD=std::min(minD,D);maxg=std::max(maxg,std::abs(g));
                if(!want_derivative)continue;
                double field_x=base*((1-3*r*r/den)/(D*D)-r*acc/(D*D*D));
                double field_v=base*r*n/(D*D);
                for(int h=0;h<width;++h)J[(i-1)*width+h]+=field_x*target.b[h];
                if(!fixed){
                    for(int h=0;h<width;++h)J[k*width+h]+=side*(-field_x*source.b[h]+field_v*w*source.d[h]);
                    J[npar-1]+=(field_x*tau*v+field_v*(v-tau*acc))/w;
                }
            }
            residual[row]=sum-w*w*target.a;
            if(want_derivative) {
                for(int h=0;h<width;++h)J[(i-1)*width+h]-=w*w*target.dd[h];
                J[npar-1]-=2*w*target.a;
            }
        }
    }
    diag[0]=mind;diag[1]=minD;diag[2]=maxg;diag[3]=maxv;
    return 0;
}
