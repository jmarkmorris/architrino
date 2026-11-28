// Freely required acceleration on a group of circular paths. Their common
// radius about the origin follows from spatial symmetry alone.
#include <algorithm>
#include <array>
#include <cmath>

using Point=std::array<double,3>;
Point scaled(Point v,double a){return {v[0]*a,v[1]*a,v[2]*a};}
Point add(Point v,Point w){return {v[0]+w[0],v[1]+w[1],v[2]+w[2]};}
Point sub(Point v,Point w){return add(v,scaled(w,-1));}
double dot(Point v,Point w){return v[0]*w[0]+v[1]*w[1]+v[2]*w[2];}
struct Circle {
    Point offset,cosine,sine;
    Point pos(double c,double s)const{return add(offset,add(scaled(cosine,c),scaled(sine,s)));}
    Point tangent(double c,double s)const{return sub(scaled(sine,c),scaled(cosine,s));}
};
extern "C" int spherical_group(int count,const Circle* members,const double* sign,double R,double beta,
                   const double* phases,int samples,double* residual,double* minDistance){
    if(!(R>0&&beta>0&&beta<1)||count<2)return 1;
    const auto &reference=members[0];
    const double maxAlpha=2.000000001*beta*(1+std::sqrt(dot(reference.offset,reference.offset)));
    *minDistance=1e50;
    for(int i=0;i<samples;i++){
        double th=phases[i],ct=std::cos(th),st=std::sin(th);
        Point x=reference.pos(ct,st),required=add(scaled(reference.cosine,-ct),scaled(reference.sine,-st)),sum{};
        for(int j=1;j<count;j++){
            const auto&path=members[j];
            Point current=sub(x,path.pos(ct,st));
            double initial=std::sqrt(dot(current,current));
            *minDistance=std::min(*minDistance,initial);
            if(initial<2e-14)continue;
            double lo=0,hi=maxAlpha,alpha=beta*initial,dist=0,jac=0;
            Point r;
            for(int it=0;it<72;it++){
                double c=std::cos(th-alpha),s=std::sin(th-alpha);
                r=sub(x,path.pos(c,s));dist=std::sqrt(dot(r,r));
                if(!(dist>0))return 2;
                jac=1-beta*dot(r,path.tangent(c,s))/dist;
                double defect=alpha-beta*dist;
                if(std::abs(defect)<3e-14*(1+alpha))break;
                if(it==71||!(jac>0))return 3;
                if(defect>0)hi=alpha;else lo=alpha;
                double next=alpha-defect/jac;
                alpha=(next>lo&&next<hi)?next:(lo+hi)/2;
            }
            double one=1+R*R*dist*dist;
            sum=add(sum,scaled(r,sign[0]*sign[j]*R*R/(beta*beta*jac*one*std::sqrt(one))));
        }
        for(int k=0;k<3;k++)residual[3*i+k]=sum[k]-required[k];
    }
    return 0;
}
