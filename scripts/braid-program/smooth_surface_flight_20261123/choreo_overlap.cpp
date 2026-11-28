// Free Cartesian research integrator with within-step retarded roots.
// The provisional dense past ends at each RK stage's own position and velocity.
#include <tuple>
#include "choreo_release.cpp"

static State dense_stage(const State& start,const State& end,double h,double u) {
    double a=1.-u;
    Vec diff=end.x-start.x;
    return {start.x+diff*(u*u*(3.-2.*u))+start.v*(h*u*a*a)-end.v*(h*u*u*a),
            diff*(6.*u*a/h)+start.v*(a*(1.-3.*u))+end.v*(u*(3.*u-2.))};
}

static double stage_speed_bound(const State& start,const State& end,double h) {
    if(h==0.) return norm(end.v);
    // A quadratic Bezier velocity lies in the hull of three control vectors.
    Vec middle=(end.x-start.x)*(3./h)-start.v-end.v;
    return std::max({norm(start.v),norm(middle),norm(end.v)});
}

struct DenseCounter {
    long long overlaps=0,coincidences=0;
    double min_gap=1.e40;
    bool mirrored_summation=false;
};

static int dense_field(History& history,const std::vector<State>& y,double t,double interval,
                       std::vector<State>& derivative,DenseCounter& counter) {
    const int n=history.n;
    const double t0=history.done*history.h;
    for(int j=0;j<n;++j) {
        double bound=stage_speed_bound(history.stored(history.done,j),y[j],interval);
        history.maxV=std::max(history.maxV,bound);
        if(!(bound<1.)) return 1;
    }
    auto sample=[&](int j,double delay) {
        if(delay<interval && interval>0.) {
            return dense_stage(history.stored(history.done,j),y[j],interval,1.-delay/interval);
        }
#ifdef RELATIVE_DELAY_SAMPLING
        // The source time is represented by its age from the most recently
        // accepted node. Computing (t-delay)/h loses fractional-step precision
        // on long histories, even when the age spans only a fraction of a step.
        const double age=std::max(0.,delay-interval);
        const int first=std::max(0,history.done-history.capacity+1);
        if(first && age>=(history.done-first)*history.h) return history.stored(first,j);
        if(age>=history.done*history.h) return history.past(j,history.done*history.h-age);
        const double cells=age/history.h;const int back=static_cast<int>(std::floor(cells));
        const int newer=history.done-back;const double frac=cells-back;
        if(frac==0.) return history.stored(newer,j);
        if(newer-1<std::max(0,history.done-history.capacity+1)) throw 5;
        return dense_stage(history.stored(newer-1,j),history.stored(newer,j),history.h,1.-frac);
#else
        return history.sample(j,std::min(t0,t-delay));
#endif
    };
    const int oldest=std::max(0,history.done-history.capacity+1);
#ifdef RELATIVE_DELAY_SAMPLING
    const double available=oldest ? interval+(history.done-oldest)*history.h : std::numeric_limits<double>::infinity();
#else
    const double available=oldest ? t-oldest*history.h : std::numeric_limits<double>::infinity();
#endif
    for(int i=0;i<n;++i) {
        Vec acceleration{};
        for(int entry=0;entry<n;++entry) {
            int j=entry;
            // Reflected receivers sum reflected source orders. At the midpoint,
            // pair opposite labels consecutively. This only changes summation order.
            if(counter.mirrored_summation) {
                if(i<n/2) j=n-1-entry;
                else if(i==n/2) j=entry%2==0 ? entry/2:n-1-entry/2;
            }
            if(i==j) continue;
            const double now=norm(y[i].x-y[j].x);
            counter.min_gap=std::min(counter.min_gap,now);
            // Under a strict subwake bound, exact present coincidence has no
            // strictly past partner root. No finite separation gets this branch.
            if(now==0.) {++counter.coincidences;continue;}
            const double lo0=0.;
            double lo=lo0,hi=std::min(2.*now,available);
            auto evaluate=[&](double tau) {
                State source=sample(j,tau);
                Vec r=y[i].x-source.x;
                double d=norm(r);
                double D=d>0. ? 1.-dot(r,source.v)/d : 1.;
                return std::tuple<Vec,double,double>{r,d,D};
            };
            auto [r,d,D]=evaluate(hi);
            while(hi<d) {
                if(hi==available) return 5;
                hi=std::min(2.*hi,available);
                std::tie(r,d,D)=evaluate(hi);
            }
            double tau=std::min(now,hi),g=0.;
            for(int k=0;;++k) {
                std::tie(r,d,D)=evaluate(tau);
                if(!(D>0.)) return 1;
                g=tau-d;
                if(d>0. && std::abs(g)<5e-14*std::max({d,now,1.})) break;
                if(k==90) return 3;
                if(g>0.) hi=tau;else lo=tau;
                double next=tau-g/D;
                tau=next>lo && next<hi ? next:(lo+hi)/2.;
                if(tau==lo || tau==hi) {
                    std::tie(r,d,D)=evaluate(tau);g=tau-d;
                    if(d>0. && D>0. && std::abs(g)<3e-13*std::max(1.,d)) break;
                    return 3;
                }
            }
            if(tau<interval) ++counter.overlaps;
            double u=1.+d*d;
            acceleration=acceleration+r*(history.signs[i]*history.signs[j]/(u*std::sqrt(u)*D));
            history.minD=std::min(history.minD,D);
            history.maxResidual=std::max(history.maxResidual,std::abs(g));
            history.minTau=std::min(history.minTau,tau);
            ++history.nroots;
            if(t-tau>0.) ++history.npositivePast;
        }
        derivative[i]={y[i].v,acceleration};
    }
    return 0;
}

