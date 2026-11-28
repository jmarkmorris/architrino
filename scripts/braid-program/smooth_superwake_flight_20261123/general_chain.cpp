// All members have independent periodic positions and share the same free equation.
// Reuse the derivative basis and its capacity from the symmetric-chain search.
#include "../smooth_surface_flight_20261123/chain_breather.cpp"

extern "C" int general_chain(int n,int H,const double* coeff,const double* signs,double w,
                             int nt,const double* phases,int derivative,double* residual,
                             double* jac,double* diag) {
    if(n<2||H<1||H>harmonic_max||w<=0)return 1;
    const int width=2*H+1,npar=n*width+1;
    double bound=0.,minimum=1e80,min_j=1.,max_g=0.,max_v=0.;
    std::vector<Point> present(n);
    for(int i=0;i<n;++i){
        double size=std::abs(coeff[i*width]);
        for(int k=1;k<=H;++k)size+=std::hypot(coeff[i*width+2*k-1],coeff[i*width+2*k]);
        bound=std::max(bound,size);
    }
    for(int l=0;l<nt;++l){
        for(int i=0;i<n;++i)curve(coeff+i*width,H,phases[l],present[i]);
        for(int i=0;i<n;++i){
            const auto& rx=present[i]; const int row=l*n+i;
            double* J=jac+static_cast<size_t>(row)*npar;
            if(derivative)std::fill(J,J+npar,0.);
            max_v=std::max(max_v,std::abs(w*rx.v));
            double a=-w*w*rx.a;
            for(int j=0;j<n;++j){
                if(j==i)continue;
                const double now=rx.x-present[j].x;
                minimum=std::min(minimum,std::abs(now));
                if(now==0.)return 2;
                const double normal=now>0?1.:-1.;
                double t=std::abs(now),lo=0.,hi=2*bound+1e-8,r=0.,v=0.,acc=0.,d=0.;
                Point src;
                for(int it=0;;++it){
                    curve(coeff+j*width,H,phases[l]-w*t,src);
                    r=rx.x-src.x;v=w*src.v;acc=w*w*src.a;d=1-normal*v;
                    if(d<=0.)return 1;
                    const double g=t-normal*r;
                    if(std::abs(g)<7e-15*std::max(1.,bound)){max_g=std::max(max_g,std::abs(g));break;}
                    if(it>=70)return 3;
                    if(g>0)hi=t;else lo=t;
                    const double next=t-g/d;
                    t=lo<next&&next<hi?next:(lo+hi)/2;
                }
                min_j=std::min(min_j,d);
                const double den=1+r*r,base=signs[i]*signs[j]/(den*std::sqrt(den));
                a+=base*r/d;
                if(derivative){
                    const double hx=base*((1-3*r*r/den)/(d*d)-r*acc/(d*d*d));
                    const double hv=base*r*normal/(d*d);
                    for(int k=0;k<width;++k){
                        J[i*width+k]+=hx*rx.b[k];
                        J[j*width+k]+=-hx*src.b[k]+hv*w*src.d[k];
                    }
                    J[npar-1]+=(hx*t*v+hv*(v-t*acc))/w;
                }
            }
            residual[row]=a;
            if(derivative){
                for(int k=0;k<width;++k)J[i*width+k]-=w*w*rx.dd[k];
                J[npar-1]-=2*w*rx.a;
            }
        }
    }
    diag[0]=minimum;diag[1]=min_j;diag[2]=max_g;diag[3]=max_v;
    return 0;
}
