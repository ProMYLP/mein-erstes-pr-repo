// Vorschaubild 1280x720 (gezeichnet in 1920x1080)
import {G,shd,INK,TAU,sin,cos,abs,min,max,PI,lerp,rng,curve,oval,ink,stroke,line,dot,person,head,CAST,DEF,baby} from './toon.js'; import * as Z from './zoo.js'; import * as K from './kit.js'; import * as X from './pieces.js';
const big=(c,s,x,y,fs,o={})=>{ c.save(); c.translate(x,y); c.rotate(o.rot||0); c.font=`${fs}px "Lilita One"`; c.textAlign=o.al||'left'; c.textBaseline='middle'; c.lineJoin='round'; c.shadowColor='rgba(0,0,0,.55)'; c.shadowBlur=30; c.shadowOffsetY=14; c.lineWidth=fs*.22; c.strokeStyle='#160b0d'; c.strokeText(s,0,0); c.shadowColor='transparent'; const g=c.createLinearGradient(0,-fs*.45,0,fs*.45); g.addColorStop(0,o.c0||'#fff04a'); g.addColorStop(1,o.c1||'#ffc21c'); c.fillStyle=g; c.fillText(s,0,0); c.restore(); };
const snow=(c,n,sd,a0=1)=>{ const q=rng(sd); for(let i=0;i<n;i++){ const x=q()*1920,y=q()*1080,r=3+q()*9; c.save(); c.globalAlpha=(.55+q()*.45)*a0; c.translate(x,y); c.rotate(-.5); c.fillStyle='#fff'; c.beginPath(); c.ellipse(0,0,r*1.5,r,0,0,TAU); c.fill(); c.restore(); } };
const icicles=(c,P,s=1)=>{ for(const [x,y,l,w] of P){ ink(c,curve([[x-w,y,1],[x+w,y,1],[x+w*.25,y+l*.6],[x,y+l,1],[x-w*.4,y+l*.6]],true,.2,.5,1700+x),'#d8f1fb',{lw:5.5*s,hi:.5}); } };
export async function draw(c,v,img){ G.t=3.35; G.boil=3; G.lw=G.lw||6; c.setTransform(1,0,0,1,0,0); c.globalAlpha=1; c.globalCompositeOperation='source-over'; c.clearRect(0,0,1920,1080); c.imageSmoothingQuality='high';
  if(v==='a'||v==='b'){ const im=await img('winopen'); const z=1.18; c.drawImage(im,-120,-110,1920*z,1080*z); c.globalCompositeOperation='multiply'; const g=c.createLinearGradient(0,0,1920,0); g.addColorStop(0,'#5c74b8'); g.addColorStop(.55,'#8296cf'); g.addColorStop(1,'#c99a7c'); c.fillStyle=g; c.fillRect(0,0,1920,1080); c.globalCompositeOperation='source-over';
    K.glow(c,1500,520,900,'255,170,80',.42); snow(c,60,5,.8);
    // Kuh rechts hinter dem Bett
    Z.cow(c,{x:1790,y:1296,s:2.75,flip:1,eye:'half',mouth:'flat',tilt:.06,hd:[6,10]});
    // Atemwolken der Kuh
    for(let i=0;i<7;i++){ const x=1108-i*46,y=704-i*11+sin(i*1.9)*12,r=50+i*13; const g=c.createRadialGradient(x,y,0,x,y,r); g.addColorStop(0,`rgba(255,240,220,${.62-i*.05})`); g.addColorStop(.6,`rgba(255,240,220,${.42-i*.04})`); g.addColorStop(1,'rgba(255,240,220,0)'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,TAU); c.fill(); }
    X.bed(c,1010,902,2240,[['you',-500,2.86,{y:-254,eye:'wide',mouth:'teeth',brow:-1,cold:1,dir:.22,look:[.9,-.05],noblink:1}]],{h:300});
    const hx=510,hy=650; icicles(c,[[hx-168,hy+186,92,15],[hx-104,hy+226,120,17],[hx-26,hy+246,146,20],[hx+58,hy+240,112,17],[hx+134,hy+206,128,17]]);
    for(const [x,y,r] of [[hx-182,hy-182,50],[hx-58,hy-246,58],[hx+86,hy-238,54],[hx+194,hy-166,44]]) ink(c,oval(x,y,r,r*.42,-.1,.8,1750+x),'#ffffff',{lw:6,sh:.08});
    // Haende an der Decke
    for(const s of [-1,1]){ const x=hx+s*286,y=918; ink(c,oval(x,y,62,50,s*.1,.6,1760+s),'#f4cfa3',{lw:9}); for(const k of [-26,2,30]) stroke(c,[[x+k,y-4],[x+k-3,y+34]],7); }
    snow(c,34,9,1);
  }
  if(v==='c'){ const im=await img('corner'); c.drawImage(im,-60,-140,1920*1.12,1080*1.12); c.globalCompositeOperation='multiply'; c.fillStyle='#93a3da'; c.fillRect(0,0,1920,1080); c.globalCompositeOperation='source-over'; K.glow(c,960,900,1100,'255,170,80',.35); Z.cow(c,{x:1900,y:1200,s:2.1,flip:1,eye:'half',mouth:'flat'}); X.bed(c,880,850,1640,[['will',-640,1.75,{y:-120,eye:'closed',mouth:'open',tilt:-.2}],['you',-300,2.3,{y:-150,eye:'wide',mouth:'teeth',look:[1,0],brow:-1,cold:1}],['baby',-20,1.7,{y:-60,cry:1}],['agnes',250,2.2,{y:-150,eye:'half',mouth:'flat',look:[1,0]}],['maud',560,1.7,{y:-120,eye:'closed',mouth:'smile',tilt:.2}]],{h:330}); }
  // Randabdunklung und Text
  const g=c.createRadialGradient(960,560,620,960,560,1250); g.addColorStop(0,'rgba(10,6,20,0)'); g.addColorStop(1,'rgba(10,6,20,.62)'); c.fillStyle=g; c.fillRect(0,0,1920,1080);
  if(v==='a') big(c,'NO HEAT',64,172,322,{rot:-.03});
  if(v==='b'){ big(c,'NO HEAT',64,172,322,{rot:-.03}); { const X0=1640,Y0=142; for(const [lw,cc] of [[24,INK],[11,'#fff6df']]){ c.strokeStyle=cc; c.lineWidth=lw; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(1560,230); c.quadraticCurveTo(1500,270,1440,322); c.moveTo(1440,322); c.lineTo(1452,266); c.moveTo(1440,322); c.lineTo(1497,312); c.stroke(); } c.save(); c.translate(X0,Y0); c.rotate(.035); c.shadowColor='rgba(0,0,0,.5)'; c.shadowBlur=24; c.shadowOffsetY=12; c.fillStyle='#f6e8c6'; c.fillRect(-250,-98,500,196); c.shadowColor='transparent'; ink(c,curve([[-252,-98,1],[-80,-104],[110,-96],[252,-102,1],[258,0],[250,100,1],[60,104],[-120,97],[-250,102,1],[-257,0]],true,.4,.8,701),'#f6e8c6',{lw:10,sh:.1}); c.fillStyle='#231410'; c.font='192px "Patrick Hand SC"'; c.textAlign='center'; c.textBaseline='middle'; c.lineWidth=6; c.lineJoin='round'; c.strokeStyle='#231410'; c.strokeText('heater',0,0); c.fillText('heater',0,0); c.restore(); } }
  if(v==='c') big(c,'1 BED',90,210,360,{rot:-.03}); }
