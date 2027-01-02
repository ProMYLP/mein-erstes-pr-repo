// Bausteine fuer Film 7: alles aus Film 5, dazu neue Figuren und Dinge, Licht fuer Wald und Sack, Verstecke hinter Baeumen, Gehen
export * from './hilf_o.js'; export * from './cast_w.js'; export * from './dinge_w.js'; import * as Z from './dinge_g.js'; export {Z}; export {F,Hd,katze,vogelK,blume} from './cast_g.js';
import {F,Hd,katze} from './cast_g.js'; import {G,INK,TAU,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,back,rng,noise,curve,oval,poly,ink,stroke,line,dot,shd,CAST} from './toon.js'; import * as K from './kit.js'; import {LIT,bgdraw,walk} from './engine.js'; import {cover,arm as H_arm} from './hilf.js'; import {oma,kid,loeffel} from './hilf_o.js';
import {kappa,jiang,yaga,troll,werwolf,dkopf} from './cast_w.js'; import {augen,mit} from './dinge_w.js'; import * as P5 from './dinge_o.js';
const C=clamp,L=lerp;
Object.assign(LIT,{ dunk:{mul:'#c3b8cc',glow:[960,420,1050,'255,214,160',.24]}, waldn:{mul:'#e2d9ec',glow:[980,240,1150,'190,226,255',.26]}, waldd:{mul:'#cfc4e2',glow:[980,240,1000,'190,226,255',.18]}, ufern:{mul:'#dcdae8',glow:[960,200,1200,'190,235,255',.22]}, nebeln:{mul:'#d2e2dc'}, alleen:{mul:'#dfd0e8',glow:[960,300,1100,'230,210,255',.2]}, seen:{mul:'#dcd8ea',glow:[960,240,1200,'205,230,255',.24]}, lichtn:{mul:'#dcd8da',glow:[960,300,1100,'210,255,190',.18]}, hexen:{mul:'#f0cfa6',glow:[330,640,1000,'255,150,60',.38]}, huegeln:{mul:'#e0d8ec',glow:[960,300,1200,'205,225,255',.24]}, arztn:{mul:'#e0d0da',glow:[960,560,620,'255,110,100',.26]}, kellern:{mul:'#aaa78f',glow:[600,300,800,'255,196,110',.30]}, betten:{mul:'#ecd8c4',glow:[960,420,900,'255,205,130',.30]}, damals:{mul:'#c9c2dc'}, morgen54:{mul:'#e2dcea'}, sackn:{mul:'#8c80a6'}, sackl:{mul:'#b9a8c4',glow:[960,640,760,'255,222,120',.62]}, abendk:{mul:'#e6c6a0',glow:[960,420,900,'255,190,100',.30]}, angstk:{mul:'#cdb6ba',glow:[360,620,900,'150,220,160',.20]}, sackd:{mul:'#4a4264'}, lampe54:{mul:'#e8d2a8',glow:[960,420,900,'255,200,110',.34]}, schneen_w:{mul:'#cdd9ff'}, deckel:{mul:'#f6dcb8',glow:[1180,760,620,'255,205,110',.55]} });
// ---------------------------------------------------------------- du im roten Mantel; gehen: p = Phase
export const du=(c,o={})=>{ const {k='kidr',geh,f=1,...r}=o; F(c,k,{x:960,y:960,s:.98,mouth:'smile',L:[-60,-186],R:[60,-186],...(geh!=null?{...walk(geh,.95),dir:.34*f}:{}),...r}); };
export const mitGurke=(rot=.3,s=.62)=>c=>{ c.save(); c.translate(6,-16); c.rotate(rot); c.scale(s,s); GU(c); c.restore(); };
import {gurke} from './dinge_w.js'; const GU=c=>gurke(c,0,0,1,0);
// Baeume im Bild waldweg / waldrand, hinter denen man sich verstecken kann (Vieleck im 1920er Bild)
export const BAUM={ waldweg:{ l1:[[-20,-20],[384,-20],[372,180],[352,420],[380,640],[430,780],[590,862],[400,900],[330,930],[-20,860]], l2:[[470,150],[620,150],[606,420],[640,560],[660,700],[740,780],[590,790],[420,700],[380,640],[470,560],[494,400]], r1:[[1590,-20],[1940,-20],[1940,800],[1640,900],[1500,900],[1380,855],[1530,770],[1590,620],[1634,420],[1610,180]], r2:[[1330,220],[1470,220],[1462,440],[1500,600],[1570,690],[1470,770],[1290,790],[1200,770],[1300,680],[1330,560]] },
 waldrand:{ l1:[[150,-20],[340,-20],[330,420],[346,700],[440,900],[300,880],[90,870],[40,780],[130,620]], r1:[[1620,-20],[1800,-20],[1810,560],[1890,760],[1700,860],[1560,910],[1480,880],[1610,700]] } };
