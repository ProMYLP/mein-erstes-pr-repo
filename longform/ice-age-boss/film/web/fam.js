// Familie der Eiszeit in Kurzform, Gruppen, Hilfen
import {G,INK,TAU,W,H,sin,cos,abs,min,max,floor,round,PI,atan2,hypot,clamp,lerp,smooth,easeOut,easeIn,back,rng,noise,curve,oval,poly,ink,stroke,line,dot,person,baby,CAST} from './toon.js';
import * as Z from './zoo.js'; import * as K from './kit.js'; import * as S from './stone.js'; import * as R from './props.js'; import {P,walk,idle} from './engine.js'; import {face} from './pieces.js';
export const Pj=(c,o)=>P(c,'pj',o),Pjb=(c,o)=>P(c,'pjb',o),Co=(c,o)=>P(c,'coat',o),Cb=(c,o)=>P(c,'coatb',o),Ch=(c,o)=>P(c,'coath',o),Mod=(c,o)=>P(c,'mod',o);
export const Boss=(c,o)=>P(c,'boss',{...o,s:(o.s||1)*.66}),Mom=(c,o)=>P(c,'mom',{...o,s:(o.s||1)*.97}),Dad=(c,o)=>P(c,'dad',{...o,s:(o.s||1)*1.04}),Bro=(c,o)=>P(c,'bro',{...o,s:(o.s||1)*.9}),Nana=(c,o)=>P(c,'nana',{...o,s:(o.s||1)*.92});
export const babe=S.babyS;
export const MomB=(c,o)=>Mom(c,{L:[-34,-262],R:[36,-250],...o,front:cc=>{ babe(cc,{x:0,y:-262,s:.86,rot:.2,cry:o.cry??1,sleep:o.sleep||0}); o.front2&&o.front2(cc); }});
export const sp=(s=.62,r=0)=>c=>R.spear(c,{s,rot:r});
// Atemwolke
export const breath=(c,x,y,q,d=1,s=1)=>{ const k=((q*.55)%1); if(k<.55) Z.puff(c,x+d*k*70*s,y-k*10,k/.55,.62*s,'#ffffff'); };
export const snowd=(c,n=110,w=40,a=.85)=>Z.snow(c,n,{wind:w,a});
// Alles leicht vernebeln / weisse Wand
export const white=(c,a,col='236,242,248')=>{ c.fillStyle=`rgba(${col},${a})`; c.fillRect(-300,-300,2600,1700); };
export const eyes=(c,x,y,s,o={})=>{ const bl=(G.t*(o.r||.31)+.4)%1<.04; if(bl&&!o.nb) return; K.glow(c,x,y,190*s,o.g||'255,214,90',.32*(o.a??1)); for(const sg of [-1,1]){ c.save(); const X=x+sg*44*s,w=(o.w||21)*s,h=(o.h||17)*s; if(o.mean){ c.beginPath(); c.moveTo(X-sg*w*1.5,y-h*.22); c.lineTo(X+sg*w*1.5,y-h*1.15); c.lineTo(X+sg*w*1.5,y+h*1.6); c.lineTo(X-sg*w*1.5,y+h*1.6); c.closePath(); c.clip(); } c.fillStyle=o.col||'#ffd95e'; c.beginPath(); c.ellipse(X,y,w,h,0,0,TAU); c.fill(); c.fillStyle='#1a1014'; c.beginPath(); c.ellipse(X+(o.look||0)*8*s,y+1,7*s,(o.slit?14:9)*s,0,0,TAU); c.fill(); c.restore(); if(o.mean){ c.strokeStyle='rgba(12,12,26,.9)'; c.lineWidth=5*s; c.lineCap='round'; c.beginPath(); c.moveTo(X-sg*w*1.0,y-h*.36); c.lineTo(X+sg*w*1.12,y-h*1.02); c.stroke(); } } };
// Kleine Karte im Sammelbild-Stil
export function card(c,x,y,k,o,draw){ if(k<=0) return; c.save(); c.translate(x,y); c.rotate(o.rot??-.04); c.scale(k,k); const w=560,h=760; c.fillStyle='rgba(20,8,8,.35)'; c.beginPath(); c.roundRect(-w/2+14,-h/2+18,w,h,34); c.fill(); c.fillStyle=o.col||'#d9a441'; c.strokeStyle=INK; c.lineWidth=11; c.beginPath(); c.roundRect(-w/2,-h/2,w,h,34); c.fill(); c.stroke(); c.save(); c.beginPath(); c.roundRect(-w/2+30,-h/2+30,w-60,400,18); c.fillStyle=o.bg||'#a9d2e2'; c.fill(); c.clip(); draw&&draw(c); c.restore(); c.lineWidth=8; c.beginPath(); c.roundRect(-w/2+30,-h/2+30,w-60,400,18); c.stroke(); K.txt(c,o.name,0,96,104,{}); (o.rows||[]).forEach(([a,b],i)=>{ K.txt(c,a,-w/2+44,180+i*63,62,{al:'left',col:'#3a2418',lw:0,font:K.F.hand}); K.txt(c,b,w/2-48,180+i*63,66,{al:'right',col:'#8f2a22',lw:0}); }); c.restore(); }
// Zeitraffer: Himmel wird Tag/Nacht
export const daynight=(c,u)=>{ const n=.5-.5*cos(u*TAU); c.save(); c.globalCompositeOperation='multiply'; c.fillStyle=`rgba(70,80,150,${n*.8})`; c.fillRect(-300,-300,2600,1700); c.restore(); };
export {face};

// Beine eines Kindes, das auf den Schultern sitzt (vor der Brust des Tragenden)
export const ride=(c,col,foot,k=1)=>{ if(k<=0) return; c.save(); c.globalAlpha=k; for(const g of [-1,1]){ const L=curve([[g*34,-330],[g*44,-280],[g*42,-228]],false,.5,.6,241+g); c.lineCap='round'; c.strokeStyle=INK; c.lineWidth=35; c.stroke(L); c.strokeStyle=col; c.lineWidth=25; c.stroke(L); ink(c,curve([[g*42-17,-232],[g*42+15,-234],[g*42+18+g*5,-208],[g*42-18+g*5,-206]],true,.7,.5,243+g),foot,{lw:5,sh:.12}); } c.restore(); };