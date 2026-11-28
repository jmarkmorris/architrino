import fs from "node:fs";
import path from "node:path";
import { csvParse, scaleLinear, scaleLog, extent, line, ticks, format } from "d3";

const dir = process.argv[2] ?? ".local-data/smooth-six-hour/lattice";
const contents = file => fs.readFileSync(path.join(dir,file),"utf8");
const txt = (x,y,label,size=18,attrs="") => `<text x="${x}" y="${y}" font-size="${size}" ${attrs}>${label}</text>`;
const stroke = (a,b,c,d,col,w=1,extra="") => `<path d="M${a},${b}L${c},${d}" stroke="${col}" stroke-width="${w}" ${extra}/>`;
const dot = (x,y,r,fill) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}"/>`;
function render(name,width,height,inner){
  fs.writeFileSync(path.join(dir,name),`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}"><rect width="100%" height="100%" fill="#fff"/><g style="font-family:Arial,Helvetica,sans-serif;fill:#182830">${inner}</g></svg>`);
}
function readTraj(name) {
  const byTime=new Map();
  for(const r of csvParse(contents(name))) {
    const t=+r.t; if(!byTime.has(t))byTime.set(t,[]);
    byTime.get(t)[+r.site]={x:[+r.x,+r.y,+r.z],v:[+r.vx,+r.vy,+r.vz],p:+r.p};
  }
  return byTime;
}
const palette=["#176e85","#ac4e32","#66558b","#3b8268"];
function chart({left,top,width,height,title,xlabel,ylabel,xdom,ydom,log=false,series,xvals,yvals}) {
  const xs=scaleLinear(xdom,[left,left+width]);
  const ys=(log?scaleLog():scaleLinear()).domain(ydom).range([top+height,top]);
  let o=txt(left,top-34,title,22,'font-weight="bold"');
  const yfmt=v=>log?(v<.001?v.toExponential(0):String(v)):format(".3~g")(v);
  for(const v of (yvals??ys.ticks(4)))o+=stroke(left,ys(v),left+width,ys(v),"#dfe7e8")+
     txt(left-10,ys(v)+5,yfmt(v),14,'text-anchor="end"');
  for(const v of (xvals??xs.ticks(6)))o+=stroke(xs(v),top+height,xs(v),top+height+5,"#56656c")+
     txt(xs(v),top+height+24,format(".3~g")(v),14,'text-anchor="middle"');
  o+=stroke(left,top,left,top+height,"#56656c")+stroke(left,top+height,left+width,top+height,"#56656c");
  o+=txt(left+width/2,top+height+48,xlabel,16,'text-anchor="middle"');
  o+=txt(0,0,ylabel,16,`transform="translate(${left-62},${top+height/2}) rotate(-90)" text-anchor="middle"`);
  const generator=line().x(p=>xs(p[0])).y(p=>ys(p[1]));
  for(const [i,s] of series.entries()){
    const c=s.color??palette[i],dash=s.dash?`stroke-dasharray="${s.dash}"`:"";
    o+=`<path d="${generator(s.data)}" fill="none" stroke="${c}" stroke-width="2.5" ${dash}/>`;
    if(s.mark)for(const p of s.data)o+=dot(xs(p[0]),ys(p[1]),3.4,c);
  }
  return o;
}
function legend(left,y,items) {
  let o=""; for(const s of items){o+=stroke(left,y-5,left+24,y-5,s.color,2.7,s.dash?`stroke-dasharray="${s.dash}"`:"")+txt(left+32,y,s.label,15);left+=s.span??158;}return o;
}
const rms=(items,other,idx)=>Math.sqrt(idx.reduce((sum,k)=>sum+items[k].x.reduce((q,a,i)=>q+(a-other[k].x[i])**2,0),0)/idx.length);
const base=readTraj("free-n3-a1-rest-h.03125.csv");
const kinds=["compact","affine","uniform"], prep=kinds.map(k=>readTraj(`free-n3-a1-${k}-h.03125.csv`));
const times=[...base.keys()].filter(t=>t<=6 && prep.every(f=>f.has(t))),ids=base.get(0).map((_,i)=>i);
const xyz=p=>[282+120*(.82*p[0]-.57*p[1]),346-120*(.25*p[0]+.36*p[1]+.9*p[2])];
let body=txt(44,48,"A pulse released inside a finite checkerboard",35,'font-weight="bold"')+
  txt(44,83,"27 free members  ·  spacing 1  ·  prepared speed 1/32 along (1, 2, 3)",19);
