// Short 17 "The boogeyman took grandma's brother. Tonight he's back." (Hochkant; Welt 1920x1080, sichtbar 607 breit bei Zoom 1)
import {P,Y,K,D,O,Z,sh,sfx,bed,F,Hd,oma,kid,du,lauer,flaeche,mann,sack,schuheO,augen,regelK,duft,knopflicht,floete,notenflug,omaS,karo,bettN,kellert,tischT,nebel,rahmen,herzen,walk,idle,mit,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_w.js';
import * as A from './abo.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const RR=(x,y,w,h,r=6)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
const NACHT=c=>{ c.fillStyle='rgba(4,6,26,.34)'; c.fillRect(-20,-20,1960,1120); }, TIEFN=c=>{ c.fillStyle='rgba(2,4,24,.42)'; c.fillRect(-20,-20,1960,1120); };
const KA=o=>({bg:'kueche',lit:'angstk',back:NACHT,...o}), KU=o=>({bg:'kueche',lit:'dunk',back:NACHT,...o}), Z5=o=>({bg:'zimmer54',lit:'damals',...o}), NU=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o});
const SW=(c,f,o='.95')=>{ c.save(); c.filter=`brightness(0) opacity(${o})`; f(); c.restore(); c.filter='none'; };
const MA=(c,o={})=>mann(c,{x:900,y:1010,s:1.5,dir:0,look:[0,.2],L:[-66,-300],R:[60,-186],...o});
// ================================================================ y1  vor 72 Jahren
sh('y1',{capY:960,bg:'p_sack',cam:[960,330,1.62,960,545,1.02],ease:'o',shake:1.5},()=>{});
sfx('streich_tief','y1',.7); bed('dunkelbrumm','y1','y1>0',.5); sfx('diele','y1+.35',.8);
sh('y1:3-.05',{bg:'haus_nacht',lit:'nachtb',tr:['x',.16],cam:[960,560,1.0,960,540,1.08],hud:(c,q)=>txt(c,'1954',540,290,260,{k:pop(q.t-.05,.18),rot:-.03})},(c,q)=>{ SW(c,()=>mann(c,{x:L(820,1010,C(q.t/1.9)),y:1030,s:1.12,...walk(q.t*5,.8),dir:.4,L:[-66,-300]})); });
sfx('stempel','y1:3',.5); bed('schritte_dielen','y1:3','y1:8',.45);
sh('y1:8-.03',{bg:null,back:c=>flaeche(c,'#e9d9b4','#d8c090'),lit:'warm',tr:['push',.16,1],cam:[960,540,1.0,960,540,1.08]},(c,q)=>{ rahmen(c,960,500,470,700,-.02,c=>{ flaeche(c,'#a8c49a','#8aa880'); F(c,'rosek',{x:-112,y:330,s:1.12,mouth:q.on('y1:11')>.3?'sad':'smile',R:[110,-230],L:[-60,-190],look:[.3,0]}); const g=q.on('y1:11'); if(g<.25){ c.save(); c.globalAlpha=1-C(g/.25); F(c,'theo',{x:118,y:330,s:.94,mouth:'grin',eye:'happy',L:[-90,-250],R:[60,-190]}); c.restore(); } else { c.save(); c.setLineDash([16,14]); c.strokeStyle='rgba(60,40,30,.75)'; c.lineWidth=7; c.beginPath(); c.ellipse(118,-70,88,92,0,0,TAU); c.stroke(); c.beginPath(); c.roundRect(58,30,120,250,44); c.stroke(); c.restore(); } },{k:1}); });
sfx('ping_traurig','y1:11+.1',.5); sfx('windstoss','y1:11',.4);
sh('y1:13-.06',{bg:'v_mann',tr:['x',.12],cam:[960,560,1.55,960,540,1.04],ease:'o',shake:t=>t<.3?10*(1-t/.3):1.2},()=>{});
sfx('schock','y1:13',.6); sfx('tusch_tief','y1:15',.5);
// ================================================================ l2  Schritte auf der Treppe
sh('l2',Z5({capY:1540,tr:['x',.3],cam:[620,560,1.0,580,600,1.24],ease:'s',back:TIEFN}),(c,q)=>{ bettN(c,560,1040,1.0,{},c=>Hd(c,'rose',0,-318,.92,{eye:q.on('l2:4')>0?'wide':'closed',mouth:q.on('l2:6')>0?'wavy':'flat',brow:q.on('l2:6')>0?-.8:0,look:[.7,-.2]})); });
bed('uhr_leise','l2','l2:10',.35); sfx('diele','l2:4',.6); sfx('diele','l2:6',.7);
sh('l2:8-.03',{bg:null,back:c=>flaeche(c,'#18203c','#090c18'),cam:[960,560,1.0,960,545,1.08]},(c,q)=>{ K.glow(c,1130,200,420,'255,220,150',.30); const st=min(5,floor(q.t*2.6)); c.fillStyle='#2a3354'; for(let i=0;i<7;i++){ c.fillRect(640+i*88,990-i*104,900,1200); c.fillStyle=i%2?'#2a3354':'#242c4a'; } SW(c,()=>mann(c,{x:710+st*88,y:990-st*104,s:.86,L:[-60,-190],R:[60,-190],lean:.08}),'1'); });
for(let i=0;i<4;i++) sfx('diele','l2:8+'+(.05+i*.385).toFixed(2),.8+.05*i);
sh('l2:10-.03',Z5({cam:[560,620,1.18,560,650,1.34],back:TIEFN}),(c,q)=>{ const g=q.on('l2:17'), k=smooth(C((g+.05)/.5)), z=noise(q.T*24,2)*4; bettN(c,560,1040,1.0,{k},c=>Hd(c,'rose',z,-318+k*30,.92,{eye:'wide',mouth:'wavy',brow:-1,look:[.7,-.2]})); });
sfx('decke','l2:17',.7); bed('zittern','l2:10','l2:23',.35);
sh('l2:23-.03',NU('#3a0f18','#1a060c',{cam:[960,560,1.0,960,555,1.10]}),(c,q)=>{ karo(c,RR(-200,-200,2400,1500,1),{a:'#4a141c',b:'rgba(120,60,60,.35)',x0:-200,x1:2200,y0:-200,y1:1300,g:150,lw:1}); Hd(c,'rose',960+noise(q.T*20,2)*4,470,2.4,{eye:'wide',mouth:'none',brow:-1,look:[.2,0],front:0}); for(const s of [-1,1]) mit(c,960+s*46,632,4.0,s*.3,c=>ink(c,curve([[-15,-13],[12,-16],[22,-2],[14,14],[-12,15]],true,.8,.5,8341+s),'#eec4a4',{lw:2.6,sh:.1})); shade(c,.24,'20,4,14'); });
bed('atem_angst','l2:23','l2>.1',.6); sfx('herzschlag','l2:24',.6); sfx('herzschlag','l2:26',.6);
// ================================================================ l3  das leere Bett
sh('l3',{bg:'v_schuhe',tr:['x',.4],cam:[1180,520,1.0,1120,500,1.10],ease:'s'},()=>{});
sfx('ping_traurig','l3:6',.4); bed('voegel_fern','l3','l3>0',.25);
sh('l3:7',{bg:'v_schuhe',tr:['push',.16,1],cam:[1290,760,1.55,1300,860,2.1],ease:'s'},()=>{});
sfx('streich_leise','l3:10',.5);
sh('l3:13-.05',{bg:null,back:c=>{ c.fillStyle='#6f7f98'; c.fillRect(-20,-20,1960,1120); for(let i=0;i<9;i++) line(c,-20,i*130+20,1940,i*130+20,7,'rgba(30,40,60,.6)'); for(const [x,y] of [[700,20],[900,150],[1200,280],[800,410],[1150,540],[750,670],[1050,800],[800,930]]) line(c,x,y,x,y+130,6,'rgba(30,40,60,.5)'); },cam:[960,540,1.0,960,520,1.10],ease:'s'},(c,q)=>{ ink(c,RR(-60,-60,2100,330,2),'#93a2ba',{lw:12,sh:0}); line(c,-60,230,2040,230,8,'rgba(30,40,60,.5)'); txt(c,'WALL',960,140,130,{col:'#e8eefa',ol:'#34425e',k:pop(q.on('l3:16')+.05)}); schuheO(c,960,600,1.7,0,{col:'#c84a50'}); K.arrow(c,1170,620,1170,330,C((q.on('l3:14')+.05)/.25),'#ffd21f',22,.02); });
sfx('streich_gruselig','l3:14',.5); sfx('ping_tief','l3:16',.4);
// ================================================================ l5  seine Namen
sh('l5:8-.03',NU('#f2c04a','#d8562e',{lit:null,tr:['x',.16],cam:[960,540,1.0,960,540,1.06],hud:(c,q)=>{ txt(c,'EL HOMBRE',540,230,150,{k:pop(q.on('l5:11')),col:'#fff6df'}); txt(c,'DEL SACO',540,390,150,{k:pop(q.on('l5:13')),col:'#fff6df'}); }}),(c,q)=>{ SW(c,()=>mann(c,{x:980+sin(q.t)*16,y:1010,s:1.28,...walk(q.t*4,.7),L:[-66,-300]}),'.9'); });
sfx('gitarre','l5:8',.5);
sh('l5:16-.03',NU('#26304e','#121828',{lit:null,tr:['push',.14,1],cam:[960,560,1.0,960,560,1.10],ease:'s',hud:(c,q)=>{ txt(c,'THE',540,150,130,{k:pop(q.on('l5:19')),col:'#cfe0ff'}); txt(c,'BOOGEYMAN',540,300,168,{k:pop(q.on('l5:20')-.02),col:'#cfe0ff'}); }}),(c,q)=>{ const a=smooth(C(q.t/1.4)); mit(c,940,1030,1,0,c=>{ ink(c,RR(-200,-800,400,800,6),'#4a3626',{lw:10}); ink(c,RR(-176,-776,352,770,4),'#0a0c16',{lw:7,sh:0}); augen(c,10,-500,1.9*(.6+.4*a),{col:'#f0f6f2',sd:3,lx:-.4,ly:.5}); ink(c,curve([[160,-760,1],[160+120*a+20,-724,1],[160+120*a+20,24,1],[160,-10,1]],true,.05,.5,8371),'#5a4230',{lw:9}); }); });
sfx('tuer_knarz','l5:16',.7); sfx('streich_tief','l5:20',.5);
sh('l5:21-.03',NU('#1c2430','#0a0e14',{tr:['push',.14,1],cam:[960,550,1.0,970,540,1.10]}),(c,q)=>{ mann(c,{x:1130,y:1080,s:1.46,dir:-.5,look:[-.7,.6],lean:-.12,L:[-66,-300]}); F(c,'kk3',{x:776,y:1030,s:.84,mouth:'wavy',eye:'wide',brow:-.9,look:[.6,-.7],shiver:1,L:[-34,-250],R:[34,-250]}); });
bed('zittern','l5:22','l5:27',.4);
sh('l5:27-.03',NU('#1c2430','#0a0e14',{cam:[960,470,1.0,970,440,1.22]}),(c,q)=>{ mann(c,{x:985,y:1270,s:1.95,sack:0,dir:-.2,look:[-.1,.1],riecht:1,glow:.7}); duft(c,[[640,700],[740,620],[830,640],[905,560]],q.T,{n:4,col:'#a8e07a',lw:13}); });
sfx('schnueffeln','l5:29',.8);
sh('l5:31-.03',NU('#1c2430','#0a0e14',{cam:[960,560,1.0,960,560,1.14]}),(c,q)=>{ sack(c,960,170,1.7,{voll:1,wackel:1.0}); });
sfx('sack_wackel','l5:31',.7); sfx('streich_gruselig','l5:33',.5);
// ================================================================ y2  Abo: Licht aus und rennen
const WAND=c=>flaeche(c,'#8fb0a4','#6e9187');
sh('y2',{bg:null,back:WAND,tr:['push',.2,1],cam:[960,540,1.0,960,540,1.05],fx:(c,q)=>{ const g=q.on('y2:0')-.40; if(g>.10) shade(c,.62,'4,6,26'); }},(c,q)=>{ const t=q.on('y2:0')-.40; ink(c,RR(700,300,520,560,60),'#e9e2cf',{lw:9,sh:.05}); for(const y of [350,810]) dot(c,960,y,13,'#b9ad92'); txt(c,'LIGHT',960,420,110,{col:'#6a5f4a',lw:0}); A.knopf(c,960,640,.58,{k:pop(q.t+.06),press:A.pr(t),done:t>.06?t-.06:-1}); A.druck(c,1010,660,t,1.0,{dx:260,dy:420}); });
sfx('klickabo','y2:0+.40',.7); sfx('lichtschalter','y2:0+.42',.7);
sh('y2:3-.08',{bg:'p_treppe',tr:['x',.12],cam:[960,620,1.34,960,545,1.02],ease:'o',shake:(t)=>5},()=>{});
bed('rennen_treppe','y2:3','y2:8',.8); sfx('schrei_klein','y2:3+.1',.6);
sh('y2:8',NU('#0a0c1c','#04050c',{tr:['push',.14,-1],cam:[960,540,1.0,960,540,1.06]}),(c,q)=>{ const n=min(9,floor(max(0,q.t-.1)/.16)+1); lauer(c,[[960,470,2.2,{gross:1}],[760,300,1.3],[1160,320,1.4,{boese:1}],[740,640,1.5],[1180,650,1.4],[960,220,1.0],[900,760,1.1,{boese:1}],[1090,860,1.2],[770,880,1.1]].slice(0,n),960); if(q.on('y2:11')>-.05) txt(c,'CLICK',960,120,120,{k:pop(q.on('y2:11')+.05),rot:-.04}); });
for(let i=0;i<9;i++) sfx('plopp','y2:8+'+(.1+i*.16).toFixed(2),.34);
sfx('lichtschalter','y2:11',.7);
// ================================================================ m4  es knarrt im Keller
sh('m4',KU({tr:['x',.3],cam:[960,560,1.0,960,560,1.10]}),(c,q)=>{ omaS(c,{mouth:q.on('m4:2')>0?'wavy':'flat',eye:'wide',brow:q.on('m4:2')>0?-1:-.3,look:[-.8,-.1],dir:-.3},{x:1066,y:1010,s:.94}); du(c,{x:742,y:1030,s:.88,dir:-.2,look:[-.7,-.2],mouth:q.on('m4:2')>0?'o':'flat',eye:q.on('m4:2')>0?'wide':'dot'}); });
sfx('diele','m4:2',1.0); sfx('stille_plopp','m4:2+.3',.4); bed('dunkelbrumm','m4','n1',.5);
sh('m4:3-.02',{bg:'keller',lit:'kellern',tr:['push',.14,1],cam:[520,560,1.0,540,480,1.30],ease:'s',back:c=>{ c.fillStyle='rgba(2,8,6,.34)'; c.fillRect(-20,-20,1960,1120); K.glow(c,690,230,420,'255,214,130',.34); }},(c,q)=>{ const st=min(8,floor(q.t*2.6)); SW(c,()=>mann(c,{x:392+st*24,y:905-st*62,s:1.02-st*.045,dir:-.3,L:[-66,-300],R:[-90,-250]})); });
for(let i=0;i<4;i++) sfx('diele','m4:3+'+(.05+i*.385).toFixed(2),.8);
// ================================================================ n1  die Tuer geht auf
const TUERE=(c,k,f)=>kellert(c,k,f);
sh('n1',KA({cam:[690,560,1.0,650,540,1.20],ease:'s'}),(c,q)=>{ kellert(c,.05+.95*smooth(C((q.t-.1)/2.0)),c=>{ const g=c.createLinearGradient(0,230,0,776); g.addColorStop(0,'#1c2a22'); g.addColorStop(1,'#0b120e'); c.fillStyle=g; c.fillRect(400,200,500,620); augen(c,640,420,1.5,{col:'#eaf6f2',sd:3,lx:.2,ly:.4}); }); });
sfx('tuer_knarz','n1:1',1.0);
sh('n1:5-.03',KA({tr:['x',.12],cam:[690,560,1.0,700,530,1.08],ease:'s'}),(c,q)=>{ kellert(c,1); const k=smooth(C((q.t-.9)/1.1)); MA(c,{x:L(640,720,k),y:L(800,985,k),s:L(1.2,1.5,k),lean:L(.5,.0,k),tilt:L(.35,.0,k),dir:.2,look:[.2,.2]}); });
sfx('diele','n1:7',.9); sfx('kleid_rauschen','n1:12',.5);
sh('n1:14-.03',KA({cam:[760,800,1.30,760,430,1.36],ease:'s'}),(c,q)=>{ kellert(c,1); MA(c,{x:760,y:1000,s:1.6,look:[.1,.3]}); });
sfx('streich_tief','n1:18',.6);
sh('n1:20-.03',KA({tr:['push',.14,-1],cam:[660,540,1.24,630,560,1.50],ease:'s'}),(c,q)=>{ kellert(c,1); MA(c,{x:760,y:1000,s:1.6,so:{wackel:q.on('n1:25')>0?2.4:.5}}); });
sfx('sack_wackel','n1:26',.8);
// ================================================================ n2  alles richtig gemacht
const DUV=(c,o={})=>du(c,{x:1080,y:1030,s:1.02,dir:-.45,look:[-.6,-.5],brow:-.5,eye:'wide',...o});
const HK=(nr,t)=>(c,q)=>{ regelK(c,nr,t,C(q.t/.16),{x:480,y:250,s:1.04,fs:66,h:170,falsch:1}); K.cross(c,946,262,2.8,C((q.t-.30)/.18)); };
sh('n2',KA({tr:['push',.18,1],cam:[900,560,1.0,910,560,1.06]}),(c,q)=>{ kellert(c,1); MA(c,{x:800,look:[.5,.5]}); du(c,{x:1120,y:1040,s:.90,dir:-.4,look:[-.6,-.7],mouth:'wavy',eye:'wide',brow:-.8,shiver:1,L:[-60,-190],R:[60,-190]}); });
sfx('herzschlag','n2:1',.6); sfx('herzschlag','n2:3',.6);
sh('n2:5-.03',KA({cam:[900,570,1.0,900,570,1.04],hud:HK(7,'BOW LOWER.')}),(c,q)=>{ kellert(c,1); MA(c,{x:780,look:[.3,-.3]}); const b=1.0*smooth(C(q.t/.2)); DUV(c,{x:1130,lean:-b,tilt:-b*.4,mouth:'flat',L:[-60,-150],R:[30,-180]}); });
sfx('falsch','n2:6',.6);
sh('n2:7-.03',KA({cam:[900,570,1.0,900,570,1.04],hud:HK(12,'HOLD YOUR BREATH.')}),(c,q)=>{ kellert(c,1); MA(c,{x:780,look:[.3,-.3]}); DUV(c,{mouth:'none',cold:.9,front:(c,{hd})=>{ for(const s of [-1,1]) ink(c,oval(hd[0]+s*52,hd[1]+34,34,30,0,.5,8023+s),'#f0a8a0',{lw:4.6,sh:.06}); }}); });
sfx('falsch','n2:10',.6);
sh('n2:11-.03',KA({cam:[900,570,1.0,900,570,1.04],hud:HK(54,'SHOW HIM GOLD.')}),(c,q)=>{ kellert(c,1); MA(c,{x:780,look:[.3,-.4]}); DUV(c,{mouth:'teeth',L:[-96,-292],R:[96,-292],glanz:1}); knopflicht(c,1103,1030-254*1.02,280,.7); });
sfx('glanz','n2:12',.4); sfx('falsch','n2:15',.6);
sh('n2:16-.03',KA({cam:[900,570,1.0,900,570,1.04],shake:2,hud:HK(38,'PLAY THE RECORDER.')}),(c,q)=>{ kellert(c,1); MA(c,{x:770,look:[.3,-.5]}); DUV(c,{x:1100,eye:'closed',mouth:'none',L:[-6,-262],R:[20,-222],bl:-1,br:1,tilt:sin(q.t*9)*.08,front:(c,{hd})=>mit(c,hd[0]-6,hd[1]+118,.92,0,c=>floete(c,0,0,1,0))}); notenflug(c,980,640,q.t+1,{schief:1,s:1.3,n:6,w:-2.4}); });
sfx('floete_schief','n2:17',.8); sfx('falsch','n2:19',.5);
sh('n2:20-.03',KA({cam:[900,560,1.0,920,560,1.10],ease:'s',hud:(c,q)=>txt(c,'SIT?',560,230,270,{k:pop(q.on('n2:23')-.02),rot:.05})}),(c,q)=>{ kellert(c,1); const g=q.on('n2:23')>0; MA(c,{x:780,look:[.3,-.4]}); DUV(c,{mouth:g?'shout':'wavy',R:[60,-190],L:g?[-126,-316]:[-60,-190],shiver:1}); });
sfx('ping_traurig','n2:23+.2',.5);
// ================================================================ n3-n5  er sieht dich nicht an
sh('n3',KA({tr:['x',.12],cam:[900,440,1.0,900,400,1.22],ease:'s'}),(c,q)=>{ kellert(c,1); MA(c,{x:900,y:1080,s:1.74,look:[.75,-.05]}); });
sfx('streich_leise','n3:2',.5);
sh('n4',KA({cam:[900,400,1.10,910,360,1.34],ease:'s'}),(c,q)=>{ kellert(c,1); const g=q.on('n4:1'), h=q.on('n4:6'); MA(c,{x:900,y:1080,s:1.74,look:[.4,-.5],tilt:-.2*smooth(C(g/.4)),riecht:h>-.1?1:0}); if(h>-.1) duft(c,[[1200,560],[1100,460],[1020,440],[950,350]],q.T,{n:4,col:'#a8e07a',lw:11,a:C((h+.1)*3)}); });
sfx('schnueffeln','n4:6',.9);
sh('n4:7-.03',KA({tr:['push',.14,1],cam:[960,600,1.10,960,640,1.24]}),(c,q)=>{ const z=noise(q.T*34,2)*9; F(c,'kidr',{x:960+z,y:1000,s:1.32,mouth:'wavy',eye:'wide',brow:-.9,look:[-.6,-.5],sweat:1,kl:.6*sin(q.T*31),kr:-.6*sin(q.T*31+.6),fl:[-20+noise(q.T*40,5)*10,0],fr:[20+noise(q.T*40,7)*10,0],L:[-34,-250],R:[34,-250]}); for(const s of [-1,1]) for(let i=0;i<2;i++){ const X=960+s*(86+i*26), u=(floor(q.T*14)+i)%2; stroke(c,[[X,820+u*6],[X+s*10,846],[X,872-u*6]],7,'rgba(255,246,223,.9)'); } });
sh('n4:13-.03',KA({tr:['x',.10],cam:[960,560,1.0,960,560,1.10]}),(c,q)=>{ mit(c,960,1010,2.35,0,c=>tischT(c,0,0,1)); for(const s of [-1,1]) for(let i=0;i<3;i++){ const X=960+s*(196+i*26), Yy=560+i*34, u=(floor(q.T*14)+i)%2; stroke(c,[[X,Yy-26+u*6],[X+s*12,Yy],[X,Yy+26-u*6]],8,'rgba(255,246,223,.9)'); } });
bed('tassen','n4:7','n4>.1',.7); bed('zittern','n4:7','n4>.1',.5);
sh('n5',KA({tr:['push',.16,-1],cam:[960,560,1.0,970,560,1.04]}),(c,q)=>{ const x=L(660,1250,C(q.t/(q.d*1.05))), p=q.t*4.2; du(c,{x:930,y:960,s:.86,dir:x>930?.4:-.4,look:[x>930?.7:-.7,-.7],mouth:'wavy',eye:'wide',brow:-.9}); MA(c,{x,y:1040,s:1.5,...walk(p,.8),dir:.5,look:[.7,.2],L:[-66,-300]}); });
bed('schritte_dielen','n5','n5>.2',.8); sfx('windstoss','n5:3',.4);
// ================================================================ y3  Fuer wen ist er da?
sh('y3',KA({tr:['x',.14],cam:[960,560,1.0,970,520,1.26],ease:'s'}),(c,q)=>{ const g=smooth(C((q.on('y3:2')+.1)/.9)); omaS(c,{mouth:'wavy',eye:'wide',brow:-1,look:[-.7,-.5],dir:-.2,L:[-34,-262],R:[34,-262],shiver:1},{x:1130,y:1030,s:1.10,px:-70}); const X=L(360,664,g); SW(c,()=>mann(c,{x:X,y:1190,s:1.9,dir:.4,L:[-66,-300],R:[70,-190],sack:0}),'1'); for(const s of [-1,1]){ const x=X+(22+s*27)*1.9*.9, y=1190-(318+8+.98*70)*1.9; K.glow(c,x,y,44,'214,236,240',.85*g); dot(c,x,y,9,'#f4fbff'); } });
sfx('streich_tief','y3:3',.7); sfx('herzschlag','y3:2',.7); sfx('herzschlag','y3:4',.7);
sh('y3:6',KA({bgs:['film_wald'],tr:['push',.16,1],cam:[960,540,1.04,960,540,1.08],back:c=>shade(c,.62,'8,10,34'),hud:(c,q)=>A.ende(c,q.t,q.on('y3:10'),'film_wald',{zeit:'15:47'})}),()=>{});
sfx('karte_ende','y3:6',.7); sfx('tippen','y3:10',.7);
