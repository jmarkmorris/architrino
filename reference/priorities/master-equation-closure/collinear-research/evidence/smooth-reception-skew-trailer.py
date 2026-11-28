"""Enclose a subwake trailer with two postfold leader rays and all ancient rows."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
from flint import arb as A, arb_series as Series


def load(name):
    path=Path(__file__).with_name('smooth-reception-skew-'+name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


pre=load('prefix');fold=load('fold')
ZERO,ONE=A(0),A(1)
dot,plus,minus,scale=pre.dot,pre.plus,pre.minus,pre.scale
bounds,interval=fold.bounds,fold.interval


class Trailer:
    def __init__(self,chart,site,drift,young=ONE,old=True,birth_axis=None):
        self.chart=chart;self.site=site;self.drift=drift;self.young=young;self.old=old
        self.birth_axis=birth_axis
        self.guard_blocks=[]
        for k in range(0,len(chart.atlas),64):
            group=chart.atlas[k:k+64]
            s=group[0].s
            for c in group[1:]:s=s.union(c.s)
            x,v=fold.hullvectors([(c.x,c.v) for c in group])
            self.guard_blocks.append((s,x,v,group))

    def emitter(self,s):
        s0=pre.constant(s);x,v,a,j=self.chart.source(s0,True)
        if not isinstance(s,Series):return x,v
        ds=Series([ZERO,*[s[k] for k in range(1,s.prec)]],prec=s.prec)
        xc=[x[i]+ds*(v[i]+ds*(a[i]/2)) for i in range(3)]
        vc=[v[i]+ds*(a[i]+ds*(j[i]/2)) for i in range(3)]
        return xc,vc

    def state(self,t,y):
        return plus(plus(self.site,scale(self.drift,t)),y[:3]),plus(self.drift,y[3:6])

    def field(self,t,y):
        x,v=self.state(t,y)
        if self.old:
            qa=plus(plus(minus(self.site,pre.SITES[0]),scale(minus(self.drift,pre.DRIFTS[0]),t)),y[:3])
            aa,d=pre.old_row(qa,0,[ZERO]*3,pre.DRIFTS[0])
            if not pre.constant(d)>pre.constant(t):raise ValueError('Ancient A emission may be positive')
            acc=scale(aa,-1)
        else:acc=[ZERO]*3
        if self.birth_axis is not None:
            own,_=pre.old_row(y[:3],0,[ZERO]*3,self.drift);acc=plus(acc,own)
        clocks=[]
        for sign,s in zip((-1,1),y[6:]):
            xa,va=self.emitter(s);d=t-s
            if not pre.constant(d)>0:raise ValueError('Nonpositive source age')
            n=scale(minus(x,xa),1/d)
            J=1-dot(n,va);b=1-dot(n,v)
            if not sign*pre.constant(J)>0:raise ValueError(f'Young source branch not regular at {bounds(pre.constant(t))}, J={bounds(pre.constant(J))}, s={bounds(pre.constant(s))}, state={[bounds(pre.constant(z)) for z in y[:6]]}')
            ff=d/(1+d*d)/(1+d*d).sqrt()
            acc=minus(acc,scale(n,(ff/(sign*J))*self.young))
            clocks.append(b/J)
        return [*y[3:6],*acc,*clocks]

    def project(self,t,y):
        x,v=self.state(t,y);out=y[:6]
        for sign,s in zip((-1,1),y[6:]):
            for _ in range(4):
                xa,va=self.emitter(s);r=minus(x,xa);J=1-dot(r,va)/pre.norm(r)
                if not sign*J>0:break
                mid=s.mid();am,_=self.emitter(mid);res=t-mid-pre.norm(minus(x,am))
                s=s.intersection(mid+res/J)
            out.append(s)
        return out

    def guard(self,t,x,v,check_speed=True):
        if not (x[0]-t>A('2.3') and self.chart.source(t)[0][0]>x[0]):raise ValueError('Lost historical front or ordering')
        if self.birth_axis is not None:
            r=minus(x,self.site);d=fold.norm(r)
            if not (dot(self.birth_axis,v)>1 and v[0]>1 and (d>t or dot(r,v)/d>1)):
                raise ValueError('Lost the no-young-self or forward speed margin after the original emission')
        if check_speed and not fold.norm(v)<1:raise ValueError('Subwake margin lost')
        def possible(s,xa,va):
            if s.lower()>t.upper() or x[0]-t>xa[0]-s or xa[0]+s>x[0]+t:return False
            d=t-s;r=minus(x,xa)
            return (fold.sq(d)-fold.norm2(r)).contains(0) and (dot(r,va)-d).contains(0)
        for s,xa,va,group in self.guard_blocks:
            if s.lower()>t.upper():break
            if possible(s,xa,va) and any(possible(c.s,c.x,c.v) for c in group):
                if check_speed:
                    self.chart.guard_outgoing(t,x,v)
                    return
                raise ValueError(f'Unresolved critical source on t={bounds(t)}, s={bounds(s)}')

    def run(self,t,y,end,bins,monitor_birth=True,history=None):
        h=ONE/bins;rows=0;guard=None;components=[];births=[];terminal=[]
        while t.lower()<end:
            before=fold.norm(self.state(t,y)[1])
            nxt,box,c,_=pre.validated_step(self.field,t,y,h,3)
            nt=t+h;nxt=self.project(nt,nxt);ts=t+ZERO.union(h)
            if history is not None:
                record=[]
                for i in range(3):
                    cc=list(c[i]);cc[0]+=self.site[i]+self.drift[i]*t;cc[1]+=self.drift[i];record.append([bounds(z) for z in cc])
                history.append([bounds(t),bounds(h),record])
            x,v=self.state(ts,box)
            if self.birth_axis is not None and ts.contains(end):
                off=(end-t).intersection(ZERO.union(h));st=[pre.polynomial(cc,off).intersection(b) for cc,b in zip(c,box)]
                terminal.append(st)
            after=fold.norm(self.state(nt,nxt)[1])
            if monitor_birth and not fold.norm(v)<1:
                acc=self.field(ts,box)[3:6];rate=2*dot(v,acc)
                if not rate>0:raise ValueError('Possible birth lacks positive derivative')
                self.guard(ts,x,v,False)
                vstart=self.state(t,y)[1];delta=(1-dot(vstart,vstart))/rate;cell=ZERO.union(h)
                if delta.overlaps(cell):
                    dt=delta.intersection(cell);active=True
                    for _ in range(5):
                        mid=dt.mid();v0=self.state(t+mid,[pre.polynomial(cc,mid) for cc in c])[1]
                        candidate=mid-(dot(v0,v0)-1)/rate
                        if not dt.overlaps(candidate):active=False;break
                        dt=dt.intersection(candidate)
                    if active:
                        et=t+dt;state=self.project(et,[pre.polynomial(cc,dt) for cc in c])
                        xx,vv=self.state(et,state);aa=self.field(et,state)[3:6]
                        if not vv[0]>0:raise ValueError('Forward chart fails at vector birth')
                        vv[0]=vv[0].intersection((1-fold.sq(vv[1])-fold.sq(vv[2])).sqrt())
                        births.append([et,*xx,*vv,*aa,dot(vv,aa),*state[6:]])
                if after>1:
                    if not births:raise ValueError('Positive crossing lacks an event enclosure')
                    if guard:self.guard(guard[0],guard[1:4],guard[4:7],False)
                    merged=births[0]
                    for b in births[1:]:merged=[u.union(v) for u,v in zip(merged,b)]
                    return {'status':'strict vector birth','time':bounds(merged[0]),'position':[bounds(z) for z in merged[1:4]],
                            'velocity':[bounds(z) for z in merged[4:7]],'incoming_acceleration':[bounds(z) for z in merged[7:10]],
                            'incoming_speed_rate':bounds(merged[10]),'source_times':[bounds(z) for z in merged[11:]],'steps':rows+1}
            group=[ts,*x,*v]
            components.append(group)
            if guard is None:guard=group
            else:guard=[a.union(b) for a,b in zip(guard,group)]
            if rows%16==15:
                strict=monitor_birth and not births
                try:self.guard(guard[0],guard[1:4],guard[4:7],strict)
                except ValueError:
                    for part in components:self.guard(part[0],part[1:4],part[4:7],strict)
                guard=None;components=[]
            y,t=nxt,nt;rows+=1
        if guard:self.guard(guard[0],guard[1:4],guard[4:7],monitor_birth)
        if self.birth_axis is not None:
            if not terminal:raise ValueError('Missed common terminal time')
            y=terminal[0]
            for line in terminal[1:]:y=[a.union(b) for a,b in zip(y,line)]
            t=end
        x,v=self.state(t,y)
        return {'status':'regular','time':bounds(t),'position':[bounds(z) for z in x],'velocity':[bounds(z) for z in v],
                'speed':bounds(fold.norm(v)),'source_times':[bounds(z) for z in y[6:]],
                'state':[bounds(z) for z in y],'steps':rows}


def known():
    h=ONE/128;cells=[]
    for k in range(512):
        t=k*h;cells.append(fold.Cell(t,h,[[2*t+4,A(2)],[ONE,ZERO],[ZERO,ZERO]],ZERO.union(A(4))))
    chart=fold.Fold(cells,[[A(8)],[ZERO],[ZERO]],A('2.5').union(A(3)))
    site=[A(8),ZERO,ZERO];drift=[ZERO]*3;t=A(3)
    def roots(t):
        m=(8-t)/3;q=(4*(t-2)**2-3).sqrt()/3
        return [m-q,m+q]
    state=[ZERO]*6+roots(t)
    moving=Trailer(chart,site,drift,ONE,False)
    measured=moving.field(t,state)[3:6];counted=[ZERO]*3
    for s in roots(t):
        d=t-s;r=[4-2*s,-ONE,ZERO];den=abs(1-2*r[0]/d)
        counted=minus(counted,scale(r,1/((1+d*d)**A('1.5')*den)))
    assert all(u.overlaps(v) for u,v in zip(measured,counted))
    frozen=Trailer(chart,site,drift,ZERO,False)
    done=frozen.run(t,state,A('3.125'),256)
    assert all(interval(u).contains(v) for u,v in zip(done['source_times'],roots(A('3.125'))))
    assert interval(done['speed']).contains(0)
    a=ONE;b=A(3)**(A(2)/3);gap=(a*b*(a+b)).sqrt();t=A(10)
    coastcells=[];hh=ONE/32
    for k in range(400):
        s=k*hh;coastcells.append(fold.Cell(s,hh,[[2*s,A(2)],[ZERO],[ZERO]],ZERO.union(A(13))))
    cc=fold.Fold(coastcells,[[-gap,A(2)],[ZERO],[ZERO]],A(9).union(A(11)))
    active=Trailer(cc,pre.SITES[0],pre.DRIFTS[0],birth_axis=[ONE,ZERO,ZERO]);w=pre.DRIFTS[0][0]
    initial=[(2-w)*t-gap,ZERO,ZERO,2-w,ZERO,ZERO,t-gap,t-gap/3]
    coasting=active.run(t,initial,A('10.125'),128,False)
    assert interval(coasting['position'][0]).contains(A('20.25')-gap) and interval(coasting['velocity'][0]).contains(2)
    return {'control':'passed','affine_regular_clocks':[bounds(z) for z in roots(A('3.125'))],
            'known_two_row_acceleration':[bounds(u) for u in counted],'measured':done,'translation_equilibrium':coasting}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=('known','run','coast'))
    p.add_argument('--output',type=Path,required=True);p.add_argument('--control',type=Path)
    p.add_argument('--atlas',type=Path);p.add_argument('--entry',type=Path)
    p.add_argument('--history',type=Path)
    p.add_argument('--until',type=float,default=9.9);p.add_argument('--bins',type=int,default=256)
    args=p.parse_args()
    if args.mode=='known':out=known()
    else:
        if json.loads(args.control.read_text()).get('control')!='passed':raise ValueError('Run controls first')
        cells,B,front=fold.load_atlas(args.atlas);chart=fold.Fold(cells,B,A('3.5').union(A('4.1')),front)
        data=json.loads(args.entry.read_text());axis=None
        if args.mode=='run':
            entry=data['outgoing'];t=interval(entry['reception']);m=interval(entry['source_center']);q=interval(entry['halfwidth']);clocks=[m-q,m+q]
        else:
            if data['status']!='affine self join':raise ValueError('Input does not prove the stationary-origin self join')
            entry=data;t=interval(entry['time']);clocks=[interval(z) for z in entry['source_times']];axis=[interval(z) for z in entry['birth_axis']]
        law=Trailer(chart,pre.SITES[1],pre.DRIFTS[1],birth_axis=axis)
        y=[interval(z) for z in entry['initial_line_position_defect']+entry['initial_line_velocity_defect']]+clocks
        history=[] if args.history else None
        out=law.run(t,y,A(args.until),args.bins,monitor_birth=args.mode=='run',history=history);out['entry']=str(args.entry);out['atlas']=str(args.atlas)
        if axis is not None:
            T=A(args.until);xl,ul,_=chart.source(T);S=A(math.ceil(float(t.upper())))
            _,vb,_=chart.source(S.union(T));early=chart.source(S)[0][0]-S
            out['leader_position']=[bounds(z) for z in xl];out['leader_velocity']=[bounds(z) for z in ul]
            out['early_end']=float(S);out['early_front_upper']=max(5.3125,bounds(early)[1])
            out['leader_vx_lower_after_early_end']=bounds(vb[0])[0];out['leader_speed_upper_after_early_end']=bounds(fold.norm(vb))[1]
        if args.history:args.history.write_text(json.dumps(history,separators=(',',':'))+'\n')
    args.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps(out,indent=2))


if __name__=='__main__':main()
