// Vorschaubild 1280x720 (gezeichnet in 1920x1080)
import {G,INK,TAU,sin,cos,abs,min,max,PI,lerp,rng,curve,oval,ink,stroke,line,dot,baby} from './toon.js'; import * as Z from './zoo.js'; import * as K from './kit.js'; import * as S from './stone.js'; import * as R from './props.js'; import {Pj,Pjb,Boss,Nana,Dad,Mom} from './fam.js';
const big=(c,s,x,y,fs,o={})=>{ c.save(); c.translate(x,y); c.rotate(o.rot||0); c.font=`${fs}px "Lilita One"`; c.textAlign=o.al||'left'; c.textBaseline='middle'; c.lineJoin='round'; c.shadowColor='rgba(0,0,0,.6)'; c.shadowBlur=34; c.shadowOffsetY=14; c.lineWidth=fs*.22; c.strokeStyle='#160b0d'; c.strokeText(s,0,0); c.shadowColor='transparent'; const g=c.createLinearGradient(0,-fs*.45,0,fs*.45); g.addColorStop(0,o.c0||'#fff04a'); g.addColorStop(1,o.c1||'#ffc21c'); c.fillStyle=g; c.fillText(s,0,0); c.restore(); };
const snow=(c,n,sd,a0=1)=>{ const q=rng(sd); for(let i=0;i<n;i++){ const x=q()*1920,y=q()*1080,r=3+q()*9; c.save(); c.globalAlpha=(.5+q()*.45)*a0; c.translate(x,y); c.rotate(-.5); c.fillStyle='#fff'; c.beginPath(); c.ellipse(0,0,r*1.5,r,0,0,TAU); c.fill(); c.restore(); } };
const pfeil=(c,P,k=1)=>{ const [a,b,d]=P; const w=Math.atan2(d[1]-b[1],d[0]-b[0]); for(const [lw,cc] of [[38*k,'#160b0d'],[19*k,'#ffffff']]){ c.strokeStyle=cc; c.lineWidth=lw; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(...a); c.quadraticCurveTo(...b,...d); for(const s of [-1,1]){ c.moveTo(...d); c.lineTo(d[0]-cos(w+s*.62)*62*k,d[1]-sin(w+s*.62)*62*k); } c.stroke(); } };
export async function draw(c,v,img){ G.t=3.35; G.boil=3; G.lw=G.lw||6; c.setTransform(1,0,0,1,0,0); c.globalAlpha=1; c.globalCompositeOperation='source-over'; c.clearRect(0,0,1920,1080); c.imageSmoothingQuality='high';
  const im=await img(v==='c'?'steppe':'nightsnow'); c.drawImage(im,-160,-60,1920*1.16,1080*1.16);
  if(v!=='c'){ c.globalCompositeOperation='multiply'; const g=c.createLinearGradient(0,0,1920,0); g.addColorStop(0,'#8fa0e6'); g.addColorStop(.5,'#8a93d8'); g.addColorStop(1,'#a07fae'); c.fillStyle=g; c.fillRect(0,0,1920,1080); c.globalCompositeOperation='source-over'; }
  const lx=1390,ly=430,ls=6.1;
  K.glow(c,lx,ly,1000,'255,140,40',v==='c'?.35:.6); snow(c,60,5,.7);
  S.lionHead(c,{x:lx,y:ly,s:ls,eye:'mean',mouth:'roar',look:-.25,rot:-.03});
  // gluehende Augen
  for(const sg of [-1,1]) K.glow(c,lx+sg*27*ls,ly-14*ls,150,'255,214,60',.42);
  snow(c,40,9,.9);
  // Atemwolke
  for(let i=0;i<6;i++){ const x=1010-i*56,y=800-i*20,r=60+i*16; const g=c.createRadialGradient(x,y,0,x,y,r); g.addColorStop(0,`rgba(235,240,255,${.34-i*.04})`); g.addColorStop(1,'rgba(235,240,255,0)'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,TAU); c.fill(); }
  const gap=v==='b'||v==='d';
  Pj(c,{x:300,y:1300,s:1.92,dir:.35,look:[.95,-.4],eye:'wide',mouth:'teeth',brow:-1,cold:1,lean:.04,L:[110,-262],R:[226,-232],noblink:1});
  Boss(c,{x:842,y:1268,s:2.46,dir:-.14,look:gap?[-.1,0]:[-.2,.05],eye:gap?'dot':'half',mouth:gap?'gap':'smirk',brow:gap?.6:-1,L:[-64,-196],R:[118,-262],noblink:1,holdR:c=>R.spear(c,{l:470,rot:.74,s:1.08})});
  const g=c.createRadialGradient(900,600,640,900,600,1300); g.addColorStop(0,'rgba(10,6,20,0)'); g.addColorStop(1,'rgba(10,6,20,.6)'); c.fillStyle=g; c.fillRect(0,0,1920,1080);
  big(c,'GRANDMA?',44,168,v==='d'?262:252,{rot:-.025}); const tx=v==='d'?0:0;
  // Zettel
  if(v!=='c'){ c.save(); c.translate(604,398); c.rotate(-.06); c.scale(1.2,1.2); c.shadowColor='rgba(0,0,0,.5)'; c.shadowBlur=22; c.shadowOffsetY=10; ink(c,curve([[-128,-66,1],[-40,-70],[60,-64],[128,-70,1],[133,0],[127,67,1],[30,71],[-60,65],[-128,69,1],[-133,0]],true,.4,.8,701),'#f6e8c6',{lw:9,sh:.1}); c.shadowColor='transparent'; c.fillStyle='#231410'; c.font='122px "Patrick Hand SC"'; c.textAlign='center'; c.textBaseline='middle'; c.lineWidth=5; c.lineJoin='round'; c.strokeStyle='#231410'; c.strokeText('age 6',0,-2); c.fillText('age 6',0,-2); c.restore(); pfeil(c,[[628,494],[634,556],[690,598]],.8); }
}
