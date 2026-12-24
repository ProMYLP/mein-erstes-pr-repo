// Vorschaubild: das Maedchen, das kurz die Augen zugemacht hat
import {G,INK,W,H,TAU,sin,cos,PI,clamp,lerp,curve,oval,ink,stroke,line,dot} from './toon.js';
import * as Z from './zoo.js'; import * as K from './kit.js'; import * as M from './rome.js'; import * as Q from './rk.js';
const F=Q.F,{txt}=K;
export async function draw(c,v,img){
  G.t=1.32; G.boil=3; c.setTransform(1,0,0,1,0,0); c.globalAlpha=1; c.clearRect(0,0,W,H); c.imageSmoothingQuality='high';
  const bild=async(n,z=1,dx=0,dy=0)=>{ const b=await img(n); c.save(); c.translate(W/2+dx,H/2+dy); c.scale(z,z); c.drawImage(b,-W/2,-H/2,W,H); c.restore(); };
  const SM='#e9e4ee',wo=(x,y,r,s=0)=>{ ink(c,curve([0,1,2,3,4,5,6,7,8].map(i=>{ const a=i/9*TAU,q=r*(i%2?.86:1.08); return [x+cos(a)*q*1.06,y+sin(a)*q*.86]; }),true,.7,.6,900+s),SM,{lw:9}); };
  // Rauch steigt auf und wird zum Totenkopf
  const kopf=(x,y,s)=>{ c.save(); c.globalAlpha=.55; K.glow(c,x,y,520*s,'200,196,255',.55); c.restore();
    for(const [a,b,r,i] of [[-150,300,64,1],[140,310,58,2],[-60,342,70,3],[62,338,66,4],[-84,232,62,5],[78,226,58,6],[0,270,74,7],[-24,170,58,8],[36,160,50,9]]) wo(x+a*s,y+b*s,r*s,i);
    ink(c,curve([[-150,-20],[-146,-150],[-70,-226],[20,-236],[108,-206],[156,-110],[148,-8],[108,56],[104,130],[36,150],[-40,148],[-98,128],[-104,54]].map(([a,b])=>[x+a*s,y+b*s]),true,.8,.8,951),SM,{lw:11,sh:.12});
    for(const g of [-1,1]) ink(c,oval(x+g*62*s,y-46*s,44*s,50*s,g*.16,.6,953),'#2a2238',{lw:0,sh:0});
    ink(c,curve([[-20,40],[0,2],[20,40]].map(([a,b])=>[x+a*s,y+b*s]),true,.4,.4,955),'#2a2238',{lw:0,sh:0});
    for(const X of [-46,-14,18,50]) line(c,x+X*s,y+88*s,x+X*s,y+142*s,8*s,'#2a2238'); };
  if(v==='d'||v==='e'){ await bild('temple',1.42,-300,110); K.nightbg(c,.50,'#3c4796'); K.glow(c,1400,560,760,'130,150,255',.42); K.shade(c,.06,'10,8,40'); }
  if(v==='f'){ c.fillStyle='#17122e'; c.fillRect(0,0,W,H); await bild('temple',1.42,-300,110); K.nightbg(c,.72,'#2c3580'); K.glow(c,1400,560,820,'130,150,255',.5); }
  if(v==='d'||v==='f'){ kopf(1400,560,.92); c.save(); c.translate(1400,1262); c.scale(3.0,3.0); M.schale(c,0,0,1,0,{fuss:0}); Z.log(c,-30,-140,.62,.24); Z.log(c,36,-138,.6,-.2); c.restore();
    c.save(); c.translate(1400,1262); c.scale(3.0,3.0); ink(c,curve([[-116,-128,1],[0,-108],[116,-128,1],[92,-74],[40,-50],[-40,-50],[-92,-74]],true,.6,.6,2517),'#b87a35',{lw:6.4,hi:.22}); c.restore(); }
  if(v==='e'){ c.save(); c.translate(1230,1262); c.scale(2.7,2.7); M.schale(c,0,0,1,0,{fuss:0}); c.restore(); for(const [a,b,r,i] of [[1150,820,54,1],[1240,780,62,2],[1300,710,50,3],[1250,640,42,4],[1310,580,34,5]]) wo(a,b,r,i);
    M.goose(c,{x:1660,y:1130,s:2.7,flip:1,eye:'mean',noblink:1}); }
  // Rauchwolke aus einem Guss: erst alle Kreise dunkel (Umriss), dann alle hell
  const wolk=(L,col,o=13)=>{ for(const [a,b,r] of L){ c.fillStyle=INK; c.beginPath(); c.arc(a,b,r+o,0,TAU); c.fill(); } for(const [a,b,r] of L){ c.fillStyle=col(b); c.beginPath(); c.arc(a,b,r+.6,0,TAU); c.fill(); } };
  const kohle=(x,y,w,rot)=>{ c.save(); c.translate(x,y); c.rotate(rot); ink(c,curve([[-w,-20,1],[w,-24,1],[w+10,0],[w,24,1],[-w,22,1],[-w-10,0]],true,.4,.8,970+x%7),'#3b3232',{lw:9,sh:.2}); for(let i=-2;i<3;i++) line(c,i*w*.36,-15,i*w*.36+14,12,5,'#1d1717'); ink(c,oval(w+2,0,11,20,0,.4,971),'#6a5a55',{lw:7,sh:0}); c.restore(); };
  if(v==='g'||v==='h'){ await bild('temple',1.42,-402,110); K.nightbg(c,.50,'#3c4796'); K.glow(c,1400,520,800,'150,165,255',.5); K.glow(c,560,640,700,'150,165,255',.22);
    const X=1410,Y=560,g=c.createLinearGradient(0,Y-260,0,Y+330); g.addColorStop(0,'#f6f3fb'); g.addColorStop(.62,'#e4def0'); g.addColorStop(1,'#a79fc6'); const col=()=>g;
    c.save(); c.translate(X,1270); c.scale(3.0,3.0); M.schale(c,0,0,1,0,{fuss:0}); c.restore();
    kohle(X-96,846,150,.2); kohle(X+110,850,140,-.2);
    const ranke=(L)=>{ for(const [lw,co] of [[40,INK],[18,'#ddd6ec']]){ c.strokeStyle=co; c.lineWidth=lw; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(X+L[0][0],Y+L[0][1]); for(let i=1;i+2<L.length+0;i+=3) c.bezierCurveTo(X+L[i][0],Y+L[i][1],X+L[i+1][0],Y+L[i+1][1],X+L[i+2][0],Y+L[i+2][1]); c.stroke(); } };
    ranke([[-60,290],[-190,250],[-250,190],[-214,120],[-196,84],[-150,92],[-160,132],[-166,150],[-184,150],[-190,138]]);
    ranke([[60,280],[200,250],[270,170],[226,92],[204,58],[156,70],[170,112],[176,130],[194,130],[200,118]]);
    wolk([[0,322,60],[-72,316,46],[72,310,48],[-34,262,58],[42,240,50],[-22,206,54],[26,184,54],
      [0,-96,164],[0,-60,162],[-52,40,96],[52,40,96],[-34,104,84],[34,104,84]].map(([a,b,r])=>[X+a*.98,Y+b*.96,r*.98]),col);
    for(const s of [-1,1]) ink(c,oval(X+s*64,Y-40,47,54,s*.16,.6,953),'#241c33',{lw:0,sh:0});
    ink(c,curve([[-22,50],[0,8],[22,50]].map(([a,b])=>[X+a,Y+b]),true,.4,.4,955),'#241c33',{lw:0,sh:0});
    for(const q of [-54,-18,18,54]) line(c,X+q,Y+96,X+q,Y+154,9,'#241c33'); line(c,X-84,Y+122,X+84,Y+122,8,'#241c33');
    for(const [a,b,r,q] of [[-30,262,30,2.4],[44,232,26,.4],[-70,312,22,2.2]]){ c.strokeStyle='rgba(80,66,120,.55)'; c.lineWidth=6; c.lineCap='round'; c.beginPath(); c.arc(X+a,Y+b,r,q,q+2.3); c.stroke(); }
    c.fillStyle='rgba(255,255,255,.5)'; c.save(); c.translate(X-92,Y-168); c.rotate(-.7); c.beginPath(); c.ellipse(0,0,40,17,0,0,TAU); c.fill(); c.restore(); c.save(); c.translate(X,1270); c.scale(3.0,3.0); ink(c,curve([[-116,-128,1],[0,-108],[116,-128,1],[92,-74],[40,-50],[-40,-50],[-92,-74]],true,.6,.6,2517),'#b87a35',{lw:6.4,hi:.22}); c.restore(); }
  F(c,'y1',{x:560,y:1990,s:5.3,dir:.12,look:[.8,-.05],eye:'wide',mouth:'teeth',brow:-1,tilt:-.05,L:[-70,-200],R:[60,-190],noblink:1,sweat:1});
  txt(c,'ONE JOB',v==='g'?1282:1250,v==='g'?166:178,v==='g'?292:300,{rot:-.03,lw:56});
}