body+=txt(48,143,"Member paths through time 6",23,'font-weight="bold"');
const cur=prep[0],initial=cur.get(0),end=cur.get(6);
for(const i of ids){
 for(const j of ids.filter(j=>j>i)){
  if(Math.abs(Math.hypot(...initial[i].x.map((a,k)=>a-initial[j].x[k]))-1)<1e-10){
   const a=xyz(initial[i].x),b=xyz(initial[j].x);body+=stroke(...a,...b,"#dce3e3",1.1);}
 }
}
for(const i of ids){
  const c=initial[i].p>0?"#ae503a":"#19776c";
  const l=line()(times.map(t=>xyz(cur.get(t)[i].x)));
  body+=`<path d="${l}" fill="none" stroke="${c}" stroke-width="2.3"/>`;
  body+=dot(...xyz(initial[i].x),2.5,"#a4afac")+dot(...xyz(end[i].x),5.1,c);
}
body+=legend(52,572,[{color:"#ae503a",label:"Positive polarity"},{color:"#19776c",label:"Negative polarity"}]);
body+=txt(52,607,"Gray edges show the supplied initial lattice.",16)+txt(52,632,"Colored points show the members at time 6.",16);
const delta=kinds.map((_,i)=>({data:times.map(t=>[t,rms(prep[i].get(t),base.get(t),ids)]),dash:["","7 4","2 4"][i]}));
body+=chart({left:665,top:175,width:450,height:153,title:"Change from the undisturbed release",xlabel:"Time",ylabel:"RMS shift",xdom:[0,6],ydom:[0,.065],series:delta});
body+=legend(645,405,[{color:palette[0],label:"Local compact",span:148},{color:palette[1],label:"Local affine",dash:"7 4",span:134},{color:palette[2],label:"Uniform drift",dash:"2 4"}]);
const shells=[1,2,3].map((sq,i)=>({color:palette[i],data:times.map(t=>[t,rms(cur.get(t),base.get(t),ids.filter(j=>Math.abs(initial[j].x.reduce((s,q)=>s+q*q,0)-sq)<1e-8))])}));
body+=chart({left:665,top:485,width:450,height:120,title:"Compact pulse by receiving shell",xlabel:"Time",ylabel:"Shell RMS shift",xdom:[0,6],ydom:[0,.055],series:shells});
body+=legend(654,686,["Face centers","Edge centers","Corners"].map((label,i)=>({color:palette[i],label,span:141})));
render("finite-lattice-trajectories.svg",1175,714,body);

const spec=JSON.parse(contents("spectrum-g160.json"));
const bodySpec=JSON.parse(contents("body-equal-density-q160.json"));
const series=["square","cube"].map((kind,i)=>({data:csvParse(contents(`${kind}-a.1-h.0078125.csv`)).map(r=>[+r.t,+r.a]),color:palette[i]}));
body=txt(52,54,"Spacing and finite-block symmetry change the response",32,'font-weight="bold"');
body+=chart({left:109,top:150,width:405,height:270,title:"Infinite alternating lattices",xlabel:"Mean spacing (density⁻¹ᐟ³)",ylabel:"Positive staggered rate",xdom:[0,8],ydom:[1e-7,1],log:true,series:[{data:spec.map(r=>[r.a,r.lambdaPositive]),mark:true},{data:bodySpec.map(r=>[r.a/Math.cbrt(2),r.lambdaPositive]),mark:true,dash:"6 4"}],yvals:[1e-7,1e-5,.001,.1,1]});
body+=chart({left:668,top:150,width:412,height:270,title:"Finite blocks from held side 0.1",xlabel:"Time",ylabel:"Signed side",xdom:[0,250],ydom:[-.06,.1],series});
body+=legend(93,497,[{label:"Simple cubic",color:palette[0],span:152},{label:"Body-centered",color:palette[1],dash:"6 4"}]);
body+=legend(685,497,[{label:"Square",color:palette[0],span:128},{label:"Cube",color:palette[1]}]);
render("checkerboard-and-blocks.svg",1140,535,body);

