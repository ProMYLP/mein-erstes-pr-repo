// Short 15 "Death came to career day. He practiced for three weeks." (Hochkant; Welt 1920x1080, sichtbar 607 breit bei Zoom 1)
import {P,Y,K,D,sh,sfx,bed,F,Hd,dackel,hamster,du,mama,papa,gluehen,spriess,asche,flaeche,zweiF,reihe,sag,herzen,uhr,tuer,walk,idle,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_g.js';
import * as A from './abo.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const KL=o=>({bg:'klasse',lit:'ktag',...o}), HU=o=>({bg:'huegel',lit:'ktag',...o}), NU=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o});
const KIN={aermel:'#f08a34',cuff:'#d26c1f'};
const pac=(c,o)=>papa(c,{k:'pac',x:960,y:1040,s:1.5,mouth:'smile',look:[0,0],...o});
const band=(c,a,b,k)=>{ if(k<=0) return; c.save(); c.translate(540,300); c.scale(k,k); c.rotate(-.025); ink(c,P.rr(-420,-190,840,370,18),'#fff6e6',{lw:14}); txt(c,a,0,-80,190,{col:'#e2392f',lw:0,mw:760}); txt(c,b,0,92,190,{col:'#2a1a12',lw:0,mw:760}); c.restore(); };
const karte=(c,x,y,s,t,r)=>{ c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.fillStyle='rgba(20,8,8,.28)'; c.fillRect(-232,-84,490,196); ink(c,P.rr(-245,-98,490,196,10),'#fffdf4',{lw:7}); for(let j=0;j<3;j++) line(c,-222,-44+j*56,222,-44+j*56,3,'rgba(90,150,210,.45)'); const Z=t.split('\n'); Z.forEach((z,j)=>txt(c,z,0,(j-(Z.length-1)/2)*76-2,Z.length>1?64:76,{col:'#2a1a12',lw:0,font:K.F.hand,mw:450})); c.restore(); };
const knochenK=(c,x,y,s,r)=>{ c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); line(c,-90,0,90,0,34); for(const a of [-1,1]) for(const b of [-1,1]) dot(c,a*96,b*15,23); line(c,-90,0,90,0,20,'#f3eee0'); for(const a of [-1,1]) for(const b of [-1,1]) dot(c,a*96,b*15,16,'#f3eee0'); c.restore(); };
const pfote=(c,x,y,s,r)=>{ c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); ink(c,curve([[-56,-20],[-50,-420,1],[60,-420,1],[58,-20]],true,.4,.6,7311),'#b9713a',{lw:9}); ink(c,oval(0,0,84,62,0,.6,7312),'#c98247',{lw:9}); for(const i of [-1,0,1]) line(c,i*30,18,i*32,52,7,INK); c.restore(); };
// ================================================================ x1  Papa beim Berufe-Tag
sh('x1',{bg:'p_beruf',capY:930,cam:[960,540,1.0,960,500,1.06],ease:'o'},()=>{});
sfx('streich_gruselig','x1',.4);
sh('x1:6',KL({tr:['push',.2,1],cam:[960,560,1.0,960,570,1.06],hud:(c,q)=>band(c,'CAREER','DAY',pop(q.on('x1:9')+.1))}),(c,q)=>{ reihe(c,1040,1.12,1,[738,1182],{dir:0,look:[0,-.4],mouth:'smile'}); F(c,'aut',{x:960,y:1034,s:1.16,mouth:'smile',look:[0,-.4],nolegs:1,shadow:0}); P.pult(c,960,1040,1.19,{}); });
sfx('schulglocke','x1:6',.6); sfx('blatt','x1:9',.5);
sh('g1:8',KL({tr:['push',.16,1],cam:[960,560,1.0,960,560,1.07]}),(c,q)=>{ F(c,'feuer',{x:920,y:1000,s:1.40,mouth:'grin',look:[.2,.1],L:[-104,-250],R:[104,-260]}); P.schlauch(c,1156,900,1.0,{an:q.on('g1:10')>0?1:0}); });
sfx('jubel_klein','g1:10',.6); sfx('sprueh','g1:10',.5);
sh('g1:11',KL({tr:['push',.16,1],cam:[960,560,1.0,960,560,1.07]}),(c,q)=>{ F(c,'zahn',{x:890,y:1000,s:1.40,mouth:'teeth',eye:'happy',look:[.2,.1],L:[-70,-200],R:[120,-280]}); P.zahnb(c,890+120*1.40+6,1000-280*1.40+220,1.4,.12+.05*sin(q.t*9)); });
sfx('glanz','g1:13',.5);
sh('g1:14',KL({tr:['push',.16,1],cam:[960,560,1.0,985,470,1.22],ease:'s'}),(c,q)=>{ const k=smooth(C(q.on('g1:15')/.7)); tuer(c,1000,960,370,690,smooth(C(q.t/.35)),c=>{},{col:'#c98a4a',nr:'',hinten:'#f0c98a'}); pac(c,{x:1000,y:985+L(80,0,k),s:1.42*L(.88,1,k),look:[-.4,.3],tilt:L(-.25,0,k),L:[-104,-330+60*k]}); reihe(c,1130,.92,5,[742,1180],{dir:.2,look:[.4,-.5],mouth:'o',eye:'wide'}); });
sfx('tuer_knarz','g1:14',.6); sfx('streich_gruselig','g1:17-.3',.35);
// ================================================================ g2  drei Wochen geuebt
sh('g2',{bg:'bad',tr:['push',.2,-1],cam:[960,560,1.0,960,560,1.08],hud:(c,q)=>{ const n=min(21,1+floor(q.t*11)); tag(c,'DAY '+n,280,240,{fs:120,rot:-.05,k:1}); sag(c,['HELLO.','HELLO!','HI, KIDS.','HELLO?'][floor(q.t*2.2)%4],770,300,{fs:104,k:1,tx:-140,ty:130}); }},(c,q)=>{ pac(c,{y:1080,s:1.52,mouth:floor(q.t*2.2)%2?'smile':'flat',tilt:[0,.08,-.08,.04][floor(q.t*2.2)%4],L:[-104,-240+20*sin(q.t*5)]}); });
bed('uhrlauf','g2','g2:5',.3);
sh('g2:5',NU('#d9c8a4','#b9a47c',{tr:['x',.16],cam:[960,540,1.0,960,530,1.07]}),(c,q)=>{ [['1. SAY HELLO',-.05,190],['2. SMILE',.04,410],["3. DON'T TOUCH\nANYTHING!",-.03,630]].forEach(([t,r,y],i)=>{ const k=back(C((q.t-i*.22)/.25)); if(k>0) karte(c,960+(1-k)*600*(i%2?-1:1),y,1.02,t,r); }); });
sfx('karte','g2:5+.05',.5); sfx('karte','g2:5+.27',.5); sfx('karte','g2:5+.49',.5);
sh('g2:10',KL({tr:['push',.16,1],cam:[960,560,1.0,960,470,1.40],ease:'s'}),(c,q)=>{ pac(c,{y:1050,s:1.56,look:[sin(q.t*1.9)*.9,.2],L:[-70,-250],R:[70,-250]}); });
bed('uhrlauf','g2:10','g3',.3);
sh('g3',KL({cam:[960,470,1.42,960,455,1.62]}),(c,q)=>{ pac(c,{y:1100,s:1.62,talk:1,look:[0,.1],eye:'dot',L:[-120,-240],R:[120,-240]}); });
sfx('streich_tief','g3:4',.5);
// ================================================================ g4  Stille
sh('g4-.55',KL({tr:['push',.14,1],cam:[960,560,1.0,960,570,1.10]}),(c,q)=>{ F(c,'feuer',{x:742,y:850,s:1.12,eye:'wide',mouth:'flat',look:[.6,0]}); F(c,'zahn',{x:1182,y:850,s:1.12,eye:'wide',mouth:'teeth',look:[-.6,0]}); reihe(c,1060,1.12,0,[738,1182],{dir:0,look:[0,-.2],mouth:'flat',eye:'wide'}); F(c,'aut',{x:960,y:1054,s:1.18,eye:'half',mouth:'flat',look:[0,.6],L:[-20,-340],nolegs:1,shadow:0}); P.pult(c,960,1060,1.20,{}); });
sfx('grille1','g4-.4',.9); sfx('uhr','g4-.3',.4);
sh('g5-.3',KL({tr:['push',.14,-1],cam:[960,470,1.40,960,465,1.48]}),(c,q)=>{ pac(c,{y:1100,s:1.62,eye:'happy',L:[-70,-250],R:[70,-250]}); });
// ================================================================ g6  die Frage
sh('g6',KL({tr:['push',.18,1],cam:[960,560,1.0,960,560,1.10],ease:'s',hud:(c,q)=>sag(c,"WHAT'S THE\nBEST PART?",560,250,{fs:112,k:pop(q.on('g6:7')),tx:-20,ty:190})}),(c,q)=>{ const u=smooth(C((q.on('g6:4')+.1)/.35)); F(c,'kk6',{x:690,y:1050,s:1.24,dir:.35,look:[.7,0],eye:'wide',mouth:'o'}); P.pult(c,690,1070,1.1,{}); F(c,'kk1',{x:1232,y:1050,s:1.24,dir:-.35,look:[-.7,0],eye:'wide',mouth:'o'}); P.pult(c,1232,1070,1.1,{}); F(c,'kk5',{x:950,y:1060,s:1.42,mouth:q.on('g6:7')>0?'open':'flat',talk:q.on('g6:7')>0?1:0,look:[.3,-.4],R:[L(62,158,u),L(-190,-420,u)],L:[-62,-196]}); P.pult(c,950,1080,1.2,{}); });
sfx('plopp','g6:4',.4); sfx('plopp','g6:7',.4);
sh('g6:14',KL({tr:['push',.18,-1],cam:[960,560,1.04,960,540,1.12]}),(c,q)=>{ const u=smooth(C(q.on('g6:17')/.6)); pac(c,{y:1060,s:1.56,mouth:'flat',look:[0,.7],L:[-66,-240],R:[L(84,40,u),L(-262,-180,u)],holdR:u<.95?c=>{ for(let i=0;i<3;i++) P.mit(c,i*8,-34-i*6,.42*(1-.6*u),.1*i,c=>ink(c,P.rr(-90,-60,180,120,6),'#fffdf4',{lw:9})); }:undefined}); });
sfx('papier','g6:18',.6);
sh('g6:21',KL({cam:[960,540,1.0,960,430,1.34],ease:'s'}),(c,q)=>{ uhr(c,1003,150,56,10+q.k*1.4); pac(c,{y:1060,s:1.56,mouth:'flat',look:[.4,-.8],eye:'dot',L:[-20,-318],R:[-40,-236],tilt:.05}); });
bed('uhrlauf','g6:22','g6>0',.5);
sh('g7-.6',KL({tr:['x',.2],cam:[960,410,1.62,960,400,1.90],ease:'s',fx:(c,q)=>K.glow(c,960,380,700,'255,214,140',.28*C(q.on('g7:0')+.2))}),(c,q)=>{ const k=C(q.on('g7:1')/.3); pac(c,{y:1110,s:1.70,mouth:k>.2?'smile':'flat',look:[0,.05],eye:'dot'}); if(k>0) for(const s of [-1,1]) K.glow(c,960+s*56*1.70*.62,1110-404*1.70,64*k,'255,220,150',.7); });
sfx('klavier_ton','g7:1',.7);
// ================================================================ g8  die Hunde
const TAFELG=(c)=>{ flaeche(c,'#2c5a48','#244a3c'); const r=rng(3); c.save(); c.globalAlpha=.045; for(let i=0;i<14;i++) line(c,r()*1920,r()*1080,r()*1920,r()*1080,20,'#fff'); c.restore(); };
const mann=(c,x,y,s,t,f=1)=>{ const a=sin(t*14)*.6; P.kreideP(c,[[x,y-150*s],[x-6*f,y-80*s]]); c.beginPath(); c.arc(x+4*f,y-180*s,30*s,0,TAU); c.strokeStyle='rgba(255,255,255,.92)'; c.lineWidth=7; c.stroke(); P.kreideP(c,[[x-6*f,y-80*s],[x-6*f+40*s*sin(a),y]]); P.kreideP(c,[[x-6*f,y-80*s],[x-6*f-40*s*sin(a),y]]); P.kreideP(c,[[x-46*s,y-190*s],[x,y-140*s],[x+46*s,y-196*s]]); };
sh('g8',{bg:null,back:c=>TAFELG(c),tr:['x',.2],cam:[960,540,1.0,960,540,1.05]},(c,q)=>{ const t=q.on('g8:3'); c.save(); c.translate(0,-150); P.kreideP(c,[[660,860],[1260,860]],8,.6); K.skull(c,960,470,1.4,'rgba(255,255,255,.92)'); P.kreideP(c,[[820,860],[850,660],[888,560],[960,540],[1032,560],[1070,660],[1100,860]]); P.kreideP(c,[[862,520],[846,440],[880,360],[960,310],[1040,360],[1074,440],[1058,520]]); P.kreideP(c,[[1122,860],[1122,400]]); P.kreideP(c,[[1122,410],[1050,330],[960,286],[870,300]]); for(let i=0;i<4;i++){ const d=i<2?-1:1, u=t>-.2?max(0,t+.2)*150:0, x=960+d*(176+(i%2)*80+(t>-.2?u%170:0)); mann(c,x,860,.86,q.t+i,d); } if(t>0) txt(c,'AAAH!',1092,232,88,{k:pop(t),rot:.10,col:'rgba(255,255,255,.95)',lw:0,font:K.F.hand}); c.restore(); });
bed('laufen','g8:3','g8:11',.5); sfx('stift','g8',.5);
sh('g8:11',HU({tr:['push',.18,1],cam:[960,620,1.0,960,620,1.08]}),(c,q)=>{ papa(c,{x:1110,y:1000,s:1.30,dir:-.3,look:[-.6,.5],mouth:'smile',L:[-120,-200],R:[90,-250]}); for(let i=0;i<8;i++){ const x=520-((i*113)%340)+min(q.t*620,600-i*62), y=940+(i*47)%130; dackel(c,x,y,.86+.06*(i%4),{lauf:1,p:q.t*3.2+i*.37,fr:1,ball:0,f:1}); } });
bed('hunde_lauf','g8:12','g8:19',.8); sfx('hund','g8:12',.8); sfx('hund','g8:14',.6);
sh('g8:16',{bg:'p_hunde',tr:['x',.14],cam:[960,640,1.35,960,540,1.02],ease:'o'},()=>{});
sfx('hund','g8:16',.8); sfx('hund','g8:17',.6);
sh('g8:19',HU({tr:['push',.18,1],cam:[960,600,1.0,956,630,1.10],ease:'s'}),(c,q)=>{ papa(c,{x:1078,y:1000,s:1.32,dir:-.3,look:[-.7,.6],mouth:'smile',eye:q.on('g8:23')>0?'happy':'dot',R:[90,-240],L:[-66,-190]}); dackel(c,800-26*abs(sin(q.t*5)),1010,1.14,{sitz:0,fr:1,ball:0,f:1,p:q.t*2}); knochenK(c,800+166-26*abs(sin(q.t*5)),882,.92,-.2+.2*sin(q.t*10)); });
sfx('hund','g8:20',.8); sfx('knochen','g8:22',.5); sfx('hund','g8:24',.7);
// ================================================================ x2  Abo: der Hund drueckt
sh('x2',HU({tr:['push',.18,1],cam:[960,540,1.0,960,540,1.05]}),(c,q)=>{ const t=q.on('x2:0')-.40, d=t<0?easeIn(C((t+.34)/.34)):1; shade(c,.14); A.knopf(c,960,668,.62,{k:pop(q.t+.06),press:A.pr(t),done:t>.06?t-.06:-1}); pfote(c,1010+L(150,0,d),L(120,612,d)+A.pr(t)*10-60*C((t-.5)/.3),.86,.16); });
sfx('klickabo','x2:0+.40',.6); sfx('hund','x2:0+.5',.6);
sh('x2:3',HU({cam:[960,640,1.12,950,640,1.24]}),(c,q)=>{ K.glow(c,960,640,520,'255,235,150',.45); const j=abs(sin(q.t*7)); dackel(c,950,985-70*j,1.75,{sitz:0,fr:1,ball:0,f:1,p:q.t*2,wedel:1.6}); herzen(c,960,420,6,{r:230,h:240,s:.8,col:'#ff6f8f'}); });
sfx('hund','x2:3+.1',.8); sfx('hund','x2:6',.8); sfx('hund','x2:9',.6);
// ================================================================ g9  neun Sekunden stolz
sh('g9',KL({tr:['x',.2],cam:[960,560,1.0,960,570,1.08]}),(c,q)=>{ F(c,'lehr',{x:742,y:850,s:1.14,eye:'closed',mouth:'smile',tear:1,dir:.2,L:[-60,-196],R:[40,-330]}); F(c,'feuer',{x:1182,y:850,s:1.14,eye:'closed',mouth:'sad',tear:1,dir:-.2}); reihe(c,1060,1.12,2,[738,1182],{dir:0,look:[0,-.3],mouth:'smile',eye:'happy'}); F(c,'aut',{x:960,y:1054,s:1.18,mouth:'smile',eye:'dot',look:[0,-.4],nolegs:1,shadow:0}); P.pult(c,960,1060,1.20,{}); });
sfx('schniefen','g9:4',.6);
sh('g9:9',KL({tr:['push',.18,1],cam:[960,560,1.24,960,540,1.44],ease:'s'}),(c,q)=>{ F(c,'aut',{x:960,y:1130,s:1.58,mouth:'grin',eye:'happy',L:[-62,-196],R:[62,-196]}); herzen(c,960,380,5,{r:210,h:220,s:.7,col:'#ff6f8f'}); });
sfx('tusch_klein','g9:12',.5);
sh('g9:15',NU('#f0d9a0','#e0b870',{tr:['x',.15],cam:[960,540,1.0,960,530,1.1]}),(c,q)=>{ P.stoppuhr(c,960,500,215,min(9,max(0,q.on('g9:15')+.1)*7.5),{}); txt(c,'PROUD',960,140,130,{k:pop(q.t),rot:-.02,col:'#ffffff'}); });
sfx('ding','g9:17',.6); bed('uhrlauf','g9:15','g9:17',.5);
// ================================================================ g10  der Hamster
const KAEF=(c,x,y,s,f,o)=>P.kaefig(c,x,y,s,f,o);
sh('g10',KL({tr:['push',.18,-1],cam:[960,560,1.0,960,550,1.08]}),(c,q)=>{ pac(c,{y:1060,s:1.5,eye:'happy',bob:abs(sin(q.t*7))*20,L:[-120,-300],R:[120,-300]}); herzen(c,960,280,4,{r:220,h:180,s:.7,col:'#ff6f8f'}); });
sfx('glanz','g10:2',.4);
sh('g10:5',NU('#cfc6e6','#9a8fc0',{tr:['x',.12],cam:[960,540,1.0,960,530,1.1]}),(c,q)=>{ for(const f of [-1,1]){ P.handK(c,960+f*150,560+sin(q.t*3+f)*10,.92,'papa',{rot:f*.10,f,krumm:.15,aermel:'#2a2736',cuff:'#191622'}); asche(c,960+f*150,330,q.t+.1,{r:120}); } });
sfx('streich_leise','g10:5',.5);
sh('g10:10',KL({tr:['push',.18,1],cam:[930,560,1.0,985,570,1.06],ease:'s'}),(c,q)=>{ P.tisch(c,1130,1000,330,{h:170,tuch:0,col:'#c08a52'}); KAEF(c,1130,836,.78,(c)=>hamster(c,0,-34,1.0,{eye:'happy',lauf:0,p:q.t}),{}); const u=C(q.on('g10:10')/1.4), p=smooth(C(q.on('g10:16')/.4)); pac(c,{x:L(520,866,smooth(u)),y:990,s:1.34,dir:.35,look:[.7,.4],R:[L(66,150,p),L(-190,-236,p)],...(u<1?walk(q.t*6,1):{})}); });
bed('schritte_stein','g10:10','g10:15',.4); sfx('hamster_quiek','g10:16',.6);
sh('g10:19+.05',KL({cam:[960,620,1.12,960,650,1.30],ease:'s'}),(c,q)=>{ const t=q.on('g10>.35'); P.tisch(c,960,1060,1500,{h:190,tuch:0,col:'#c08a52'}); KAEF(c,960,870,1.36,(c)=>hamster(c,0,t>0?-60:-36,1.05,{tot:t>0?1:0,eye:t>0?'zu':'happy'}),{}); const d=smooth(C(q.t/.25))*(1-smooth(C((t-.1)/.3))); P.handK(c,L(1500,1070,d),L(120,520,d),.76,'papa',{rot:PI+.5,f:1,krumm:.3,aermel:'#2a2736',cuff:'#191622'}); if(t>0) asche(c,960,790,t,{r:150}); });
sfx('welken','g10>.35',.8); sfx('ding_falsch','g10>.6',.5);
// ================================================================ x4  Mama ist Mutter Natur
sh('x4',{bg:null,back:c=>zweiF(c),tr:['push',.2,1],cam:[960,560,1.02,960,560,1.10]},(c,q)=>{ mama(c,{x:812,y:1000,s:1.26,dir:.2,look:[.4,.2],mouth:'smile',eye:q.on('x4:4')>0?'happy':'dot'}); const u=smooth(C(q.on('x4:3')/.35)); F(c,'autb',{x:1096,y:1040,s:1.14,dir:-.1,look:[-.2,L(0,.2,u)],mouth:u>.5?'grin':'flat',eye:'dot',L:[-60,-196],R:[L(60,112,u),L(-196,-330,u)]}); if(u>.4){ gluehen(c,1096+112*1.14,1040-344*1.14,150*u,.7,'170,240,110'); spriess(c,1096+112*1.14,1040-370*1.14,q.on('x4:3')-.12,{r:90}); } });
sfx('glanz','x4:3',.6);
sh('x4:6',KL({tr:['push',.16,-1],cam:[960,620,1.10,960,640,1.26]}),(c,q)=>{ const g=q.on('x4:8'); P.tisch(c,960,1060,1500,{h:190,tuch:0,col:'#c08a52'}); KAEF(c,960,870,1.36,(c)=>hamster(c,0,g>.25?-36:-60,1.05+.1*C(g/.8),{tot:g>.25?0:1,eye:g>.25?'wide':'zu'}),{t:0}); const d=smooth(C((q.t-.05)/.35)); P.handK(c,L(420,840,d),L(120,540,d),.72,'kind',{...KIN,rot:PI-.5,f:-1,krumm:.2}); if(g>0){ gluehen(c,960,800,200,.6,'170,240,110'); spriess(c,960,780,g,{r:170}); } });
sfx('glanz','x4:8',.7); sfx('hamster_quiek','x4:8+.25',.6);
sh('x4:10-.05',KL({tr:['x',.12],cam:[960,640,1.30,960,560,1.0],ease:'s',shake:t=>8*C(t/1)}),(c,q)=>{ const g=C(q.t/.95), z=1+g*g*2.6; P.tisch(c,960,1060,1500,{h:190,tuch:0,col:'#c08a52'}); if(g<.42) KAEF(c,960,870,1.36,(c)=>hamster(c,0,-36,1.1*z,{eye:'wide'}),{}); else hamster(c,960,890,1.05*z*.72,{eye:'wide'}); gluehen(c,960,700,260+200*g,.7,'170,240,110'); });
sfx('wuchs','x4:10',1.0); sfx('knall_klein','x4:11',.6);
// ================================================================ g12  drei Meter Hamster
sh('g12',{bg:'p_hamster',tr:['x',.14],cam:[960,620,1.45,960,545,1.02],ease:'o',hud:(c,q)=>tag(c,'10 FEET',540,250,{k:pop(q.on('g12:5')),fs:160,rot:.05})},()=>{});
sfx('monster_brumm','g12:1',.5); sfx('tadaa','g12:5',.5);
sh('g12:9',KL({tr:['push',.2,1],cam:[960,560,1.0,960,560,1.07],hud:(c,q)=>tag(c,'FREE POWER',540,205,{k:pop(q.on('g12:12')),fs:120,rot:.04})}),(c,q)=>{ const a=q.t*7,X=942,Z=610; c.save(); c.translate(X,Z); c.scale(.93,.93); ink(c,oval(0,0,300,300,0,.6,7061),'#d9dee4',{lw:12,sh:0}); ink(c,oval(0,0,258,258,0,.6,7062),'#f4f7f9',{lw:9,sh:0}); c.rotate(a*.4); for(let i=0;i<12;i++){ c.rotate(TAU/12); line(c,260,-10,298,-10,9,'#8a94a0'); } c.restore(); line(c,X-64,960,X,Z,20,'#6b7480'); line(c,X+64,960,X,Z,20,'#6b7480'); hamster(c,X,Z+232,1.5,{lauf:1,p:q.t*3,eye:'happy'}); stroke(c,[[X+230,800],[1180,860],[1230,640],[1170,420]],12,INK); stroke(c,[[X+230,800],[1180,860],[1230,640],[1170,420]],5,'#e2392f'); const b=q.on('g12:10')>0?1:0; P.gluehlampe(c,1160,330,1.0,b); });
bed('laufen','g12:9','g12>0',.4); sfx('ding','g12:12',.5);
// ================================================================ x5  Papa kuendigt
sh('x5',KL({bg:'flur',tr:['push',.2,1],cam:[960,560,1.0,960,540,1.12],shake:t=>0}),(c,q)=>{ const u=back(C((q.on('x5:5')+.12)/.28)); papa(c,{x:960,y:1050,s:1.5,mouth:u>.5?'smile':'flat',look:[0,.1],eye:u>.5?'happy':'dot',L:[L(-66,-104,u),L(-196,-292,u)],R:[L(66,104,u),L(-196,-292,u)]}); if(u>.05){ c.save(); c.translate(960,1050-282*1.5); c.scale(u,u); c.rotate(-.04); ink(c,P.rr(-190,-105,380,210,10),'#fffdf4',{lw:9}); txt(c,'I QUIT!',0,2,120,{col:'#e2392f',lw:0,font:K.F.brush}); c.restore(); } });
sfx('papier','x5:5',.6); sfx('streich_tief','x5:5',.5);
sh('x5:8',{bg:'p_beruf',bgs:['film_gold'],tr:['push',.16,1],cam:[960,540,1.04,960,540,1.08],back:c=>shade(c,.55,'8,10,30'),hud:(c,q)=>A.ende(c,q.t,q.on('x5:12'),'film_gold',{zeit:'12:50'})},()=>{});
sfx('karte_ende','x5:8',.7); sfx('tippen','x5:12',.7);
