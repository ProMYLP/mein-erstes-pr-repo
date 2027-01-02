// Film 7, Kapitel n bis p: der Mann mit dem Sack, im Sack, der Knoten
import {P,Y,K,D,O,Z,sh,sfx,bed,F,Hd,katze,fig,oma,kid,du,hinter,lauer,flaeche,wandR,mann,sack,sackauf,gurke,tasche,buchzu,notiz,floete,notenflug,schuhe,schuheO,augen,regelK,duft,handt,knoten,schlinge,goldknopf,knopflicht,sofa,omaS,deckeS,karo,bettN,zelt,kellert,KT_,tischT,sackkinder,loeffel,tuer,fenster,nebel,lampeK,dunkel,spotl,sag,jahr,rahmen,herzen,uhr,arm,denk,stern,klopfer,walk,idle,bgdraw,cover,sepia,mit,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_w.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const RR=(x,y,w,h,r=8)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
const NACHT=c=>{ c.fillStyle='rgba(4,6,26,.34)'; c.fillRect(-20,-20,1960,1120); };
const KA=o=>({bg:'kueche',lit:'angstk',back:NACHT,...o}), KW=o=>({bg:'kueche',lit:'abendk',...o}), SA=o=>({bg:'sack',lit:'sackn',...o});
const OA=(c,o={},d={})=>omaS(c,{mouth:'wavy',eye:'wide',brow:-1,look:[-.7,-.2],dir:-.25,...o},{x:1340,...d});
const MA=(c,o={})=>mann(c,{x:760,y:985,s:1.5,dir:0,look:[0,.2],L:[-66,-300],R:[60,-186],...o});
const SOCK=(o={})=>({k:'kidrb',...o});
// ================================================================ n  Der Mann mit dem Sack
sh('n1',{bg:'v_mann',cam:[960,560,1.35,960,540,1.02],ease:'o',shake:1.5,pre:1.3,tr:['x',.3]},(c,q)=>{ });
sfx('tuer_knarz','n1-1.5',.75); bed('dunkelbrumm','n1-1.2','n6',.6); sfx('streich_tief','n1:5',.8);
sh('n1:5-.03',KA({cam:[720,560,1.15,740,520,1.25],ease:'s'}),(c,q)=>{ kellert(c,1); const k=smooth(C((q.t-.9)/1.1)); MA(c,{x:L(660,740,k),y:L(800,975,k),s:L(1.2,1.5,k),lean:L(.5,.0,k),tilt:L(.35,.0,k),dir:.2,look:[.2,.2]}); });
sfx('diele','n1:9',.9); sfx('diele','n1:12',.8);
sh('n1:14-.03',KA({cam:[760,760,1.5,760,480,1.6],ease:'s'}),(c,q)=>{ kellert(c,1); MA(c,{x:760,s:1.6,look:[.1,.3]}); });
sh('n1:20-.03',KA({cam:[620,560,1.7,600,600,1.95],ease:'s'}),(c,q)=>{ kellert(c,1); MA(c,{x:760,s:1.6,so:{wackel:q.on('n1:26')>0?2.4:.5}}); });
sfx('streich_gruselig','n1:20',.6); sfx('stoff','n1:26',.6); sfx('ping_traurig','n1:26+.1',.4);
// ---- n2 alle Regeln
const DUV=(c,o={})=>du(c,{x:1130,y:1000,s:1.12,dir:-.45,look:[-.6,-.4],brow:-.5,eye:'wide',...o});
const FAIL=(nr,t)=>(c,q)=>regelK(c,nr,t,C(q.t/.16),{x:1380,y:250,s:.66,fs:56,haken:0,falsch:1}); const KREUZ=(c,q)=>{ K.cross(c,1640,330,1.7,C((q.t-.34)/.2)); };
const HUDK=(nr,t)=>(c,q)=>{ FAIL(nr,t)(c,q); KREUZ(c,q); };
sh('n2',KA({cam:[960,560,1.05,960,560,1.1]}),(c,q)=>{ kellert(c,1); MA(c,{x:640,look:[.4,.4]}); OA(c,{},{x:1560}); du(c,{x:1080,y:1000,s:1.0,dir:-.4,look:[-.6,-.6],mouth:'wavy',eye:'wide',brow:-.8,shiver:1,L:[-60,-190],R:[60,-190]}); });
sh('n2:6-.03',KA({cam:[960,600,1.2,960,600,1.26],hud:HUDK(7,'BOW LOWER.')}),(c,q)=>{ kellert(c,1); MA(c,{x:640,look:[.3,-.3]}); const b=1.1*smooth(C(q.t/.2)); DUV(c,{lean:-b,tilt:-b*.4,mouth:'flat',L:[-60,-150],R:[30,-180]}); });
sh('n2:8-.03',KA({cam:[960,560,1.35,960,560,1.4],hud:HUDK(12,'HOLD YOUR BREATH.')}),(c,q)=>{ kellert(c,1); MA(c,{x:640,look:[.3,-.3]}); DUV(c,{mouth:'none',cold:.9,front:(c,{hd})=>{ for(const s of [-1,1]) ink(c,oval(hd[0]+s*52,hd[1]+34,34,30,0,.5,8023+s),'#f0a8a0',{lw:4.6,sh:.06}); }}); });
sh('n2:12-.03',KA({cam:[960,560,1.2,960,560,1.26],hud:HUDK(54,'SHOW HIM GOLD.')}),(c,q)=>{ kellert(c,1); MA(c,{x:640,look:[.3,-.4]}); DUV(c,{mouth:'teeth',L:[-96,-292],R:[96,-292],glanz:1}); knopflicht(c,1155,1000-254*1.12,300,.7); });
sh('n2:16-.03',KA({cam:[960,560,1.05,960,560,1.1],shake:2,hud:HUDK(38,'PLAY THE RECORDER.')}),(c,q)=>{ kellert(c,1); MA(c,{x:600,look:[.3,-.5]}); DUV(c,{x:1160,eye:'closed',mouth:'none',L:[-6,-262],R:[20,-222],bl:-1,br:1,tilt:sin(q.t*9)*.08,front:(c,{hd})=>mit(c,hd[0]-6,hd[1]+118,.92,0,c=>floete(c,0,0,1,0))}); notenflug(c,980,640,q.t+1,{schief:1,s:1.6,n:6,w:-2.7}); });
bed('floete_schief','n2:16','n2:20',.7);
sh('n2:20-.03',KA({cam:[960,540,1.2,960,530,1.3],hud:(c,q)=>{ txt(c,'SIT?',1330,240,230,{k:pop(q.on('n2:23')-.05),rot:.05}); }}),(c,q)=>{ kellert(c,1); MA(c,{x:640,look:[.3,-.4]}); DUV(c,{mouth:q.on('n2:23')>0?'shout':'wavy',R:[60,-190],L:q.on('n2:23')>0?[-126,-316]:[-60,-190],shiver:1}); });
for(const a of ['n2:6','n2:8','n2:12','n2:16']) sfx('buzzer',a+'+.34',.4);
// ---- n3, n4 er schaut dich nicht einmal an
sh('n3',KA({cam:[760,360,1.6,760,340,1.85],ease:'s'}),(c,q)=>{ kellert(c,1); MA(c,{x:760,s:1.5,look:[.75,-.05]}); });
sfx('streich_leise','n3',.5);
sh('n4',KA({cam:[780,360,1.8,800,330,2.1],ease:'s'}),(c,q)=>{ kellert(c,1); const g=q.on('n4:2'), h=q.on('n4:6'); MA(c,{x:760,s:1.5,look:[.4,-.5],tilt:-.2*smooth(C(g/.4)),riecht:h>-.1?1:0}); if(h>-.1) duft(c,[[1400,560],[1180,480],[1010,470],[880,390]],q.T,{n:4,col:'#a8e07a',lw:11,a:C((h+.1)*3)}); });
sfx('riechen','n4:6',.9);
sh('n4:7-.03',KA({cam:[1120,840,1.7,1100,850,1.85]}),(c,q)=>{ const z=noise(q.T*34,2)*9; F(c,'kidr',{x:1180+z,y:1010,s:1.5,mouth:'wavy',kl:.6,kr:-.6,fl:[-20+noise(q.T*40,5)*8,0],fr:[20+noise(q.T*40,7)*8,0],L:[-60,-190],R:[60,-190]}); tischT(c,900,1010,1); });
bed('tassen','n4:7','n5>0',.7);
// ---- n5 er geht an dir vorbei
sh('n5',KA({cam:[1000,560,1.05,1060,560,1.12]}),(c,q)=>{ kellert(c,1); const x=L(560,1330,C(q.t/(q.d*1.05))), p=q.t*4.2; OA(c,{},{x:1640}); du(c,{x:1010,y:985,s:1.0,dir:x>1010?.4:-.4,look:[x>1010?.7:-.7,-.7],mouth:'wavy',eye:'wide',brow:-.9}); MA(c,{x,y:1010,s:1.5,...walk(p,.8),dir:.5,look:[.7,.2],L:[-66,-300]}); });
bed('schritte_schwer','n5','n5>.1',.8);
// ---- n6 da bist du ja
sh('n6',KA({cam:[1080,520,1.25,1100,500,1.45],ease:'s'}),(c,q)=>{ omaS(c,{mouth:'wavy',eye:'wide',brow:-1,look:[-.6,-.6],dir:-.3,cold:.3},{x:1330}); MA(c,{x:830,s:1.5,dir:.5,look:[.7,.7],lean:.42,tilt:.18,mouth:'smirk',L:[-66,-300],R:[70,-150]}); });
sfx('streich_lang','n6',.7);
sh('n6:3-.03',KA({cam:[1240,590,1.85,1240,590,2.1]}),(c,q)=>{ omaS(c,{mouth:'none',eye:'wide',brow:-1,look:[-.7,-.5],dir:-.2,tear:1,noblink:1,cold:.4},{x:1330}); });
sfx('herzschlag','n6:4',.7); sfx('herzschlag','n6:7',.8);
// ---- n7 du warst es nie
sh('n7',KA({cam:[960,470,1.6,960,455,1.8]}),(c,q)=>{ du(c,{x:960,y:1040,s:1.4,mouth:q.on('n7:4')>0?'o':'flat',eye:'wide',brow:-.4,look:[.6,0]}); });
sfx('streich_leise','n7:2',.4);
const RUECK=(a,o)=>({...o,tr:['x',.2]});
sh('n7:8-.03',{bg:'haus_nacht',lit:'nachtb',cam:[985,520,2.6,985,540,2.2],tr:['x',.25]},(c,q)=>{ for(const [x,y] of [[868,596],[1100,596],[985,436]]) K.glow(c,x,y,110,'255,220,110',.7); });
bed('spieluhr','n7:8','n8',.35);
sh('n7:20-.03',{bg:'veranda',lit:'dunk',cam:[1370,520,1.5,1380,510,1.65],back:NACHT,tr:['x',.2]},(c,q)=>{ fenster(c,1383,560,300,440,c=>{ c.fillStyle='#ffd98a'; c.fillRect(1100,300,600,600); F(c,'oma',{x:1383,y:1010,s:1.16,mouth:'wavy',brow:-1,eye:'wide',look:[-.8,.1],shadow:0,L:[-34,-262],R:[34,-262]}); },{vcol:'#c8323c',auf:.7}); K.moon(c,300,180,70); });
sfx('uhr','n7:22',.4);
sh('n7:25-.03',{bg:'zimmer',lit:'mondn',cam:[1200,600,1.25,1180,590,1.35],tr:['x',.2]},(c,q)=>{ Hd(c,'kidp',1620,612,.86,{eye:'closed',mouth:q.on('n7:26')>0&&q.on('n7:26')<.3?'yuck':'open',tilt:.12}); cover(c,'zimmer',[1100,740],[1300,660],[1500,676],[1690,690],[1730,1000],[1100,1040]); oma(c,{x:1010,y:1010,s:1.16,dir:.3,look:[.7,.2],mouth:'wavy',brow:-1,eye:'wide',lo:0,L:[-34,-262],R:[34,-262]}); });
sfx('husten','n7:26',.4);
sh('n7:30-.03',{bg:'kueche',lit:'dunk',back:NACHT,cam:[960,600,1.05,960,620,1.2],tr:['x',.2]},(c,q)=>{ mit(c,1130,930,1,-PI/2+.10,c=>oma(c,{x:0,y:0,s:1.24,lo:0,shadow:0,mouth:'sad',brow:-1,eye:'wide',look:[.8,-.2],dir:.2,L:[-90,-160],R:[190,-330],noblink:1,tear:1})); shd(c,860,962,430,20,.3); tuer(c,380,790,230,470,1,c=>{ c.fillStyle='#0f1a3c'; c.fillRect(200,200,400,700); K.moon(c,410,400,34); },{col:'#8a3a30',nr:''}); });
sfx('tuer_zu','n7:33',.5);
// ---- n8 durch alle Baeume
sh('n8',{bg:'haus_nacht',lit:'nachtb',cam:[985,620,1.7,960,540,1.0],ease:'s',tr:['x',.2]},(c,q)=>{ K.glow(c,985,600,160,'255,220,110',.7); const k=C(q.t/1.3); duft(c,[[985,570],[L(985,860,k),470],[L(985,620,k),L(570,420,k)],[L(985,300,k),L(570,330,k)],[L(985,40,k),L(570,300,k)]],q.T,{n:5,d:46,col:'#a8e07a',lw:13}); duft(c,[[985,570],[L(985,1120,k),460],[L(985,1360,k),L(570,400,k)],[L(985,1640,k),L(570,320,k)],[L(985,1900,k),L(570,280,k)]],q.T+2,{n:5,d:46,col:'#a8e07a',lw:13}); });
sfx('wind_leise1','n8',.4);
sh('n8:5-.03',{bg:'waldweg',lit:'waldd',back:c=>{ c.fillStyle='rgba(4,6,28,.4)'; c.fillRect(-20,-20,1960,1120); },cam:[960,430,1.5,970,400,1.8]},(c,q)=>{ mann(c,{x:960,y:1150,s:1.7,dir:-.2,look:[-.4,-.3],riecht:1,tilt:-.1}); duft(c,[[-60,620],[260,520],[560,600],[850,470]],q.T,{n:5,col:'#a8e07a',lw:13}); });
sfx('riechen','n8:5+.2',.5);
// ---- n9 es war immer sie
sh('n9',KA({cam:[1180,520,1.4,1200,470,1.9],ease:'s',tr:['x',.25]}),(c,q)=>{ omaS(c,{mouth:'sad',eye:'wide',brow:-1,look:[-.5,.2],dir:-.2,tear:1,L:[-34,-240],R:[34,-240]},{x:1330}); duft(c,[[1200,420],[1080,340],[960,380],[820,300]],q.T,{n:4,col:'#a8e07a',lw:12,a:.7}); });
sfx('klavier_ton','n9',.5); sfx('klavier_ton','n9:3',.5);
// ---- n10 du bist nie herausgekommen
sh('n10',KA({cam:[830,400,1.7,850,380,1.9]}),(c,q)=>{ MA(c,{x:800,s:1.5,dir:.4,look:[.7,.5],lean:.24,tilt:.12,mouth:'smirk'}); });
sfx('streich_tief','n10',.6);
sh('n10:4-.03',KA({cam:[1250,520,1.6,1250,480,2.0],ease:'s'}),(c,q)=>{ const g=q.on('n10:9'), k=smooth(C((g+.2)/.7)); omaS(c,{mouth:'none',eye:'wide',brow:-1,look:[-.7,-.4],dir:-.25,noblink:1},{x:1330}); if(k>0){ c.save(); c.globalAlpha=k; omaS(c,{mouth:'wavy',eye:'wide',brow:-1,look:[-.7,-.4],noblink:1},{x:1330,k:'rose',fuss:1}); c.restore(); } });
sfx('klavier_ton','n10:10',.5); sfx('regen_klein','n10:9',.5);
sh('n10:14-.03',KA({cam:[850,380,2.1,870,360,2.5]}),(c,q)=>{ MA(c,{x:800,s:1.5,dir:.4,look:[.7,.5],lean:.24,tilt:.12,mouth:'grin',lid:.4}); });
sfx('glocke_tief','n10:15',.5);
// ---- n11 er oeffnet den Sack
sh('n11',KA({cam:[960,560,1.1,900,640,1.35],ease:'s',shake:2}),(c,q)=>{ const g=q.on('n11:2'); omaS(c,{mouth:'wavy',eye:'wide',brow:-1,look:[-.8,.2],dir:-.4},{x:1470}); mann(c,{x:700,y:985,s:1.5,sack:0,dir:.3,look:[.4,.7],lean:.2,L:[40,-160],R:[140,-160]}); sackauf(c,900,1010,.94,{b:.3+.8*back(C((g+.1)/.4))},c=>{ K.glow(c,0,-330,220,'150,90,220',.5); }); });
sfx('stoff_riss','n11:2',.7); bed('sack_wind','n11:2','o5',.6);
// ================================================================ o  In den Sack
sh('o1',KA({cam:[1000,600,1.25,960,620,1.4],ease:'s'}),(c,q)=>{ sackauf(c,760,1020,1.0,{},c=>{ K.glow(c,0,-330,220,'150,90,220',.5); augen(c,-40,-344,.8,{col:'#d8c8ff',sd:4}); }); du(c,{x:1180,y:1000,s:1.16,dir:-.35,look:[-.6,.4],mouth:'flat',brow:-.8,eye:'wide'}); });
sfx('streich_leise','o1',.4);
sh('o1:8-.03',KA({cam:[1180,460,1.5,1180,450,1.65],lit:'dunk'}),(c,q)=>{ du(c,{x:1180,y:1010,s:1.3,dir:-.15,look:[-.2,-.6],mouth:'flat',brow:-.7}); denk(c,760,300,460,320,c=>{ flaeche(c,'#93a2ba','#6f7f98'); schuheO(c,0,30,.9,-PI/2,{col:'#c84a50'}); txt(c,'WALL',0,-120,54,{col:'#e8eefa',ol:'#34425e'}); },{k:pop(q.t-.1)}); });
sfx('klavier_ton','o1:10',.5); sfx('ping_traurig','o1:14',.4);
sh('o2',KA({cam:[960,470,1.7,960,455,1.95],lit:'dunk',shake:2}),(c,q)=>{ const z=noise(q.T*30,2)*4; du(c,{x:960+z,y:1040,s:1.4,mouth:'wavy',eye:'wide',brow:-1,look:[-.2,.2],cold:.7,sweat:1}); });
bed('herz','o2','o3',.8);
sh('o2:9-.03',KA({cam:[960,470,2.0,960,440,2.5],ease:'s',lit:'dunk'}),(c,q)=>{ const k=smooth(C(q.on('o2:11')/.3)); du(c,{x:960,y:1040,s:1.4,mouth:'flat',eye:k>.5?'dot':'closed',brow:L(-.8,.7,k),look:[-.1,0],glanz:.6}); });
sfx('tusch_klein','o2:11',.5);
// ---- o3 Schuhe aus
sh('o3',KA({cam:[960,760,1.25,1000,790,1.4]}),(c,q)=>{ const g=q.on('o3:5'); omaS(c,{mouth:'o',eye:'wide',brow:-.9,look:[-.5,.6],dir:-.3},{x:1360,s:1.06}); const u=C(q.t/.5); if(g<-.1){ du(c,{x:900,y:1000,s:1.12,k:'kidrb',lean:.35,look:[.2,.9],mouth:'flat',brow:.3,L:[-40,-120],R:[80,-110],fr:[40,-14-24*u]}); schuhe(c,1010,1010-90*sin(u*PI*.5)*(1-u*.0),.62,{f:1,col:'#8a2a2a'}); } else { du(c,{x:900,y:1000,s:1.12,k:'kidrb',dir:.3,lean:.5,look:[.6,.9],mouth:'flat',brow:.3,L:[60,-120],R:[150,-110]}); schuhe(c,1100,1012,.66,{f:-1,col:'#8a2a2a'}); } });
sfx('schuh','o3:3',.5); sfx('schuh','o3:7',.6);
sh('o3:11-.03',{bg:null,back:c=>{ c.fillStyle='#8a5a3c'; c.fillRect(-20,-20,1960,1120); for(let i=0;i<9;i++) line(c,-20,i*130+20,1940,i*130+20,7,'rgba(50,24,14,.6)'); for(const [x,y] of [[300,20],[900,150],[1500,280],[500,410],[1200,540],[250,670],[1650,800],[800,930]]) line(c,x,y,x,y+130,6,'rgba(50,24,14,.5)'); },lit:'abendk',cam:[960,540,1.0,950,540,1.02]},(c,q)=>{ const k=back(C((q.t-.15)/.4)); ink(c,RR(-60,190,250,700),'#7d4a30',{lw:12}); ink(c,RR(-20,250,170,250),'#8f5738',{lw:7}); ink(c,RR(-20,580,170,250),'#8f5738',{lw:7}); dot(c,150,545,22,INK); dot(c,150,545,14,'#e0b84a'); txt(c,'DOOR',138,130,76,{col:'#fff6df'}); karo(c,RR(1400,120,700,860,40),{x0:1300,x1:2200,y0:0,y1:1200,g:90,lw:12}); schuheO(c,1080,560,1.65,L(-2.5,-PI/2,k),{col:'#8a2a2a'}); K.arrow(c,900,560,330,560,C((q.on('o3:14'))/.3),'#ffd21f',30,.02); });
sfx('klick','o3:14',.5);
sh('o3:15-.03',KA({cam:[900,560,1.15,880,600,1.4],ease:'s',shake:(t,on)=>on('o3:20')>.2?3:0}),(c,q)=>{ const g=q.on('o3:18'), u=C((g+.1)/.75), k=u*u; omaS(c,{mouth:'shout',eye:'wide',brow:-1,look:[-.7,.2],dir:-.4,L:[-190,-300]},{x:1470}); mann(c,{x:560,y:985,s:1.5,sack:0,dir:.3,look:[.5,.7],mouth:'flat',L:[60,-160],R:[190,-170]}); sackauf(c,880,1010,1.0,{},c=>{ if(u<1) du(c,{x:0,y:L(-330,230,k)-(1-u)*60,s:.92,k:'kidrb',shadow:0,mouth:'flat',brow:.4,look:[0,.6],L:[-86,-330],R:[86,-330]}); K.glow(c,0,-330,200,'150,90,220',.4); }); });
sfx('schwung','o3:18',.6); sfx('stoff','o3:20',.7);
// ---- o4 ganz allein
sh('o4',KA({cam:[640,340,1.7,650,320,1.95]}),(c,q)=>{ mann(c,{x:640,y:985,s:1.5,sack:0,dir:.2,look:[.4,.8],mouth:'o',brow:-.7,lid:0,browUp:6,L:[60,-160],R:[120,-170]}); txt(c,'?',980,260,170,{k:pop(q.on('o4:1')),col:'#fff6df',rot:.1}); });
sfx('ping_traurig','o4:1',.4);
sh('o4:2-.03',KA({cam:[900,620,1.15,880,640,1.25],hud:(c,q)=>txt(c,'1,000 YEARS:\n0 PEOPLE',1370,190,110,{k:pop(q.on('o4:5')),col:'#fff6df'})}),(c,q)=>{ mann(c,{x:560,y:985,s:1.5,sack:0,dir:.3,look:[.6,.9],mouth:'flat',L:[60,-160],R:[190,-170],lean:.12}); sackauf(c,880,1010,1.0,{},c=>K.glow(c,0,-330,200,'150,90,220',.4)); omaS(c,{mouth:'o',eye:'wide',brow:-1,look:[-.7,.2],dir:-.4},{x:1470}); });
sfx('hm_tief','o4:3',.4);
// ---- o5 im Dunkeln
sh('o5',SA({pre:1.2,cam:[960,560,1.35,960,560,1.0],ease:'o',tr:['iris',.5],lit:'sackd',back:c=>{ c.fillStyle='rgba(2,0,8,.45)'; c.fillRect(-20,-20,1960,1120); }}),(c,q)=>{ const k=C((q.t+.1)/.6); du(c,{x:960,y:L(400,960,k*k),s:.9,k:'kidrb',mouth:'o',eye:'wide',brow:-.7,look:[sin(q.t*3)*.6,-.2],glanz:.15,L:k<1?[-110,-330]:[-60,-190],R:k<1?[110,-330]:[60,-190],shadow:k>=1?1:0}); });
sfx('poltern','o5-.6',.5); bed('sack_wind','o5','p1',.35); sfx('streich_tief','o5:1',.5);
sh('o5:3-.03',{bg:null,back:c=>flaeche(c,'#08060e','#040308'),cam:[960,540,1.0,960,540,1.1]},(c,q)=>{ augen(c,960,520,1.9,{col:'#fffdf6',gross:1,sd:3,lx:sin(q.t*2.4)*.8}); });
sh('o5:10-.03',{bg:null,back:c=>flaeche(c,'#0c0914','#060409'),cam:[960,560,1.0,960,560,1.14]},(c,q)=>{ const q2=rng(8); for(let i=0;i<34;i++){ const row=floor(i/9), x=140+(i%9)*206+(row%2)*90+q2()*40, y=300+row*190+q2()*40, k=C((q.t-q2()*.9)/.3); if(k>0) mit(c,x,y,.62+row*.14,0,c=>{ ink(c,curve([[-62,150,1],[-66,40],[0,-50],[66,40],[62,150,1]],true,.7,.6,8401+i),'#15101f',{lw:4,line:'#2a2238',sh:0}); augen(c,0,-4,.62*k,{col:'#cfc4e8',sd:i*1.3,ly:.6}); }); } });
sfx('fluester','o5:12',.4); bed('atem_viele','o5:10','o6',.5); sfx('streich_leise','o5:17',.5);
// ---- o6 Abwasch im Dunkeln
sh('o6',{bg:null,back:c=>flaeche(c,'#08060e','#040308'),cam:[960,560,1.05,960,540,1.2],hud:(c,q)=>regelK(c,31,'WASH THE DISHES\nIN THE DARK.',C((q.on('o6:2'))/.25),{x:960,y:220,s:.86,haken:C(q.on('o6:9')/.25)})},(c,q)=>{ const g=q.on('o6:8'); augen(c,960,640,2.0,{col:'#fffdf6',sd:3,lx:0,boese:g>0?0:0}); if(g>0) stroke(c,[[880,760],[960,800],[1040,760]],11,'#fffdf6',.7,.3,8411); });
sfx('ding','o6:9',.5);
// ---- o7 kleine Haende
sh('o7',SA({lit:'sackd',cam:[960,560,1.1,960,560,1.2],back:c=>{ c.fillStyle='rgba(2,0,8,.5)'; c.fillRect(-20,-20,1960,1120); }}),(c,q)=>{ du(c,{x:L(860,1000,C(q.t/2)),y:980,s:1.1,k:'kidrb',geh:q.t*5.5,dir:.3,eye:'wide',look:[.6,0],mouth:'flat',brow:.2,L:[-150,-262+sin(q.t*3)*12],R:[156,-262+sin(q.t*3+1)*12],glanz:.2}); });
bed('schritte_dumpf','o7','o7:10',.5);
sh('o7:10-.03',{bg:null,back:c=>flaeche(c,'#1a1226','#0c0812'),cam:[960,560,1.2,960,560,1.45],ease:'s'},(c,q)=>{ const g=q.on('o7:13'), k=smooth(C((g+.15)/.4)); K.glow(c,960,560,460,'255,214,120',.16+.12*k); Z.handK(c,690,880,1.3,'#f9d8b8',{rot:.95+.03*sin(q.t*3),aermel:'#e0262f',cuff:'#b3141f',lang:700,krumm:.32*smooth(C((g-.15)/.35))}); if(k>0) Z.handK(c,L(1560,1058,k),L(180,600,k),.82,'#f3c9a0',{rot:-2.28,f:-1,aermel:'#f4f1e6',cuff:'#d9d3c0',lang:900,krumm:.3*smooth(C((g-.2)/.35))}); });
sfx('greifen','o7:14',.4); sfx('klavier_ton','o7:14',.6);
sh('o7:17-.03',{bg:null,back:c=>flaeche(c,'#1a1226','#0c0812'),cam:[960,560,1.0,960,560,1.1]},(c,q)=>{ K.glow(c,960,560,620,'255,214,120',.3); const H=[[1.57,'#f9d8b8','#e0262f','#b3141f'],[-.35,'#8a5a3c','#f4f1e6','#d9d3c0'],[3.5,'#f3c9a0','#3f78c0','#2c5a96'],[-1.1,'#fbdcc0','#8a5a7a','#6a4260'],[4.25,'#6e4630','#e8a33a','#b97a1c'],[.45,'#e9b98e','#5f9f5a','#417a3d'],[2.7,'#c98f62','#9ccff4','#6fa8d4']]; H.forEach(([a,haut,arm,cu],i)=>{ const k=i?back(C((q.t-(i-1)*.2)/.25)):1; if(k<=0) return; const R=(i?430:330)*(1.9-.9*k); Z.handK(c,960+cos(a)*R*1.25,560+sin(a)*R*.86,i?.78:.95,haut,{rot:Math.atan2(-cos(a),sin(a)),f:i%2?1:-1,aermel:arm,cuff:cu,lang:900}); }); });
for(let i=0;i<5;i++) sfx('greifen','o7:17+'+(i*.2+.1).toFixed(2),.3); sfx('klavier_ton','o7:18',.5); sfx('klavier_ton','o7:21',.5);
sh('o7:23-.05',{bg:'v_sack',cam:[960,600,1.6,960,545,1.0],ease:'s',tr:['x',.35],lit:null},()=>{});
sfx('glanz','o7:24',.8); sfx('tusch_klein','o7:24',.5);
sh('o7:28-.03',SA({lit:'sackl',cam:[960,600,1.1,960,600,1.2]}),(c,q)=>{ const p=q.t*5; sackkinder.slice(0,7).forEach((n,i)=>F(c,n,{x:760-i*150+q.t*30,y:990-(i%2)*14,s:.62+(i%3)*.05,...walk(p+i,.9),dir:.4,look:[.7,-.2],mouth:i%3?'smile':'flat',R:[96,-230],L:[-96,-230],bob:-abs(cos(p+i))*6})); du(c,{x:990+q.t*30,y:1000,s:1.06,k:'kidrb',geh:p,dir:.35,mouth:'smile',look:[.6,-.1],glanz:1,L:[-110,-220]}); knopflicht(c,1010+q.t*30,730,460,.5); });
bed('kinder_schritte','o7:23','o8',.5); bed('spieluhr','o7:23','o8:10',.45);
// ---- o8 das Seil
sh('o8',SA({lit:'sackl',cam:[960,520,1.15,960,420,1.4],ease:'s'}),(c,q)=>{ stroke(c,[[960,-80],[966,140],[954,300]],40,INK,.4,.4,8421); stroke(c,[[960,-80],[966,140],[954,300]],28,'#c9a66a',.4,.4,8421); du(c,{x:960,y:1000,s:1.1,k:'kidrb',look:[0,-.9],mouth:'o',glanz:1,L:[-60,-190],R:[4,-470],br:1}); knopflicht(c,985,720,420,.45); });
sfx('seil','o8:4',.6);
sh('o8:6-.03',SA({lit:'sackl',cam:[960,300,1.4,960,300,1.6],hud:(c,q)=>txt(c,'WAY OUT',560,190,150,{k:pop(q.on('o8:8')),col:'#fff6df'})}),(c,q)=>{ knoten(c,960,330,1.0,{k:0}); K.glow(c,960,330,420,'255,220,130',.35); });
sh('o8:10-.03',SA({lit:'sackl',cam:[960,560,1.0,960,540,1.1],hud:(c,q)=>txt(c,'1,000 YEARS',960,170,140,{k:pop(q.on('o8:12')),col:'#fff6df'})}),(c,q)=>{ knoten(c,960,470,.62,{k:0,rot:sin(q.t*14)*.03}); const Q=['krit','ksock','kholl','kzw1']; Q.forEach((n,i)=>F(c,n,{x:380+i*390,y:1010,s:.86,look:[(960-(380+i*390))/500,-.7],mouth:i%2?'flat':'wavy',eye:i===0?'dot':'dot',L:i<2?[-60,-190]:[-120,-380+sin(q.t*12+i)*10],R:i<2?[130,-390+sin(q.t*12+i)*10]:[60,-190]})); });
sfx('seil','o8:15',.5); sfx('buzzer','o8:18',.3);
sh('o8:19-.03',SA({lit:'sackl',cam:[960,500,1.5,960,480,1.75]}),(c,q)=>{ const b=q.on('o8:23'); du(c,{x:960,y:1030,s:1.36,k:'kidrb',mouth:'flat',eye:q.on('o8:21')>0?'closed':'dot',glanz:1,...(b>0?{backL:1,backR:1,L:[-30,-190],R:[30,-190]}:{L:[-60,-190],R:[60,-190]})}); knopflicht(c,991,1030-254*1.36,360,.4); });
sfx('klavier_ton','o8:21',.5);
sh('o8:30-.03',SA({lit:'sackl',cam:[960,560,1.05,960,560,1.2]}),(c,q)=>{ knoten(c,960,520,1.0,{k:.18*sin(C(q.t/1.0)*PI),rot:sin(q.t*8)*.02}); for(const s of [-1,1]) Z.handK(c,960+s*(345-sin(q.t*7)*22),742+cos(q.t*6)*14,1.05,'#f9d8b8',{rot:-s*.62,f:-s,aermel:'#e0262f',cuff:'#b3141f',lang:800,krumm:.35+.15*sin(q.t*7)}); });
sfx('seil','o8:31',.6); sfx('seil','o8>-.05',.5);
// ---- o9, o10 Omas Knoten
sh('o9',SA({lit:'sackl',cam:[960,500,1.6,960,480,1.8]}),(c,q)=>{ const h=q.on('o9:2'); du(c,{x:960,y:1030,s:1.36,k:'kidrb',mouth:h>0?'grin':'smirk',eye:h>0?'happy':'closed',glanz:1,backL:1,backR:1,L:[-30,-190],R:[30,-190],bob:h>0?-abs(sin(q.t*15))*9:0,tilt:h>0?sin(q.t*7)*.07:0}); knopflicht(c,991,1030-254*1.36,360,.45); });
sfx('kicher_kind','o9:4',.6);
sh('o10',{bg:null,back:c=>flaeche(c,'#5a3a4a','#2a1828'),cam:[960,540,1.0,960,540,1.12],shake:t=>t<.3?8*(1-t/.3):0,hud:(c,q)=>txt(c,'GRANNY KNOT',960,170,150,{k:pop(q.on('o10:2')-.02),col:'#ffd93b'})},(c,q)=>{ K.rays(c,960,600,20,'rgba(255,226,140,.18)',q.T*.3); knoten(c,960,600,1.24,{k:0}); const g=q.on('o10:2'); if(g>.1) mit(c,1480,760,pop(g-.1,.25),.05,c=>{ Hd(c,'oma',0,0,1.1,{eye:'happy',mouth:'smile'}); }); });
sfx('tadaa','o10:2',.6);
sh('o10>.12',SA({lit:'sackl',cam:[960,560,1.2,960,500,1.7],ease:'s',ohneText:1,shake:3}),(c,q)=>{ const k=smooth(C(q.t/.9)); knoten(c,960,430,1.1,{k:k*1.25}); K.glow(c,960,120,900*k,'255,240,190',.9); if(k>.6){ c.fillStyle=`rgba(255,246,214,${C((k-.6)/.4)})`; c.fillRect(-400,-400,2800,2000); } });
sfx('seil','o10>.2',.8); sfx('glanz','o10>.7',.8); sfx('tusch','o10>.9',.6);
// ================================================================ p  Dreihundertelf Kinder
const WURF=(c,n,t,x0,x1,y1,s,o={})=>{ const T=.62, u=C(t/T); if(t<0) return; const x=L(x0,x1,u), y=L(700,y1,u*u)-sin(u*PI)*150; F(c,n,{x,y,s,rot:u<1?(1-u)*(o.r||-2.4):0,shadow:u>=1?1:0,mouth:u<1?'o':(o.m||'grin'),eye:u<1?'wide':'dot',L:u<1?[-110,-330]:[-60,-190],R:u<1?[110,-330]:[60,-190],...(u>=1?(o.nach?o.nach(t-T):{}):{}),...(o.p||{})}); };
const SACKL=(c,x,y,s,o={})=>mit(c,x,y,s,o.rot??-PI/2,c=>sackauf(c,0,0,1,{b:1.1,innen:'#3a1c14',...o},o.f));   // liegt auf der Seite, Oeffnung zeigt nach rechts
sh('p1',KW({cam:[760,620,1.25,780,620,1.35],shake:(t,on)=>{ const g=on('p1:2'); return g>0&&g<.4?18*(1-g/.4):2; },tr:['x',.2]}),(c,q)=>{ const g=q.on('p1:1'); mann(c,{x:300,y:985,s:1.5,sack:0,dir:.4,look:[.6,.7],mouth:'o',brow:-.7,browUp:6}); mit(c,560,930,1.05,PI/2-.12+noise(q.T*18,2)*.05,c=>sackauf(c,0,150,1,{b:.4+.75*back(C(g/.25)),innen:'#fff0c0'},null)); if(g>0) K.glow(c,960,860,420*C(g*3),'255,236,170',.8*(1-C((g-.5)/.6)*.6)); });
sfx('plopp','p1:2',.9); sfx('impact_gold','p1:2',.6);
sh('p1:4-.03',KW({cam:[960,620,1.1,960,620,1.16]}),(c,q)=>{ mit(c,380,930,1.05,PI/2-.12+noise(q.T*18,2)*.04,c=>sackauf(c,0,150,1,{b:1.15,innen:'#fff0c0'},null)); WURF(c,'ksock',q.on('p1:8'),700,1150,1000,.96,{m:'grin'}); });
sfx('poltern','p1:10',.6); sfx('uff','p1:12',.4);
sh('p1:16-.03',KW({cam:[960,620,1.1,960,620,1.16],shake:2}),(c,q)=>{ mit(c,300,930,1.05,PI/2-.12+noise(q.T*18,2)*.04,c=>sackauf(c,0,150,1,{b:1.15,innen:'#fff0c0'},null)); F(c,'ksock',{x:1560,y:1000,s:.96,mouth:'smile',dir:-.3,look:[-.6,.1]}); WURF(c,'kholl',q.on('p1:17'),620,1280,1005,.92,{r:2.6}); WURF(c,'kzw1',q.on('p1:22'),620,980,1000,.84); WURF(c,'kzw2',q.on('p1:22')-.12,620,800,1010,.84,{r:2.2}); });
sfx('klopf_holz','p1:20',.6); sfx('poltern','p1:22+.5',.5); sfx('kicher_kind','p1:22',.4);
sh('p1:23-.03',KW({cam:[960,760,1.5,960,770,1.65]}),(c,q)=>{ const g=q.on('p1:26'); WURF(c,'krit',g,500,960,1000,.6,{r:-3,p:{visier:g>.7?C((g-.7)/.2):0}}); for(let i=0;i<4;i++) if(g>.6&&g<1.1) line(c,960+cos(i*1.5)*110,900+sin(i*1.5)*80,960+cos(i*1.5)*160,900+sin(i*1.5)*120,7,'#fff6df'); });
sfx('metall','p1:27+.1',.7);
sh('p1:28-.03',{bg:'v_raus',cam:[960,600,1.5,960,545,1.0],ease:'o',shake:t=>4},()=>{});
bed('kinder_jubel','p1:28','p3',.6); bed('poltern_viele','p1:28','p1>.2',.6);
sh('p1:33-.03',KW({cam:[960,560,1.0,960,560,1.05],hud:(c,q)=>txt(c,'20 MINUTES',960,150,140,{k:pop(q.on('p1:34')),rot:-.02})}),(c,q)=>{ Z.stoppuhr(c,960,480,200,L(0,20,C(q.t/1.2)),{u:C(q.t/1.2)*6,rot:sin(q.t*24)*.012}); sackkinder.slice(0,16).forEach((n,i)=>F(c,n,{x:110+i*114,y:1130-(i%2)*70,s:.8,nolegs:1,shadow:0,mouth:i%3?'grin':'smile',bob:-abs(sin(q.t*9+i))*16,look:[sin(q.t*2+i)*.6,-.2]})); });
// ---- p2 311
sh('p2',{bg:null,back:c=>flaeche(c,'#f6d08a','#e8a860'),cam:[960,540,1.0,960,540,1.08]},(c,q)=>{ K.rays(c,960,480,20,'rgba(255,255,230,.25)',q.T*.3); const n=floor(311*easeOut(C(q.t/.8))); sackkinder.forEach((k,i)=>F(c,k,{x:60+i*106,y:1100-(i%2)*80,s:.72,nolegs:1,shadow:0,mouth:'smile',bob:-abs(sin(q.t*8+i))*12})); txt(c,String(n),960,430,420,{}); });
bed('zaehlen','p2','p2:4',.6);
sh('p2:5-.05',KW({cam:[900,620,1.2,930,600,1.35]}),(c,q)=>{ mit(c,420,930,1.05,PI/2-.12,c=>sackauf(c,0,150,1,{b:1.1,innen:'#fff0c0'},null)); WURF(c,'kidrb',q.on('p2:5')+.1,680,1000,1000,1.1,{m:'grin',p:{glanz:1}}); omaS(c,{mouth:'open',eye:'wide',brow:-.6,look:[-.6,.1],dir:-.3,tear:1,L:[-200,-300],R:[60,-190]},{x:1470}); });
sfx('poltern','p2:7+.3',.5); sfx('jubel_klein','p2:7+.4',.5);
// ---- p3 nichts mehr zu riechen
sh('p3',KW({cam:[960,560,1.0,960,550,1.1]}),(c,q)=>{ const Q=sackkinder; [0,1,2,3,4,5,6,7].forEach(i=>F(c,Q[(i*2+1)%18],{x:i<4?150+i*150:1230+(i-4)*170,y:900,s:.72,mouth:'smile',look:[i<4?.5:-.5,-.5]})); mann(c,{x:960,y:985,s:1.5,sack:0,look:[0,.7],mouth:'flat',brow:-.6,L:[-60,-250],R:[60,-250],vorn:0}); mit(c,960,720,.62,0,c=>{ ink(c,curve([[-150,-60,1],[150,-60,1],[120,120],[60,260],[-60,260],[-120,120]],true,.5,1.2,8431),'#a8794a',{lw:9,sh:.14}); }); });
bed('kinder_leise','p3','p5',.3); sfx('stille_plopp','p3:4',.4);
sh('p3:9-.03',KW({cam:[960,340,1.7,960,320,2.0]}),(c,q)=>{ mann(c,{x:960,y:985,s:1.5,sack:0,look:[q.on('p3:13')>0?.6:-.6,0],mouth:q.on('p3:16')>0?'wavy':'flat',brow:-.7,riecht:q.on('p3:10')>-.05?1:0,tilt:q.on('p3:13')>0?.12:-.12,L:[-60,-250],R:[60,-250]}); if(q.on('p3:16')>0) txt(c,'0',1330,300,190,{k:pop(q.on('p3:16')),col:'#fff6df'}); });
sfx('riechen','p3:10',.8); sfx('riechen','p3:13',.8); sfx('ping_traurig','p3:17',.5);
sh('p3:18-.03',KW({cam:[960,560,1.05,960,560,1.12]}),(c,q)=>{ const Q=['krit','ksock','kholl','kzw1','kzw2']; Q.forEach((n,i)=>F(c,n,{x:300+i*330,y:930,s:.92,mouth:'flat',brow:.6,look:[0,.1],L:[34,-236],R:[-34,-236]})); du(c,{x:960,y:1040,s:1.24,k:'kidrb',mouth:'smirk',brow:.6,look:[0,.1],L:[34,-236],R:[-34,-236],glanz:.6}); });
sfx('tusch_klein','p3:22',.5);
// ---- p4 Oma steht auf
sh('p4',KW({cam:[1180,560,1.3,1200,540,1.4]}),(c,q)=>{ omaS(c,{mouth:'flat',eye:'dot',brow:L(-.6,.7,smooth(C(q.t/.8))),look:[-.6,.1],dir:-.3},{x:1290}); });
sh('p4:3-.03',KW({cam:[1100,560,1.1,1080,560,1.2],shake:(t,on)=>{ const g=on('p4:5'); return g>0&&g<.3?8*(1-g/.3):0; }}),(c,q)=>{ const k=back(C((q.on('p4:4'))/.45)); sofa(c,1330,960,1.0,{}); oma(c,{x:L(1240,1080,k),y:L(940,985,k),s:1.2,lo:0,dir:-.3,look:[-.6,-.3],mouth:'flat',brow:.8,sit:(1-C(k))*84,fr:[34,-54,-.3],fl:[-6,0],L:[-84,-196],R:[84,-196],bl:1,front:c=>{}}); stroke(c,[[1080+30*1.2,985-60*1.2],[1080+46*1.2,985-46*1.2]],k>.9?34:0.01,'#f6f2ea'); });
sfx('tusch_klein','p4:5',.5);
sh('p4:9-.03',KW({cam:[860,540,1.0,860,540,1.08],hud:(c,q)=>txt(c,"4' 10\"",1420,300,190,{k:pop(q.on('p4:10')),rot:.04})}),(c,q)=>{ mann(c,{x:560,y:985,s:1.6,sack:0,dir:.3,look:[.5,.8],mouth:'wavy',brow:-.9,L:[-60,-250],R:[60,-250]}); oma(c,{x:1100,y:985,s:1.2,lo:0,dir:-.35,look:[-.6,-.7],mouth:'flat',brow:.8,fr:[34,-54,-.3],fl:[-6,0],L:[-84,-206],R:[84,-206],bl:1}); });
sh('p4:14-.03',KW({cam:[960,560,1.15,900,600,1.3]}),(c,q)=>{ sackauf(c,700,1010,.9,{},null); mann(c,{x:380,y:985,s:1.5,sack:0,dir:.3,look:[.6,.5],mouth:'wavy',brow:-.9}); oma(c,{x:1150,y:985,s:1.24,lo:0,dir:-.4,look:[-.7,.2],mouth:'flat',brow:.9,fr:[34,-54,-.3],fl:[-6,0],L:[-190,-250],R:[84,-206],bl:1}); });
sfx('schwung','p4:15',.5);
sh('p4:19-.03',KW({cam:[960,470,1.6,960,445,2.2],ease:'s'}),(c,q)=>{ oma(c,{x:960,y:1040,s:1.44,lo:0,mouth:'flat',brow:1,look:[-.3,.05],L:[-84,-206],R:[84,-206],eye:'dot',noblink:1}); });
bed('trommel','p4:19','p5-.05',.6);
// ---- p5 bis p7
sh('p5',KW({cam:[1060,440,1.8,1070,430,2.1],ease:'o',shake:t=>t<.5?22*(1-t/.5):0,hud:(c,q)=>txt(c,'IN.',1560,500,380,{k:pop(q.t-.02,.12),col:'#ffd93b'})}),(c,q)=>{ K.lines(c,960,400,420,900,22,'rgba(255,240,200,.5)',13); oma(c,{x:960,y:1040,s:1.44,lo:0,mouth:q.t<.5?'shout':'flat',brow:1,look:[-.3,.05],L:[-190,-330],R:[84,-206]}); });
sfx('tusch','p5',.9); sfx('poltern','p5',.6);
sh('p6',KW({cam:[760,560,1.15,760,600,1.3]}),(c,q)=>{ const u=C((q.t-.1)/.7), k=u*u; sackauf(c,760,1010,1.05,{},c=>{ if(u<1) mann(c,{x:0,y:L(-250,420,k)-sin(u*PI)*60,s:1.24,sack:0,shadow:0,mouth:'o',look:[.4,.3],brow:-1,L:[-70,-330],R:[70,-330]}); else { mit(c,0,-352,1,0,c=>{ mann(c,{x:0,y:560,s:1.1,sack:0,shadow:0,mouth:'wavy',look:[sin(q.t*3)*.6,.1],brow:-1}); }); } }); oma(c,{x:1200,y:985,s:1.1,lo:0,dir:-.35,look:[-.6,.1],mouth:'flat',brow:.8,fr:[34,-54,-.3],fl:[-6,0],L:[-170,-270],R:[84,-206],bl:1}); });
sfx('schwung','p6:1',.6); sfx('stoff','p6:2',.7); 
sh('p6:3-.03',KW({cam:[760,640,1.7,760,630,1.95]}),(c,q)=>{ sackauf(c,760,1010,1.05,{},c=>mit(c,0,-352,1,0,c=>{ mann(c,{x:0,y:530,s:1.1,sack:0,shadow:0,mouth:'flat',look:[sin(q.t*2.6)*.7,.1],brow:-1}); })); txt(c,'?',1060,420,140,{k:pop(q.on('p6:6')),col:'#fff6df',rot:.1}); });
sfx('ping_traurig','p6:6',.4);
sh('p7',KW({cam:[760,620,1.35,760,600,1.55]}),(c,q)=>{ const k=C((q.on('p7:3'))/.4); mit(c,760,600,1.25,0,c=>sack(c,0,0,1.0,{wackel:.5+1.0*(1-k)})); shd(c,760,1078,200,16,.3); du(c,{x:1090,y:1000,s:1.1,k:'kidrb',dir:-.4,look:[-.6,.0],mouth:'smirk',L:[-170+sin(q.t*12)*10,-330],R:[-110-sin(q.t*12)*10,-346],glanz:.4}); });
sfx('seil','p7:3',.7);
sh('p7:5-.03',{bg:null,back:c=>flaeche(c,'#f6d08a','#e8a860'),cam:[960,540,1.0,960,540,1.1],shake:t=>t>.42&&t<.8?12*(1-(t-.42)/.38):0},(c,q)=>{ K.rays(c,960,560,20,'rgba(255,255,230,.25)',q.T*.3); const u=C(q.t/.42); mit(c,960,560,L(1.25,1,u),0,c=>{ for(const [w,col] of [[58,INK],[42,'#c9a66a']]){ stroke(c,[[-900,-20],[-300,10],[-120,-60],[40,-110],[150,-20],[60,90],[-80,60],[-130,-40],[-20,-130],[120,-150]],w,col,.7,.4,8441); stroke(c,[[900,-20],[300,10],[120,70],[-40,110],[-150,20],[-60,-90],[80,-60],[130,40],[20,130],[-120,150]],w,col,.7,.4,8443); } }); if(q.on('p7:11')>0) K.tick(c,1420,330,4.4*pop(q.on('p7:11')),'#3fae4a'); if(q.on('p7:11')>0) txt(c,'A GOOD ONE.',960,930,130,{k:pop(q.on('p7:11'))}); });
sfx('greifen','p7:7',.7); sfx('tadaa','p7:11',.7);