const dispersed=readTraj("scatter-n3-a.5-compact-h.00390625.csv");
const last=dispersed.get(64),sample=[...dispersed.keys()].filter(t=>t<=64 && t%1===0);
const mapProjection=p=>[313+1.11*(.82*p[0]-.57*p[1]),340-1.11*(.25*p[0]+.36*p[1]+.9*p[2])];
body=txt(45,52,"A local preparation disperses a 27-member lattice",33,'font-weight="bold"')+
     txt(45,86,"Initial spacing ½  ·  one central compact pulse  ·  numerical evolution from the original release",18);
body+=txt(47,149,"Three-dimensional paths through time 64",22,'font-weight="bold"');
for (const i of ids) {
  const c=last[i].p>0?"#ae503a":"#19776c";
  const d=line()(sample.map(t=>mapProjection(dispersed.get(t)[i].x)));
  body+=`<path d="${d}" fill="none" stroke="${c}" stroke-width="1.7"/>`+dot(...mapProjection(last[i].x),3.9,c);
}
body+=legend(80,550,[{color:"#ae503a",label:"Positive polarity"},{color:"#19776c",label:"Negative polarity"}]);
const gapSeries=sample.map(t=>{
 const points=dispersed.get(t);let min=Infinity,max=0;
 for(const i of ids)for(const j of ids.slice(i+1)) {
  const d=Math.hypot(...points[i].x.map((x,k)=>x-points[j].x[k]));min=Math.min(d,min);max=Math.max(d,max);
 }
 return [t,min,max];
});
body+=chart({left:675,top:182,width:403,height:280,title:"Separation of member pairs",xlabel:"Time",ylabel:"Separation",xdom:[0,64],ydom:[0,350],
   series:[{data:gapSeries.map(x=>[x[0],x[2]])},{data:gapSeries.map(x=>[x[0],x[1]]),dash:"7 4"}]});
body+=legend(675,550,[{label:"Largest gap",color:palette[0],span:150},{label:"Smallest gap",color:palette[1],dash:"7 4"}]);
body+=txt(47,609,"A separate proof releases a dyadic reconstruction at time 64. All 351 gaps then grow at least linearly.",18);
render("finite-lattice-dispersion.svg",1140,641,body);

const coherent = [1,2].map((a,i)=>{
  const rows=csvParse(contents(`bulk-late-a${a}-t${a===1?82:160}-h.015625.csv`));
  return {color:palette[i],data:rows.filter(r=>+r.t<=70).map(r=>[+r.t,+r.y-a/2])};
});
body=txt(46,53,"A released infinite checkerboard can breathe in unison",32,'font-weight="bold"')+
     txt(46,89,"Complete stationary past, followed by a compact staggered release at speed 0.01.",18);
body+=chart({left:118,top:171,width:475,height:250,title:"Motion relative to a paired center",xlabel:"Time since release",ylabel:"Signed half separation",xdom:[0,70],ydom:[-1.02,.43],yvals:[-1,-.5,0,.4],series:coherent});
body+=legend(118,499,[{color:palette[0],label:"Spacing 1",span:133},{color:palette[1],label:"Spacing 2"}]);
const spectrumData=csvParse(contents("sideband-var-h.03125-t104.csv")).filter(r=>+r.polarization===0);
const modes=[{q:.25,label:"π/4"},{q:.5,label:"π/2"},{q:.75,label:"3π/4"}];
const key=["optical_position","optical_velocity","acoustic_position","acoustic_velocity"];
const gainSeries=modes.map((m,i)=>({color:palette[i],data:spectrumData.filter(r=>+r.q_over_pi===m.q).map(r=>[+r.t,Math.hypot(...key.map(k=>+r[k]))])}));
body+=chart({left:733,top:171,width:417,height:250,title:"Growth of unequal-cell disturbances",xlabel:"Time since original release",ylabel:"Modal gain",xdom:[56,104],ydom:[.1,2e6],log:true,series:gainSeries,yvals:[.1,1,100,10000,1e6]});
body+=legend(733,499,modes.map((m,i)=>({color:palette[i],label:"q = "+m.label,span:112})));
body+=txt(47,562,"At spacing 2 the full gap cycles from zero to about 0.398. Disturbances enter at time 56.",18);
body+=txt(47,593,"The right panel follows the linearized delayed rows. The curves depend on the wavelength along the lattice axis.",16);
render("collective-lattice-breathing.svg",1210,626,body);