static int integrate_dense(int n,int kind,const double* cyl,const double* curve,const double* q,
        double rate,double vmax,const double* kick,double gamma,double h,int steps,int stride,
        double depth,double major,double tube,double limit,double* samples,double* times,double* initial,double* diag) {
    History hist(n,cyl,q,0.,kick,gamma,h,steps,kind,curve,1.,rate,depth);
    std::vector<State> y(n),trial(n),k1(n),k2(n),k3(n),k4(n);
    for(int j=0;j<n;++j) {
        y[j]=hist.stored(0,j)=hist.past(j,0.);
        Vec v={kick[3*j],kick[3*j+1],kick[3*j+2]};
        double bound=vmax+std::abs(gamma)*norm(v);
        if(kind==-3) {
            const Vec im={curve[10*j],curve[10*j+1],curve[10*j+2]};
            bound=vmax+(std::abs(gamma)+std::abs(rate))*(norm(v)+norm(im));
        }
        hist.maxV=std::max(hist.maxV,bound);
    }
    if(!(hist.maxV<1.))return 4;
    int written=0;
    auto save=[&](){
        times[written]=hist.done*h;
        for(int j=0;j<n;++j) {
            double* row=samples+6*(static_cast<size_t>(written)*n+j);
            auto [x,v]=y[j];row[0]=x.x;row[1]=x.y;row[2]=x.z;row[3]=v.x;row[4]=v.y;row[5]=v.z;
        }
        ++written;
    };
    auto stage=[&](const std::vector<State>& d,double dt) {
        for(int j=0;j<n;++j)trial[j]={y[j].x+d[j].x*dt,y[j].v+d[j].v*dt};
    };
    save();
    DenseCounter counter;
    counter.mirrored_summation=(kind==-3 || kind==3) && n%2==1;
    int status=0;
    auto heartbeat=std::chrono::steady_clock::now();
    try {
        for(int k=0;k<steps;++k) {
            double t=k*h;
            if(k%2048==0 && std::chrono::steady_clock::now()-heartbeat>=std::chrono::seconds(30)) {
                std::fprintf(stderr,"within-step release n=%d t=%.7f accepted=%d/%d short roots=%lld\n",n,t,k,steps,counter.overlaps);
                std::fflush(stderr);heartbeat=std::chrono::steady_clock::now();
            }
            if((status=dense_field(hist,y,t,0.,k1,counter))) break;
            if(k==0)for(int j=0;j<n;++j) {initial[3*j]=k1[j].v.x;initial[3*j+1]=k1[j].v.y;initial[3*j+2]=k1[j].v.z;}
            stage(k1,h/2.);
            if((status=dense_field(hist,trial,t+h/2.,h/2.,k2,counter))) break;
            stage(k2,h/2.);
            if((status=dense_field(hist,trial,t+h/2.,h/2.,k3,counter))) break;
            stage(k3,h);
            if((status=dense_field(hist,trial,t+h,h,k4,counter))) break;
            bool outside=false;
            for(int j=0;j<n;++j) {
                trial[j]={y[j].x+(k1[j].x+k2[j].x*2.+k3[j].x*2.+k4[j].x)*(h/6.),
                          y[j].v+(k1[j].v+k2[j].v*2.+k3[j].v*2.+k4[j].v)*(h/6.)};
                const double bound=stage_speed_bound(y[j],trial[j],h);
                hist.maxV=std::max(hist.maxV,bound);
                if(!(bound<1.)) {status=1;break;}
                if(limit>0.) {
                    Vec x=trial[j].x;
                    double distance=std::hypot(std::hypot(x.x,x.y)-major,x.z);
#ifdef TRAVELING_RELEASE
                    if(major<0.)distance=std::hypot(std::hypot(x.x,x.y),major*x.z);
#endif
                    outside|=std::abs(distance/tube-1.)>=limit;
                }
            }
            if(status)break;
            ++hist.done;
            for(int j=0;j<n;++j) hist.stored(hist.done,j)=y[j]=trial[j];
            if(hist.done%stride==0 || hist.done==steps || outside)save();
            if(outside){status=6;break;}
        }
    } catch(int reason){status=reason;}
    if(times[written-1]<hist.done*h)save();
    diag[0]=hist.done;diag[1]=written;diag[2]=hist.minD;diag[3]=hist.maxResidual;
    diag[4]=hist.maxV;diag[5]=hist.minTau;diag[6]=hist.nroots;diag[7]=hist.npositivePast;
    diag[8]=counter.overlaps;diag[9]=counter.coincidences;diag[10]=counter.min_gap;
    return status;
}

