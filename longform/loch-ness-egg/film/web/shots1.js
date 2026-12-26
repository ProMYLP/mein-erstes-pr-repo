// Nessie, Kapitel 0 und 1: das Ei, der schlechteste Dudelsack Schottlands
import {N,R,K,D,O,sh,sfx,bed,F,Hd,pfeifer,fotograf,stern,tv,wasser,glanzw,platsch,augen,denk,sag,jahr,hals,stein,steine,amSteg,schrei,leute,album,karte,rahmen,herzen,kalender,uhr,arm,walk,idle,bgdraw,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_n.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const nebel=(c,y,n=6,a=.35)=>{ for(let i=0;i<n;i++){ const x=((i*430+G.t*(14+i*5))%2600)-340; c.save(); c.translate(x,y+sin(i*2.1)*60); c.scale(1,.17); const g=c.createRadialGradient(0,0,0,0,0,520); g.addColorStop(0,`rgba(238,243,245,${a*(.7+.3*sin(G.t*.5+i))})`); g.addColorStop(.55,`rgba(238,243,245,${a*.45*(.7+.3*sin(G.t*.5+i))})`); g.addColorStop(1,'rgba(238,243,245,0)'); c.fillStyle=g; c.fillRect(-520,-520,1040,1040); c.restore(); } c.globalAlpha=1; };
const VORN=[[560,1010,120],[770,1040,96],[1290,1030,130],[1480,1060,100],[380,1070,130],[1660,1040,120],[1840,1070,120],[160,1050,120]];
// ================================================================ a  Einstieg
sh('a1',{bg:'strand',lit:'nebel',cam:[1000,655,1.42,985,680,1.6],ease:'s',fx:c=>nebel(c,560),hud:(c,q)=>txt(c,'1923',1560,230,210,{k:pop(q.on('a1:1')+.1),rot:-.04,col:'#ffd93b'})},(c,q)=>{ F(c,'bub',{x:730,y:960,s:1.12,dir:.55,look:[.8,.6],mouth:'o',eye:'wide',brow:.5,crouch:.0,L:[-60,-190],R:[118,-190],lean:.06}); N.ei(c,1090,930,1.25,{riss:C((q.t-.2)/1.4),wackel:q.t>.25?1:0}); steine(c,VORN.slice(0,5)); });
sh('a1:6',{bg:'v_ei',cam:[960,470,1.5,960,540,1.04],ease:'o',fx:(c,q)=>K.rays(c,960,470,18,`rgba(255,240,170,${.16*C(1-q.t/2)})`,q.t*.1),hud:(c,q)=>D.blitz(c,q.t,.16)},()=>{});
sfx('ei_riss','a1:2',.8); sfx('harfe_glanz','a1:6',.8); bed('see_ufer','a1','a2',.6);
// ---- a2 Tonne
sh('a2',{bg:'hof',lit:'day',cam:[960,560,1.12,960,520,1.3],hud:(c,q)=>tag(c,'FRIDAY',q.wx(1330),q.wy(270),{k:pop(q.on('a2:1')),fs:112,rot:.05,tx:q.wx(1090),ty:q.wy(430)})},(c,q)=>{ F(c,'agnes',{x:540,y:985,s:1.18,dir:.4,look:[.7,-.1],eye:'half',mouth:'flat',brow:.4,L:[40,-226],R:[-34,-206]}); R.tonne(c,{x:970,y:985,s:1.18,voll:1},c=>hals(c,0,-270,170+sin(q.t*3)*8,1.0,{mouth:'open',eye:'happy',dir:.1})); for(let i=0;i<5;i++) D.tropf(c,970+(i-2)*70,600-abs(sin(q.t*5+i))*60,1.2,'#cfeaf7'); });
sfx('platsch','a2:1',.6); sfx('plopp','a2:1',.4);
sh('a2:8',{bg:'hof',lit:'winter',tr:['push',.22,1],cam:[960,560,1.05,960,520,1.2],fx:c=>D.schnee(c,90,{v:120,wind:20}),hud:(c,q)=>tag(c,'CHRISTMAS',q.wx(1480),q.wy(200),{k:pop(q.on('a2:9')-.02),fs:104,rot:.04,col:'#d8362a',ink:'#fff',tx:q.wx(1240),ty:q.wy(330)})},(c,q)=>{ c.fillStyle='rgba(244,248,255,.92)'; c.beginPath(); c.ellipse(960,1040,1100,130,0,0,TAU); c.fill(); R.truemmer(c,1040,960,1.35); N.baby(c,{x:1040,y:985,s:2.35,mouth:'smile',eye:'wide',look:[-.7,.5],shadow:0}); c.save(); c.translate(1040,652); c.rotate(.08); c.strokeStyle=INK; c.lineWidth=30; c.beginPath(); c.ellipse(0,0,112,30,0,0,PI); c.stroke(); c.strokeStyle='#8b96a0'; c.lineWidth=17; c.stroke(); c.restore(); F(c,'agnes',{x:430,y:985,s:1.18,dir:.4,look:[.9,-.3],eye:'half',mouth:'flat',brow:1,L:[42,-226],R:[-36,-206]}); });
sfx('holz_bruch','a2:8',.9); sfx('platsch','a2:8',.7);
// ---- a3 Name
sh('a3',{bg:'stube',lit:'feuer',tr:['push',.25,1],cam:[960,560,1.1,960,540,1.22],hud:(c,q)=>{ tag(c,'AGNES',q.wx(560),q.wy(236),{k:pop(q.on('a3:5')-.02),fs:100,rot:-.04,tx:q.wx(640),ty:q.wy(420)}); tag(c,'AGNES',q.wx(1340),q.wy(300),{k:pop(q.on('a3:6')+.12),fs:100,rot:.04,tx:q.wx(1230),ty:q.wy(470)}); }},(c,q)=>{ const w=q.on('a3:5')>-.1; F(c,'agnes',{x:700,y:990,s:1.3,dir:w?.35:0,look:w?[.8,.1]:[0,0],eye:'half',mouth:'flat',brow:.6,L:[40,-222],R:[-34,-204]}); N.baby(c,{x:1200,y:990,s:1.75,dir:-.3,look:[-.8,-.1],eye:w?'half':'dot',mouth:w?'flat':'smile'}); });
sfx('plopp','a3:5',.5); sfx('plopp','a3:6+.14',.5);
const see2=(c,q)=>{ c.fillStyle='rgba(12,24,44,.45)'; c.fillRect(-50,-50,2020,1200); };
sh('a3:7',{bg:'stube',lit:'feuer',tr:['push',.2,1],cam:[960,470,1.0,960,470,1.08],back:c=>shade(c,.42,'30,16,14')},(c,q)=>{ R.schild(c,'AGNES',960,450,{k:pop(q.t+.1,.18),w:1080,h:330,fs:230}); const k=easeOut(C((q.on('a3:12')-.05)/.22)); if(k>0){ stroke(c,[[430,560],[L(430,960,k),L(560,460,k)],[L(430,1500,k),L(560,340,k)]],54,INK); stroke(c,[[430,560],[L(430,960,k),L(560,460,k)],[L(430,1500,k),L(560,340,k)]],38,'#d8362a'); } });
sfx('pinsel','a3:12',.8);
sh('a3:13',{bg:'see',lit:'night',cam:[960,600,1.0,960,500,1.14],ease:'o',back:see2,fx:(c,q)=>{ const k=C((q.on('a3:17')+.02)/.12); if(k>0&&k<1){ c.fillStyle=`rgba(230,240,255,${.6*(1-k)})`; c.fillRect(-50,-50,2020,1200); } nebel(c,900,6,.3); },hud:(c,q)=>txt(c,'NESSIE',960,250,330,{k:pop(q.on('a3:17')-.02,.2),col:'#ffd93b',lw:52})},(c,q)=>{ const k=smooth(C((q.t+.1)/1.3)); N.nessie(c,{x:960,y:960,s:1.7,h:300,hoch:.35+.65*k,buckel:3,dir:0,eye:q.on('a3:17')>.1?'happy':'half',mouth:q.on('a3:17')>.1?'smile':'flat',ks:1.2}); wasser(c,985,{col:'#16283e',col2:'#24405c'}); });
sfx('donner','a3:13',.7); sfx('gong','a3:17',.9); bed('wasser_dunkel','a3:13','a4',.5);
// ---- a4 die ganze Welt sucht
sh('a4',{bg:'lager',lit:'winter',cam:[960,560,1.25,960,560,1.02],ease:'o',tr:['push',.22,1],fx:c=>D.schnee(c,50,{v:80,wind:20})},(c,q)=>{ const L_=[[250,0],[560,1],[1380,0],[1690,1]]; F(c,'jaeger',{x:960,y:960,s:1.28,dir:sin(q.t*2.2)*.6,look:[sin(q.t*2.2),-.1],eye:'half',mouth:'flat',R:[78,-376],L:[-70,-190],holdR:c=>{ ink(c,R.rr(-34,-30,64,34,8),'#3a2a26',{lw:5}); }}); L_.forEach(([x,i],n)=>fotograf(c,x,975,1.08,i,{dir:(n<2?-1:1)*.35*(sin(q.t*1.7+n)>0?1:-1),mouth:'o'})); });
sfx('menge','a4',.6);
sh('a4:8',{cam:[960,540,1.0,960,540,1.1],back:c=>{ c.fillStyle='#2a2f3a'; c.fillRect(-20,-20,1960,1120); },hud:(c,q)=>D.blitz(c,q.t-.42,.16)},(c,q)=>{ [[430,470,2.7,0],[1490,450,2.7,.18],[960,600,3.6,.42]].forEach(([x,y,s,d],i)=>{ const u=q.t-d; R.kamh(c,x,y,s,{rot:(i-1)*.07}); if(u>0&&u<.2) stern(c,x-28*s,y-62*s,(80+240*u/.2)*1.6); }); });
sfx('kamera','a4:8',.9); sfx('kamera','a4:8+.2',.9); sfx('kamera','a4:8+.42',1);
sh('a4:10',{cam:[960,540,1.0,960,540,1.12],back:c=>{ c.fillStyle='#10201c'; c.fillRect(-20,-20,1960,1120); }},(c,q)=>R.sonar(c,960,540,470,{ziele:[R.echo(.3,-.28,1.15,{a:C((q.t-.2)/.2)})]}));
sfx('ping','a4:10+.1',.9);
sh('a4:12',{bg:'see',lit:'storm',cam:[930,560,1.2,1010,540,1.35],ease:'o',shake:(t,on)=>on('a4:14')>0&&on('a4:14')<.25?10:0,fx:c=>wasser(c,900,{col:'#1b3148',col2:'#2c4c68',am:16})},(c,q)=>{ const z=sin(q.t*2)*8; R.boote(c,820,900+z,2.6,{}); R.harpune(c,1080,770+z,1.7,{rot:-.12}); F(c,'jaeger',{x:760,y:930+z,s:1.15,dir:.6,look:[.9,0],eye:'half',mouth:'grin',shadow:0,nolegs:1,R:[210,-240],L:[-20,-200]}); });
sfx('metall','a4:14',.9);
// ---- a5 niemand hat sie gefunden
sh('a5',{bg:'see',lit:'day',tr:['push',.22,-1],cam:[960,560,1.05,960,560,1.12],hud:(c,q)=>stamp(c,'NOT FOUND',960,610,pop(q.on('a5:2')-.02,.14),{fs:190,rot:-.12})},(c,q)=>{ R.papier(c,960,478,.98,{w:640,h:820,rot:.02,k:1,col:'#efdcae'},(c,w,h)=>{ txt(c,'WANTED',0,-306,118,{col:'#3a1d14',lw:0,font:K.F.oldsc}); c.fillStyle='#d9c08a'; c.fillRect(-250,-220,500,400); N.nessie(c,{x:60,y:160,s:.72,h:300,buckel:1,eye:'half',mouth:'flat',trocken:1}); c.strokeStyle=INK; c.lineWidth=6; c.strokeRect(-250,-220,500,400); txt(c,'£20,000',0,290,130,{col:'#8a1f1a',lw:0}); }); });
sfx('blatt','a5',.6); sfx('stempel','a5:2',.9);
sh('a5:4',{bg:'steg_tag',lit:'sommer',cam:[900,560,1.12,960,540,1.28],ease:'s'},(c,q)=>{ N.nessie(c,{x:1230,y:830,s:1.3,h:300,buckel:2,dir:-.3,look:[-.4,-.7],eye:'wide',mouth:'flat',neig:-20}); c.save(); c.translate(1204,560); c.rotate(sin(q.t*1.6)*.03); line(c,-140,-64,-60,-100,6); line(c,140,-64,60,-100,6); R.schild(c,'NOT A MONSTER',0,0,{w:430,h:120,fs:58}); c.restore(); R.ente(c,1206,330+sin(q.t*1.3)*4,.62,{wasser:1}); F(c,'bub',{x:470,y:705,s:1.12,dir:.1,look:[0,0],eye:'dot',mouth:'o',brow:.4,R:[30,-352],L:[-62,-180],holdR:c=>{ line(c,0,-6,4,-40,15); line(c,0,-6,4,-40,9,'#f8d5b0'); }}); });
sfx('psst','a5:4',.7); sfx('ente','a5:7',.6);
sh('a5:8',{bg:'werkbank',tr:['push',.2,1],cam:[960,540,1.0,960,540,1.06],back:c=>shade(c,.35,'30,16,14')},(c,q)=>{ karte(c,390,500,-.07,pop(q.on('a5:8')+.05),'#7fb0c8',()=>{ R.uboot(c,10,60,1.35,{hals:0,bob:1}); },'toy submarine'); karte(c,960,520,.03,pop(q.on('a5:12')),'#c9a98a',()=>{ R.schirmst(c,0,220,1.45,{}); },'umbrella stand'); karte(c,1530,500,.08,pop(q.on('a5:16')+.1),'#9ab8d8',()=>{ F(c,'agnes',{x:0,y:330,s:1.12,eye:'half',mouth:'flat',brow:.6,L:[40,-222],R:[-34,-204],shadow:0}); },'Grandma'); });
sfx('karte','a5:8',.8); sfx('karte','a5:12',.8); sfx('karte','a5:16',.9);
// ---- a6 sie wartet
sh('a6',{bg:'tief',tr:['x',.4],cam:[960,560,1.05,960,540,1.22],lit:'unter',fx:c=>{ for(let i=0;i<12;i++){ const k=(G.t*.12+i*.137)%1; c.globalAlpha=.5*sin(k*PI); c.strokeStyle='#cfeee6'; c.lineWidth=4; c.beginPath(); c.arc(300+(i*251)%1400,1080-k*1100,7+i%4*4,0,TAU); c.stroke(); } c.globalAlpha=1; }},(c,q)=>{ N.baby(c,{x:1000,y:990,s:2.7,dir:-.1,look:[0,-.9],eye:'dot',mouth:'flat',shadow:0}); N.boot(c,1000,800,1.15,{rot:-.12}); });
sh('a6:7',{bg:'v_warten',tr:['x',.4],cam:[960,560,1.03,1040,470,1.25],ease:'s',fx:c=>nebel(c,760,5,.18)},()=>{});
sfx('herz','a6:7',.4);
sh('a6>1.35',{bg:'album',bgs:['v_ei'],cam:[960,540,1.0,960,520,1.06],tr:['page',.45],back:(c,q)=>album(c,q,'v_ei',{label:'1923. I found an egg.'})},()=>{});
sfx('blatt','a6>1.35',.8); sfx('kamera','a6>1.9',.4);
// ================================================================ b  Der schlechteste Dudelsack Schottlands
sh('b1',{bg:'dorf',lit:'day',tr:['push',.3,1],cam:[960,560,1.05,960,500,1.3],hud:(c,q)=>tag(c,'YOU, EIGHT',q.wx(1330),q.wy(330),{k:pop(q.on('b1:1')-.02),fs:100,rot:.04,tx:q.wx(1070),ty:q.wy(480)})},(c,q)=>{ F(c,'bub',{x:960,y:985,s:1.45,mouth:'smile',eye:'dot',R:[96,-330+sin(q.t*11)*16],L:[-62,-180]}); });
sfx('moewe','b1',.5); bed('dorf_luft','b1','b3',.4);
sh('b1:2',{bg:'see_oben',cam:[560,620,2.2,960,540,1.0],ease:'s',hud:(c,q)=>{ tag(c,'small village',q.wx(330),q.wy(285),{k:pop(q.on('b1:6')-.02),fs:84,rot:-.04,tx:q.wx(480),ty:q.wy(430)}); txt(c,'VERY BIG LAKE',q.wx(1010),q.wy(760),130,{k:pop(q.on('b1:11')-.02),rot:-.06,col:'#dff2fb'}); }},()=>{});
sfx('wind_leise','b1:2',.5); sfx('plopp','b1:6',.4); sfx('plopp','b1:11',.6);
sh('b1:13',{bg:'dorf',lit:'day',cam:[960,560,1.35,960,500,1.5],shake:(t,on)=>on('b1:17')>.1?7:0,fx:(c,q)=>{ if(q.on('b1:17')>.1) schrei(c,960,560,330,980,18); }},(c,q)=>{ const an=q.on('b1:17')>.05; pfeifer(c,'bub',{x:960,y:990,s:1.45,an,n:4}); });
sfx('dudel_quak','b1:17+.05',1);
// ---- b2 Abstimmung
sh('b2',{bg:'dorf',lit:'day',tr:['push',.2,1],cam:[960,560,1.15,960,540,1.25]},(c,q)=>{ leute(c,[['mackay',420,{}],['mayor',760,{}],['macleod',1120,{}],['kerl',1470,{}]],985,1.12,{eye:'closed',mouth:'teeth',brow:1,L:[-92,-398],R:[92,-398],shiver:.5}); R.ente(c,1720,990,1.1,{hop:1,flip:1,boese:1,koffer:1}); });
sh('b2:3',{bg:'saal',lit:'warm',tr:['push',.22,1],cam:[960,520,1.0,960,470,1.12]},(c,q)=>{ R.abstimmung(c,960,440,floor(C((q.on('b2:3')-.1)/2.6)*42),C(q.on('b2:13')/.5),{s:1.12}); F(c,'mayor',{x:250,y:1000,s:1.2,dir:.4,look:[.8,-.2],eye:'half',mouth:'smile',R:[128,-330],L:[-66,-180]}); });
sfx('kreide','b2:3+.1',.6); sfx('kreide','b2:3+.9',.6); sfx('kreide','b2:3+1.7',.6);
sh('b2:10',{bg:'saal',cam:[960,540,1.0,960,540,1.06],back:c=>shade(c,.5,'20,30,24'),shake:t=>t<.18?12:0,hud:(c,q)=>{ txt(c,'42',610,470,560,{k:pop(q.t+.06,.16),col:'#ff6a4d',lw:66}); txt(c,':',960,430,360,{k:pop(q.on('b2:13')),lw:50}); txt(c,'1',1290,470,560,{k:pop(q.on('b2:14')-.02,.16),col:'#8fe06a',lw:66}); }},()=>{});
sfx('schlag','b2:12',.8); sfx('plopp','b2:14',.7);
sh('b2:15',{bg:'saal',lit:'warm',cam:[960,560,1.2,960,520,1.42],ease:'s'},(c,q)=>{ leute(c,[['macleod',330,{dir:.3}],['mackay',600,{dir:.3}],['kerl',1330,{dir:-.3}],['weib',1600,{dir:-.3}]],985,1.05,{eye:'half',mouth:'flat',brow:.7,look:[0,0],L:[42,-226],R:[-36,-206]}); F(c,'bub',{x:965,y:990,s:1.3,eye:'happy',mouth:'grin',R:[62,-452+sin(q.t*10)*12],L:[-62,-180]}); });
sfx('huesteln','b2:18+.2',.6);
// ---- b3 der alte Steg
sh('b3',{bg:'strasse',lit:'day',tr:['push',.25,1],cam:[900,560,1.05,1060,560,1.12]},(c,q)=>{ const x=L(420,1180,q.k); R.schild(c,'VILLAGE  2 MILES',420,470,{w:560,h:120,fs:66,rot:-.03}); line(c,420,530,420,930,18); line(c,420,530,420,930,10,'#a87243'); N.dudel(c,x-70,745,.9,{}); F(c,'bub',{x,y:940,s:1.12,dir:.55,look:[.8,.1],mouth:'sad',eye:'half',...walk(q.t*6,.7),L:[-40,-206]}); });
sfx('schritte','b3',.6);
sh('b3:14',{bg:'strand',lit:'nebel',tr:['x',.3],cam:[960,600,1.0,960,580,1.06],fx:c=>nebel(c,620,6,.4)},(c,q)=>{ F(c,'bub',{x:1130,y:800,s:.36,dir:-.2,mouth:'flat'}); N.dudel(c,1180,745,.3,{}); });
bed('see_ufer','b3:14','c1',.6); sfx('wind_leise','b3:14',.5);
sh('b3:20',{bg:'strand',lit:'nebel',cam:[700,820,1.7,1355,820,1.7],ease:'s',hud:(c,q)=>{ [['stone',470,560,'b3:22',0],['stone',880,590,'b3:22',.28],['stone',1290,540,'b3:22',.56],['stone?',1700,500,'b3:22',.95]].forEach(([s,x,y,a,d],i)=>tag(c,s,q.wx(x),q.wy(y),{k:pop(q.on(a)-d),fs:i===3?104:80,rot:(i%2?.04:-.04),col:i===3?'#ffd93b':undefined,tx:q.wx(x),ty:q.wy(y+150)})); }},(c,q)=>{ steine(c,[[470,880,140],[880,900,120],[1290,870,150]]); N.ei(c,1700,890,1.2,{}); steine(c,[[250,980,120],[670,985,110],[1090,990,130],[1510,985,110],[1890,980,120]]); });
sfx('plopp','b3:22',.4); sfx('plopp','b3:22+.28',.4); sfx('plopp','b3:22+.56',.4); sfx('plopp','b3:22+.95',.6);
// ---- b4 die Kuh auf der Treppe
sh('b4',{bg:'strand',lit:'nebel',cam:[960,560,1.3,960,520,1.45]},(c,q)=>{ const an=q.on('b4:4')>-.15; pfeifer(c,'bub',{x:960,y:985,s:1.35,an,n:4}); });
const treppe=(c)=>{ c.fillStyle='#f7efda'; c.fillRect(-40,-40,2000,1160); const q=rng(4); for(let i=0;i<40;i++){ c.fillStyle='rgba(160,130,80,.10)'; c.beginPath(); c.arc(q()*1920,q()*1080,4+q()*26,0,TAU); c.fill(); } for(let j=0;j<5;j++){ const P=[]; for(let i=-1;i<8;i++) P.push([i*270,250+i*96+j*28,1],[i*270+270,250+i*96+j*28,1]); stroke(c,P,8,INK,.05,.5,2120+j); } };
sh('b4:7',{cam:[960,540,1.0,1000,560,1.08],back:treppe,shake:(t)=>(t*3.4%1)<.2?8:0},(c,q)=>{ const u=q.t*2.5+.25, n=floor(u), f=u-n, x=-70+(n+f)*270, y=170+n*96+(f*96)-sin(f*PI)*150; R.kuh(c,x+100,y-10,.86,u*1.5); for(let i=0;i<5;i++){ const k=(q.t*1.3+i/5)%1; c.save(); c.globalAlpha*=sin(k*PI); K.note(c,x+90+cos(i*1.9)*(150+k*170),y-60+sin(i*1.9)*(110+k*150),1.5,INK,i%2); c.restore(); } });
sfx('kuh_treppe','b4:7',1);
sh('b4>.15',{bg:'strand',lit:'nebel',cam:[960,560,1.05,960,540,1.12],shake:4,fx:(c,q)=>{ for(let i=0;i<3;i++){ const k=C((q.t-.1-i*.22)/.9); if(k<=0||k>=1) continue; c.save(); c.translate(560+i*380,L(-80,900,easeIn(k))); c.rotate(PI+k*2); c.scale(.5,.5); R.ente(c,0,0,1,{wasser:1,zu:1,kopf:'#e9ecee',col:'#fbfbf6'}); c.restore(); } }},(c,q)=>pfeifer(c,'bub',{x:960,y:985,s:1.2,an:1,n:6}));
sfx('moewe_tot','b4>.3',.6);
// ---- b5 bis b8 das Ei
sh('b5',{bg:'strand',lit:'nebel',cam:[1080,680,1.5,1170,740,2.05],ease:'s'},(c,q)=>{ pfeifer(c,'bub',{x:600,y:950,s:.95,an:q.on('b5:10')<.5,n:3}); N.ei(c,1230,940,1.35,{riss:C((q.on('b5:10')+.1)/.5),wackel:q.on('b5:10')>-.5?1.2:0}); steine(c,[[1060,1010,110],[1420,1010,120],[880,1040,110],[1620,1040,130]]); });
sfx('ei_riss','b5:10',1);
const kopfauf=(c,q,k,o)=>{ N.schale(c,960,880,2.0,0); hals(c,960,900,L(30,235,k),1.75,{...o}); N.schale(c,960+4,L(800,900-235*1.75-86*1.75+30,k),1.35,1,.06+sin(q.t*3)*.04); c.save(); c.beginPath(); c.rect(600,884,720,400); c.clip(); N.schale(c,960,880,2.0,0); c.restore(); };
sh('b6',{bg:'strand',lit:'nebel',cam:[960,620,1.15,960,560,1.3],ease:'s'},(c,q)=>{ const k=easeOut(C((q.on('b6:2')+.05)/.8)); kopfauf(c,q,k,{mouth:'flat',eye:k<.5?'closed':'wide',look:[0,-.2],noblink:1}); steine(c,[[700,1040,130],[1230,1040,130],[470,1060,120],[1460,1060,120]]); });
sfx('ei_auf','b6:2',.9); sfx('plopp','b6:2+.3',.6);
sh('b6:6',{bg:'strand',lit:'nebel',cam:[960,560,1.28,960,560,1.36]},(c,q)=>{ F(c,'bub',{x:560,y:1060,s:1.5,dir:.6,look:[.9,.1],eye:'wide',mouth:'flat',brow:.6,L:[-60,-190],R:[72,-170]}); kopfauf2(c,1300,q,{dir:-.55,look:[-.9,-.2],eye:'wide',mouth:'flat',noblink:1}); });
function kopfauf2(c,x,q,o){ N.schale(c,x,900,1.6,0); hals(c,x,915,235,1.4,o); N.schale(c,x+2,915-235*1.4-86*1.4+24,1.08,1,.06+sin(q.t*3)*.04); c.save(); c.beginPath(); c.rect(x-300,902,600,400); c.clip(); N.schale(c,x,900,1.6,0); c.restore(); steine(c,[[x-190,1040,120],[x+190,1040,120]]); }
sh('b6:10',{bg:'strand',lit:'nebel',cam:[960,470,1.3,960,470,1.7],ease:'s'},(c,q)=>{ Hd(c,'bub',960,500,3.0,{look:[0,.2],eye:'wide',mouth:'flat',brow:.8,sweat:1}); });
sfx('trommel','b6:10',.6);
sh('b6:16',{bg:'strand',lit:'nebel',cam:[960,470,1.25,960,470,1.6],ease:'s'},(c,q)=>{ hals(c,960,1060,260,2.4,{look:[0,-.1],eye:'half',mouth:'flat',noblink:1}); });
sh('b7',{bg:'strand',lit:'morgen',pre:.0,cam:[960,560,1.2,960,540,1.3],shake:(t)=>t<.5?6:2,fx:(c,q)=>{ K.rays(c,960,540,18,'rgba(255,236,150,.22)',q.t*.2); N.noten(c,960,520,7,{nc:'#8a2a4a'}); }},(c,q)=>{ pfeifer(c,'bub',{x:560,y:1040,s:1.4,an:1,n:0,dir:.4}); kopfauf2(c,1300,q,{dir:-.4,look:[-.5,-.4],eye:'closed',mouth:'sing',tilt:sin(q.t*7)*.09}); });
sfx('sing_baby','b7',.9);
sh('b7>.35',{bg:'dorf',lit:'day',tr:['push',.2,1],cam:[960,540,1.05,960,540,1.12],shake:5},(c,q)=>{ leute(c,[['mayor',520,{}],['weib',900,{}],['matro',1280,{}]],985,1.15,{eye:'wide',mouth:'o',brow:1,L:[-92,-398],R:[92,-398]}); txt(c,'TWO?!',960,250,190,{k:pop(q.t-.35),rot:-.05,col:'#ffd93b'}); });
sfx('sing_fern','b7>.35',.8);
sh('b8',{bg:'strand',lit:'morgen',cam:[960,520,1.25,960,520,1.45],ease:'s'},(c,q)=>{ const w=q.on('b8:2')>.2; F(c,'bub',{x:640,y:1040,s:1.45,dir:.5,look:[.8,.1],eye:w?'happy':'wide',mouth:w?'grin':'o',tear:w?.7:0,L:[-60,-190],R:[84,-250]}); kopfauf2(c,1260,q,{dir:-.5,look:[-.9,-.1],eye:'happy',mouth:'smile'}); if(w) herzen(c,950,560,4,{s:.8,r:60}); });
sfx('herz','b8:2+.2',.7);