const collectLocal=(file)=>{
 const map=new Map();for(const p of csvParse(contents(file))){
  const i=+p.i,j=+p.j,key=i+","+j,amp=["ux","uy","uz","vx","vy","vz"].reduce((s,f)=>s+(+p[f])**2,0);
  map.set(key,(map.get(key)??0)+amp);
 }
 return [...map].map(([key,v])=>[...key.split(",").map(Number),Math.sqrt(v)]);
};
const stops=[[.1,[240,245,244]],[1,[180,212,206]],[10,[79,146,143]],[100,[32,88,107]],[600,[19,48,71]]];
function localColor(a){
 if(a<.1)return "#f5f7f6";
 let n=1;while(n<stops.length-1 && a>stops[n][0])n++;
 const [lo,c1]=stops[n-1],[hi,c2]=stops[n];const f=Math.min(1,Math.log(a/lo)/Math.log(hi/lo));
 return "rgb("+c1.map((u,i)=>Math.round(u+(c2[i]-u)*f)).join(",")+")";
}
function pulseMap(left,top,values,label){const w=275,h=275,r=17.5;let ret=txt(left,top-22,label,20,'font-weight="bold"');
 const scale=w/(2*r);ret+=`<rect x="${left}" y="${top}" width="${w}" height="${h}" fill="#f5f7f6"/>`;
 for(const [i,j,g] of values){if(g<.1 || Math.abs(i)>17||Math.abs(j)>17)continue;
  ret+=`<rect x="${left+(i+r-.5)*scale}" y="${top+(r-j-.5)*scale}" width="${scale+.1}" height="${scale+.1}" fill="${localColor(g)}"/>`;}
 for(const t of [-15,0,15])ret+=txt(left+(r+t)*scale,top+h+20,t,13,'text-anchor="middle"')+
 txt(left-7,top+(r-t)*scale+4,t,13,'text-anchor="end"');
 ret+=stroke(left+r*scale-4,top+r*scale,left+r*scale+4,top+r*scale,"#ab4c33",2)+stroke(left+r*scale,top+r*scale-4,left+r*scale,top+r*scale+4,"#ab4c33",2);
 return ret;
}
body=txt(45,48,"One disturbed member in a breathing lattice",33,'font-weight="bold"')+
 txt(45,81,"Spacing 2  ·  oblique input in direction (1, 2, 3)  ·  one site released at time 56",18);
const localShort="local-impulse-oblique-h.03125-t76.csv",localLong="local-impulse-oblique-h.03125-t88.csv";
body+=pulseMap(64,155,collectLocal(localShort+".sites.csv"),"Time 76")+pulseMap(386,155,collectLocal(localLong+".sites.csv"),"Time 88");
body+=txt(362,486,"Site index along the breathing direction",16,'text-anchor="middle"')+
 txt(0,0,"Transverse site index",15,'transform="translate(20,295) rotate(-90)" text-anchor="middle"');
for(const [j,[s]] of stops.entries()){const x=65+108*j;body+=`<rect x="${x}" y="507" width="24" height="12" fill="${localColor(s)}" stroke="#cbd8d5"/>`+txt(x+32,518,s,14);}
body+=txt(65,549,"Color shows the response norm added in quadrature along the viewing axis.",15);
const pt=csvParse(contents(localLong));
body+=chart({left:768,top:155,width:374,height:275,title:"Gain from one oblique kick",xlabel:"Time",ylabel:"Gain relative to input",xdom:[56,88],ydom:[.55,4000],log:true,
 series:[{data:pt.map(r=>[+r.t,+r.norm])},{data:pt.map(r=>[+r.t,+r.peak]),dash:"6 4"}],yvals:[1,10,100,1000]});
body+=legend(764,505,[{color:palette[0],label:"All sites",span:126},{color:palette[1],label:"Largest one-site gain",dash:"6 4"}]);
body+=txt(46,603,"The maps show the Cartesian first variation of the infinite lattice. The red cross marks the only prepared site.",17);
render("collective-lattice-local-impulse.svg",1195,635,body);

