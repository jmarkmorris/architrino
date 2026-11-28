// First variation of the full spatial law along an exactly symmetric small block.
#define main radial_research_cli
#include "smooth-hypercube-breathers.cpp"
#undef main
using V3=std::array<F,3>;
V3 scale(F c,V3 v){return {c*v[0],c*v[1],c*v[2]};}
V3 plus(V3 u,V3 v){return {u[0]+v[0],u[1]+v[1],u[2]+v[2]};}
F prod(V3 a,V3 b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
struct VNode {F t,b,db,c,dc;};
VNode dense(VNode x,VNode y,F t){
    Node b=cubic({x.t,x.b,x.db},{y.t,y.b,y.db},t);
    Node c=cubic({x.t,x.c,x.dc},{y.t,y.c,y.dc},t);return {t,b.a,b.v,c.a,c.v};
}
struct Variation{
    Field& base;std::vector<VNode> knots{{0,1,0,0,0}};
    VNode at(F t,VNode trial)const{
        if(t<=0)return {t,1,0,0,0};
        if(t>=knots.back().t)return dense(knots.back(),trial,t);
        auto r=std::lower_bound(knots.begin(),knots.end(),t,[](VNode n,F z){return n.t<z;});
        if(r==knots.begin())return *r;return dense(*(r-1),*r,t);
    }
    VNode rates(VNode now){
        Node rx=base.sample(now.t,base.knots.back());
        int d=base.dim;F bb=0,cc=0;
        for(int k=1;k<=d;++k){
            F R0=std::sqrt(F(k))*std::abs(rx.a),R=R0,r=0,J=1;Node src{};
            if(R0==0){ // isolated coincidence has no strictly past ordinary rows
                continue;
            }
            F aplus=0,aminus=0;
            for(int it=0;it<30;++it){
                src=base.sample(now.t-R,base.knots.back());
                aplus=(rx.a+src.a)/2;aminus=(rx.a-src.a)/2;
                r=std::hypot(std::sqrt(F(k))*aplus,std::sqrt(F(d-k))*aminus);
                J=1-src.v*((d-k)*aminus-k*aplus)/(2*r);
                if(std::abs(R-r)<1e-16L*(1+r))break;R-=(R-r)/J;
            }
            VNode s=at(now.t-R,now);
            F g=1/std::pow(1+r*r,1.5L);
            if(d==2){
                int multiplicity=k==1?2:1;
                bb+=multiplicity*g/J*((k%2?-1:1)*now.b-s.b);continue;
            }
            F srcAcc=src.t<=0?0:base.accel(src);
            for(int mask=1;mask<8;++mask){
                if(__builtin_popcount(unsigned(mask))!=k)continue;
                V3 eps{},dr{},n{},vel{},acc{};
                for(int j=0;j<3;++j){
                    eps[j]=(mask&(1<<j))?-1:1;
                    dr[j]=eps[j]<0?aplus:aminus;n[j]=dr[j]/r;
                    vel[j]=eps[j]*src.v/2;acc[j]=eps[j]*srcAcc/2;
                }
                F p=k%2?-1:1;
                V3 u=plus({now.b,now.c,now.c},scale(-p,{s.b,eps[0]*eps[1]*s.c,eps[0]*eps[2]*s.c}));
                V3 dv=scale(p,{s.db,eps[0]*eps[1]*s.dc,eps[0]*eps[2]*s.dc});
                F ds=-prod(n,u)/J; V3 dq=plus(u,scale(-ds,vel));dv=plus(dv,scale(ds,acc));
                V3 dn=scale(1/r,plus(dq,scale(-prod(n,dq),n)));
                F dInv=(prod(dn,vel)+prod(n,dv))/(J*J);
                V3 H=plus(dq,scale(-3*prod(dr,dq)/(1+r*r),dr));
                V3 delta=scale(p*g,plus(scale(1/J,H),scale(dInv,dr)));
                bb+=delta[0];cc+=(delta[1]+delta[2])/2;
            }
        }
        return {0,now.db,bb,now.dc,cc};
    }
    void step(F h){
        VNode l=knots.back();
        auto add=[&](VNode a,F dt){return VNode{l.t+dt,l.b+dt*a.b,l.db+dt*a.db,l.c+dt*a.c,l.dc+dt*a.dc};};
        VNode a=rates(l),b=rates(add(a,h/2)),c=rates(add(b,h/2)),d=rates(add(c,h));
        knots.push_back(add({0,(a.b+2*b.b+2*c.b+d.b)/6,(a.db+2*b.db+2*c.db+d.db)/6,
                                 (a.c+2*b.c+2*c.c+d.c)/6,(a.dc+2*b.dc+2*c.dc+d.dc)/6},h));
    }
};
int main(int argc,char**argv){
    if(argc!=7){std::cerr<<"dim a0 h horizon stride output\n";return 2;}
    int d=std::stoi(argv[1]);F a=std::stold(argv[2]),h=std::stold(argv[3]),t=std::stold(argv[4]),stride=std::stold(argv[5]);
    if(d!=2 && d!=3)return 2;
    Field base{d,{{0,a,0}}};int steps=std::llround(t/h),every=std::max<long>(1,std::lround(stride/h));
    for(int k=0;k<steps;++k)base.step(h);
    Variation var{base};std::ofstream out(argv[6]);
    out<<std::setprecision(17)<<"t,a,b,db,c,dc,energy_norm,integrated_abs_side,bdd,cdd\n";
    F area=0;
    for(int k=0;k<=steps;++k){
        auto z=var.knots.back();Node p=base.knots[k];
        if(k%every==0||k==steps){
            auto z2=var.rates(z);out<<p.t<<','<<p.a<<','<<z.b<<','<<z.db<<','<<z.c<<','<<z.dc<<','
                <<std::hypot(std::sqrt(F(1<<d))*z.b,z.db)<<','<<area<<','<<z2.db<<','<<z2.dc<<'\n';
        }
        if(k<steps) {area+=h*(std::abs(p.a)+std::abs(base.knots[k+1].a))/2;var.step(h);}
    }
    std::cout<<"d "<<d<<" a "<<a<<" completed t="<<t<<std::endl;
}
