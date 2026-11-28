// Transverse variational equation on the validated collinear quartet history.
// The nominal research certificate supplies the oriented position/speed atlas.
#define main quartet_nominal_entry
#include "smooth-reception-quartet-enclosure.cpp"
#undef main
#include <memory>

I mag(I a){return a.l>=0?a:(a.h<=0?-a:I(0,std::max(-a.l,a.h)));}
I green(I d){I p=phi(d);return p*p*p;}
struct NodeQ{I t,x;};
struct BranchQ{
    int j,n,orient,sign;
    std::vector<NodeQ> nodes;
    std::vector<double> lower,upper;
    BranchQ(int which,int normal,int facing,int increasing):j(which),n(normal),orient(facing),sign(increasing){}
    I key(NodeQ p)const{return I(sign)*(p.t-I(n*orient)*p.x);}
    void index(){
        lower.resize(nodes.size());upper.resize(nodes.size());double l=-infinity,h=infinity;
        for(size_t k=0;k<nodes.size();k++){l=std::max(l,key(nodes[k]).l);lower[k]=l;}
        for(size_t k=nodes.size();k-->0;){h=std::min(h,key(nodes[k]).h);upper[k]=h;}
    }
    I invert(I k)const{
        k=I(sign)*k;
        auto lo=std::lower_bound(upper.begin(),upper.end(),k.l)-upper.begin();
        auto hi=std::upper_bound(lower.begin(),lower.end(),k.h)-lower.begin();
        auto a=nodes[std::max<std::ptrdiff_t>(0,lo-1)],b=nodes[std::min<std::ptrdiff_t>(nodes.size()-1,hi)];
        // Refine the affine ancient portion directly, which otherwise starts
        // at a single very distant source time.
        if(nodes.front().t.h<0&&k.l<=key(nodes[1]).h){
            I old=I(sign)*k+I(n*orient)*nodes[0].x;
            if(k.h<=key(nodes[1]).l)return old;
            a.t=I(old.l,0);
        }
        return {a.t.l,b.t.h};
    }
    bool fits(I k)const{k=I(sign)*k;return k.h>=lower.front()&&k.l<=upper.back();}
    bool full(I k)const{k=I(sign)*k;return k.l>=upper.front()&&k.h<=lower.back();}
};
struct XS{I x,v;};
struct PhysicalQ{
    Quartet4& base;Path4& path;int id,mesh;double h;I firstContact;
    std::vector<I> xs,vs,blocks;std::array<std::vector<BranchQ>,2> branch;
    PhysicalQ(Quartet4& b,Path4& p,int frequency,int stop,I encounter):base(b),path(p),id(p.id),mesh(frequency),h(1./mesh),firstContact(encounter){
        const int size=stop*mesh;xs.resize(size+1);vs.resize(size);
        I bt=base.b[id],bw=base.bw[id];
        for(int k=0;k<=size;k++){
            I t(k*h);bool a=t.l<=bt.h,c=t.h>=bt.l;
            if(a)xs[k]=base.pre[id].position(t);
            if(c){I pos=t+path.atlas.Wtime(t);xs[k]=a?hull(xs[k],pos):pos;}
            if(k==size)break;
            I next(k*h,(k+1)*h);a=next.l<=bt.h;c=next.h>=bt.l;
            if(a)vs[k]=base.pre[id].time(I(next.l,std::min(next.h,bt.h))).v;
            if(c){I end(std::max(next.l,bt.l),next.h);I vel=path.atlas.query(2,end,true).v;vs[k]=a?hull(vs[k],vel):vel;}
            if(k%32==0)blocks.push_back(vs[k]);else blocks.back()=hull(blocks.back(),vs[k]);
        }
        for(int e:{1,-1})for(int n:{-1,1}){
            auto& v=branch[e>0];int en=e*n;
            BranchQ early(id,n,e,1);early.nodes.push_back({I(-128),base.pre[id].initial});
            for(int k=0;k<=size && (en<0||k*h<bt.l);k++)early.nodes.push_back({I(k*h),xs[k]});
            if(en==1)early.nodes.push_back({bt,bt+bw});early.index();v.push_back(std::move(early));
            if(en==1){BranchQ late(id,n,e,-1);late.nodes.push_back({bt,bt+bw});
                for(int k=0;k<=size;k++)if(k*h>bt.h)late.nodes.push_back({I(k*h),xs[k]});
                late.index();v.push_back(std::move(late));}
        }
    }
    I velocity(I t)const{
        if(t.h<=0)return I(0);
        int first=std::max(0,int(std::floor(std::max(0.,t.l)*mesh))-1);
        int last=std::min(int(vs.size()-1),int(std::floor(t.h*mesh))+1);
        I result=vs[first];for(int k=first;k<=last;){
            if(k%32==0&&k+31<=last){result=hull(result,blocks[k/32]);k+=32;}
            else result=hull(result,vs[k++]);}
        return t.l<0?hull(I(0),result):result;
    }
    I position(I t)const{
        int a=std::max(0,int(std::floor(t.l*mesh))),b=std::min(int(xs.size()-1),std::max(0,int(std::ceil(t.h*mesh))));
        return {xs[a].l,xs[b].h};
    }
    I ownScaledUpper(I t)const{
        if(t.h>=firstContact.l)throw std::runtime_error("self-birth comparison extends beyond contact");
        I bt=base.b[id];double bound=0;
        for(size_t k=0;k<path.birthCells.size();k++){
            auto& c=path.birthCells[k];I ts=bt+c.tau;if(ts.h<t.l)continue;if(ts.l>t.h)break;
            I coeff=k==0?(I(1)+path.zeta)/path.ar:(c.q+c.tau)/c.j;
            bound=std::max(bound,coeff.h);
        }
        if(bound<=0||t.h>(bt+path.birthCells.back().tau).l)throw std::runtime_error("missing self-birth source chart");
        return I(0,bound);
    }
};
struct WeightQ{int j,mirror,pol;I source,beta;bool selfAverage=false;};
std::vector<WeightQ> weightsQ(const std::array<PhysicalQ*,2>& bodies,int receiver,int ix){
    auto& i=*bodies[receiver];double h=i.h;I t(ix*h,(ix+1)*h),v=i.vs[ix];std::vector<WeightQ> rows;
    for(int j:{0,1})for(int e:{1,-1})for(const BranchQ& branch:bodies[j]->branch[e>0]){
        auto& tx=*bodies[j];int n=branch.n;bool self=receiver==j&&e==1;
        if(self&&(n!=1||branch.sign!=1||t.h<=i.base.b[receiver].l))continue;
        I ka=I(t.l)-I(n)*i.xs[ix],kb=I(t.h)-I(n)*i.xs[ix+1],kt=hull(ka,kb);
        if(n==1 && t.l<=i.base.b[receiver].h&&t.h>=i.base.b[receiver].l)kt=hull(kt,-i.base.bw[receiver]);
        if(!branch.fits(kt))continue;
        I st=branch.invert(kt);if(st.l>=t.h)continue;
        bool causal=st.h<=t.l;st.h=std::min(t.h,st.h);
        if(self && t.l>=i.base.b[receiver].h)causal=true;
        I age=zeroPositive(t-st),J=mag(I(1)-I(n*e)*tx.velocity(st));
        if(self && J.l<.02 && t.h<i.firstContact.l && t.h<(i.base.b[receiver]+i.path.birthCells.back().tau).l){
            I scale=i.ownScaledUpper(t);rows.push_back({j,e,1,hull(st,t),I(h)*scale,true});continue;
        }
        I mu(0,infinity);bool determined=false;
        if(J.l>0){I mass=I(h)/J;mu=I(causal&&branch.full(kt)?mass.l:0,mass.h);determined=true;}
        I jr=mag(I(1)-I(n)*v);
        if(jr.l>0){
            // A clipped inverse is constant beyond either end of a source
            // sector. Its endpoint difference integrates even a full fold.
            I sa=branch.invert(ka),sb=branch.invert(kb);
            I mass=mag(sb-sa)/jr;if(!causal)mass.l=0;
            mu=determined?overlap(mu,mass):mass;determined=true;
        }
        if(!determined)throw std::runtime_error("unresolved simultaneous source and receiver zero");
        if(mu.h<=0)continue;
        rows.push_back({j,e,receiver==j?1:-1,st,green(age)*mu,false});
    }
    return rows;
}
using M2Q=std::array<std::array<I,2>,2>;
using V2Q=std::array<I,2>;
M2Q identityQ(){return {{{I(1),I(0)},{I(0),I(1)}}};}
double midQ(I a){return (a.l+a.h)/2;}
M2Q productQ(M2Q a,M2Q b){M2Q c{};for(int i:{0,1})for(int j:{0,1})c[i][j]=a[i][0]*b[0][j]+a[i][1]*b[1][j];return c;}
V2Q applyQ(M2Q a,V2Q b){return {a[0][0]*b[0]+a[0][1]*b[1],a[1][0]*b[0]+a[1][1]*b[1]};}
M2Q inverseQ(M2Q a){I d=a[0][0]*a[1][1]-a[0][1]*a[1][0];return {{{a[1][1]/d,-a[0][1]/d},{-a[1][0]/d,a[0][0]/d}}};}
struct FrameQ{
    M2Q b=identityQ();V2Q c{},e{};
    V2Q move(M2Q a,V2Q r,I h){
        auto ab=productQ(a,b),next=ab;double maxv=0;
        for(int i:{0,1})for(int j:{0,1}){next[i][j]=I(midQ(next[i][j]));maxv=std::max(maxv,mag(next[i][j]).h);}
        if(maxv>6)next=identityQ();
        auto ni=inverseQ(next);V2Q center{c[0]+h*c[1],c[1]},delta;
        for(int i:{0,1}){center[i]=center[i]+r[i];c[i]=I(midQ(center[i]));delta[i]=center[i]-c[i];}
        auto carry=applyQ(productQ(ni,ab),e),res=applyQ(ni,delta);
        e={carry[0]+res[0],carry[1]+res[1]};b=next;
        auto box=applyQ(b,e);return {c[0]+box[0],c[1]+box[1]};
    }
};
struct TransverseQ{
    double h;int parity;std::array<I,2> init,y,p{};
    struct Slab{I y,p;};std::array<std::vector<Slab>,2> past,blocks;std::array<FrameQ,2> frames;
    TransverseQ(double step,int mirror,std::array<I,2> start):h(step),parity(mirror),init(start),y(start){for(int j:{0,1})frames[j].c[0]=start[j];}
    I sample(int j,I t,const Slab& current,bool velocity)const{
        if(t.h<=0)return velocity?I(0):init[j];
        int k=std::max(0,int(std::floor(t.l/h))-1),last=std::min(int(past[j].size()),int(std::floor(t.h/h))+1);
        bool seen=false;I result;
        auto add=[&](Slab s){I val=velocity?s.p:s.y;result=seen?hull(result,val):val;seen=true;};
        if(t.l<=0)add({init[j],I(0)});
        while(k<=last){
            if(k==int(past[j].size())){add(current);break;}
            if(k%32==0&&k+31<=last&&k+31<int(past[j].size())){add(blocks[j][k/32]);k+=32;}
            else add(past[j][k++]);}
        if(!seen)throw std::runtime_error("transverse emission sample outside history");return result;
    }
    I value(const WeightQ& w,int i,const std::array<Slab,2>& tube)const{
        if(w.selfAverage)return sample(i,w.source,tube[i],true);
        return tube[i].y-I(w.mirror==1?1:parity)*sample(w.j,w.source,tube[w.j],false);
    }
    void advance(const std::array<std::vector<WeightQ>,2>& rows){
        std::array<Slab,2> tube;double pad=.25;
        for(int tries=0;;tries++){
            for(int j:{0,1}){tube[j].p=p[j]+I(-pad,pad);tube[j].y=y[j]+I(0,h)*tube[j].p;}
            std::array<I,2> increments{};
            for(int j:{0,1})for(const auto& w:rows[j])increments[j]=increments[j]+I(w.pol)*I(0,w.beta.h)*value(w,j,tube);
            if(mag(increments[0]).h<pad&&mag(increments[1]).h<pad){
                for(int j:{0,1}){tube[j].p=p[j]+increments[j];tube[j].y=y[j]+I(0,h)*tube[j].p;}break;
            }
            pad=2*std::max({pad,mag(increments[0]).h,mag(increments[1]).h});
            if(tries>12||pad>1e10)throw std::runtime_error("transverse Picard tube failed");
        }
        bool framed = past[0].size()*h>=5.75;
        std::array<I,2> velocity{},moment{},coef{},coefMoment{};
        for(int j:{0,1})for(const auto& w:rows[j]){
            I val=framed?(w.selfAverage?sample(j,w.source,tube[j],true):frames[j].c[0]+I(0,h)*tube[j].p-I(w.mirror==1?1:parity)*sample(w.j,w.source,tube[w.j],false)):value(w,j,tube);
            I signedMass=I(w.pol)*w.beta,signedMoment=I(0,h)*signedMass;
            velocity[j]=velocity[j]+signedMass*val;moment[j]=moment[j]+signedMoment*val;
            if(!w.selfAverage){coef[j]=coef[j]+signedMass;coefMoment[j]=coefMoment[j]+signedMoment;}
        }
        for(int j:{0,1}){
            M2Q a={{{I(1)+coefMoment[j],I(h)},{coef[j],I(1)}}};
            if(framed){auto result=frames[j].move(a,{moment[j],velocity[j]},I(h));y[j]=result[0];p[j]=result[1];}
            else{y[j]=y[j]+I(h)*p[j]+moment[j];p[j]=p[j]+velocity[j];frames[j].c={I(midQ(y[j])),I(midQ(p[j]))};frames[j].e={y[j]-frames[j].c[0],p[j]-frames[j].c[1]};}
            if(past[j].size()%32==0)blocks[j].push_back(tube[j]);
            else {auto& c=blocks[j].back();c.y=hull(c.y,tube[j].y);c.p=hull(c.p,tube[j].p);}
            past[j].push_back(tube[j]);
        }
    }
};
I detQ(V2Q a,V2Q b){return a[0]*b[1]-a[1]*b[0];}
I leadTermQ(V2Q Q,V2Q P,V2Q c,I v,I q,I u){return -(v*detQ(Q,c)+q*detQ(c,P))/u;}
struct AngularQ{
    I W;bool initialized=false,hasBuffer=false;V2Q bufferM{},bufferB{};
    std::array<std::vector<I>,2> cumulative;
    AngularQ(){for(auto& c:cumulative)c.emplace_back(0);}
    void update(const std::array<PhysicalQ*,2>& physics,TransverseQ& E,TransverseQ& A,
                const std::array<std::vector<WeightQ>,2>& rows,int step){
        int mesh=physics[0]->mesh;I t(double(step)/mesh,double(step+1)/mesh);
        if(t.h<=2.75){for(auto& c:cumulative)c.emplace_back(0);return;}
        std::array<TransverseQ*,2> modes{&E,&A};I L=physics[1]->position(t),u=physics[1]->vs[step];
        I B=physics[0]->position(t),v=physics[0]->vs[step],q=B-L,p=v-u;
        V2Q Q,P,m,b,absRate{};std::array<TransverseQ::Slab,2>Lm,Bm;
        for(int j:{0,1}){
            auto& z=*modes[j];Lm[j]=z.past[1].back();Bm[j]=z.past[0].back();
            m[j]=Lm[j].p/u;b[j]=Lm[j].y-m[j]*L;Q[j]=Bm[j].y-Lm[j].y-q*m[j];P[j]=Bm[j].p-Lm[j].p-p*m[j];
        }
        auto chord=[&](const WeightQ& w,bool improve){
            if(w.selfAverage)throw std::runtime_error("angular step too early");
            I xs=I(w.mirror)*physics[w.j]->position(w.source);V2Q c;
            for(int j:{0,1}){
                auto& z=*modes[j];auto tube=w.j==1?Lm[j]:Bm[j];
                I ys=I(w.mirror==1?1:z.parity)*z.sample(w.j,w.source,tube,false);
                c[j]=b[j]-ys+m[j]*xs;
                if(improve&&w.j==1&&w.mirror==1&&w.source.l>=2.75){
                    int from=std::max(0,int(std::floor(w.source.l*mesh))-1);
                    I variation=cumulative[j].back()-cumulative[j][from]+absRate[j];
                    I lim=mag(L-xs)*I(0,variation.h);c[j]=overlap(c[j],I(-lim.h,lim.h));
                }
            }return c;
        };
        for(auto& w:rows[1]){
            auto c=chord(w,false);for(int j:{0,1}){
                I amount=w.beta*c[j]/u;absRate[j]=absRate[j]+mag(amount);
            }
        }
        // Q and P vary over a cell. Enclose each signed row before summing.
        I inc(0);
        for(auto& w:rows[1]){auto c=chord(w,false);inc=inc+I(w.pol)*w.beta*leadTermQ(Q,P,c,v,q,u);}
        for(auto& w:rows[0]){auto c=chord(w,true);inc=inc+I(w.pol)*w.beta*detQ(Q,c);}
        for(int j:{0,1})cumulative[j].push_back(cumulative[j].back()+I(absRate[j].h));
        I xf=physics[0]->xs[step+1]-physics[1]->xs[step+1];V2Q eq,ep;
        for(int j:{0,1}){auto& z=*modes[j];I m1=z.p[1]/u;eq[j]=z.y[0]-z.y[1]-xf*m1;ep[j]=z.p[0]-z.p[1]-p*m1;}
        I endpoint=detQ(eq,ep);W=initialized?overlap(W+inc,endpoint):endpoint;initialized=true;
        if(t.h>=10.5){for(int j:{0,1}){bufferM[j]=hasBuffer?hull(bufferM[j],m[j]):m[j];bufferB[j]=hasBuffer?hull(bufferB[j],b[j]):b[j];}hasBuffer=true;}
        if(t.h==13)std::cout<<"mode buffer 10.5..13 m "<<bufferM[0]<<" "<<bufferM[1]<<" b "<<bufferB[0]<<" "<<bufferB[1]<<"\n";
        if(t.h==13)std::cout<<"mode tail m "<<m[0]<<" "<<m[1]<<" b "<<b[0]<<" "<<b[1]<<" Q "<<Q[0]<<" "<<Q[1]<<" P "<<P[0]<<" "<<P[1]<<"\n";
    }
};

