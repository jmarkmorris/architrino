// Direct Cartesian nonlinear perturbation of the full infinite breathing material.
// Current receive positions and source time are recomputed, including the static exterior.
#define LOCAL_IMPULSE_LIBRARY
#include "smooth-bulk-localized-variation.cpp"
struct Wave3{int i,j,k;double w;};
struct Physical{int x,y,z,p;bool self;V3 anchor;double age;V3 baseline,old;};
struct Nonlinear : Local {
    double eps,horizon;
    std::vector<Wave3> modes;
    int nfre=0;
    bool joint=false;P nominalStage{};double maxPhysicalSpeed=0;
    void enableJoint(){
        if(std::abs(rh-h)>1e-12)throw std::runtime_error("joint run needs the same baseline knot interval");
        base.knots.clear();
        for(int j=0;j<=std::lround(T0/h);++j)base.knots.push_back({j*h,reference[j].y,reference[j].v});
        nominalStage=base.knots.back();joint=true;
    }
    Ref at(double t)const{
        if(!joint)return Local::at(t);
        P s=base.lookup(t,nominalStage);
        return {s.x,s.v,0}; // nonlinear rows use position and velocity only
    }
    template<class Rates>void advanceTogether(double t,Rates rate){
        const P p=base.knots.back();nominalStage=p;const double a1=base.accel(p);auto k1=rate(t,history.back(),0);
        const P m{p.t+h/2,p.x+h*p.v/2,p.v+h*a1/2};nominalStage=m;
        const double a2=base.accel(m);auto k2=rate(t+h/2,add(k1,h/2),1);
        const P u{p.t+h/2,p.x+h*m.v/2,p.v+h*a2/2};nominalStage=u;
        const double a3=base.accel(u);auto k3=rate(t+h/2,add(k2,h/2),2);
        const P v{p.t+h,p.x+h*u.v,p.v+h*a3};nominalStage=v;
        const double a4=base.accel(v);auto k4=rate(t+h,add(k3,h),3);
        const P end{t+h,p.x+h*(p.v+2*m.v+2*u.v+v.v)/6,p.v+h*(a1+2*a2+2*a3+a4)/6};
        const double baseControl=3*(end.x-p.x)/h-p.v-end.v;
        Grid z=history.back();for(std::size_t j=0;j<z.size();++j){
            z[j].u+=(k1[j].u+k2[j].u*2+k3[j].u*2+k4[j].u)*(h/6);
            z[j].v+=(k1[j].v+k2[j].v*2+k3[j].v*2+k4[j].v)*(h/6);
            auto old=history.back()[j];V3 ctrl=(z[j].u-old.u)*(3/h)-z[j].v-old.v;
            V3 l=old.v,r=z[j].v,m=ctrl;l.x+=sites[j].p*p.v;r.x+=sites[j].p*end.v;m.x+=sites[j].p*baseControl;
            double bound=std::max({std::sqrt(l.dot(l)),std::sqrt(r.dot(r)),std::sqrt(m.dot(m))});
            maxPhysicalSpeed=std::max(maxPhysicalSpeed,bound);
            if(bound>=.985)throw std::runtime_error("physical Hermite velocity approaches wake speed");}
        base.knots.push_back(end);nominalStage=end;history.push_back(std::move(z));
    }
    Nonlinear(double a,double h,double T0,double T,V3 b,std::string r,std::string x,std::string y,double kick,
              double eps,std::string full):Local(a,h,T0,T,b*eps,r,x,y,kick),eps(eps),horizon(T){
        std::ifstream file(full);Wave3 g;while(file>>g.i>>g.j>>g.k>>g.w){modes.push_back(g);nfre=std::max({nfre,g.i,g.j,g.k});}
        if(modes.empty())throw std::runtime_error("full static reciprocal modes missing");}
    V3 frozen3(V3 target)const{
        double f=std::acos(-1.)/a;std::vector<V3> s(nfre+1),c(nfre+1);
        for(int i=1;i<=nfre;i+=2){double q=i*f;s[i]={std::sin(q*target.x),std::sin(q*target.y),std::sin(q*target.z)};
            c[i]={std::cos(q*target.x),std::cos(q*target.y),std::cos(q*target.z)};}
        V3 v;for(auto g:modes){v.x+=g.w*g.i*s[g.i].x*c[g.j].y*c[g.k].z;
            v.y+=g.w*g.j*c[g.i].x*s[g.j].y*c[g.k].z;v.z+=g.w*g.k*c[g.i].x*c[g.j].y*s[g.k].z;}return v*f;
    }
    V3 row(V3 d,int p,double J=1)const{double w=1+d.dot(d);return d*(p/(J*w*std::sqrt(w)));}
    std::vector<Physical> nominalRows(double time,Ref now,double margin=.75)const{
        std::vector<Physical> list;double front=time+L;int mx=std::ceil((front+std::abs(now.y)+margin+.25)/a);
        std::vector<std::vector<Tail>> group(mx*mx+1);
        for(int y=-mx;y<=mx;++y)for(int z=-mx;z<=mx;++z)if(y*y+z*z<=mx*mx)group[y*y+z*z].push_back({y,z});
        for(auto s:base.rows){if(s.length>front+std::abs(now.y)+margin)break;
            double dx0=now.y-s.x,r0=std::sqrt(dx0*dx0+s.rho2);if(r0>front+margin)continue;
            double R=r0,dx=dx0,J=1,p=s.sign;int ix=std::lround(s.x/a),q=std::lround(s.rho2/(a*a));
            if(!s.self && r0<front)for(int it=0;it<32;++it){
                auto v=at(time-R);dx=now.y-s.x-p*v.y;double r=std::sqrt(dx*dx+s.rho2);
                J=r>0?1-p*v.v*dx/r:1;
                if(std::abs(r-R)<2e-13*(1+r)){R=r;break;}
                if(it==31 || J<=.1)throw std::runtime_error("center root failed");R=std::max(0.,R-(R-r)/J);}
            for(auto u:group[q]){V3 anchor{s.x,a*u.y,a*u.z},d0{dx0,-anchor.y,-anchor.z},d{dx,-anchor.y,-anchor.z};
                V3 old=row(d0,s.sign),v=s.self?V3{}:row(d,s.sign,J);
                list.push_back({ix,u.y,u.z,s.sign,s.self,anchor,R,v,old});}
        }return list;
    }
    // p times the perturbation in the reflected frame of the receiver.
    UV get(double t,double now,const Grid& trial,int j,int p)const{
        if(j<0 || t<=T0-L)return{};
        auto z=emit(segment(t,now,trial),j);return{z.u*p,z.v*p};
    }
    int sourceId(const Site&i,const Physical&s)const{
        int x=i.x+i.p*s.x,y=i.y+i.p*s.y,z=i.z+i.p*s.z;
        if(std::max({std::abs(x),std::abs(y),std::abs(z)})>radius)return -1;
        return index[address(x,y,z)];
    }
    V3 dynamic(V3 target,const Physical&s,double t,const Grid& trial,int j,int p,bool generic)const{
        double age=s.age,J=1;V3 d{};bool ok=false;
        for(int it=0;it<28;++it){
            Ref src=at(t-age);UV v=generic?get(t-age,t,trial,j,p):UV{};
            d=target-s.anchor-v.u;d.x-=s.p*src.y;
            double r=std::sqrt(d.dot(d));V3 sv=v.v;sv.x+=s.p*src.v;
            J=r>0?1-d.dot(sv)/r:1;
            if(J<=.006)throw std::runtime_error("nonlinear source reception approaches a characteristic tangent");
            if(std::abs(age-r)<2e-13*(1+r)){ok=true;break;}
            age=std::max(0.,age-(age-r)/J);
        }
        if(!ok)throw std::runtime_error("Cartesian retarded source failed");
        return row(d,s.p,J);
    }
    Grid rates3(double t,const Grid& trial)const{
        Ref now=at(t);V3 center{now.y,0,0},cold=frozen3(center);
        auto rows=nominalRows(t,now);Grid out(sites.size());double front=t+L;
        for(std::size_t i=0;i<sites.size();++i){auto s=sites[i];out[i].u=trial[i].v;
            if(s.length>t-T0+L+2*Y+.001)continue;
            V3 shift=trial[i].u*s.p,target=center+shift;double magnitude=std::sqrt(shift.dot(shift));
            if(magnitude>.5)throw std::runtime_error("nonlinear local box exceeded");
            bool moves=magnitude>0;V3 acc=moves?frozen3(target)-cold:V3{};
            for(const auto&r:rows){
                if(!moves && r.age>t-T0+L+.01)continue;
                int j=(r.age<=t-T0+L+magnitude+.51)?sourceId(s,r):-1;
                bool changed=j>=0;
                if(!moves && !changed)continue;
                if(!moves && changed){auto z=get(t-r.age,t,trial,j,s.p);
                    if(z.u.dot(z.u)+z.v.dot(z.v)==0)continue;}
                V3 d0=target-r.anchor;double d2=d0.dot(d0);
                if(d2>=front*front){if(moves)acc+=r.old-r.baseline;continue;}
                V3 dOld=moves?row(d0,r.p):r.old;
                if(r.self){acc+=r.old-dOld;continue;}
                V3 b=dynamic(target,r,t,trial,j,s.p,changed);
                acc+=(b-r.baseline)+(r.old-dOld);
            }
            out[i].v=acc*s.p;
        }
        return out;
    }
    void step3(double t){
        if(joint){advanceTogether(t,[&](double time,const Grid&trial,int){return rates3(time,trial);});return;}
        auto k1=rates3(t,history.back()),k2=rates3(t+h/2,add(k1,h/2)),k3=rates3(t+h/2,add(k2,h/2)),k4=rates3(t+h,add(k3,h));
        Grid z=history.back();for(std::size_t j=0;j<z.size();++j){z[j].u+=(k1[j].u+k2[j].u*2+k3[j].u*2+k4[j].u)*(h/6);
            z[j].v+=(k1[j].v+k2[j].v*2+k3[j].v*2+k4[j].v)*(h/6);
            auto old=history.back()[j];V3 ctrl=(z[j].u-old.u)*(3/h)-z[j].v-old.v;
            auto r=at(t),q=at(t+h);double speed=std::max({std::sqrt(z[j].v.dot(z[j].v)),std::sqrt(ctrl.dot(ctrl)),std::sqrt(old.v.dot(old.v))});
            double baseSpeed=std::max({std::abs(q.v),std::abs(r.v),std::abs(3*(q.y-r.y)/h-r.v-q.v)});
            if(speed+baseSpeed>.90)throw std::runtime_error("nonlinear history slope bound");}
        history.push_back(std::move(z));
    }
};
#ifndef LOCAL_DIRECT_LIBRARY
int main(int argc,char**argv){
    if(argc!=15 && argc!=16){std::cerr<<"a h T0 T baseline xcoeff ycoeff fullcoeff out dx dy dz baseline_kick eps [joint]\n";return 2;}
    double a=std::stod(argv[1]),h=std::stod(argv[2]),T0=std::stod(argv[3]),T=std::stod(argv[4]),eps=std::stod(argv[14]);
    V3 d{std::stod(argv[10]),std::stod(argv[11]),std::stod(argv[12])};
    Nonlinear m(a,h,T0,T,d,argv[5],argv[6],argv[7],std::stod(argv[13]),eps,argv[8]);if(argc==16 && std::string(argv[15])=="joint")m.enableJoint();std::ofstream out(argv[9]);
    out<<std::setprecision(16)<<"t,norm,peak,origin_x,origin_y,origin_z,origin_vx,origin_vy,origin_vz\n";
    int nt=std::llround((T-T0)/h),stride=std::max(1,int(std::llround(.125/h)));
    for(int k=0;k<=nt;++k){double t=T0+k*h;if(k%stride==0 || k==nt){double norm=0,peak=0;auto&z=m.history.back();
            for(auto v:z){double n=v.u.dot(v.u)+v.v.dot(v.v);norm+=n;peak=std::max(peak,n);}
            auto c=z[m.origin];out<<t<<','<<std::sqrt(norm)<<','<<std::sqrt(peak)<<','<<c.u.x<<','<<c.u.y<<','<<c.u.z<<','<<c.v.x<<','<<c.v.y<<','<<c.v.z<<'\n';out.flush();}
        if(k==nt)break;if(k && k%8==0)std::cout<<"progress "<<t<<'/'<<T<<std::endl;m.step3(t);}
}
#endif
