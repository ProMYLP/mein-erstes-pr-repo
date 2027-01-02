import {bettN,P,Y,K,D,O,Z,sh,sfx,bed,F,Hd,katze,fig,flaeche,stern,denk,sag,tuer,fenster,nebel,dunkel,spotl,rahmen,herzen,uhr,arm,armW,walk,idle,bgdraw,cover,sofa,mit,kind,mama,papa,papaK,kopfP,schalP,hutP,brilleP,tuete,wachs,GESICHT,schlange,figur,zeigF,heldF,HP,GART,statue,garten,fotogS,friS,lider,zahl,fotoAlt,fotoNeu,rahmenF,mamaSp,schwert,speer,schildR,spiegelS,kamera,wachsst,zeitg,sandw,mehl,mehlf,mehlw,mehlb,staub,fussab,farbe,farbkl,schirmst,heldbein,kbild,KBILD,buchH,schalt,augeS,maske,strickz,schalS,wolle,fleck,wort,STR,kuehls,topf,dampf,schere,bus,puff,suppe,loeffelH,reihe,KLA,G,CAST,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_m.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp, RR=(x,y,w,h,r=8)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
const KU=o=>({bg:'kueche',lit:'kmorgen',...o}), WO=o=>({bg:'wohn',lit:'wohna',...o}), WD=o=>({bg:'wohn_dunkel',lit:'wohnd',...o}), GA=o=>({bg:'garten',lit:'hell',...o}), GN=o=>({bg:'garten_nacht',lit:'gartenn',...o}), FL=o=>({bg:'flur',lit:'hell',...o}), KL=o=>({bg:'klasse',lit:'schulk',...o}), ZI=o=>({bg:'zimmer',lit:'zimmern',...o}), FA=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o});
const an=(q,a,d=.3)=>C(q.on(a)/d), wink=(t,v=9,a=26)=>[104+sin(t*v)*a,-420];
// gemeinsame Helfer
const pfanne=(c,ei=1)=>{ line(c,30,0,120,-14,20); line(c,30,0,120,-14,11,'#3a3f4c'); ink(c,oval(-30,4,70,20,0,.4,12),'#3a3f4c',{lw:6}); if(ei){ ink(c,oval(-34,0,44,11,0,.8,13),'#fffdf6',{lw:3.4,sh:0}); dot(c,-32,-3,10,'#ffc02e'); } };
const rosen=c=>{ ink(c,curve([[-110,0],[-130,-90],[-70,-170],[10,-190],[90,-150],[130,-70],[106,0]],true,.8,1,22),'#4a9a4e',{lw:7}); for(const [x,y] of [[-70,-60],[-30,-130],[40,-150],[76,-80],[10,-70],[-90,-110],[60,-20],[-40,-20]]){ ink(c,oval(x,y,20,19,0,.8,23+x),'#e0354a',{lw:4.4}); stroke(c,[[x-7,y],[x,y-7],[x+7,y+1],[x-1,y+6]],3,'rgba(90,0,20,.6)'); } };
const kleider=(c,x,y)=>{ ink(c,curve([[x-110,y+4],[x-80,y-60],[x,y-78],[x+90,y-62],[x+124,y+2],[x,y+20]],true,.7,1,33),'#969ca6',{lw:6.4}); ink(c,curve([[x-60,y-50],[x-10,y-84],[x+60,y-64],[x+20,y-40]],true,.7,1,34),'#d8322c',{lw:5}); mit(c,x-10,y-40,.8,-.08,c=>hutP(c,{innen:0})); };
const TREP=[[850,604],[845,568],[830,490],[815,425],[800,372],[790,327],[780,288],[770,255],[765,225],[758,199],[750,172],[744,151],[738,132]].map(([x,y],i)=>[x*1.6,y*1.6+6,L(1.12,.5,(i/12)**.8)]);
const treppeP=(c,n,o={})=>{ const i=min(11,floor(n)), f=smooth(C(n-i)), a=TREP[i], b=TREP[i+1]; papa(c,{x:L(a[0],b[0],f),y:L(a[1],b[1],f)-sin(f*PI)*10,s:L(a[2],b[2],f),dir:-.3,L:[-96,-240],R:[60,-190],fl:[-24,i%2?0:-sin(f*PI)*24],fr:[24,i%2?-sin(f*PI)*24:0],...o}); return i; };
const brei=(c,x,y,u,s=1)=>{ const q=rng(4), N=16; for(let i=0;i<N;i++){ const a=q()*TAU,R=30+q()*46, X=x+cos(a)*R*s, Yy=y+sin(a)*R*.7*s+sin(G.t*2+i)*4; ink(c,oval(X,Yy,(12+q()*13)*s,(10+q()*10)*s,q()*3,.8,40+i),['#e0a85c','#7ac04a','#e8604a','#ffd24a','#f2cf94'][i%5],{lw:4,sh:.08}); } c.save(); c.setLineDash([12,12]); c.lineDashOffset=-G.t*20; c.strokeStyle='rgba(255,255,255,.75)'; c.lineWidth=5; c.stroke(oval(x,y,112*s,84*s,0,.6,57)); c.restore(); };
const IN=o=>({bg:'insel',lit:'sturmn',...o}), IH=o=>({bg:'insel_haus',lit:'inselh',...o});
const regen=(c,n=90,sp=1500,x=-.25,a=.5)=>{ const r=rng(5); c.save(); c.strokeStyle=`rgba(205,228,255,${a})`; c.lineWidth=3; c.beginPath(); for(let i=0;i<n;i++){ const v=sp*(.7+r()*.6), X=r()*2300-100, Y0=(r()*1260+G.t*v)%1260-80; c.moveTo(X,Y0); c.lineTo(X+x*70,Y0+70); } c.stroke(); c.restore(); };
const blitz=(c,t,a=.75)=>{ if(t>0&&t<.35){ c.fillStyle=`rgba(235,240,255,${a*(1-t/.35)})`; c.fillRect(-60,-60,2060,1200); } };
const offen=(c,k=1,o={})=>{ if(k<=0) return; const x0=830,x1=1165,y0=290,y1=880,m=(x0+x1)/2, a=L(0,167,k); c.save(); c.beginPath(); c.rect(m-a,y0,2*a,y1-y0); c.clip(); const g=c.createLinearGradient(0,y0,0,y1); g.addColorStop(0,'#1c2a5a'); g.addColorStop(1,'#3a4f86'); c.fillStyle=g; c.fillRect(x0,y0,x1-x0,y1-y0); regen(c,420,1500,-.3,.6); if(o.f) o.f(c); c.restore(); for(const s of [-1,1]){ const X=s<0?x0:x1, w=52*k; ink(c,poly([X,y0],[X-s*-w,y0-26],[X-s*-w,y1+34],[X,y1]),'#7a5030',{lw:8,sh:.2}); } ink(c,poly([m-a,y1],[m+a,y1],[m+a*1.2,y1+50],[m-a*1.2,y1+50]),'rgba(120,160,230,.28)',{lw:0,sh:0}); };
const med=(c,o)=>F(c,'med0',{x:960,y:980,s:1.3,L:[-52,-396],R:[52,-396],schl:'horch',...o});
const topfF=(c,x,y)=>{ topf(c,x,y,.66,{}); dampf(c,x,y-150,1.1,.8); };
const sofaZ=(c,q,o={})=>{ sofa(c,1000,1000,1.42,{w:640,col:'#c8733f',dk:'#a85c2f'}); papa(c,{x:1210,y:930,s:1.3,sit:80,dir:-.5,L:[-92,-250],R:[62,-200],tilt:-.05}); F(c,'mamh',{x:790,y:930,s:1.3,sit:80,mouth:'none',schl:'froh',schz:[300,0],R:[92,-250],...o.m}); };
const bettK=(c,o={},d={})=>bettN(c,d.x??860,d.y??1030,d.s??1.25,{w:560,col:'#5a78b8',karo:{a:'#ffd24a',b:'#f2a93c'},...d.b},c=>{ Hd(c,'du8',d.hx??0,-322,1.0,o); });
const amBett=(c,q,k={},p={},d={})=>{ bettK(c,{eye:'dot',mouth:'flat',look:[.8,-.1],dir:.3,...k},{x:760,...d}); papa(c,{x:1330,y:1010,s:1.4,dir:-.4,L:[-92,-230],R:[62,-190],...p}); };
const tasseD=c=>{ ink(c,RR(-50,-86,100,90,14),'#3f86e2',{lw:7}); stroke(c,[[50,-66],[84,-60],[80,-24],[48,-20]],17); stroke(c,[[50,-66],[84,-60],[80,-24],[48,-20]],8,'#3f86e2'); dampf(c,0,-96,.7,.7); };
const TAG=(c,s,k,x=1396,y=232)=>{ if(k<=0) return; mit(c,x,y,k,.05,c=>{ ink(c,RR(-240,-74,480,148,14),'#fffaf0',{lw:9,sh:.05}); ink(c,RR(-240,-74,480,36,14),'#d8413a',{lw:7,sh:0}); txt(c,s,0,26,82,{k:1,col:'#3a2a6a',lw:0}); }); };
const vogel2=c=>{ ink(c,curve([[-34,0],[-20,-34],[14,-40],[34,-14],[60,-22],[40,8],[6,18]],true,.7,.5,21),'#7ab0e8',{lw:5}); ink(c,poly([-34,-14],[-54,-6],[-32,0]),'#f2b81c',{lw:4,sh:0}); dot(c,-14,-20,6,INK); for(const x of [0,14]) line(c,x,18,x,30,4); };
const tafel=(c,s,y,fs,k,col='#fffdf4')=>{ if(k>0) txt(c,s,1042,y,fs,{k:1,col,lw:0}); };
const kuehl8=(c,x,y,s)=>mit(c,x,y,s,0,c=>{ shd(c,0,4,190,18,.3); ink(c,RR(-170,-660,340,660,34),'#bfe3ea',{lw:9}); line(c,-166,-440,166,-440,7); for(const Y of [-560,-300]) ink(c,RR(112,Y,18,86,9),'#eef6f8',{lw:5,sh:0}); kbild(c,-34,-250,214,'katze',{rot:PI+.05}); kbild(c,-36,-548,170,'haus',{rot:-.05}); for(const [a,b,k] of [[-34,-322,'#ff8fb1'],[-36,-602,'#ffd93b'],[66,-150,'#6abf4e'],[-110,-120,'#ff9f4a']]) ink(c,oval(a,b,14,14,0,.3,6019),k,{lw:4,sh:0}); });
// Nacht, Held, Dunkelheit (ab Kapitel j)
const SEP8=(f)=>({fx:(c,q)=>{ c.fillStyle='rgba(150,104,48,.26)'; c.fillRect(-60,-60,2060,1200); const g=c.createRadialGradient(960,540,420,960,540,1150); g.addColorStop(0,'rgba(40,20,0,0)'); g.addColorStop(1,'rgba(40,20,0,.62)'); c.fillStyle=g; c.fillRect(-60,-60,2060,1200); f&&f(c,q); }});
const MUL=(c,col)=>{ c.save(); c.globalCompositeOperation='multiply'; c.fillStyle=col; c.fillRect(-60,-60,2060,1200); c.restore(); };
const NF=({fx,...o}={})=>({bg:'flur',lit:'hell',...o,fx:(c,q)=>{ MUL(c,'#7f88cc'); fx&&fx(c,q); }}), LF=({fx,...o}={})=>({bg:'flur',lit:'hell',...o,fx:(c,q)=>{ MUL(c,'#f6d8aa'); fx&&fx(c,q); }}), SWZ=o=>FA('#07080f','#04050a',{cam:[960,540,1,960,540,1.04],...o});
const leer=(c,o={})=>fleck(c,735,420,300,390,{col:'rgba(255,255,255,.34)',...o});
const SPG=c=>spiegelS(c,-20,10,116,null), SWT=(r=.26)=>c=>schwert(c,0,6,.95,r);
const HE=(c,o)=>F(c,'held',{x:960,y:1040,s:1.5,mouth:'smirk',brow:.5,wind:.3,L:[-62,-190],R:[62,-190],...o});
const schlafM=(c,q,o={})=>{ sofa(c,o.sx??1180,1000,1.42,{w:640,col:'#c8733f',dk:'#a85c2f'}); F(c,'mamh',{x:(o.sx??1180)+(o.dx||0),y:930,s:1.3,sit:80,mouth:'none',schl:o.schl||'schlaf',tilt:o.tilt??.14,bob:sin(q.T*1.7)*5}); };
const zzz=(c,x,y,q,o={})=>{ for(let i=0;i<3;i++){ const u=(q.T*.34+i/3)%1; txt(c,'Z',x+u*120+sin(u*6+i)*14,y-u*190,(40+u*46)*(o.s||1),{k:C(u*5)*(1-u*.5),col:'#cfe0ff',rot:.1*sin(i+q.T)}); } };
const AU=(c,x,y,s,t,o={})=>{ const z=o.zu?.08:((t+x*.013)%2.9<.11?.08:1); for(const d of [-1,1]){ c.save(); c.translate(x+d*30*s,y); c.scale(s,s*z); dot(c,0,0,22,o.col||'#ffffff'); if(!o.leer) dot(c,(o.look?o.look[0]:0)*9,(o.look?o.look[1]:0)*9,10,'#0a0a14'); c.restore(); if(o.brille){ c.strokeStyle='#8a94a8'; c.lineWidth=5*s; c.beginPath(); c.arc(x+d*31*s,y,29*s,0,TAU); c.stroke(); } } };
const nachtP=(c,x,y,s,pose={},a=.5,id='np')=>{ const e=figur(id,'papw',{mouth:'smile',L:[-62,-186],R:[62,-186],...pose},{w:900,h:900,q:1.5}); c.save(); c.globalAlpha*=a; zeigF(c,e,x,y,s,{farbe:1,schatten:0}); c.restore(); };
// Spiegel auf dem Teppich (ab Kapitel m)
const tepp=c=>{ flaeche(c,'#a2402f','#6e231c'); c.save(); c.strokeStyle='rgba(255,208,120,.38)'; c.lineWidth=12; c.strokeRect(40,40,1840,1000); c.lineWidth=5; c.strokeRect(78,78,1764,924); for(let j=0;j<5;j++) for(let i=0;i<8;i++){ c.save(); c.translate(130+i*260+(j%2?130:0),140+j*210); c.rotate(PI/4); c.fillStyle='rgba(255,200,110,.17)'; c.fillRect(-36,-36,72,72); c.fillStyle='rgba(28,40,96,.28)'; c.fillRect(-19,-19,38,38); c.restore(); } c.restore(); };
const TP=o=>({bg:null,back:tepp,lit:'mild',cam:[960,540,1,960,540,1.08],...o});
const SP5=(c,q,m={},o={})=>spiegelS(c,o.x??960,o.y??490,o.r??385,c=>{ mamaSp(c,{s:2.1,mouth:'flat',eye:'dot',schl:'horch',...m}); o.f&&o.f(c); },{schatten:1,rot:o.rot||0,glanz:o.glanz??.75});
const FUSS=c=>{ for(const s of [-1,1]){ stroke(c,[[960+s*120,1150],[960+s*112,1030]],96,INK); stroke(c,[[960+s*120,1150],[960+s*112,1030]],80,'#4a6fd0'); ink(c,oval(960+s*108,985,62,84,s*.08,.4,301+s),'#ffd23a',{lw:8}); } };
const pw=(c,o)=>F(c,'papw',{x:1330,y:1030,s:1.5,dir:-.4,look:[-.7,0],mouth:'flat',L:[-62,-186],R:[62,-186],...o});
// Kind haelt den Schild so, dass man Mama darin sieht
const halt=(c,q,m={},k={})=>{ F(c,'du8s',{x:600,y:1010,s:1.5,noarms:1,dir:.25,look:[.8,0],mouth:'smile',...k}); spiegelS(c,600,706,232,c=>mamaSp(c,{s:2.1,mouth:'smile',eye:'dot',look:[.7,0],schl:'horch',...m}),{schatten:1,glanz:.7}); for(const s of [-1,1]) ink(c,oval(600+s*262,690,30,34,0,.4,311+s),'#f6cfa6',{lw:7}); };
const reisst=(c,q,o={})=>{ flaeche(c,'#24507a','#122a48'); };
// ================================================================ p  Das bist du – und deine Eltern
const BKP={kinn:[962,671],mund:[960,595],ohrl:[665,425],ohrr:[1255,425]};
const PFT=(c,w,x,y,ax,ay,z,col,o={})=>{ if(z<=0) return; txt(c,w,x,y,o.fs||66,{k:pop(z),rot:o.rot??-.03,col}); K.arrow(c,o.bx??x,o.by??y+46,ax,ay,C((z-.08)/.28),col,13,o.b??.16); };
sh('p1-.05',KL({cam:[1000,540,1.05,1000,510,1.26],ease:'s',tr:['page',.35]}),(c,q)=>{ F(c,'leh8',{x:560,y:990,s:1.35,dir:.4,mouth:'smile',talk:1,L:[-62,-190],R:[150,-330]}); kbild(c,1010,500,560,'du',{k:pop(q.on('p1:5')+.35),rot:.02}); TAG(c,'FRIDAY',pop(q.t-.15),1480,250); });
sfx('kalenderblatt','p1',.6); sfx('papier','p1:5',.6);
sh('p1:9-.03',KL({cam:[960,480,1.4,960,470,1.55]}),(c,q)=>{ F(c,'oli',{x:860,y:1080,s:1.75,dir:.1,mouth:'smirk',brow:.5,talk:1,look:[.3,-.1],L:[-130,-330],R:[62,-190]}); const z=q.on('p1:12')+.05; sag(c,"THAT'S NOT\nYOUR FAMILY.",1290,300,{fs:58,k:pop(z),tx:-170,ty:140}); });
sfx('pop','p1:12',.4);
sh('p1:16-.05',KL({cam:[960,510,1.2,960,500,1.32],tr:['x',.12]}),(c,q)=>{ kbild(c,960,520,820,'du',{rot:-.015}); stamp(c,'JUST YOU',1210,800,pop(q.on('p1:18')),{fs:96,col:'#d8413a',rot:-.1}); });
sfx('stempel','p1:18',.8);
sh('p2-.05',KL({cam:[960,480,1.7,960,465,1.9]}),(c,q)=>{ kind(c,{x:960,y:1070,s:1.65,eye:'dot',mouth:'smirk',look:[.2,0],dir:sin(C(q.t/.6)*TAU)*.25}); });
sfx('ping_tief','p2',.5);
// das eigene Bild: drei Dinge, die man kennt
const BK=(c)=>kbild(c,960,500,1000,'du',{rot:0});
sh('p2:3-.03',FA('#2c5f9a','#173a66',{cam:[960,540,1.1,960,600,1.5],ease:'s'}),(c,q)=>{ BK(c); PFT(c,"MOM'S CHIN",1300,808,BKP.kinn[0]+14,BKP.kinn[1]+6,q.on('p2:5'),'#a4f58c',{bx:1225,by:772,b:.16,fs:56}); });
sfx('ping','p2:5',.5);
sh('p2:7-.03',FA('#2c5f9a','#173a66',{cam:[960,600,1.5,960,590,1.62],ease:'s'}),(c,q)=>{ BK(c); PFT(c,"MOM'S CHIN",1300,808,BKP.kinn[0]+14,BKP.kinn[1]+6,9,'#a4f58c',{bx:1225,by:772,b:.16,fs:56}); PFT(c,"MOM'S GAP",590,740,BKP.mund[0]-16,BKP.mund[1]+4,q.on('p2:9'),'#a4f58c',{bx:690,by:718,b:-.14,fs:56}); });
sfx('ping','p2:9',.55);
sh('p2:10-.03',FA('#2c5f9a','#173a66',{cam:[960,590,1.6,960,500,1.06],ease:'s'}),(c,q)=>{ BK(c); PFT(c,"MOM'S CHIN",1300,808,BKP.kinn[0]+14,BKP.kinn[1]+6,9,'#a4f58c',{bx:1225,by:772,b:.16,fs:56}); PFT(c,"MOM'S GAP",590,740,BKP.mund[0]-16,BKP.mund[1]+4,9,'#a4f58c',{bx:690,by:718,b:-.14,fs:56}); const z=q.on('p2:15'); PFT(c,"DAD'S EARS",960,150,BKP.ohrl[0],BKP.ohrl[1],z,'#8fd8ff',{bx:810,by:170,b:-.2,fs:84}); PFT(c,'',960,150,BKP.ohrr[0],BKP.ohrr[1],z,'#8fd8ff',{bx:1110,by:170,b:.2}); });
sfx('ping','p2:15',.6); sfx('tadaa','p2:15+.2',.4);
sh('p3-.05',FA('#1a2450','#0f1634',{cam:[960,540,1.05,960,530,1.18],tr:['x',.25]}),(c,q)=>{ kind(c,{x:960,y:1040,s:1.3,eye:'dot',mouth:'flat',look:[sin(q.T*1.5)*.7,-.6],L:[-62,-186],R:[40,-330]}); mit(c,470,470,1.35,0,c=>{ c.globalAlpha=.9; ink(c,curve([[-120,-150],[0,-190],[120,-150],[140,0],[90,140],[0,170],[-90,140],[-140,0]],true,.8,.6,601),'#31427c',{lw:8,sh:.1}); txt(c,'?',0,6,200,{k:1,col:'#a4f58c'}); c.globalAlpha=1; }); mit(c,1450,470,1.35,0,c=>{ c.globalAlpha=.9; ink(c,curve([[-120,-150],[0,-190],[120,-150],[140,0],[90,140],[0,170],[-90,140],[-140,0]],true,.8,.6,602),'#31427c',{lw:8,sh:.1}); txt(c,'?',0,6,200,{k:1,col:'#8fd8ff'}); c.globalAlpha=1; }); txt(c,'11 YEARS',960,140,96,{k:pop(q.on('p3:1')),rot:-.02}); });
sfx('denkblase','p3',.5);
sh('p3:10-.03',FA('#f0b85a','#c8803a',{cam:[960,540,1.0,960,520,1.16],ease:'s',tr:['push',.2]}),(c,q)=>{ K.rays(c,960,560,24,'rgba(255,255,255,.12)',q.T*.12); const k=C((q.on('p3:13')+.1)/.5); K.glow(c,960,520,520,'255,246,200',.5*k); Hd(c,'mamg',420,560,1.45,{dir:.35,look:[.7,0],eye:'dot',mouth:'gap',schl:'froh'}); Hd(c,'papf',1500,560,1.45,{dir:-.35,look:[-.7,0],eye:'dot',mouth:'smile',shiver:0}); kind(c,{x:960,y:1120,s:1.62,eye:'happy',mouth:'gap'}); const z=q.on('p3:13'); if(z>0){ const u=C(z/.6); strahlP(c,[[470,650],[690,790],[925,566]],u,'#a4f58c'); strahlP(c,[[1380,470],[1260,330],[1120,420]],u,'#8fd8ff'); } });
const strahlP=(c,P,k,col)=>{ if(k<=0) return; const n=28; for(let i=0;i<n*k;i++){ const u=i/(n-1), x=(1-u)*(1-u)*P[0][0]+2*u*(1-u)*P[1][0]+u*u*P[2][0], y=(1-u)*(1-u)*P[0][1]+2*u*(1-u)*P[1][1]+u*u*P[2][1]; dot(c,x,y,11,INK); dot(c,x,y,7,col); } };
bed('klavier_leise','p3:10','p3>.8',.6); sfx('warm','p3:13',.9);
// ================================================================ q  Schluss
const TAGW=o=>({bg:'wohn',lit:'wohnt',...o});
const zieht=(c,q,o={})=>{ const u=sin(q.T*7); schirmst(c,960,1010,1.75,{innen:c=>heldbein(c,{v:13}),rot:u*.035}); papa(c,{x:600,y:1020,s:1.42,dir:.5,lean:-.16+u*.04,L:[150,-330],R:[170,-352],schal:1}); kind(c,{x:1262,y:1030,s:1.25,dir:-.5,lean:.16-u*.04,mouth:'teeth',eye:'closed',noblink:1,L:[-150,-360],R:[-140,-330]}); };
sh('q1-.05',TAGW({cam:[960,560,1.05,960,540,1.2],ease:'s',tr:['page',.35]}),(c,q)=>{ zieht(c,q); txt(c,'STUCK.',960,190,130,{k:pop(q.on('q1:5')),rot:-.03}); });
sfx('ruck','q1:2',.6); sfx('ruck','q1:2+.9',.7);
// er sitzt fest: nur der Kopf schaut oben heraus
const steckt=(c,x,y,s,h={},dz=0)=>schirmst(c,x,y,s,{leer:1,innen:c=>{ Hd(c,'held',0,-268+dz,.94,{dir:0,mouth:'flat',...h}); }});
sh('q1:9-.03',TAGW({cam:[960,560,1.2,980,530,1.4],ease:'s'}),(c,q)=>{ const u=(q.t*.55)%1, k=u<.45?smooth(u/.45):1-smooth((u-.45)/.55), X=L(880,1130,k), Y=L(700,520,k); steckt(c,1200,1030,1.75,{mouth:k>.8?'o':'smile',look:[-.7,.2],eye:'dot'}); mama(c,{x:690,y:1040,s:1.5,dir:.5,gs:'froh',schl:'horch',schz:[240,0],L:[-52,-214],R:[(X-840)/1.5,(Y-990)/1.5]}); mit(c,612,676,1,0,c=>P5(c)); loeffelH2(c,X,Y); txt(c,'SOUP',1500,300,90,{k:pop(q.on('q1:13')),rot:.05}); });
const P5=c=>{ ink(c,curve([[-90,-20,1],[90,-20,1],[66,50],[0,66],[-66,50]],true,.7,.4,611),'#e8b04a',{lw:7,sh:.16}); ink(c,oval(0,-20,90,20,0,.3,612),'#d9602f',{lw:6,sh:0}); dampf(c,0,-40,.6,.8); };
const loeffelH2=(c,x,y)=>{ stroke(c,[[x-150,y+50],[x-20,y]],18); stroke(c,[[x-150,y+50],[x-20,y]],10,'#c9d2dc'); ink(c,oval(x+10,y,40,20,-.1,.3,613),'#d9602f',{lw:7,sh:0}); };
sfx('schluerf','q1:12',.6); sfx('schluerf','q1:13+.6',.6);
sh('q1:15-.03',TAGW({cam:[960,560,1.25,960,545,1.4]}),(c,q)=>{ steckt(c,960,1060,2.0,{mouth:'open',talk:1,look:[0,.7],eye:'dot',lese:1}); mit(c,960,770,1.35,-.03,c=>buchH(c,0,0,1,{auf:1})); txt(c,'HIS BOOK',1400,330,74,{k:pop(q.on('q1:25')),rot:.05}); });
sfx('page_um','q1:20',.6);
sh('q1:26-.05',{bg:'v_tuer',lit:'hell',cam:[960,540,1.0,820,460,1.5],ease:'s',tr:['page',.35]},(c,q)=>{ const k=C(q.on('q1:31')/.6); K.glow(c,790,345,420,'255,226,130',.42*k); stern(c,920,190,110*sin(C((q.on('q1:31')-.2)/.7)*PI)); });
bed('voegel','q1:26','q1:38',.5); sfx('glanz_tief','q1:31',.5);
// Brennofen mit Gesicht darueber
const ofen=(c,q,z)=>{ flaeche(c,'#d99a5a','#8f5426'); c.fillStyle='#6b3a20'; c.fillRect(-60,900,2060,300); for(let j=0;j<7;j++) for(let i=0;i<14;i++) line(c,-60+i*160+(j%2?80:0),j*130,-60+i*160+(j%2?80:0),j*130+130,4,'rgba(70,30,14,.25)'); for(let j=0;j<8;j++) line(c,-60,j*130,1980,j*130,4,'rgba(70,30,14,.25)'); ink(c,curve([[480,960,1],[500,560],[700,300],[960,230],[1220,300],[1420,560],[1440,960,1]],true,.75,1,621),'#c8693a',{lw:12,sh:.18}); for(let i=0;i<9;i++){ const a=PI+i/8*PI; line(c,960+cos(a)*330,940+sin(a)*360,960+cos(a)*430,940+sin(a)*470,7,'rgba(70,26,10,.55)'); } ink(c,curve([[690,960,1],[700,760],[820,640],[960,610],[1100,640],[1220,760],[1230,960,1]],true,.75,.6,622),'#2a0f0a',{lw:10,sh:0}); K.glow(c,960,880,330,'255,150,50',.9+sin(q.T*11)*.1); for(let i=0;i<7;i++){ const X=790+i*57,h=90+sin(q.T*9+i*2)*34; ink(c,curve([[X-34,950,1],[X-20,900],[X,950-h],[X+22,900],[X+34,950,1]],true,.8,.5,630+i),i%2?'#ffb23a':'#ff7a2a',{lw:5,sh:0}); } for(const [X,s] of [[860,1],[1060,1.1]]) mit(c,X,930,s,0,c=>{ ink(c,curve([[-34,-6,1],[-46,-60],[-22,-104],[22,-104],[46,-60],[34,-6,1]],true,.8,.4,641),'#e8a05a',{lw:6,sh:.2}); stroke(c,[[-42,-58],[42,-58]],6,'#5a2414'); }); maske(c,960,425,1.25*z); };
sh('q1:38-.05',FA('#d99a5a','#8f5426',{cam:[960,560,1.05,960,500,1.3],ease:'s',tr:['push',.2]}),(c,q)=>{ ofen(c,q,pop(q.on('q1:41')+.3)); txt(c,'OVEN',1560,800,80,{k:pop(q.on('q1:41')),rot:.04}); });
bed('feuer_leise','q1:38','q1:42',.8); sfx('klonk_gold','q1:41-.25',.6);
// kleine Schattenwesen hauen ab
const schatten=(c,x,y,s,i,t,o={})=>mit(c,x,y-abs(sin(t*11+i))*34*s,s,sin(t*11+i)*.1,c=>{ ink(c,curve([[-78,0,1],[-92,-90],[-64,-180],[-78,-236,1],[-30,-204],[30,-204],[78,-236,1],[64,-180],[92,-90],[78,0,1],[40,-22],[0,0,1],[-40,-22]],true,.7,.8,650+i),['#3a2f66','#2f4a5a','#5a2f56'][i%3],{lw:8,sh:.1}); for(const s of [-1,1]){ ink(c,oval(s*32-10,-128,26,30,0,.3,660+s),'#fffdf4',{lw:5,sh:0}); dot(c,s*32-18,-126,10,INK); } ink(c,oval(-8,-66,22,28,0,.3,663),'#1a0c14',{lw:5,sh:0}); for(const s of [-1,1]) stroke(c,[[s*80,-110],[s*120,-170-sin(t*17+i+s)*26]],14,INK); });
sh('q1:42-.05',{bg:'v_tuer',lit:'hell',cam:[700,620,1.45,620,640,1.5],shake:t=>t<.4?6:0},(c,q)=>{ K.glow(c,790,345,420,'255,226,130',.4); const u=easeIn(C((q.t-.25)/1.5)); for(let i=0;i<3;i++){ const X=L(700+i*130,-320+i*60,C(u*1.15-i*.06)); schatten(c,X,990+((i*37)%50),.84,i,q.T); } for(let i=0;i<3;i++) if(u>.1) stroke(c,[[L(1000,300,u)+i*60,820+i*50],[L(1160,520,u)+i*60,820+i*50]],6,'rgba(255,255,255,.7)'); txt(c,'NOPE!',420,560,110,{k:pop(q.on('q1:44')),rot:-.08}); });
sfx('quietsch_ente','q1:43',.5); bed('laufen_klein','q1:43','q1>.3',.8);
sh('q2-.05',{bg:'v_tuer',lit:'hell',cam:[1200,620,1.3,1290,500,1.75],ease:'s',tr:['x',.2]},(c,q)=>{ });
sh('q2:5-.03',{bg:'v_tuer',lit:'gold',cam:[1100,640,1.5,900,760,1.9],ease:'s'},(c,q)=>{ herzen(c,1350,330,4,{r:180}); K.glow(c,950,700,600,'255,226,150',.3); for(let i=0;i<3;i++){ const u=(q.T*.45+i/3)%1; txt(c,'z',1000+u*70,880-u*150,50+u*30,{k:min(1,u*4,(1-u)*4),col:'#ffffff'}); } });
bed('hund_schnarcht','q2:5','q2:10',.5); sfx('warm','q2:9',.6);
sh('q2:10-.05',FA('#3a2a6a','#1e1440',{cam:[960,540,1.0,960,540,1.1],tr:['push',.2]}),(c,q)=>{ K.rays(c,960,480,22,'rgba(255,255,255,.06)',q.T*.12); maske(c,960,380,2.1*pop(q.t+.1)); txt(c,'MEDUSA',760,800,150,{k:pop(q.on('q2:17')),col:'#a4f58c'}); txt(c,'= ?',1230,800,150,{k:pop(q.on('q2:18'))}); });
sfx('aha','q2:17',.4);
sh('q2:19-.05',FA('#e8b23a','#b8741c',{cam:[960,540,1.0,960,530,1.14],tr:['x',.15],shake:(t,on)=>on('q2:20')>0&&on('q2:20')<.25?10:0}),(c,q)=>{ K.rays(c,960,420,24,'rgba(255,255,255,.18)',q.T*.2); K.glow(c,960,400,520,'255,250,210',.7); maske(c,960,380,2.1+.12*pop(q.on('q2:20'))); txt(c,'GUARDIAN',960,800,190,{k:pop(q.on('q2:20')),col:'#fffdf4'}); stamp(c,'TRUE',1560,250,pop(q.on('q2:22')+.02),{fs:120,col:'#2f8a3a',rot:.12}); });
sfx('tusch','q2:20',.7); sfx('stempel','q2:22',.9);
sh('q2:24-.03',FA('#5a8ad0','#2f5596',{cam:[960,540,1.05,960,530,1.16]}),(c,q)=>{ ink(c,RR(360,330,1200,170,85),'#fffdf8',{lw:12,sh:.05}); const s='what does medusa mean', n=floor(C((q.t-.05)/.9)*s.length); c.save(); c.textAlign='left'; c.textBaseline='middle'; c.font='600 66px '+(K.F&&K.F.body||'Nunito, sans-serif'); c.fillStyle='#2a2340'; c.fillText(s.slice(0,n)+(floor(q.T*3)%2?'|':''),440,418); c.restore(); c.save(); c.lineWidth=16; c.strokeStyle='#2f5596'; c.beginPath(); c.arc(1450,408,34,0,TAU); c.stroke(); line(c,1474,434,1504,466,16,'#2f5596'); c.restore(); kind(c,{x:960,y:1240,s:1.35,eye:'dot',mouth:'smile',look:[0,-.9]}); });
bed('tippen','q2:25','q2>.1',.7);
sh('q3-.05',TAGW({cam:[960,560,1.3,960,540,1.5],tr:['x',.2]}),(c,q)=>{ steckt(c,960,1090,2.0,{mouth:'grin',look:[0,.5],eye:'wide',browUp:1,lese:1}); mit(c,960,800,1.35,-.03,c=>buchH(c,0,0,1,{auf:1})); txt(c,'+ 1',1380,350,120,{k:pop(q.on('q3:3')),col:'#9be08a',rot:.06}); });
sfx('page_um','q3:2',.7);
sh('q3:8-.03',FA('#1f4f86','#12294e',{cam:[960,540,1.0,960,540,1.08],tr:['page',.3]}),(c,q)=>{ const z=q.on('q3:10'), k=C(z/.3); txt(c,'MONSTER',500,420,128,{k:pop(q.t),col:'#ff9f8a'}); ink(c,RR(928,130,64,800,22),'#e0ac3c',{lw:10,sh:.15}); ink(c,RR(946,156,28,748,10),'#dff0fa',{lw:6,sh:0}); if(k>0){ c.save(); c.translate(1420,420); c.scale(-1,1); txt(c,'MONSTER',0,0,128,{k:pop(z),col:'#9be08a'}); c.restore(); } const w=q.on('q3:13'); if(w>-.1){ K.arrow(c,330,700,670,700,C(w/.3),'#ff9f8a',18,0); K.arrow(c,1590,700,1250,700,C((w-.15)/.3),'#9be08a',18,0); txt(c,'STONE',500,800,70,{k:pop(w),col:'#c9cfdc'}); txt(c,'NOT STONE',1420,800,70,{k:pop(w-.15),col:'#9be08a'}); } });
sfx('glanz','q3:10',.5); sfx('schwung_klein','q3:13',.5);
sh('q3:14-.03',GA({cam:[960,560,1.0,1040,580,1.16],ease:'s',tr:['push',.2]}),(c,q)=>{ GART.forEach(([t,p,x,y,s,f],i)=>{ if(i>11) return; statue(c,t,p,x,y,s,{flip:f,schal:i}); }); const u=C(q.t/3.0); F(c,'mam8',{x:L(420,1010,u),y:1010,s:1.3,...walk(q.t*6,1.0),dir:.5,gs:'froh',schl:'horch',schz:[260,0],L:[-20,-230],R:[120,-230],front:c=>mit(c,70,-214,.56,0,c=>spiegelS(c,0,0,200,null,{}))}); kind(c,{x:L(140,700,u),y:1050,s:1.05,geh:q.t*6+1}); TAG(c,'SATURDAY',pop(q.t-.1),1500,220); });
sfx('kalenderblatt','q3:15',.6); bed('schritte_gras','q3:17','q3:26',.8); bed('voegel','q3:14','q3:34',.5);
// sie schaut rueckwaerts in den Schild: darin der Garten
const GSP=(c,q,k=()=>1)=>{ c.save(); c.scale(-.36,.36); c.translate(-960,-700); bgdraw(c,'garten'); GART.forEach(([t,p,x,y,s,f],i)=>{ statue(c,t,p,x,y,s,{flip:f,schal:i,k:k(i)}); }); c.restore(); };
sh('q3:26-.03',GA({cam:[960,540,1.1,960,500,1.4],ease:'s'}),(c,q)=>{ c.fillStyle='rgba(20,50,30,.28)'; c.fillRect(-60,-60,2060,1200); spiegelS(c,960,400,330,c=>GSP(c,q),{schatten:0,glanz:.6}); for(const s of [-1,1]) ink(c,oval(960+s*352,420,40,52,0,.4,671+s),'#a4cf8e',{lw:8}); F(c,'mamh',{x:960,y:1830,s:2.0,mouth:'none',schl:'horch',schz:[0,-300],L:[-60,-190],R:[60,-190]}); });
bed('klavier_leise','q3:26','q3>.3',.5);
const ZUR=(z,i)=>1-C((z-.12-i*.045)/.40);
sh('q3:34-.03',GA({cam:[960,600,1.06,960,620,1.16],tr:['x',.1]}),(c,q)=>{ const z=q.t; K.glow(c,960,560,900,'255,240,170',.55*sin(C(z/1.2)*PI)); GART.forEach(([t,p,x,y,s,f],i)=>{ const k=ZUR(z,i); statue(c,t,p,x,y+(k<=0?sin(q.T*9+i)*2:0),s,{flip:f,schal:i,k}); if(k>0&&k<1) staubP(c,x,y-300*s,i); }); });
const staubP=(c,x,y,i)=>{ for(let j=0;j<5;j++) dot(c,x+((i*53+j*71)%150)-75,y+((i*31+j*47)%170)-60,7+j%3*3,'rgba(226,222,212,.85)'); };
for(let i=0;i<8;i++) sfx('krack_klein','q3:34+'+(.15+i*.15).toFixed(2),.4); sfx('harfe','q3:34+.2',.6);
sh('q3>.35',GA({ohneText:1,cam:[960,645,1.5,960,640,1.58],shake:t=>t<.35?8:0}),(c,q)=>{ [[0,2],[2,0],[4,0],[1,4],[3,1]].forEach(([t,i],j)=>{ const x=360+j*300; F(c,'he'+t,{x,y:1060,s:1.15,eye:q.t>1.0?'dot':'wide',mouth:q.t<.85?'shout':'flat',brow:q.t<.85?.6:-.3,look:q.t>1.1?[(j%2?-1:1)*.9,.1]:[0,0],L:[-104,-236],R:[70,q.t<.9?-400:-250],holdR:c=>schwert(c,0,6,.66,.30)}); mit(c,x,1060,1.15,0,c=>schalS(c,0,-322,1,j)); }); if(q.t<1.0) txt(c,'—STER!',960,352,120,{k:pop(q.t),col:'#ff9f8a',rot:-.03}); if(q.t>1.45) txt(c,'...',960,360,110,{k:pop(q.t-1.45),col:'#fffdf4'}); });
sfx('ster','q3>.35',1); sfx('grille1','q3>1.7',.7);
// ---- Bushaltestelle
const HELDX=[[3,150,845,.74],[1,390,850,.72],[5,640,846,.74],[2,880,850,.72],[4,1120,846,.74],[0,1350,850,.72],[5,1560,846,.72]], HELDV=[[0,250,1000,1.0],[2,540,1010,1.02],[4,830,1004,1.0],[1,1120,1010,1.02],[3,1400,1004,1.0]];
const BUSH=(c,q,o={})=>{ txt(c,'BUS',1766,182,50,{k:1,col:'#fffdf4'}); [...HELDX,...HELDV].forEach(([t,x,y,s],i)=>{ const v=i>=7; const e=figur('bush'+t+'_'+(i%3),'he'+t,{mouth:['flat','wavy','sad'][i%3],eye:i%3===1?'half':'dot',brow:-.5,look:[[.8,.3],[-.8,.4],[0,.9]][i%3],blush:.9,L:[-56,-190],R:[56,-190]},{w:640,h:860,q:1.3}); zeigF(c,e,x,y+sin(q.T*2+i)*1.5,s,{farbe:1}); if(!(o.ohne===i)) mit(c,x,y+sin(q.T*2+i)*1.5,s,0,c=>schalS(c,0,-322,1,i)); }); };
sh('q4-.05',{bg:'bus',lit:'hell',cam:[700,620,1.35,1180,600,1.06],ease:'s',tr:['x',.25],hud:(c,q)=>{ txt(c,'31 HEROES',800,120,130,{k:pop(q.on('q4:2')),rot:-.02}); txt(c,'VERY EMBARRASSED',800,232,70,{k:pop(q.on('q4:5')),col:'#ffb066',rot:-.02}); }},(c,q)=>{ BUSH(c,q); });
bed('auto_leise','q4','q4:22',.4); bed('voegel','q4','q4:22',.4); sfx('husten','q4:7',.5);
sh('q4:10-.05',{bg:'bus',lit:'hell',cam:[1120,640,1.7,1120,630,1.85]},(c,q)=>{ BUSH(c,q); });
sh('q4:12-.03',GA({cam:[960,580,1.15,960,570,1.28]}),(c,q)=>{ F(c,'mam8',{x:420,y:1040,s:1.45,dir:.5,gs:'herz',schl:'froh',L:[-20,-270],R:[20,-270]}); [0,2,4,1].forEach((t,i)=>{ const x=800+i*245; F(c,'he'+t,{x,y:1030,s:1.16,dir:-.5,look:[-.7,.7],eye:'half',mouth:'sad',brow:-.9,hy:14,L:[-40,-196],R:[40,-196]}); mit(c,x,1030,1.16,0,c=>schalS(c,0,-322,1,i)); sag(c,'SORRY.',x+20,i%2?250:350,{fs:42,k:pop(q.on('q4:15')-.3+i*.16),tx:-30,ty:90}); }); });
for(let i=0;i<4;i++) sfx('pop','q4:15'+(['-.30','-.14','+.02','+.18'][i]),.4);
sh('q4:16-.05',{bg:'bus',lit:'hell',cam:[960,560,1.2,960,545,1.36]},(c,q)=>{ [[5,420],[3,780],[0,1140]].forEach(([t,x],i)=>{ F(c,'he'+t,{x,y:1060,s:1.4,eye:'happy',mouth:'smile',blush:.9,tilt:sin(q.T*2+i)*.05,L:[-40,-300],R:[40,-300]}); mit(c,x,1060,1.4,0,c=>schalS(c,0,-322,1.15,i+2)); }); F(c,'he2',{x:1500,y:1060,s:1.4,eye:'dot',mouth:'teeth',shiver:1,look:[-.9,.1],brow:-.7,L:[-30,-262],R:[30,-262]}); txt(c,'MOST.',1500,250,84,{k:pop(q.on('q4:16')+.1),rot:.05,col:'#9be0ff'}); });
sfx('warm','q4:20',.5); bed('zittern','q4:17','q4:22',.5);
sh('q4:22-.03',{bg:'salon',lit:'salonl',cam:[960,560,1.08,960,545,1.2],tr:['push',.18]},(c,q)=>{ const z=q.on('q4:22'); [330,750,1170,1590].forEach((x,i)=>{ const k=1-C((z-.1-i*.16)/.4); zeigF(c,friS((i*2+1)%3),x,1030,1.3,{flip:i%2,k}); if(k>0&&k<1) staubP(c,x,620,i); }); const s=q.on('q4:28'); if(s>-.2) for(let i=0;i<4;i++) txt(c,'SNIP',330+i*420,230+(i%2)*60,64,{k:pop(s-i*.13),rot:(i%2?.1:-.1),col:'#ffffff'}); });
for(let i=0;i<4;i++) sfx('krack_klein','q4:23+'+(.1+i*.16).toFixed(2),.4); for(let i=0;i<4;i++) sfx('schere','q4:28+'+(i*.13).toFixed(2),.6);
// Schlangen mit Lockenwicklern
const wickler=(c,x,y,i,t)=>mit(c,x,y,1,sin(t*2+i)*.05,c=>{ ink(c,RR(-62,-34,124,68,30),['#ff8ab8','#8fd0ff','#ffd24a'][i%3],{lw:8,sh:.14,hi:.3}); for(let j=-2;j<=2;j++) line(c,j*22,-30,j*22,30,5,'rgba(60,20,60,.55)'); });
const LOCK=(c,q,o={})=>{ for(let i=0;i<7;i++){ const x=300+i*220, y=1010+(i%2)*40, l=360+((i*71)%110), ph=i*.9; schlange(c,x,y,-PI/2+(i-3)*.05,l,{lw:78,ph,amp:.10,col:[['#3f9a4a','#8fd05a'],['#2f8a5a','#7ac88a'],['#4aa83a','#b8e070']][i%3],brow:o.brow??-.4,maul:o.maul||0,zunge:0,ziel:o.ziel}); } };
sh('q4:31-.05',{bg:'salon',lit:'salonl',cam:[960,560,1.25,960,545,1.4]},(c,q)=>{ const z=q.on('q4:34')+.05; const s=C(q.t*3); F(c,'fri0',{x:640,y:1060,s:1.5,dir:.4,mouth:'grin',talk:1,eye:'happy',L:[-62,-260],R:[120,-330],holdR:c=>schere(c,6,8,.62,{auf:.2+.18*sin(q.T*14),rot:.5})}); mama(c,{x:1200,y:1110,s:1.5,dir:-.3,gs:'angst',schl:'steil'}); sag(c,z<0?'SO...':'WHAT ARE WE\nDOING TODAY?',z<0?900:960,z<0?270:250,{fs:z<0?64:52,k:pop(z<0?q.t-.1:z),tx:-150,ty:120}); });
sfx('pop','q4:31+.1',.4); sfx('pop','q4:34',.5); bed('schere_schnipp','q4:31','q4>1.4',.7);
sh('q4>.1',{bg:'salon',lit:'salonl',ohneText:1,cam:[960,560,1.0,960,540,1.14],ease:'s'},(c,q)=>{ for(let i=0;i<7;i++){ const x=255+i*235, top=470+((i*71)%130); schlange(c,x,1160,-PI/2,1160-top,{lw:74,ph:i*.9,amp:.05,col:[['#3f9a4a','#8fd05a'],['#2f8a5a','#7ac88a'],['#4aa83a','#b8e070']][i%3],brow:-.5,ziel:[960,80]}); } for(let i=0;i<7;i++) wickler(c,255+i*235,735+((i*53)%90),i,q.T); mit(c,1500,190+sin(q.T*3)*14,1.5,-2.2,c=>schere(c,0,0,1,{auf:.16+.16*abs(sin(q.T*10))})); txt(c,'CURLS.',640,190,140,{k:pop(q.t-.15),rot:-.04,col:'#ff8ab8'}); });
sfx('tusch_klein','q4>.1',.5);
// ---- Fotograf und Kamera
sh('q5-.05',GA({cam:[960,560,1.25,960,540,1.42],tr:['page',.3]}),(c,q)=>{ F(c,'fotog',{x:960,y:1060,s:1.55,mouth:'grin',eye:'happy',tilt:sin(q.T*3)*.05,L:[-44,-286],R:[44,-286],front:c=>kamera(c,0,-300,.92,{blitz:0})}); for(let i=0;i<4;i++) stern(c,820+i*100,500+(i%2)*120,34*abs(sin(q.T*4+i*1.3))); txt(c,'NEW!',1330,330,100,{k:pop(q.on('q5:5')-.1),rot:.08}); });
sfx('tadaa','q5:5',.5); bed('voegel','q5','q5:7',.5);
sh('q5:7-.03',FA('#2b3350','#171c30',{cam:[960,540,1.0,960,532,1.05],tr:['x',.2]}),(c,q)=>{ const z=q.on('q5:10'), u=C((q.t-.3)/1.5);
 mit(c,1078,540,.86,0,c=>{ c.translate(-960,-540);
 ink(c,RR(520,330,880,520,44),'#4a5268',{lw:13,sh:.1}); ink(c,poly([760,332,1],[840,190,1],[1080,190,1],[1160,332,1]),'#4a5268',{lw:13,sh:.1}); c.fillStyle='#20253a'; c.fillRect(570,380,780,420); c.fillStyle='#20253a'; c.fillRect(800,300,320,90);
 ink(c,RR(250,430,300,330,26),'#3a4156',{lw:12,sh:.1}); for(const X of [300,380,460]) ink(c,oval(X,595,24,132,0,.3,701+X),'#9fd8f5',{lw:7,sh:0});
 ink(c,poly([850,350,1],[960,236,1],[1070,350,1]),'#9fd8f5',{lw:8,sh:0});
 c.save(); c.translate(960,595); c.rotate(-PI/4); ink(c,RR(-170,-15,340,30,8),'#eef8ff',{lw:9,sh:0}); c.restore();
 strahl6(c,[[100,595],[960,595],[960,300],[1600,300]],u,'#ffd93b');
 if(u>=1) Hd(c,'fotog',1730,330,.78,{dir:-.5,look:[-.8,0],eye:'dot',mouth:'smile'});
 PFT(c,'MIRROR',1200,735,1012,604,z,'#ffd93b',{fs:96,bx:1120,by:688,b:-.14}); }); Hd(c,'mamg',215,590,.72,{dir:.3,look:[.9,0],mouth:'gap',schl:'froh'}); });