void transverseControls(){
    BranchQ plane(0,1,1,-1);for(int k=0;k<=64;k++){I t(k/16.);plane.nodes.push_back({t,I(3)*t+I(.25)});}plane.index();
    for(int k=0;k<=32;k++){I s(k/8.),key=-I(2)*s-I(.25);if(!covers(plane.invert(key),s))throw std::runtime_error("affine oriented root");}
    V2Q q{I(1),I(3)},p{I(2),I(-1)},cb{I(4),I(1)},cl{I(2),I(-1)};
    I expected=I(1.5)*detQ(q,cb)+I(2)*leadTermQ(q,p,cl,I(1.5),I(-2),I(2));
    if(!covers(expected,I(-6)))throw std::runtime_error("angular variation product rule");
    for(int end:{128,512}){
        double h=1./end;I k=green(I(2));TransverseQ mode(h,1,{I(1),I(0)});
        for(int it=0;it<end*6;it++){
            std::array<std::vector<WeightQ>,2> rows;
            rows[0].push_back({1,1,-1,I(-2,-1),I(h)*k});rows[1].push_back({0,1,-1,I(-2,-1),I(h)*k});mode.advance(rows);
        }
        double w=std::pow(5.,-.75),y=std::cos(6*w),p=-w*std::sin(6*w);
        if(!covers(mode.y[0],I(y))||!covers(mode.y[1],I(1-y))||!covers(mode.p[0],I(p))||!covers(mode.p[1],I(-p)))
            throw std::runtime_error("manufactured delayed transverse oscillator");
    }
    std::cout<<"Affine inverse, moving-frame oscillator, exact angular product rule and reflected source passed\n";
}
int main(int argc,char** argv){try{
    std::cout<<std::setprecision(16);
    if(argc==2&&std::string(argv[1])=="--controls"){transverseControls();return 0;}
    if(argc!=4)return 2;int div=std::stoi(argv[1]),mesh=std::stoi(argv[2]),stop=std::stoi(argv[3]);
    if(div<4096||(div&(div-1))||mesh<128||(mesh&(mesh-1))||stop<1||stop>13)return 2;
    Quartet4 r;r.regular(div);Path4 outer(r,0),inner(r,1);outer.newborn(div,2.464052);inner.newborn(div,2.464052);
    I when=Flight4::crossing(outer,inner,I(2.46401,2.46405));Flight4 f(outer,inner,div,when);
    outer.cutQ=outer.contactQ(when);inner.cutQ=inner.contactQ(when);
    auto cfI=f.fold(1,outer,when,outer.cutQ,false,1);auto cfO=f.fold(0,inner,when,inner.cutQ,false,1);
    f.advanceW(1,true,cfI,0,26);f.advanceW(0,false,cfO,0,3.26);
    I co=Flight4::crossing(outer,outer,I(3.215,3.252)),ow=outer.atlas.Wtime(co),ov=outer.atlas.query(2,co).v;
    auto folded=f.fold(0,outer,co,r.b[0]-r.pre[0].invert(1,-ow).t,true,-1,ov);
    auto last=f.advanceW(0,true,folded,2,0);f.parallel(last,13);
    PhysicalQ O(r,outer,mesh,stop,when),N(r,inner,mesh,stop,when);std::array<PhysicalQ*,2> base{&O,&N};
    TransverseQ E(1./mesh,1,{I(0),I(1)}),A(1./mesh,-1,{I(0),I(1)}),tilt(1./mesh,-1,{I(-2.125),I(.125)});
    AngularQ angular;
    for(int step=0;step<mesh*stop;step++){
        std::array<std::vector<WeightQ>,2> rows;
        try{for(int i:{0,1})rows[i]=weightsQ(base,i,step);E.advance(rows);A.advance(rows);tilt.advance(rows);angular.update(base,E,A,rows,step);}
        catch(const std::exception& ex){std::cerr<<"at t="<<double(step)/mesh<<' '<<ex.what()<<'\n';throw;}
        if((step+1)%(mesh/4)==0){
            I x=O.xs[step+1]-N.xs[step+1],v=O.vs[step]-N.vs[step],u=N.vs[step];
            auto project=[&](TransverseQ& z){return std::pair<I,I>{z.y[0]-z.y[1]-x*z.p[1]/u,z.p[0]-z.p[1]-v*z.p[1]/u};};
            auto ev=project(E),av=project(A);I det=ev.first*av.second-av.first*ev.second;
            for(int i:{0,1}){overlap(tilt.y[i],base[i]->xs[step+1]);overlap(tilt.p[i],base[i]->vs[step]);}
            std::cout<<"transverse t "<<double(step+1)/mesh<<" determinant "<<det<<" integrated "<<angular.W<<" Qe "<<ev.first<<" Pe "<<ev.second<<" Qa "<<av.first<<" Pa "<<av.second<<" y_width "<<E.y[0].width()<<"\n"<<std::flush;
        }
    }
}catch(const std::exception& ex){std::cerr<<ex.what()<<'\n';return 1;}}
