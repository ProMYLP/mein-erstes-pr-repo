// Bausteine fuer Film 6: alles aus Film 5 plus neue Dinge, Licht, Familientisch, Haende fassen
export * from './hilf_o.js'; import * as PG from './dinge_g.js'; export {PG as P};
import {katze,dackel,hamster,ball,blt,blume,mixc,vogelK,nest,pilz,laubF,F,Hd} from './cast_g.js'; export {katze,dackel,hamster,ball,blt,blume,mixc,vogelK,nest,pilz,laubF,F,Hd};
import {G,INK,TAU,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,back,rng,noise,curve,oval,poly,ink,stroke,line,dot,shd,CAST} from './toon.js'; import * as K from './kit.js'; import {LIT} from './engine.js'; import {tuer} from './hilf_o.js';
Object.assign(LIT,{ morgen:{mul:'#fffaf0',glow:[560,240,1300,'255,236,170',.22]}, heiss:{mul:'#fff1cc',glow:[960,40,1500,'255,212,90',.34]}, lampe:{mul:'#e6cda8',glow:[960,460,980,'255,190,100',.30]}, goldn:{mul:'#ffeec4',glow:[960,520,1300,'255,205,90',.34]}, schneen:{mul:'#d3deff'}, kuehll:{mul:'#e6f0f4'}, dschn:{mul:'#cfe2d2'}, grau2:{mul:'#d6d4dc'}, nachtb:{mul:'#a3a8dc'}, laternl:{mul:'#c4cbf0',glow:[960,620,900,'255,206,120',.34]} });
// Weltpunkt in Handkoordinaten einer Figur
export const hin=(o,x,y)=>[(x-o.x)/(o.s||1),(y-o.y)/(o.s||1)];
// du: k = 'aut' (Handschuh) | 'autb' (blosse Hand) ; Mamas Hand = L (im Bild links), Papas Hand = R (im Bild rechts)
export const du=(c,o={})=>F(c,o.k||'aut',{x:960,y:1000,s:1.2,mouth:'flat',...o});
export const mama=(c,o={})=>F(c,o.k||'mam',{x:560,y:1000,s:1.4,mouth:'smile',...o});
export const papa=(c,o={})=>F(c,o.k||'pa',{x:1360,y:1000,s:1.66,mouth:'flat',...o});
// Kuechentisch, an dem noch Aepfel wachsen (k = Wuchs)
export function kt(c,Li,o={}){ const y=o.y||985,w=o.w||1180,x=o.x||960; for(const [n,X,s,p={}] of Li) F(c,n,{x:X,y:y-8,s,sit:62,shadow:0,...p}); PG.tisch(c,x,y,w,{h:190,tuch:0,col:'#c08a52',...o.t}); const ty=PG.TY(y); if(o.aeste!==0){ PG.ast(c,x-w*.44,ty+6,o.as||.86,o.k??1,{rot:-.2}); PG.ast(c,x+w*.45,ty+6,(o.as||.86)*.74,o.k??1,{rot:.24}); } o.auf&&o.auf(c,ty); }
export const gluehen=(c,x,y,r=90,a=.8,col='255,222,110')=>K.glow(c,x,y,r,col,a);
// Mamas Zauber: kleine Blaetter und Punkte steigen; Papas: graue Flocken fallen
export function spriess(c,x,y,t,o={}){ if(t<0) return; const n=o.n||12, q=rng(o.sd||4), R=o.r||150; for(let i=0;i<n;i++){ const a=i/n*TAU+q(), k=clamp((t-q()*.2)/.8); if(k<=0||k>=1) continue; const r=R*(1-(1-k)*(1-k)); c.save(); c.globalAlpha*=1-k*k; if(i%2) blt(c,x+cos(a)*r,y+sin(a)*r-k*40,.5,a+k*3,'#7ccf5a',{lw:4,ad:0}); else dot(c,x+cos(a)*r,y+sin(a)*r-k*40,9*(1-k*.4),'#ffe27a'); c.restore(); } }
export function asche(c,x,y,t,o={}){ if(t<0) return; const n=o.n||14, q=rng(o.sd||6), R=o.r||130; for(let i=0;i<n;i++){ const a=q()*TAU, k=clamp((t-q()*.25)/1.0); if(k<=0||k>=1) continue; c.save(); c.globalAlpha*=(1-k)*.9; dot(c,x+cos(a)*R*q()*(.5+k),y+sin(a)*R*.5+k*110-40,(6+q()*9),i%2?'#8c8791':'#b9b4bd'); c.restore(); } }
// einfache Flaechen
export const flaeche=(c,a,b)=>{ const g=c.createLinearGradient(0,0,0,1080); g.addColorStop(0,a); g.addColorStop(1,b||a); c.fillStyle=g; c.fillRect(-500,-400,2920,1900); };
export const zweiF=(c,o={})=>{ c.fillStyle=o.l||'#a9dc8a'; c.fillRect(-500,-400,1460,1900); c.fillStyle=o.r||'#8f8a9c'; c.fillRect(960,-400,1460,1900); if(o.deko!==0){ const q=rng(5); for(let i=0;i<15;i++){ blume(c,30+q()*880,30+q()*1000,17+q()*16,['#ff8fb1','#fff4d6','#ffd23f','#c79bff'][i%4],i%4===2?'#e8842f':'#ffd84a',i); } c.save(); c.globalAlpha*=.4; for(let i=0;i<12;i++) K.skull(c,1030+q()*860,50+q()*980,.5+q()*.4,'#b9b4c6'); c.restore(); } line(c,960,-400,960,1500,12); };
// Haustuer in der Mitte des Hauses (haus): Tuer selbst wird je nach Bild gezeichnet
export const sand=(c,y=640)=>{ };
// Klasse von hinten / von vorn
export const KLA=(c,L,y,s,o={})=>L.forEach(([n,x,p={}],i)=>F(c,'kk'+n,{x,y,s,shadow:0,sit:0,mouth:['smile','flat','grin'][i%3],...o,...p}));
export const reihe=(c,y,s,n0,xs,o={},pu={})=>{ xs.forEach((x,i)=>F(c,'kk'+((n0+i)%14),{x,y:y-6*s,s,shadow:0,nolegs:1,mouth:'flat',...o,...(o.je?o.je(i):{})})); xs.forEach(x=>PG.pult(c,x,y,s*1.06,pu)); };
export const zaehler=(c,s,x,y,k=1,o={})=>K.tag(c,s,x,y,{k,fs:86,...o});