const strahl6=(c,P,k,col)=>{ if(k<=0) return; const d=[]; let g=0; for(let i=1;i<P.length;i++){ d.push(Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1])); g+=d[i-1]; } let r=g*C(k); const Q=[P[0]]; for(let i=1;i<P.length;i++){ const f=min(1,r/d[i-1]); Q.push([L(P[i-1][0],P[i][0],f),L(P[i-1][1],P[i][1],f)]); r-=d[i-1]; if(r<=0) break; } for(const [w,cc] of [[26,INK],[15,col]]){ c.lineCap='round'; c.lineJoin='round'; c.strokeStyle=cc; c.lineWidth=w; c.beginPath(); Q.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p)); c.stroke(); } };
sfx('glanz','q5:10',.6);
sh('q5:15-.03',FA('#2b3350','#171c30',{cam:[980,520,1.12,980,520,1.2],shake:t=>t>.1&&t<.3?9:0}),(c,q)=>{ stamp(c,'TRUE, TOO',960,520,pop(q.t-.05,.18),{fs:190,col:'#4fbf5a',rot:-.08}); });
sfx('stempel','q5:15+.05',1);
// ---- Das neue Familienfoto
sh('q5>.35',{bg:null,ohneText:1,back:c=>{ c.fillStyle='#ffffff'; c.fillRect(-60,-60,2060,1200); },cam:[960,540,1,960,540,1]},(c,q)=>{ });
sfx('kamera','q5>.3',1);
const NEU=o=>({bg:null,bgs:['garten'],back:c=>{ c.fillStyle='#222'; c.fillRect(-60,-60,2060,1200); },...o});
const WEISS=(c,q,d=.7)=>{ const a=1-C(q.t/d); if(a>0){ c.fillStyle=`rgba(255,255,255,${a})`; c.fillRect(0,0,1920,1080); } };
sh('q5>.5',NEU({cam:[960,540,1.02,960,545,1.10],ease:'s',hud:(c,q)=>WEISS(c,q)}),(c,q)=>{ fotoNeu(c,{}); });
bed('klavier_leise','q6','q7>.8',.7); sfx('warm','q6:1',.7);
sh('q6:7-.03',NEU({cam:[700,470,1.5,660,450,1.85],ease:'s'}),(c,q)=>{ fotoNeu(c,{mama:{look:[.1,0],eye:q.t>.7?'happy':'dot'}}); });
sfx('ping','q6:7',.5);
sh('q6:10-.03',NEU({cam:[1240,470,1.5,1290,450,1.85],ease:'s'}),(c,q)=>{ fotoNeu(c,{}); });
sfx('ping','q6:10',.5);
sh('q6:13-.03',NEU({cam:[1290,440,2.1,1290,430,2.4],ease:'s'}),(c,q)=>{ const z=q.on('q6:20')>-.05; fotoNeu(c,{papa:{mouth:z?'teeth':'grin',look:[0,z?.9:-.3],sweat:1,brow:-.4}}); for(let i=0;i<14;i++){ const u=(q.T*.5+i*.137)%1; dot(c,1160+((i*83)%270),330+u*330,3.4+(i%3)*1.6,`rgba(255,255,255,${.9*(1-u)})`); } });
bed('mehl_rieseln','q6:13','q6>.4',.9); sfx('krack_klein','q6:20+.15',.35);
sh('q7-.05',NEU({cam:[968,560,1.5,968,520,1.95],ease:'s'}),(c,q)=>{ fotoNeu(c,{}); });
sh('q7:6-.03',NEU({cam:[968,510,2.5,968,505,2.9],ease:'s'}),(c,q)=>{ fotoNeu(c,{}); for(const s of [-1,1]) stern(c,968+s*44-12,470,24*sin(C((q.on('q7:9')-.02-s*.06)/.6)*PI)); });
sfx('blinzel','q7:9',.5); sfx('harfe','q7:10',.7);
// ---- Aua
sh('q8-.05',TAGW({bgs:['garten'],cam:[960,580,1.1,960,600,1.3],ease:'s',tr:['page',.35]}),(c,q)=>{ sofa(c,960,1010,1.5,{w:560,col:'#4f8f7a',dk:'#3c7463'}); const z=q.on('q8:3'), k=smooth(C(z/.35)); kind(c,{x:960,y:L(1010,960,k),s:1.35,...(k>0?{sit:L(150,84,k)}:{}),mouth:'smile',eye:k>.9?'happy':'dot'}); rahmenF(c,500,330,300,-.03,c=>fotoNeu(c,{}),{}); });
sfx('sofa_plumps','q8:3+.3',.8);
sh('q8:6-.03',TAGW({bgs:['garten'],cam:[960,580,1.3,960,560,1.55]}),(c,q)=>{ sofa(c,960,1010,1.5,{w:560,col:'#4f8f7a',dk:'#3c7463'}); const z=q.on('q8:9'); kind(c,{x:960,y:960,s:1.35,sit:84,mouth:z>0?'teeth':'smile',eye:z>0?'wide':'dot',look:[0,z>0?.9:.2],bob:z>0?-sin(C(z/.25)*PI)*26:0}); sag(c,'OW.',1290,870,{fs:80,k:pop(z),tx:-180,ty:0}); });
sfx('pop_tief','q8:9',.6);
sh('q9-.05',TAGW({cam:[960,520,1.9,960,510,2.0]}),(c,q)=>{ sofa(c,960,1010,1.5,{w:560,col:'#4f8f7a',dk:'#3c7463'}); kind(c,{x:960,y:960,s:1.35,sit:84,mouth:'flat',eye:'half',look:[0,0],talk:q.t<.7?1:0}); });
sfx('tusch_klein','q9>.15',.6);
// ---- Bild an der Wand und Frage
const WAND=(c,q)=>{ flaeche(c,'#1d4a52','#0f2a33'); for(let i=0;i<13;i++) line(c,i*160,-60,i*160,1140,3,'rgba(255,255,255,.05)'); };
sh('q9>1.15',{bg:null,bgs:['garten'],ohneText:1,back:WAND,lit:'abendk',cam:[960,540,1.12,960,540,1.0],ease:'s',tr:['x',.4]},(c,q)=>{ rahmenF(c,960,530,1240,-.01,c=>fotoNeu(c,{papa:{eye:(q.T%3.1)<.14?'closed':'dot'}}),{col:'#d9a43a'}); });
sh('q9>4.2',{bg:null,bgs:['garten'],ohneText:1,back:WAND,lit:'abendk',cam:[960,540,1.0,960,540,1.04],fadeOut:.6,fx:(c,q)=>shade(c,.46*C(q.t/.4),'14,22,34'),hud:(c,q)=>{ txt(c,'WHAT DO YOU HAVE',960,150,118,{k:pop(q.t-.2),col:'#ffffff',rot:-.01}); txt(c,'FROM YOUR MOM OR DAD?',960,282,118,{k:pop(q.t-.5),col:'#ffd93b',rot:-.01}); }},(c,q)=>{ rahmenF(c,960,530,1240,-.01,c=>fotoNeu(c,{papa:{eye:(q.T%3.1)<.14?'closed':'dot'}}),{col:'#d9a43a'}); });