extern "C" int choreo_dense_release(int n,int H,const double* c,const double* embedding,const double* q,
        double omega,double vmax,const double* kick,double gamma,double h,int steps,int stride,
        double depth,double major,double tube,double limit,double* samples,double* times,double* initial,double* diag) {
    order=H;mode_order=-1;coeffs.assign(c,c+4*H+2);
    std::vector<double> dummy(3*n,0.);
    return integrate_dense(n,2,dummy.data(),embedding,q,omega,vmax,kick,gamma,h,steps,stride,
                           depth,major,tube,limit,samples,times,initial,diag);
}
extern "C" int chain_dense_release(int n,const double* cyl,const double* imaginary,const double* q,
        double nu,const double* kick,double gamma,double h,int steps,int stride,
        double depth,double* samples,double* times,double* initial,double* diag) {
    return integrate_dense(n,-3,cyl,imaginary,q,nu,0.,kick,gamma,h,steps,stride,
                           depth,0.,1.,0.,samples,times,initial,diag);
}

extern "C" int chain_wave_release(int n,int H,const double* waveform,const double* q,double omega,double vmax,
        const double* perturb,double gamma,int K,double alpha,double nu,double scale,const double* real,const double* imag,
        double h,int steps,int stride,double depth,double* samples,double* times,double* init,double* diag) {
    chain_order=H;chain_mode_order=K;chain_mode_alpha=alpha/omega;chain_mode_nu=nu/omega;chain_mode_scale=scale;
    chain_coefficients.assign(waveform,waveform+n*(2*H+1));
    if(K>=0){
        chain_modes.resize(static_cast<size_t>(n)*(2*K+1)*3);
        for(size_t i=0;i<chain_modes.size();++i)chain_modes[i]={real[i],imag[i]};
    }
    std::vector<double> dummy(3*n,0.),embed(10*n,0.);
    for(int j=0;j<n;++j)embed[10*j+3]=j;
    int status=integrate_dense(n,3,dummy.data(),embed.data(),q,omega,vmax,perturb,gamma,h,steps,stride,
                       depth,0.,1.,0.,samples,times,init,diag);
    chain_mode_order=-1;return status;
}

#ifdef TRAVELING_RELEASE
extern "C" int twisted_dense_free(int n,int H,const double* c,const double* embedding,const double* q,
        double omega,double vmax,const double* kick,double gamma,double h,int steps,int stride,
        double depth,double major,double tube,double limit,double* y,double* t,double* a,double* diag) {
    order=H;mode_order=-1;coeffs.assign(c,c+3*(2*H+1));std::vector<double> dummy(3*n,0.);
    return integrate_dense(n,4,dummy.data(),embedding,q,omega,vmax,kick,gamma,h,steps,stride,
                           depth,major,tube,limit,y,t,a,diag);
}
#endif

#ifdef MATCHED_POPULATION_RELEASE
extern "C" int population_dense_mode(int n,int H,const double* c,const double* embedding,const double* q,
        double rate,double vmax,int K,int cyclic,double alpha,double nu,double scale,const double* real,
        const double* imag,double step,int steps,int stride,double depth,double* y,double* t,double* initial,double* diag) {
    order=H;mode_order=K;sector=cyclic;growth_over_w=alpha/rate;shift_over_w=nu/rate;mode_scale=scale;
    coeffs.assign(c,c+4*H+2);mode_coeff.resize(2*(2*K+1)*3);
    for(size_t j=0;j<mode_coeff.size();++j) mode_coeff[j]={real[j],imag[j]};
    std::vector<double> zero(3*n);
    int status=integrate_dense(n,2,zero.data(),embedding,q,rate,vmax,zero.data(),0.,step,steps,stride,
            depth,0.,1.,0.,y,t,initial,diag);
    mode_order=-1;
    return status;
}
#endif
