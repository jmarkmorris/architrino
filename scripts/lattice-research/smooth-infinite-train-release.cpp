// Four-site periodic displacements on the translating infinite checkerboard train.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Vec {
  double x{}, y{};
};
Vec operator+(Vec a, Vec b) { return {a.x+b.x, a.y+b.y}; }
Vec operator-(Vec a, Vec b) { return {a.x-b.x, a.y-b.y}; }
Vec operator*(double x, Vec a) { return {x*a.x,x*a.y}; }
double dot(Vec a, Vec b) { return a.x*b.x+a.y*b.y; }
double norm(Vec a) { return std::sqrt(dot(a,a)); }
struct Body { Vec q, v; };
using Cell=std::array<Body,4>;
constexpr double spacing=2.946271478797150726;
constexpr double speed=2.0;
constexpr std::array<double,4> offsets{1,0,-1,0};

class Train {
  double dt;
  int sources;
  std::vector<Cell> history;
  std::vector<double> nominal;
 public:
  Train(double step, int count, double amplitude):dt(step),sources(count) {
    Cell initial{};
    for (int j=0;j<4;++j) initial[j].q.y=amplitude*offsets[j];
    history.push_back(initial);
    for(int n=1;n<=sources;++n) {
      double accel=0;
      for(double sign : {-1.,1.}) {
        double b=speed-sign,d=n*spacing/b;
        accel+=sign*d/(b*std::pow(1+d*d,1.5));
      }
      nominal.push_back(accel);
    }
  }
  Body past(int j,double t) const {
    if(t<=0) return history.front()[j];
    auto k=static_cast<std::size_t>(std::floor(t/dt));
    if(k+1>=history.size())throw std::runtime_error("delay history too short");
    const Body &a=history[k][j], &b=history[k+1][j];
    double u=t/dt-k,v=1-u;
    return {(v*v*(1+2*u))*a.q+(u*u*(3-2*u))*b.q+(dt*u*v*v)*a.v-(dt*u*u*v)*b.v,
      (6*u*v/dt)*(b.q-a.q)+(v*(1-3*u))*a.v+(u*(3*u-2))*b.v};
  }
  Vec pair(int j,int n,double t,Vec q) const {
    int source=(j+n)%4;
    Vec r=q-history[0][source].q;
    r.x-=n*spacing;
    double disc=r.x*r.x-3*r.y*r.y;
    if(disc<=0) throw std::runtime_error("affine root chart lost");
    Vec result{};
    for(int sign : {-1,1}) {
      double d=(-speed*r.x+sign*std::sqrt(disc))/3;
      Vec chord{r.x+speed*d,r.y}, v{speed,0};
      if(d<t) {
        double residual=0;
        int iter=0;
        for(;iter<10;++iter) {
          Body src=past(source,t-d);
          chord=q-src.q;chord.x+=speed*d-n*spacing;
          v=src.v;v.x+=speed;
          double length=norm(chord);residual=length-d;
          if(std::abs(residual)<4e-13*std::max(1.,d))break;
          d-=residual/(dot(chord,v)/length-1);
        }
        if(iter==10)throw std::runtime_error("retarded ray iteration");
      }
      double J=1-dot(chord,v)/d;
      if(d<=0||J*sign>=0||std::abs(J)<.20)throw std::runtime_error("nonordinary sheet");
      result=result+(1/((1+d*d)*std::sqrt(1+d*d)*std::abs(J)))*chord;
    }
    return result;
  }
  Cell rhs(double t,const Cell& c)const {
    Cell result{};
    for(int j=0;j<4;++j) {
      if(norm(c[j].q)>.20||norm(c[j].v)>.30)throw std::runtime_error("end of regular survey domain");
      Vec a{};
      for(int n=1;n<=sources;++n) {
        Vec delta=pair(j,n,t,c[j].q);
        delta.x-=nominal[n-1];
        a=a+(n%2 ? -1. : 1.)*delta;
      }
      result[j]={c[j].v,a};
    }
    return result;
  }
  static Cell add(const Cell& c,const Cell& g,double h) {
    Cell r{};
    for(int j=0;j<4;++j)r[j]={c[j].q+h*g[j].q,c[j].v+h*g[j].v};
    return r;
  }
  void step() {
    double t=dt*(history.size()-1);
    const Cell& c=history.back();
    auto k1=rhs(t,c), k2=rhs(t+dt/2,add(c,k1,dt/2));
    auto k3=rhs(t+dt/2,add(c,k2,dt/2)), k4=rhs(t+dt,add(c,k3,dt));
    history.push_back(add(add(add(add(c,k1,dt/6),k2,dt/3),k3,dt/3),k4,dt/6));
  }
  const Cell& current()const{return history.back();}
};
int main(int argc,char** argv) {
  if(argc==2 && std::string(argv[1])=="--controls") {
    Train grid(.02,128,0);
    auto r=grid.pair(0,1,0,{});
    auto f=[](double x){return x/std::pow(1+x*x,1.5);};
    if(std::abs(r.x-f(spacing)+f(spacing/3)/3)>5e-16||r.y!=0)return 2;
    for(int i=0;i<60;++i)grid.step();
    for(auto b:grid.current())if(norm(b.q)>1e-13||norm(b.v)>1e-13)return 3;
    Train displaced(.02,128,.00001);
    auto affine=displaced.pair(0,1,0,displaced.current()[0].q);
    double stiffness=1/std::pow(1+spacing*spacing,1.5)+1/(3*std::pow(1+spacing*spacing/9,1.5));
    if(std::abs(affine.y/.00001-stiffness)>1e-9)return 4;
    std::cout<<"Closed affine row and transverse derivative, exact unperturbed lattice through the first delay passed.\n";
    return 0;
  }
  if(argc!=6)throw std::invalid_argument("dt sources amplitude end file");
  double dt=std::stod(argv[1]),amp=std::stod(argv[3]),end=std::stod(argv[4]);
  Train grid(dt,std::stoi(argv[2]),amp);
  std::ofstream out(argv[5]);if(!out)throw std::runtime_error("open output");
  out<<"t,amp_y,max_q,max_v,x0,y0,x1,y1,x2,y2,x3,y3\n"<<std::setprecision(16);
  for(int i=0;i<=std::lround(end/dt);++i) {
    auto& c=grid.current();
    if(i%std::max(1,static_cast<int>(std::lround(.125/dt)))==0) {
      double q=0,v=0;
      for(auto b:c){q=std::max(q,norm(b.q));v=std::max(v,norm(b.v));}
      out<<i*dt<<','<<std::hypot(c[0].q.y-c[2].q.y,c[1].q.y-c[3].q.y)/2<<','<<q<<','<<v;
      for(auto b:c)out<<','<<b.q.x<<','<<b.q.y;
      out<<'\n';
    }
    if(i<std::lround(end/dt))grid.step();
  }
}
