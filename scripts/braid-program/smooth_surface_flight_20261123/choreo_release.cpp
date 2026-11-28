// Supply a Fourier prehistory to the controlled free Cartesian release instrument.
// Every post-release degree of freedom is the same three-dimensional state as in release.cpp.
#include "paths.hpp"
#include <vector>
#include <complex>
static thread_local std::vector<double> coeffs;
static thread_local int order=0;
static thread_local int mode_order=-1,sector=0;
static thread_local double growth_over_w=0,shift_over_w=0,mode_scale=0;
static thread_local std::vector<std::complex<double>> mode_coeff;

static thread_local int chain_order=0,chain_mode_order=-1;
static thread_local double chain_mode_alpha=0.,chain_mode_nu=0.,chain_mode_scale=0.;
static thread_local std::vector<double> chain_coefficients;
static thread_local std::vector<std::complex<double>> chain_modes;

static CurvePoint chain_wave(const double* member,double phase) {
    const int index=static_cast<int>(member[3]);
    const double* coeff=chain_coefficients.data()+index*(2*chain_order+1);
    CurvePoint out={{0.,0.,coeff[0]},{0.,0.,0.},{0.,0.,0.}};
    std::complex<double> unit=std::polar(1.,phase),power(1.,0.);
    for(int k=1;k<=chain_order;++k) {
        power*=unit;
        auto wave=power*std::complex<double>(coeff[2*k-1],-coeff[2*k]);
        out.x[2]+=wave.real();out.v[2]-=k*wave.imag();
    }
    if(chain_mode_order>=0) {
        power=std::polar(1.,-chain_mode_order*phase);
        auto envelope=std::polar(chain_mode_scale*std::exp(chain_mode_alpha*phase),chain_mode_nu*phase);
        const int width=2*chain_mode_order+1;
        for(int j=0;j<width;++j,power*=unit) {
            std::complex<double> derivative(chain_mode_alpha,chain_mode_nu+j-chain_mode_order);
            for(int k=0;k<3;++k) {
                auto u=chain_modes[(index*width+j)*3+k]*power*envelope;
                out.x[k]+=u.real();out.v[k]+=(derivative*u).real();
            }
        }
    }
    return out;
}

static CurvePoint fourier_curve(int kind,const double* p,double phase){
#ifdef TRAVELING_RELEASE
    if(kind==4) {
        const int width=2*order+1;double az=p[0]+p[3]*phase;
        double u[3]={},v[3]={};const auto base=std::polar(1.,phase+p[2]);
        for(int i=0;i<3;++i) {
            const double* c=coeffs.data()+i*width;u[i]=c[0];std::complex<double> power(1.,0.);
            for(int k=1;k<=order;++k) {
                power*=base;const auto term=power*std::complex<double>(c[2*k-1],-c[2*k]);
                u[i]+=term.real();v[i]-=k*term.imag();
            }
        }
        double ca=std::cos(az),sa=std::sin(az);double vx=v[0]-p[3]*u[1],vy=v[1]+p[3]*u[0];
        return {{ca*u[0]-sa*u[1],sa*u[0]+ca*u[1],p[1]*u[2]},
                {ca*vx-sa*vy,sa*vx+ca*vy,p[1]*v[2]},{0.,0.,0.}};
    }
#endif
    if(kind==3)return chain_wave(p,phase);
    if(kind!=2)return curve_point(kind,p,phase);
    int width=2*order+1;double u=phase+p[2],cc=std::cos(u),ss=std::sin(u),c=1.,s=0.;
    double r=coeffs[0],z=coeffs[width],dr=0,dz=0;
    for(int k=1;k<=order;++k){
        double next=c*cc-s*ss;
        s=s*cc+c*ss;c=next;
        int i=2*k-1;
        r+=coeffs[i]*c+coeffs[i+1]*s;
        z+=coeffs[width+i]*c+coeffs[width+i+1]*s;
        dr+=k*(-coeffs[i]*s+coeffs[i+1]*c);
        dz+=k*(-coeffs[width+i]*s+coeffs[width+i+1]*c);
    }
    double ca=std::cos(p[0]),sa=std::sin(p[0]);
    CurvePoint result={{r*ca,r*sa,z*p[1]},{dr*ca,dr*sa,dz*p[1]},{0,0,0}};
    if(mode_order>=0){
        int side=p[2]>1?1:0, width=2*mode_order+1;
        std::complex<double> unit=std::polar(1.,phase), h=std::polar(1.,-mode_order*phase);
        std::complex<double> factor=std::polar(mode_scale*std::exp(growth_over_w*phase),
                                               shift_over_w*phase+sector*p[0]);
        double add[3]={},vel[3]={};
        for(int i=0;i<width;++i,h*=unit){
            std::complex<double> d(growth_over_w,shift_over_w+i-mode_order);
            for(int k=0;k<3;++k){
                auto v=mode_coeff[(side*width+i)*3+k]*h*factor;
                add[k]+=v.real();vel[k]+=(d*v).real();
            }
        }
        result.x[0]+=ca*add[0]-sa*add[1];result.x[1]+=sa*add[0]+ca*add[1];result.x[2]+=p[1]*add[2];
        result.v[0]+=ca*vel[0]-sa*vel[1];result.v[1]+=sa*vel[0]+ca*vel[1];result.v[2]+=p[1]*vel[2];
    }
    return result;
}
#define curve_point fourier_curve
#define release unused_choreo_circle
#define release_paths unused_choreo_general_path
#include "release.cpp"
#undef curve_point
#undef release
#undef release_paths
extern "C" int choreo_release(int n,int H,const double* c,const double* embedding,const double* q,
    double omega,double vmax,const double* perturb,double gamma,double step,int steps,int stride,
    double retention,double* y,double* ts,double* initial,double* diagnostics){
    order=H;mode_order=-1;
    coeffs.assign(c,c+(4*H+2));std::vector<double> dummy(3*n,0);
    return simulate(n,dummy.data(),q,0.,perturb,gamma,step,steps,stride,y,ts,initial,diagnostics,
                    2,embedding,1.,omega,vmax,retention,0.);
}

extern "C" int choreo_mode_release(int n,int H,const double* c,const double* embedding,const double* q,
        double omega,double vmax,int K,int cyclic,double alpha,double nu,double scale,const double* real,
        const double* imag,double step,int steps,int stride,double retention,double* y,double* ts,double* initial,double* diag){
    order=H;mode_order=K;sector=cyclic;growth_over_w=alpha/omega;shift_over_w=nu/omega;mode_scale=scale;
    coeffs.assign(c,c+4*H+2);mode_coeff.resize(2*(2*K+1)*3);
    for(size_t k=0;k<mode_coeff.size();++k)mode_coeff[k]={real[k],imag[k]};
    std::vector<double> dummy(3*n,0);
    int status=simulate(n,dummy.data(),q,0.,dummy.data(),0.,step,steps,stride,y,ts,initial,diag,
                        2,embedding,1.,omega,vmax,retention,0.);
    mode_order=-1;
    return status;
}