// Include the nonlinear all-pairs figure when its independently named trajectory is supplied.
const disturbedFile = process.argv[3];
if (disturbedFile) {
  const measurements = csvParse(contents(disturbedFile));
  const pathRows = csvParse(contents(disturbedFile + ".pair.csv"));
  if (!measurements.length || !pathRows.length || !("max_pair_gap" in measurements[0])) {
    throw new Error("The nonlinear figure requires direct whole-array gap extrema and the pair path.");
  }
  const last = Math.min(+measurements.at(-1).t, +pathRows.at(-1).t);
  const rows = measurements.filter(p => +p.t <= last);
  const pair = pathRows.filter(p => +p.t <= last);
  const upper = Math.ceil(4 * Math.max(...rows.map(p => +p.max_pair_gap))) / 4;
  const left=99, top=175, width=518, height=300;
  const x=scaleLinear([56,last],[left,left+width]), y=scaleLinear([0,upper],[top+height,top]);
  const duration=disturbedFile.includes("single-prep")?"1/32":"1/4";
  body=txt(44,52,"A local disturbance changes how the lattice breathes",33,'font-weight="bold"')+
       txt(44,88,`Spacing 2  ·  one member prepared for ${duration} time unit, with oblique velocity change 0.002 at release time 56`,18);
  body+=chart({left,top,width,height,title:"Gaps of original opposite partners",xlabel:"Time",ylabel:"Separation",
    xdom:[56,last],ydom:[0,upper],series:[]});
  const ribbon = [...rows.map(p=>[x(+p.t),y(+p.max_pair_gap)]),
                  ...rows.toReversed().map(p=>[x(+p.t),y(+p.min_pair_gap)])];
  body+=`<path d="${line()(ribbon)}Z" fill="#b6d6d5" fill-opacity=".82"/>`;
  body+=`<path d="${line()(pair.map(p=>[x(+p.t),y(Math.hypot(+p.gap_x,+p.gap_y,+p.gap_z))]))}" fill="none" stroke="#185e78" stroke-width="1.9"/>`;
  const edge=315, px=796, py=157;
  const Y=p=>(2*p.gap_y+3*p.gap_z)/Math.sqrt(13);
  const limit=Math.ceil(10*Math.max(...pair.map(p=>Math.max(Math.abs(+p.gap_x), Math.abs(Y(p))))))/10;
  const xx=scaleLinear([-limit,limit],[px,px+edge]), yy=scaleLinear([-limit,limit],[py+edge,py]);
  body+=chart({left:px,top:py,width:edge,height:edge,title:"Relative path of the disturbed pair",xlabel:"Axial separation",ylabel:"Transverse projection",xdom:[-limit,limit],ydom:[-limit,limit],series:[]});
  body+=stroke(xx(0),py,xx(0),py+edge,"#b8c3c6",1)+stroke(px,yy(0),px+edge,yy(0),"#b8c3c6",1);
  const segment = Math.max(1,Math.ceil((last-56)/3));
  const spans = [56,56+segment,56+2*segment,last];
  const stages=[];
  for(let k=0;k<3;k++){
    const sub=pair.filter(p=>+p.t>=spans[k]&&+p.t<=spans[k+1]);
    body+=`<path d="${line()(sub.map(p=>[xx(+p.gap_x),yy(Y(p))]))}" fill="none" stroke="${palette[k]}" stroke-width="1.7"/>`;
    stages.push({label:`${spans[k]}–${format(".4~g")(spans[k+1])}`,color:palette[k],span:96});
  }
  body+=legend(811,554,stages);
  body+='<rect x="102" y="541" width="25" height="13" fill="#b6d6d5"/>'+txt(137,554,"Range over every pair",15);
  body+=legend(336,554,[{label:"Disturbed pair",color:"#185e78"}]);
  body+=txt(44,612,"The shaded range includes all sites in the disturbance and the unaltered infinite exterior.",17);
  body+=txt(44,642,"The right panel projects the full three-dimensional separation onto the initial chord and transverse kick directions, at equal scale.",16);
  render("collective-lattice-local-gap.svg",1220,674,body);
}
