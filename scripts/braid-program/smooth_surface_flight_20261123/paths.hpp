// Dimensionless circular/elliptical sections or toroidal winding curves.
// Derivatives are with respect to the common phase. Each row has ten coefficients.
#pragma once
#include <cmath>
struct CurvePoint { double x[3],v[3],a[3]; };
inline CurvePoint curve_point(int kind,const double* p,double phase){
    CurvePoint y{};
    if(kind==0){
        double speed=p[9],c=std::cos(speed*phase),s=std::sin(speed*phase);
        for(int k=0;k<3;++k){
            double delta=p[3+k]*c+p[6+k]*s;
            y.x[k]=p[k]+delta;
            y.v[k]=speed*(-p[3+k]*s+p[6+k]*c);
            y.a[k]=-speed*speed*delta;
        }
    }else{
        double a=p[0]+p[2]*phase,b=p[1]+p[3]*phase,ratio=p[4];
        double ca=std::cos(a),sa=std::sin(a),cb=std::cos(b),sb=std::sin(b);
        double radius=1+ratio*cb,vr=-ratio*sb*p[3],ar=-ratio*cb*p[3]*p[3]-radius*p[2]*p[2];
        double vt=radius*p[2],at=2*vr*p[2];
        y={{radius*ca,radius*sa,ratio*sb},
           {vr*ca-vt*sa,vr*sa+vt*ca,ratio*p[3]*cb},
           {ar*ca-at*sa,ar*sa+at*ca,-ratio*p[3]*p[3]*sb}};
    }
    return y;
}