export const hinter=(c,bg,...n)=>{ for(const k of n) cover(c,bg,...BAUM[bg][k]); };
// Augenpaare im Dunkeln: Liste [x,y,s,{…}] , blicken auf X
export const lauer=(c,Li,X=960,o={})=>Li.forEach(([x,y,s,p={}],i)=>augen(c,x,y,s,{sd:i*1.7+1,lx:C((X-x)/500,-1,1),col:['#ffe44a','#c8ff6a','#ff9a5a','#bfe8ff'][i%4],...o,...p}));
// zitternde Monster hinter Baeumen: k = Name
export function versteck(c,k,x,y,s,o={}){ const z=noise(G.t*26,x*.01)*4*(o.zit??1), X=x+z, lx=o.lx??C((960-x)/600,-1,1); if(k==='kappa') kappa(c,{x:X,y,s,look:[lx,.2],dir:lx*.4,eye:'wide',brow:-.7,wasser:.8,L:[-40,-250],R:[40,-250],...o.p}); else if(k==='jiang') F(c,'jiang',{x:X,y,s,look:[lx,.2],dir:lx*.4,eye:'wide',brow:-.7,mouth:'wavy',spruch:0,L:[-40,-250],R:[40,-250],...o.p}); else if(k==='wolf') werwolf(c,{x:X,y,s,look:[lx,.3],mund:'zu',brow:-.8,ohr:1,eye:'gross',arme:'kopf',...o.p}); else if(k==='troll') troll(c,{x:X,y,s,look:[lx,.3],mund:'schief',brow:-.9,arm:['haengt','haengt'],...o.p}); else if(k==='yaga') yaga(c,{x:X,y,s,look:[lx,.2],dir:lx*.4,eye:'wide',brow:-.7,L:[-40,-250],R:[40,-250],...o.p}); else if(k==='sir') F(c,'sir',{x:X,y,s,look:[lx,.2],dir:lx*.4,eye:'wide',brow:-.7,mouth:'wavy',L:[-50,-300],R:[50,-300],...o.p}); else if(k==='dkopf') dkopf(c,X,y,s,{look:[lx,.2],eye:'wide',brow:-.7,mouth:'wavy',...o.p}); }
export const flaeche=(c,a,b)=>{ const g=c.createLinearGradient(0,0,0,1080); g.addColorStop(0,a); g.addColorStop(1,b||a); c.fillStyle=g; c.fillRect(-500,-400,2920,1900); };
// Tafel im Stil eines Stickbilds: gruene Wand mit Herzen fuer die Regeln
export const wandR=(c,a='#7fae92',b='#6a9a7e')=>{ flaeche(c,a,b); const q=rng(4); for(let j=0;j<8;j++) for(let i=0;i<13;i++) K.heart(c,40+i*158+(j%2)*78,60+j*150,.42,'rgba(255,255,255,.14)'); };
// Baumstaemme als schneller Vorbeizug (Vordergrund)
export const vorbei=(c,p,n=3,o={})=>{ for(let i=0;i<n;i++){ const x=((i*1500-p*1500)%(n*1500)+n*1500)%(n*1500)-300; if(x<2300) import_stamm(c,x,o.w||250,{col:o.col||'#1b2038',dk:'#12162a',...o}); } };
import {stamm as import_stamm} from './dinge_w.js';
// Sprung-Phase aus der Zeit: n Spruenge pro Sekunde
export const huepf=(t,n=1.6)=>t*n;
// Tisch mit Tischtuch in der Kueche und Oma dahinter
export const kuecheT=(c,y=1000,w=1200,o={})=>P5.tisch(c,960,y,w,o);
export const TYw=P5.TY;
// Licht des goldenen Knopfes
export const knopflicht=(c,x,y,r=380,a=.6)=>{ K.glow(c,x,y,r,'255,214,96',a); K.glow(c,x,y,r*.4,'255,240,180',a); };
// ---------------------------------------------------------------- Sofa in der Kueche, rot-weiss karierte Decke, Bett von 1954
const RR=(x,y,w,h,r=8)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
export const karo=(c,p,o={})=>{ const {lw=7,a='#d23a3e',b='rgba(255,244,226,.62)',g=46,x0=-700,x1=700,y0=-700,y1=300,rot=0}=o; ink(c,p,a,{lw:0,sh:0}); c.save(); c.clip(p); c.rotate(rot); c.fillStyle=b; for(let x=x0;x<x1;x+=g) c.fillRect(x,y0,g*.42,y1-y0); for(let y=y0;y<y1;y+=g) c.fillRect(x0,y,x1-x0,g*.42); c.restore(); c.strokeStyle=INK; c.lineWidth=lw; c.lineJoin='round'; c.stroke(p); };
// Sofa: x,y = Boden Mitte; f(c) zeichnet, wer darauf sitzt (Ursprung Boden, Sitz bei y -118)
export function sofa(c,x,y,s=1,o={},f){ const {w=560,col='#5f8f7a',dk='#4a7463'}=o, a=w/2; mit(c,x,y,s,0,c=>{ shd(c,0,4,a+40,22,.3); for(const q of [-1,1]) ink(c,RR(q*(a-34)-13,-24,26,30,5),'#5a3a22',{lw:6}); ink(c,RR(-a,-420,w,400,66),col,{lw:9,sh:.08}); line(c,0,-400,0,-150,5,'rgba(20,50,40,.45)'); for(const X of [-a/2,a/2]) dot(c,X,-290,9,dk); ink(c,RR(-a+34,-150,w-68,130,26),dk,{lw:8}); f&&f(c); ink(c,RR(-a+34,-64,w-68,50,14),dk,{lw:7,sh:0}); for(const q of [-1,1]) ink(c,RR(q*(a+4)-46,-236,92,226,42),col,{lw:9,sh:.1}); o.vorn&&o.vorn(c); }); }
// verbundener Fuss auf einem Hocker (Ursprung wie Sofa)
export const hockF=(c,x=226)=>{ ink(c,RR(x-66,-76,132,30,12),'#c98a4a',{lw:7}); for(const q of [-1,1]) line(c,x+q*46,-46,x+q*52,4,13,'#8a5a30'); stroke(c,[[70,-128],[x-20,-100],[x+22,-92]],50,INK,.4,.4,9711); stroke(c,[[70,-128],[x-20,-100],[x+22,-92]],38,'#f6f2ea',.4,.4,9711); ink(c,curve([[x+4,-116,1],[x+42,-150],[x+74,-142],[x+70,-96],[x+44,-76],[x+4,-78,1]],true,.6,.5,9712),'#f6f2ea',{lw:6,sh:.06}); for(let i=0;i<3;i++) line(c,x+14+i*17,-112-i*8,x+22+i*16,-80,4.4,'rgba(120,110,120,.55)'); for(let i=0;i<4;i++) dot(c,x+66+i*3,-140+i*13,8,'#f0c4a8'); };
export const deckeS=(c,o={})=>{ const {w=170,h=0}=o; karo(c,curve([[-w*.62,-168-h,1],[0,-186-h],[w*.62,-168-h,1],[w,-60],[w*.86,-2,1],[-w*.86,-2,1],[-w,-60]],true,.5,.8,9713)); };
// Oma auf dem Sofa: o = Figur-Angaben, d = {decke,fuss,x,y,s,w,neben(c)}
export const omaS=(c,o={},d={})=>{ const {x=1200,y=960,s=1.0,decke=1,fuss=1,w=560,k='oma',px=-90}=d; sofa(c,x,y,s,{w,vorn:c=>{ d.vorn&&d.vorn(c); }},c=>{ d.neben&&d.neben(c); mit(c,px,0,1,0,c=>{ F(c,k,{x:0,y:-14,s:1.02,sit:84,nolegs:1,shadow:0,lo:0,...o}); if(fuss) hockF(c); if(decke) deckeS(c); d.schoss&&d.schoss(c); }); }); };
// Kellertuer in der Kueche
export const KT_={x:640,y:776,w:250,h:540};
export const kellert=(c,k=0,f,o={})=>tuer(c,KT_.x,KT_.y,KT_.w,KT_.h,k,f||(c=>{ const g=c.createLinearGradient(0,230,0,776); g.addColorStop(0,'#1c2a22'); g.addColorStop(1,'#0b120e'); c.fillStyle=g; c.fillRect(400,200,500,620); }),{col:'#6a4630',rahmen:'#8a6442',nr:'',...o});
// kleiner Tisch mit zwei Tassen; zit = Zittern
export const tischT=(c,x,y,zit=0,o={})=>{ P5.tisch(c,x,y,230,{h:150,tuch:0,col:'#a8743e'}); const ty=y-150-26; for(const [i,q] of [[0,-54],[1,52]]) if((o.ohne??-1)!==i) DT(c,{x:x+q+noise(G.t*42,i+3)*7*zit,y:ty+8-abs(noise(G.t*50,i+9))*7*zit,s:.62,dampf:zit?0:1}); };
import {tasse as DT} from './dinge.js'; import {tuer} from './hilf_o.js';
// Bett von vorn (1954): f(c) zeichnet die Koepfe, k = wie weit die Decke ueber den Kopf gezogen ist
export const bettN=(c,x,y,s=1,o={},f)=>mit(c,x,y,s,0,c=>{ const {k=0,w=620,col='#6a4630',licht=0}=o, a=w/2; ink(c,curve([[-a-20,0,1],[-a-20,-420],[-a*.6,-520],[0,-548],[a*.6,-520],[a+20,-420],[a+20,0,1]],true,.5,.8,9721),col,{lw:11,sh:.1}); for(let i=-2;i<3;i++) line(c,i*a*.36,-490+abs(i)*16,i*a*.36,-120,6,'rgba(40,18,10,.5)'); ink(c,RR(-a+20,-330,w-40,190,60),'#f3eee4',{lw:8,sh:.08}); f&&f(c); const Y=L(-190,-430,k); if(licht) K.glow(c,0,-200,360,'255,214,120',licht); karo(c,curve([[-a-6,Y+20,1],[-a*.4,Y-6-k*20],[0,Y-14-k*50],[a*.4,Y-6-k*20],[a+6,Y+20,1],[a+24,0,1],[-a-24,0,1]],true,.5,1,9723),{lw:9,g:58,...(o.karo||{})}); });
// Zelt aus der karierten Decke mit warmem Licht darin
export const zelt=(c,x,y,s=1,o={},f)=>mit(c,x,y,s,0,c=>{ const {h=430,w=360,auf=0}=o; shd(c,0,4,w+30,22,.3); const p=curve([[-w,0,1],[-w*.86,-h*.5],[-w*.34,-h*.94],[0,-h],[w*.4,-h*.9],[w*.88,-h*.46],[w,0,1]],true,.7,1.2,9731); karo(c,p,{lw:10,g:60}); K.glow(c,0,-h*.36,w*1.1,'255,220,130',.55); f&&f(c); });

// Arm, der von ausserhalb ins Bild greift: Hand am Weltpunkt X,Y, Aermel kommt vom Weltpunkt von
export const armW=(c,n,X,Yy,s=1.7,von=[X+500,Yy+700],o={})=>{ const dx=von[0]-X, dy=von[1]-Yy, d=Math.hypot(dx,dy)||1, Sx=X+dx/d*134*s, Sy=Yy+dy/d*134*s, li=o.onlyarms===3, x=Sx-(li?-42:42)*s, y=Sy+308*s; H_arm(c,n,x,y,s,[(X-x)/s,(Yy-y)/s],{von,...o}); };
