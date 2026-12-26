// Nessie, Kapitel 10 und 11: niemand schaut mehr hin, das Lied, der Schluss
import {N,R,K,D,O,sh,sfx,bed,F,Hd,pfeifer,fotograf,stern,tv,bauchbinde,wasser,glanzw,platsch,augen,denk,sag,jahr,hals,stein,steine,amSteg,schrei,leute,album,karte,rahmen,herzen,kalender,uhr,arm,walk,idle,bgdraw,sepia,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_n.js'; import {knockBild,kopfAufSteg,buch,ladenschild} from './gemein.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const nachts=(c,a=.32)=>{ c.fillStyle=`rgba(16,20,54,${a})`; c.fillRect(-60,-60,2040,1220); };
const steg=(o={})=>({bg:'steg_alt',lit:'mondn',...(o.bg?{}:{back:c=>shade(c,.24,'4,8,26')}),...o});
// ================================================================ k1 die Wahrheit
sh('k1',{bg:'stube',lit:'feuer',tr:['x',.5],cam:[960,560,1.0,960,500,1.35],ease:'s',hud:(c,q)=>txt(c,'1994',320,210,190,{k:pop(q.on('k1:3')),rot:-.04,col:'#ffd93b'})},(c,q)=>{ tv(c,960,480,860,560,(c,w,h)=>{ c.fillStyle='#6a8a9a'; c.fillRect(-w/2,-h/2,w,h); for(let i=0;i<5;i++){ c.fillStyle='rgba(255,255,255,.12)'; c.fillRect(-w/2+i*190,-h/2,70,h); } F(c,'uralt',{x:0,y:440,s:1.15,dir:0,look:[0,0],eye:'dot',mouth:'smile',talk:q.on('k1:5')>0?1:0,L:[-46,-210],R:[46,-210]}); bauchbinde(c,'IT WAS A TOY','old man tells the truth about the photo',-w/2,h/2-150,w); }); });
sfx('fernseher','k1',.5); sfx('nachrichten','k1:4',.5);
sh('k1:13',{bg:'werkbank',tr:['x',.35],cam:[960,560,1.1,960,560,1.22],lit:'warm',fx:c=>sepia(c,.8)},(c,q)=>{ F(c,'jaeger',{x:380,y:1080,s:1.3,shadow:0,nolegs:1,dir:.4,look:[.8,.4],eye:'happy',mouth:'grin',R:[120,-230],L:[-62,-190]}); F(c,'matro',{x:850,y:1060,s:1.25,shadow:0,nolegs:1,dir:.3,look:[.6,.5],eye:'dot',mouth:'smile',L:[-60,-230],R:[70,-230]}); F(c,'bursch',{x:1540,y:1080,s:1.3,shadow:0,nolegs:1,dir:-.4,look:[-.8,.4],eye:'happy',mouth:'grin',L:[-120,-230],R:[62,-190]}); R.uboot(c,1210,930,1.2,{hals:1}); });
sh('k1:19',{bg:'stube',lit:'feuer',tr:['x',.25],cam:[960,480,1.3,960,480,1.45]},(c,q)=>{ tv(c,960,480,860,560,(c,w,h)=>{ c.fillStyle='#6a8a9a'; c.fillRect(-w/2,-h/2,w,h); F(c,'uralt',{x:-150,y:470,s:1.2,dir:.2,look:[.6,.2],eye:'dot',mouth:'smile',talk:q.on('k1:20')<.6?1:0,L:[-46,-210],R:[150,-260]}); R.uboot(c,170,110,.9,{hals:1}); bauchbinde(c,'IT WAS A TOY','old man tells the truth about the photo',-w/2,h/2-150,w); }); });
sfx('plopp','k1:25',.5);
// ================================================================ k2
sh('k2',{bg:'hotel',lit:'warm',tr:['push',.2,1],cam:[960,540,1.08,960,520,1.2],hud:(c,q)=>sag(c,'OH.',960,190,{fs:140,k:pop(q.on('k2:4')-.06),tx:0,ty:110})},(c,q)=>{ leute(c,[['mackay',300,{}],['matro',630,{}],['weib',960,{}],['kerl',1290,{}],['polizei',1620,{}]],985,1.14,{eye:'dot',mouth:q.on('k2:4')>-.1?'o':'flat',look:[0,.1]}); });
sh('k2:5',{bg:'hotel',tr:['push',.18,1],cam:[960,540,1.0,960,518,1.07],back:c=>shade(c,.3,'30,16,14')},(c,q)=>R.zeitung(c,960,560,1.04,{titel:'NO MONSTER',fs:140,rot:.02},c=>{ c.fillStyle='#a9b8bc'; c.fillRect(-330,-200,660,240); c.fillStyle='#5f7780'; c.fillRect(-330,30,660,200); R.ente(c,0,66,.9,{wasser:1}); }));
sfx('zeitung','k2:5',.7); sfx('ente','k2:9',.5);
// ================================================================ k3 alle fahren heim
sh('k3',{bg:'steg_tag',lit:'day',tr:['push',.22,1],cam:[900,560,1.1,940,560,1.16]},(c,q)=>{ const x=q.on('k3:1')*150; R.kamera(c,430+max(0,x)*-1.2,705,.95,{}); F(c,'presse2',{x:300-max(0,x)*1.2,y:705,s:1.05,dir:-.5,look:[-.7,.2],eye:'half',mouth:'flat',...walk(q.t*6,.6),R:[88,-250]}); });
sfx('holz_leise','k3:1',.6);
sh('k3:5',{bg:'strasse',lit:'abend',tr:['push',.22,1],cam:[960,560,1.05,960,560,1.12]},(c,q)=>{ R.bus(c,L(760,1900,easeIn(q.k)),920,1.2,{text:'MONSTER TOURS',seed:1,col:'#4f86c2'}); });
sfx('bus_weg','k3:5',.7);
sh('k3:9',{bg:'laden_aussen',lit:'abend',tr:['x',.4],cam:[960,560,1.15,960,540,1.02],ease:'s',fx:c=>{ c.fillStyle='rgba(60,40,90,.26)'; c.fillRect(-60,-60,2040,1220); }},(c,q)=>{ const w=sin(q.t*1.6)*.05; ladenschild(c,1); R.schild(c,'SEE THE MONSTER',620,470,{w:560,h:130,fs:76,rot:.16+w}); line(c,620,535,660,960,18); line(c,620,535,660,960,10,'#a87243'); const x=((q.t*260)%2400)-240; for(let i=0;i<2;i++){ c.save(); c.translate(x-i*420,930-abs(sin(q.t*4+i))*60); c.rotate(q.t*5+i); ink(c,R.rr(-34,-44,68,88,4),'#f3ead2',{lw:5}); c.restore(); } });
sfx('wind_leise','k3:9',.7);
sh('k3:19',{bg:'steg_alt',lit:'mondn',tr:['x',.6],cam:[960,560,1.12,960,560,1.0],ease:'s'},(c,q)=>{ glanzw(c,1300,800,150,9,'240,238,214'); });
bed('nacht_see','k3:19','k5',.5);
// ================================================================ k4
sh('k4',steg({pre:.4,cam:[640,560,1.05,520,480,1.5],ease:'s'}),(c,q)=>{ F(c,'opa',{x:430,y:705,s:1.1,dir:.2,look:[.6,.1],eye:'dot',mouth:'flat',brow:-.4,L:[-52,-170],R:[52,-170]}); });
// ================================================================ k5 die Kiste
sh('k5',{bg:'dachboden',lit:'dachb',tr:['x',.4],cam:[960,560,1.08,960,580,1.2],hud:(c,q)=>tag(c,'YOU, 79',300,180,{k:pop(q.on('k5:1')-.02),fs:100,rot:-.04,tx:q.wx(400),ty:q.wy(380)})},(c,q)=>{ const k=C((q.on('k5:3')+.1)/.5); R.kiste(c,{x:955,y:965,s:1.3,auf:k>0?max(.001,k):0,w:460,h:286,nagel:6},c=>N.dudel(c,0,-272,1.0,{rot:.08})); F(c,'opa',{x:500,y:985,s:1.35,dir:.4,look:[.8,.5],eye:'dot',mouth:'flat',L:[-52,-170],R:[k>0?150:120,k>0?-300:-220]}); if(k>0&&k<1) for(let i=0;i<8;i++){ c.globalAlpha=1-k; ink(c,oval(750+i*60,610-k*90-(i%3)*30,20+k*30,14+k*20,0,.5,2401+i),'#d8c8ac',{lw:4}); } c.globalAlpha=1; });
sfx('nagel_raus','k5:3',.7); sfx('quietsch','k5:4',.7); bed('dachboden_luft','k5','k6',.3);
const imKasten=(c,q,m)=>{ R.kiste(c,{x:960,y:1080,s:2.3,auf:1,w:460,h:180},c=>{ N.dudel(c,-10,-176,1.05,{rot:.08}); }); };
sh('k5:6',{bg:'dachboden',lit:'dachb',cam:[960,560,1.15,960,520,1.35],ease:'s'},(c,q)=>{ imKasten(c,q); const k=back(C((q.on('k5:8')+.12)/.3)); if(k>0) R.maus(c,1010,L(660,486,k),1.5,{hut:1}); R.kiste(c,{x:960,y:1080,s:2.3,auf:0.0001,w:460,h:180}); });
sfx('maus','k5:8',.7);
sh('k5:13',{bg:'dachboden',lit:'dachb',cam:[960,480,1.3,960,470,1.42]},(c,q)=>{ F(c,'opa',{x:960,y:1000,s:1.55,dir:0,look:[0,.6],eye:'dot',mouth:'sad',talk:q.on('k5:14')>-.05&&q.on('k5:16')<.3?1:0,brow:-1,L:[-44,-214],R:[44,-214]}); });
sh('k5:17',{bg:'dachboden',lit:'dachb',cam:[960,640,1.35,960,660,1.5]},(c,q)=>{ const w=q.on('k5:21')>0; if(!w) R.maus(c,960,900,2.2,{hut:1,boese:1}); else { const x=960+q.on('k5:21')*420; R.maus(c,x,900-abs(sin(q.t*11))*24,2.2,{hut:1,boese:1,koffer:1}); } });
sfx('maus','k5:22',.6);
// ================================================================ k6 neun Uhr
sh('k6',steg({tr:['x',.6],cam:[960,540,1.12,960,540,1.2],back:c=>nachts(c,.2)}),(c,q)=>{ uhr(c,960,520,330*pop(q.t+.1,.3),9); });
sfx('glocke9','k6:1',.6); bed('nacht_see','k6','l1',.5);
sh('k6:3',steg({tr:['x',.4],cam:[960,560,1.0,860,540,1.12],ease:'s'}),(c,q)=>{ N.dudel(c,418,520,.95,{teil:1}); F(c,'opa',{x:440,y:705,s:1.15,dir:.3,look:[.7,0],eye:'dot',mouth:'flat',brow:-.4,noarms:1}); N.dudel(c,418,520,.95,{teil:2}); F(c,'opa',{x:440,y:705,s:1.15,onlyarms:1,shadow:0,L:[20,-190],R:[70,-150]}); ink(c,curve([[250,705,1],[330,705,1],[330,650,1],[250,650,1]],true,.1,.4,2411),'#d9b04a',{lw:6}); K.glow(c,290,640,150,'255,210,120',.7); glanzw(c,1300,800,150,9,'240,238,214'); });
sh('k6:13',steg({cam:[440,424,1.5,440,374,1.75],ease:'s'}),(c,q)=>pfeifer(c,'opa',{x:440,y:705,s:1.2,an:1,n:4,nc:'#ffe6a0'}));
// ================================================================ k7 immer noch schrecklich
sh('k7',steg({tr:['push',.16,1],pre:.5,cam:[900,560,1.0,900,560,1.08],shake:4,fx:(c,q)=>{ N.noten(c,790,300,5,{nc:'#ffe6a0'}); for(let i=0;i<3;i++){ const k=C((q.t-.5-i*.3)/.9); if(k<=0||k>=1) continue; c.save(); c.translate(980+i*260,L(-60,820,easeIn(k))); c.rotate(PI+k*3); c.scale(.5,.5); R.ente(c,0,0,1,{wasser:1,zu:1,kopf:'#3a3a44',col:'#4a4a56'}); c.restore(); } }}),(c,q)=>pfeifer(c,'opa',{x:440,y:705,s:1.2,an:1,n:0}));
sfx('moewe_tot','k7:1',.6);
// ================================================================ k8 nichts passiert
sh('k8',steg({tr:['x',.5],pre:.9,cam:[1100,600,1.25,1100,600,1.12],ease:'s'}),(c,q)=>{ glanzw(c,1300,800,150,9,'240,238,214'); });
sh('k8:1',steg({cam:[440,386,1.7,440,344,1.95],ease:'s'}),(c,q)=>{ N.dudel(c,418,520,.95,{teil:1}); F(c,'opa',{x:440,y:705,s:1.2,dir:.35,look:[.8,.1],eye:'dot',mouth:'flat',brow:-.8,noarms:1}); N.dudel(c,418,520,.95,{teil:2}); F(c,'opa',{x:440,y:705,s:1.2,onlyarms:1,shadow:0,L:[20,-190],R:[70,-150]}); });
// ================================================================ k9
sh('k9',steg({tr:['x',.3],cam:[700,508,1.2,740,490,1.26]}),(c,q)=>pfeifer(c,'opa',{x:440,y:705,s:1.2,an:1,n:4,nc:'#ffe6a0'}));
sh('k9:4',steg({tr:['x',.4],cam:[1150,760,1.6,1150,740,1.35],ease:'s',back:c=>shade(c,.6,'2,4,14')}),(c,q)=>{ glanzw(c,1300,800,150,9,'240,238,214'); });
sh('k9:12',steg({tr:['x',.4],cam:[440,352,1.86,440,322,2.1],ease:'s'}),(c,q)=>{ F(c,'opa',{x:440,y:705,s:1.2,dir:.25,look:[.7,.2],eye:'dot',mouth:'sad',brow:-1,L:[-50,-176],R:[54,-176]}); });
sh('k9:19',steg({tr:['x',.6],cam:[900,540,1.0,780,530,1.15],ease:'s',fx:c=>sepia(c,.7)}),(c,q)=>{ N.nessie(c,{x:1230,y:830,s:1.35,h:300,boot:1.1,schal:{},eye:'sad',look:[-.9,0],dir:-.5,mouth:'sad',neig:-60}); const x=L(400,180,q.k); F(c,'bursch',{x,y:705,s:1.15,dir:-.6,look:[-.8,.6],eye:'dot',mouth:'sad',brow:-1,...walk(q.t*4,.55)}); });
sh('k9:27',steg({tr:['x',.6],cam:[960,540,1.15,960,540,1.0],ease:'s'}),(c,q)=>{ F(c,'opa',{x:440,y:705,s:1.05,dir:.2,look:[.6,.3],eye:'dot',mouth:'sad',brow:-1,L:[-50,-176],R:[54,-176]}); glanzw(c,1300,800,150,9,'240,238,214'); });
// ================================================================ k10
sh('k10',steg({tr:['x',.3],cam:[560,500,1.4,550,500,1.5]}),(c,q)=>{ const k=C((q.on('k10:2')+.1)/.35); ink(c,R.rr(560,596,250,110,10),'#6b4431',{lw:7}); for(const X of [572,770]){ ink(c,R.rr(X,590,28,120,4),'#8f6242',{lw:5}); dot(c,X+14,622,4,INK); dot(c,X+14,684,4,INK); } c.save(); c.translate(560,600); c.rotate(-1.5*(1-k)); ink(c,R.rr(0,-28,250,34,10),'#7d5139',{lw:7}); stroke(c,[[92,-28],[96,-50],[154,-50],[158,-28]],9,INK); stroke(c,[[92,-28],[96,-50],[154,-50],[158,-28]],4,'#c9a24a'); c.restore(); if(k>.9) ink(c,R.rr(668,596,34,30,4),'#d9b04a',{lw:5}); F(c,'opa',{x:440,y:705,s:1.15,crouch:44,dir:.4,look:[.7,.8],eye:'dot',mouth:'sad',brow:-1,L:[-40,-150],R:[L(150,200,k),L(-200,-80,k)]}); });
sfx('kasten_zu','k10:2',.8);
sh('k10:5',steg({tr:['x',.35],cam:[900,540,1.05,760,540,1.12],ease:'s'}),(c,q)=>{ const x=L(400,170,smooth(q.k)); F(c,'opa',{x,y:705,s:1.12,dir:-.55,look:[-.7,.7],eye:'dot',mouth:'sad',brow:-1,...walk(q.t*3.8,.45),lean:-.06}); glanzw(c,1300,800,150,9,'240,238,214'); });
sfx('schritte_holz','k10:5',.6);
// ================================================================ k11 Holz auf Holz
sh('k11',{pre:.25,cam:[900,620,1.12,860,640,1.3],ease:'s'},(c,q)=>knockBild(c,q,{b:'k11:6+.40',alt:1}));
sfx('knock','k11:6+.40',1);
sh('k11:7',steg({cam:[250,352,1.85,250,332,2.0],ease:'s'}),(c,q)=>{ F(c,'opa',{x:250,y:705,s:1.2,dir:-.3,look:[-.2,-.1],eye:'wide',mouth:'flat',brow:-.6,L:[-52,-170],R:[52,-170]}); });
sfx('herz','k11:8',.6); sfx('herz','k11:9',.6);
// ================================================================ k12 diesmal drehst du dich um
sh('k12',steg({pre:.6,cam:[250,332,2.0,300,354,1.84],ease:'s'}),(c,q)=>{ const k=smooth(C((q.on('k12:3')+.1)/.8)); F(c,'opa',{x:250,y:705,s:1.2,dir:L(-.3,.55,k),look:[L(-.2,.8,k),L(-.1,-.7,k)],eye:'wide',mouth:k>.7?'o':'flat',brow:-.6,tear:k>.9?.8:0,L:[-52,-170],R:[52,-170]}); });
// ================================================================ k13 sie ist gewachsen
const RIESE=(c,q,o={})=>N.nessie(c,{x:1250,y:1010,s:2.35,h:330,buckel:0,dir:-.4,look:[-.6,.6],eye:'dot',mouth:'smile',neig:-60,ks:1.25,boot:0,schal:{w:58},...o});
sh('k13',steg({bg:'steg_licht',pre:1.9,tr:['x',.4],cam:(k,t)=>[960,L(800,420,smooth(C((t-.5)/2.0))),L(1.7,1.04,smooth(C((t-.5)/2.0)))]}),(c,q)=>{ RIESE(c,q,{y:1100,h:348}); F(c,'opa',{x:330,y:705,s:.8,dir:.5,look:[.8,-.8],eye:'wide',mouth:'o',L:[-52,-170],R:[52,-170]}); });
sfx('chor','k13-1.3',.9);
sh('k13:5',steg({bg:'steg_licht',cam:[960,540,1.0,960,528,1.03],ease:'s'}),(c,q)=>{ RIESE(c,q,{eye:'happy',y:1105,h:346}); F(c,'opa',{x:330,y:705,s:.8,dir:.5,look:[.8,-.8],eye:'dot',mouth:'smile',tear:1,L:[-52,-170],R:[52,-170]}); });
// ================================================================ k14 das Boot
sh('k14',steg({bg:'steg_licht',pre:.4,tr:['x',.35],cam:[1130,560,1.12,1130,400,1.36],ease:'s'}),(c,q)=>{ RIESE(c,q,{y:1290,boot:.62,eye:q.on('k14:5')>0?'happy':'dot'}); });
sfx('glanz','k14:5',.7);
// ================================================================ l1 zusammen
sh('l1',steg({bg:'steg_licht',pre:.6,tr:['x',.4],cam:[440,470,1.4,500,470,1.3]}),(c,q)=>pfeifer(c,'opa',{x:440,y:705,s:1.2,an:q.on('l1:2')>-.2,n:4,nc:'#ffe6a0'}));
sh('l1:3',{bg:'v_singen2',tr:['x',.5],cam:[700,560,1.35,960,540,1.02],ease:'s',fx:(c,q)=>N.noten(c,960,330,7,{nc:'#ffe6a0'})},()=>{});
sfx('sing_nessie','l1:12',.9);
sh('l1:11',steg({bg:'steg_licht',tr:['push',.18,1],cam:[1000,540,1.0,1000,525,1.04],shake:3,fx:(c,q)=>K.glow(c,960,500,900,'255,226,150',.22)}),(c,q)=>{ RIESE(c,q,{boot:.62,y:1115,h:292,eye:'closed',mouth:'sing',tilt:sin(q.t*6)*.07}); pfeifer(c,'opa',{x:360,y:705,s:.95,an:1,n:5,nc:'#ffe6a0'}); });
// ================================================================ l2 NOT AGAIN
const LICHT=[[1754,585,1803,646],[929,537,947,561],[1485,543,1532,598],[1148,533,1169,564],[1403,541,1420,573],[1680,402,1709,461],[1213,534,1233,563],[1041,536,1058,563],[1893,595,1914,653],[1333,480,1348,504],[1496,449,1524,486],[1093,535,1108,559],[1634,559,1671,646],[1267,535,1287,561],[932,490,945,516],[1152,481,1164,503],[1455,328,1472,375]];
sh('l2',{bg:'dorf_nacht',tr:['x',.45],cam:[960,560,1.12,960,560,1.02],ease:'s',fx:(c,q)=>{ N.noten(c,1300,330,5,{nc:'#dfe8ff'}); LICHT.forEach(([x,y,X,Y],i)=>{ const k=C((q.on('l2:9')-i*.13)/.1); if(k<=0) return; const mx=(x+X)/2,my=(y+Y)/2; c.fillStyle=`rgba(255,216,118,${k})`; c.fillRect(x,y,X-x,Y-y); c.strokeStyle=`rgba(50,30,20,${.85*k})`; c.lineWidth=2.4; c.beginPath(); c.moveTo(mx,y); c.lineTo(mx,Y); c.moveTo(x,my); c.lineTo(X,my); c.stroke(); K.glow(c,mx,my,(X-x)*3.4,'255,206,110',.55*k); }); }},()=>{});
for(let i=0;i<6;i++) sfx('schalter','l2:9+'+(i*.34).toFixed(2),.5);
sh('l2:15',{bg:'dorf_nacht',tr:['push',.16,1],cam:[960,540,1.02,960,520,1.16],back:c=>shade(c,.35,'14,18,40'),shake:(t,on)=>on('l2:22')>0?5:0,hud:(c,q)=>{ const k=pop(q.on('l2:22')-.04,.16); if(k>0) txt(c,'NOT AGAIN!',960,210,230,{k,rot:-.04,col:'#ff6a4d'}); }},(c,q)=>{ const k=C((q.on('l2:17')+.1)/.25), z=q.on('l2:22')>-.1; ink(c,R.rr(560,300,800,860,8),'#ffdf9a',{lw:16,line:'#5a3a2a'}); if(k>=.5) F(c,'mayorn',{x:960,y:1180,s:1.75,dir:0,look:[0,0],eye:z?'wide':'half',mouth:z?'shout':'flat',brow:1,L:z?[-128,-352]:[-62,-190],R:z?[128,-352]:[62,-190],shadow:0,lean:z?sin(q.t*20)*.01:0}); for(const s of [-1,1]){ const w=400*cos(k*1.35); ink(c,poly([960+s*400,300],[960+s*(400-w),300-k*26],[960+s*(400-w),1160+k*26],[960+s*400,1160]),'#7a4f34',{lw:9}); } });
sfx('fenster_auf','l2:17',.8); sfx('ruf','l2:22',.9);
// ================================================================ l3 am Morgen
sh('l3',{bg:'strand_morgen',lit:'morgen',tr:['x',.7],pre:.6,cam:[960,540,1.12,960,540,1.02],ease:'s'},(c,q)=>{ F(c,'opa',{x:560,y:900,s:.85,dir:.4,look:[.8,-.1],eye:'dot',mouth:'smile',L:[-52,-170],R:[52,-170]}); });
bed('see_ufer','l3','l5>8',.55); sfx('moewe','l3:1',.4);
sh('l3:9',{bg:'strand_morgen',lit:'morgen',tr:['x',.4],cam:[900,600,1.2,1000,640,1.35],ease:'s'},(c,q)=>{ const x=L(420,760,smooth(q.k)); N.ei(c,1290,880,1.05,{schal:{w:62}}); steine(c,[[1130,930,100],[1430,935,110],[1290,975,110]],'#6f6a66'); F(c,'opa',{x,y:940,s:1.2,dir:.45,look:[.9,.4],eye:'wide',mouth:'o',...walk(q.t*4,.5)}); });
sh('l3:16',{bg:'v_ei2',tr:['x',.5],cam:[960,560,1.02,960,560,1.4],ease:'s'},()=>{});
sfx('glanz','l3:18',.6); sfx('herz','l3:22',.5);
// ================================================================ l4
sh('l4',{bg:'strand_morgen',lit:'morgen',tr:['x',.4],cam:[960,560,1.2,960,540,1.32]},(c,q)=>{ const z=q.on('l4:3')>-.1; F(c,'opa',{x:820,y:985,s:1.35,dir:.3,look:z?[.4,-.6]:[.8,.6],eye:z?'closed':'dot',mouth:z?'teeth':'flat',brow:z?.6:0,lean:.10,R:[60,-190],L:z?[-96,-196]:[-52,-170]}); N.ei(c,1250,890,1.15,{schal:{w:62}}); steine(c,[[1100,935,100],[1400,940,110]],'#6f6a66'); });
sfx('knacks','l4:4',.7);
sh('l4:5',{bg:'strand_morgen',lit:'morgen',cam:[960,470,1.35,960,455,1.6],ease:'s'},(c,q)=>{ const z=q.on('l4:10')>.1; F(c,'opa',{x:960,y:1000,s:1.5,dir:0,look:z?[.5,.8]:[0,0],eye:'dot',mouth:z?'smile':'flat',brow:z?-.3:.4,L:[-46,-200],R:[46,-200]}); });
// ================================================================ l5 der Dudelsack
sh('l5',{bg:'strand_morgen',lit:'morgen',pre:.4,tr:['x',.35],cam:[960,560,1.15,960,540,1.25],ease:'s'},(c,q)=>{ const k=q.on('l5:4'); if(k<.15){ N.dudel(c,900,L(860,640,smooth(C((q.on('l5:1')+.1)/.5))),1.2,{teil:1}); F(c,'opa',{x:900,y:985,s:1.4,dir:.2,look:[.5,.5],eye:'dot',mouth:'smile',noarms:1}); N.dudel(c,880,L(860,690,smooth(C((q.on('l5:1')+.1)/.5))),1.2,{teil:2}); F(c,'opa',{x:900,y:985,s:1.4,onlyarms:1,shadow:0,L:[10,-190],R:[70,-160]}); } else pfeifer(c,'opa',{x:900,y:985,s:1.4,an:0}); N.ei(c,1330,890,1.15,{schal:{w:62}}); steine(c,[[1180,935,100],[1480,940,110]]); });
sh('l5>.55',{bg:'strand_morgen',lit:'morgen',cam:[1000,560,1.12,1140,640,1.7],ease:'s',fx:(c,q)=>K.rays(c,1330,800,16,`rgba(255,236,150,${.22*C(q.t-1.4)})`,q.t*.15)},(c,q)=>{ pfeifer(c,'opa',{x:760,y:985,s:1.35,an:1,n:5}); N.ei(c,1330,890,1.25,{schal:{w:62},riss:C((q.t-1.1)/.6),wackel:q.t>.9?1.2:0}); steine(c,[[1170,940,100],[1490,945,110]],'#6f6a66'); });
sfx('dudel_quak','l5>.6',.9); sfx('ei_riss','l5>1.75',1);
// ---- Album und Frage
sh('l5>3.3',{bg:'album',bgs:['v_familie'],tr:['page',.6],cam:[960,540,1.0,960,530,1.05],ohneText:1,back:(c,q)=>album(c,q,'v_familie',{y:452,w:1300,label:'No. 2: Agnes',fs:78})},()=>{});
sh('l5>6.3',{bg:'album',tr:['page',.5],cam:[960,540,1.05,960,530,1.1],ohneText:1,back:(c,q)=>{ rahmen(c,960,400,900,520,-.02,(c,w,h)=>{ c.fillStyle='#1c3038'; c.fillRect(-w/2,-h/2,w,h); K.glow(c,0,40,380,'90,190,170',.4); txt(c,'?',0,14,420,{k:pop(q.t-.45,.4),col:'#ffd93b',lw:46}); },{label:''}); },hud:(c,q)=>{ txt(c,'WHO SHOULD JOIN',960,800,118,{k:pop(q.t-.8),col:'#fff'}); txt(c,'THE FAMILY NEXT?',960,930,138,{k:pop(q.t-1.05)}); }},()=>{});
sh('l5>9.5',{tr:['x',.35],cam:[960,530,1.12,960,530,1.0],ease:'s',ohneText:1,fadeOut:.7,back:(c,q)=>buch(c,q,1)},()=>{});
sfx('blatt','l5>3.3',.7); sfx('kamera','l5>3.7',.5); sfx('blatt','l5>6.3',.7); sfx('plopp','l5>6.8',.6); sfx('buch_zu','l5>9.5',.9);
