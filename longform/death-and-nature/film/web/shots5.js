// Film 6, Kapitel o bis q: der Herbst kommt, Mrs. Pepper wird abgeholt, ein neues Leben
import {P,Y,K,D,sh,sfx,bed,F,Hd,katze,dackel,hamster,ball,blt,blume,mixc,vogelK,nest,pilz,du,mama,papa,kt,hin,gluehen,spriess,asche,flaeche,zweiF,reihe,KLA,herz,denk,sag,jahr,rahmen,herzen,kalender,uhr,zeitung,wasser,dunkel,spotl,nebel,regenS,tuer,fenster,tv,walk,idle,bgdraw,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_g.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp, schnee=D.schnee;
const KU=o=>({bg:'kueche',lit:'morgen',...o}), HD=o=>({bg:'haus_dschungel',lit:'dschn',...o}), HG=o=>({bg:'haus_gold',lit:'goldn',...o}), WZ=o=>({bg:'wohnzimmer',lit:'lampe',...o}), NU=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o}), SV=o=>({bg:'veranda_schnee',lit:'schneen',...o}), SS=o=>({bg:'strasse_schnee',lit:'schneen',...o}), WE=o=>({bg:'weg',lit:'schneen',...o});
const KIN={aermel:'#f08a34',cuff:'#d26c1f'}, PAP={aermel:'#2a2736',cuff:'#191622'};
const BH={hL:{b:'#f3eee0'},hR:{b:'#f3eee0'}};
// ================================================================ o  der Herbst
sh('o1',HD({tr:['iris',.45,960,540],cam:[960,560,1.1,960,560,1.18]}),(c,q)=>{ const X=min(1,q.t/1.6); papa(c,{k:'pam',x:L(1900,1500,X),y:1010,s:1.5,dir:-.3,look:[-.7,.2],mouth:'flat',...BH,...(X<1?walk(q.t*5,1):{}),y:1010}); F(c,'autb',{x:L(1650,1240,X),y:1010,s:1.22,dir:-.3,look:[-.7,.1],mouth:'flat',...(X<1?walk(q.t*6,1):{}),y:1010}); tuer(c,560,960,330,600,1,c=>{},{col:'#c98a4a',nr:'',hinten:'#ffd98a'}); mama(c,{x:560,y:985,s:1.36,eye:'half',mouth:'flat',look:[.6,.1],muede:1}); });
bed('grille','o1','o2',.7);
sh('o1:11',HD({cam:[960,470,1.44,960,430,1.8],ease:'s',tr:['push',.18,-1],hud:(c,q)=>tag(c,'MUSHROOM',330,560,{k:pop(q.on('o1:17')),fs:84,rot:-.05,tx:735,ty:700})}),(c,q)=>{ mama(c,{x:960,y:1110,s:1.72,eye:q.on('o1:15')>0?'half':'closed',mouth:'wavy',look:[.4,.2],muede:1,pilz:1}); });
sfx('plopp','o1:17',.5);
// ---- o2
sh('o2',HD({cam:[960,450,1.6,960,440,1.68],tr:['push',.16,1]}),(c,q)=>{ mama(c,{x:960,y:1110,s:1.74,eye:'half',mouth:'open',talk:q.on('o2:2')<0?1:0,look:[.6,.1],muede:1,pilz:1}); });
sh('o2:4',HD({cam:[960,450,1.6,960,440,1.68],tr:['push',.16,1]}),(c,q)=>{ papa(c,{k:'pam',x:960,y:1100,s:1.72,mouth:'flat',look:[-.6,L(.1,.8,C(q.on('o2:7')/.4))],...BH}); });
bed('uhrlauf_langsam','o2:4','o2:10',.4);
sh('o2:10',HD({cam:[960,560,1.16,960,560,1.26],ease:'s',tr:['push',.16,-1]}),(c,q)=>{ const u=smooth(C(q.on('o2:12')/.7)); mama(c,{x:620,y:1010,s:1.44,dir:.3,look:[.7,.5],eye:u>.5?'wide':'half',mouth:'flat',muede:1,pilz:1}); papa(c,{k:'pam',x:1300,y:1010,s:1.56,dir:-.3,look:[-.7,.2],mouth:'flat',L:[L(-62,-190,u),L(-190,-240,u)],...BH}); });
sfx('klavier_ton','o2:13',.6);
// ---- o3
sh('o2>.25',NU('#3a5a4a','#2c4438',{cam:[960,560,1.0,960,560,1.14],ease:'s',tr:['x',.2]}),(c,q)=>{ const k=smooth(C((q.t-.15)/.8)); P.griff(c,960,560,1.24,k,{arm:'#f4efe2',kk:'#8a5638',kind:'#6abf4e',kcuff:'#ffd23f',glatt:1}); if(q.t>.9){ gluehen(c,960,540,200+500*(q.t-.9),.8,'255,214,96'); P.ring(c,960,540,(q.t-.9)*900,{n:26,s:.4}); } });
sfx('herzschlag','o2>.4',.8); sfx('glanz_tief','o2>1.1',.9);
sh('o2>1.45',HD({lit:'goldn',bgs:['haus_gold'],cam:[960,560,1.2,960,560,1.0],ease:'o',tr:['x',.14]}),(c,q)=>{ P.kreis(c,960,640,30+q.t*1500,c=>bgdraw(c,'haus_gold'),{s:.46}); mama(c,{k:q.t>.35?'mag':'mam',x:760,y:1010,s:1.36,dir:.2,look:[.6,.1],eye:'happy',mouth:'smile',gold:q.t>.35?1:0,R:[130,-200]}); papa(c,{k:'pam',x:1130,y:1010,s:1.5,dir:-.2,look:[-.6,.1],mouth:'smile',L:[-136,-176],...BH}); });
sfx('impact_gold','o2>1.45',.7); sfx('streich_lang','o2>1.6',.6);
sh('o3-.1',{bg:'v_welle',cam:[960,540,1.3,960,540,1.03],ease:'o',tr:['x',.2]},(c,q)=>{ P.laubR(c,30,21,{v:160,s:.4,w:-160}); });
sh('o3:5+.05',NU('#2a2450','#5a3a6a',{cam:[960,540,1.0,960,540,1.12],tr:['x',.2]}),(c,q)=>{ for(let i=0;i<40;i++) dot(c,(i*397)%1920,(i*211)%1080,2+i%3,'rgba(255,255,255,.7)'); P.globus(c,960,520,360,smooth(C((q.t)/1.3)),q.t*.4); });
sfx('glanz','o3:5',.6);
// ---- o4 alles loest sich auf
sh('o4-1.05',{bg:'strasse_gold',lit:'goldn',cam:[960,560,1.0,960,560,1.06],tr:['push',.18,1]},(c,q)=>{ const t=q.on('o4:2'); F(c,'aut',{x:1300,y:1010,s:0.001}); F(c,'post',{x:640,y:1010,s:1.36,eye:t>.2?'happy':'wide',mouth:t>.2?'grin':'yuck',look:[.3,-.5],L:t>.2?[-110,-320]:[-110,-340+30*sin(q.t*14)],R:t>.2?[110,-320]:[110,-340-30*sin(q.t*14)]}); const n=Math.round(46*(1-C((t+.35)/.6))); if(n>0) P.schwarm(c,960,420,560,n,.34,4); for(let i=0;i<14;i++){ const u=C((t+.35-i*.03)/.8); if(u>0&&u<1) P.muecke(c,300+i*100,420+(i*67)%200+u*u*560,.3,{}); } P.laubR(c,18,22,{v:120,s:.34}); });
bed('muecke','o4-1.0','o4:1',.8); sfx('stille_plopp','o4:3',.5);
sh('o4:4',{bg:'strasse_gold',lit:'goldn',cam:[960,480,1.6,960,470,1.7],tr:['push',.16,1],hud:(c,q)=>txt(c,q.on('o4:6')>0?'PHEW.':'HIC!',1560,230,140,{k:q.on('o4:6')>0?pop(q.on('o4:6')):pop(q.t,.1),rot:.06,col:q.on('o4:6')>0?'#8fe07a':'#8fd8ff'})},(c,q)=>{ const g=q.on('o4:6')>0; F(c,'post',{x:900,y:1110-(!g&&q.t<.16?40:0),s:1.7,eye:g?'happy':'wide',mouth:g?'smile':'o',look:[.1,0]}); P.laubR(c,10,23,{v:110,s:.3}); });
sfx('hicks','o4:4',.7); sfx('ding','o4:6',.4);
sh('o4:7',{bg:'klasse',cam:[960,380,1.5,960,400,1.4],tr:['push',.16,1],shake:t=>t>.3?7:0},(c,q)=>{ const w=q.on('o4:9')>-.2?.5*sin(q.t*26):0; c.save(); c.translate(960,210); c.rotate(w); ink(c,curve([[-130,190,1],[-96,140],[-78,40],[0,-16],[78,40],[96,140],[130,190,1]],true,.7,.6,8450),'#ffc83a',{lw:9}); dot(c,0,208,24,'#8a5f1e'); c.restore(); if(w) K.lines(c,960,330,240,330,14,'rgba(255,240,150,.95)',9,.1); reihe(c,1060,1.12,3,[440,700,960,1220,1480],{mouth:'grin',eye:'happy',look:[0,-.4],je:i=>({L:[-80,-330],R:[80,-330]})}); });
sfx('schulglocke','o4:9',.9); sfx('jubel_klein','o4:9+.2',.6);
const KINO=(c,q,f)=>{ ink(c,P.rr(440,130,1040,560,8),'#f4f6f8',{lw:9,sh:0}); c.save(); c.beginPath(); c.rect(448,138,1024,544); c.clip(); f(c); c.restore(); for(let r=0;r<2;r++) for(let i=0;i<9;i++){ const x=100+i*220+(r?100:0), y=1000+r*90; c.fillStyle=r?'#120c1a':'#1d1526'; c.beginPath(); c.ellipse(x,y-120,62,68,0,0,TAU); c.fill(); c.beginPath(); c.ellipse(x,y+30,112,110,0,0,TAU); c.fill(); } };
sh('o4:11-.15',{bg:'aula',cam:[960,460,1.24,960,440,1.4],ease:'s',tr:['push',.16,1]},(c,q)=>{ KINO(c,q,c=>{ c.fillStyle='#120c1a'; c.fillRect(400,100,1200,700); txt(c,'THE END',960,400,210,{k:pop(q.on('o4:15')+.05),col:'#ffd23f',font:K.F.old,lw:0}); }); if(q.on('o4:16')>0) K.confetti(c,q.on('o4:16'),46); });
bed('applaus','o4:16','o4:19',.7);
sh('o4:17',KU({lit:'lampe',cam:[1100,540,1.36,1100,540,1.44],tr:['push',.16,1],hud:(c,q)=>sag(c,'WELL, ANYWAY.',q.wx(900),q.wy(270),{fs:84,k:pop(q.on('o4:21')),tx:230,ty:110})}),(c,q)=>{ kt(c,[['onk',1350,1.36,{dir:-.2,look:[-.5,.1],mouth:q.on('o4:22')>0?'smile':'open',talk:1,L:[-90,-240]}],['aut',700,1.2,{dir:.2,eye:q.on('o4:22')>0?'wide':'half',mouth:q.on('o4:22')>0?'grin':'flat',look:[.5,.1]}]],{}); });
sfx('klavier_ton','o4:22',.3);
// ---- o5 ein ganzer Herbst in einer Nacht
sh('o5',{bg:'huegel_gold',lit:'goldn',cam:[960,560,1.0,960,560,1.1],tr:['iris',.45,960,540],hud:(c,q)=>{ const h=(21+q.t*2.2)%12; uhr(c,1660,220,110,h); }},(c,q)=>{ const k=C(q.t/3.2); P.baumK(c,520,1000,2.4,1,{col:mixc('#ef8a2c','#c8602a',k),kahl:k>.85?1:0}); P.baumK(c,1330,990,2.1,1,{col:mixc('#f5cf3c','#d2482a',k),kahl:k>.72?1:0}); P.laubR(c,46,24,{v:260,s:.4,w:-140}); });
bed('rauschen_wind','o5','o5:8',.7); bed('uhrlauf','o5:3','o5:7',.4);
sh('o5:8',NU('#2a2f5e','#8a6a7a',{cam:[960,440,1.24,960,620,1.24],ease:'s',tr:['x',.25]}),(c,q)=>{ stroke(c,[[-40,300],[420,250],[760,330],[1040,290]],46,INK,.7,.4,8460); stroke(c,[[-40,300],[420,250],[760,330],[1040,290]],30,'#6a4a3a',.7,.4,8460); const t=q.on('o5:12'); const x=1030+(t>0?70*sin(t*3):0), y=350+(t>0?t*300:0); P.ahorn(c,x,y,1.3,t>0?.6*sin(t*3+1):.1*sin(q.t*4),1,{}); });
sfx('stille_plopp','o5:12',.4);
const SOFA=(c)=>{ ink(c,P.rr(420,560,1080,330,60),'#b8543a',{lw:9}); ink(c,P.rr(380,680,170,300,50),'#c8623f',{lw:8}); ink(c,P.rr(1370,680,170,300,50),'#c8623f',{lw:8}); ink(c,P.rr(520,790,880,170,40),'#d2704a',{lw:8}); };
sh('o5:15',WZ({cam:[960,560,1.16,960,560,1.3],ease:'s',tr:['x',.25]}),(c,q)=>{ SOFA(c); papa(c,{k:'pas',x:1130,y:1000,s:1.5,sit:110,shadow:0,mouth:'smile',look:[-.5,.6],eye:'half',L:[-104,-200],...BH}); mama(c,{k:'mag',x:810,y:1010,s:1.32,sit:90,shadow:0,eye:'closed',mouth:'smile',tilt:.22,lean:.12,gold:1,schlaf:1}); P.zzz(c,640,330,1.0); });
sfx('klavier_ton','o5:18',.5); bed('kamin','o5:15','o5:23',.6);
sh('o5:23',{bg:'flur',lit:'nachtb',cam:[900,560,1.1,1000,560,1.16],ease:'s',tr:['push',.2,1],fx:(c,q)=>shade(c,.22,'10,10,34')},(c,q)=>{ const X=L(560,1240,C(q.t/2.3)); for(let i=0;i<9;i++) if(200+i*120<X-60) P.ahorn(c,200+i*120,975+(i%2)*14,.34,i*1.7,.3+(i%4)*.22,{}); const w=walk(q.t*4,1); papa(c,{k:'pas',x:X,y:1000,s:1.5,dir:.3,look:[.4,.5],mouth:'smile',eye:'half',L:[-120,-232],R:[120,-232],...BH,...w,y:1000}); c.save(); c.translate(X+30,1000-250*1.5); c.rotate(-PI/2+.16); mama(c,{k:'mag',x:0,y:330,s:.98,eye:'closed',mouth:'smile',gold:1,shadow:0,schlaf:1,nolegs:1}); c.restore(); F(c,'pas',{x:X,y:1000,s:1.5,dir:.3,onlyarms:2,L:[-120,-232],R:[120,-232],...BH,shadow:0}); });
bed('schritte_flur','o5:23','o5:27',.35);
sh('o5:28-.1',{bg:'schlafzimmer',lit:'nachtb',cam:[1200,560,1.2,1320,560,1.3],ease:'s',tr:['x',.2],fx:(c,q)=>{ const g=q.on('o5:30'); if(g>0) shade(c,.62*C(g/.08),'8,10,34'); }},(c,q)=>{ const u=smooth(C(q.on('o5:29')/.35)); papa(c,{k:'pas',x:1290,y:1010,s:1.5,dir:.2,look:[.6,.1],mouth:'smile',eye:'half',R:[L(62,150,u),L(-190,-250,u)],...BH}); });
sfx('klick','o5:30',.8);
// ---- o6
sh('o6-.55',{bg:'haus_schnee',lit:'schneen',cam:[960,520,1.0,960,560,1.12],ease:'s',tr:['x',.6]},(c,q)=>{ schnee(c,120,{v:110,wind:20}); });
sfx('glanz','o6:3',.4); bed('wind_leise','o6-.5','p1',.5);
sh('o6>.1',{bg:'haus_schnee',lit:'schneen',cam:[960,430,1.5,960,430,1.6],tr:['x',.4],ohneText:1},(c,q)=>{ F(c,'autw',{x:960,y:1120,s:1.6,look:[.1,-.8],eye:'wide',mouth:'smile',L:[-80,-300],R:[80,-300]}); schnee(c,150,{v:120,wind:20,seed:8}); });
// ================================================================ p  Mrs. Pepper
sh('p1',{bg:'flur',lit:'nachtb',cam:[960,560,1.1,960,560,1.18],tr:['iris',.45,960,540]},(c,q)=>{ papa(c,{k:'pab',x:1080,y:1010,s:1.6,mouth:'flat',look:[-.5,.3],dir:-.2,R:[110,-250],holdR:c=>{ c.save(); c.scale(-1,1); P.sense(c,-6,60,.62,.1); c.restore(); },L:[-62,-196],hL:{b:'#f3eee0'}}); });
sfx('klinge','p1:3',.4);
sh('p1:7',{bg:'flur',lit:'nachtb',cam:[900,560,1.16,900,550,1.26],tr:['push',.18,1],hud:(c,q)=>sag(c,'WANT TO COME?',q.wx(690),q.wy(200),{fs:84,k:pop(q.on('p1:16')),tx:250,ty:110})},(c,q)=>{ papa(c,{k:'pab',x:1160,y:1010,s:1.6,mouth:q.on('p1:16')>0?'smile':'flat',look:[-.6,.4],dir:-.25,L:[-130,-230],R:[110,-250],holdR:c=>{ c.save(); c.scale(-1,1); P.sense(c,-6,60,.62,.1); c.restore(); },hL:{b:'#f3eee0'}}); F(c,'autw',{x:640,y:1010,s:1.32,dir:.3,look:[.7,-.4],eye:q.on('p1:20')>0?'wide':'dot',mouth:q.on('p1:20')>0?'o':'flat'}); });
sfx('klavier_ton','p1:21',.5);
// ---- p2 bis p4
const BANK=(c)=>{ ink(c,P.rr(560,800,800,44,10),'#a86f3f',{lw:8}); for(const x of [600,1320]) ink(c,P.rr(x-14,840,28,170,6),'#8a5630',{lw:7}); ink(c,P.rr(560,640,800,60,10),'#b98050',{lw:7}); for(const x of [580,1340]) ink(c,P.rr(x-12,640,24,170,6),'#8a5630',{lw:6}); ink(c,curve([[556,646],[760,618],[1000,630],[1200,616],[1364,646,1]],true,.6,.6,8470),'#fff',{lw:5,sh:0}); };
const PORCH=(c,o={})=>{ BANK(c); F(c,'pep',{x:960,y:1010,s:1.36,sit:100,shadow:0,mouth:'smile',eye:'dot',look:[0,.1],L:[-56,-200],R:[56,-200],...o.pe}); if(o.koffer!==0) P.koffer(c,1290,1010,1.0,{}); };
sh('p2',SV({cam:[960,560,1.0,960,570,1.14],ease:'s',tr:['page',.4]}),(c,q)=>{ PORCH(c,{}); schnee(c,110,{v:110,wind:20}); });
sh('p2:8',SV({cam:[960,520,1.5,960,510,1.6],tr:['push',.16,1]}),(c,q)=>{ PORCH(c,{pe:{look:[-.6,-.1],mouth:'open',talk:q.on('p2:10')<0?1:0}}); schnee(c,70,{v:110,wind:20}); });
sh('p3',SV({cam:[960,470,1.44,960,460,1.52],tr:['push',.16,-1]}),(c,q)=>{ papa(c,{k:'pab',x:1080,y:1080,s:1.66,mouth:'flat',talk:0,look:[.6,.5],dir:.2,L:[-62,-240],R:[62,-240],...BH}); F(c,'autw',{x:620,y:1080,s:1.36,dir:.2,look:[.7,0],mouth:'smile'}); schnee(c,70,{v:110,wind:20,seed:8}); });
sh('p4',SV({cam:[960,520,1.5,960,510,1.64],ease:'s',tr:['push',.16,1]}),(c,q)=>{ const u=smooth(C(q.on('p4:4')/.5)); PORCH(c,{pe:{look:[-.5,.1],mouth:'smile',eye:q.on('p4:7')>0?'happy':'dot',R:[L(56,100,u),L(-200,-300,u)]}}); if(u>.1) P.ahorn(c,960+L(56,100,u)*1.36+16,1110-L(200,300,u)*1.36-20,.7,.15,1,{}); schnee(c,70,{v:110,wind:20}); });
sfx('klavier_ton','p4:7',.4);
// ---- p5 der Weg
const GEH=(c,q,k,X,sp,o={})=>{ const w=walk(q.t*sp,1); papa(c,{k:'pab',x:X+330,y:1010,s:1.5,dir:.25,look:[.3,.1],mouth:'smile',R:[80,-190],holdR:c=>P.koffer(c,10,190,.62,{}),hL:{b:'#f3eee0'},...walk(q.t*sp*.8,1),y:1010}); F(c,k,{x:X,y:1010,s:o.s||1.34,dir:.2,look:[.5,0],mouth:'smile',eye:o.eye||'dot',...w,y:1010}); F(c,'autw',{x:X-300,y:1010,s:1.22,dir:.25,look:[.6,.0],mouth:'smile',...walk(q.t*sp*1.1,1),y:1010}); };
sh('p5',SS({cam:[960,560,1.0,960,560,1.06],tr:['x',.3]}),(c,q)=>{ GEH(c,q,'pep',760+q.t*40,3.2); schnee(c,120,{v:110,wind:-30}); });
bed('schritte_schnee','p5','p6',.6);
sh('p5:15',SS({cam:[900,540,1.44,960,530,1.5],tr:['x',.2],hud:(c,q)=>txt(c,'101',1560,250,220,{k:pop(q.on('p5:20')),col:'#f0a8ff'})}),(c,q)=>{ const X=840+q.t*26; F(c,'pep',{...walk(q.t*2.6,1),x:X,y:1010,s:1.4,dir:.2,look:[.5,.2],mouth:'smile',eye:'dot'}); schnee(c,100,{v:110,wind:-30}); });
sh('p5:23',SS({cam:[900,560,1.12,960,560,1.16],tr:['x',.2],hud:(c,q)=>txt(c,String(Math.round(L(101,70,C(q.t/2)))),230,220,190,{k:1,col:'#f0a8ff'})}),(c,q)=>{ GEH(c,q,q.t<.9?'pep':'pep2',780+q.t*60,q.t<.9?3.4:5); if(q.t>.8&&q.t<1.4) K.glow(c,780+q.t*60,620,340*(1-abs(q.t-1.1)/.3),'255,240,190',.9); schnee(c,90,{v:110,wind:-40}); });
sfx('glanz','p5:27',.5);
sh('p5:29',SS({cam:[700,540,1.36,1180,540,1.36],tr:['x',.2],hud:(c,q)=>txt(c,String(Math.round(L(70,19,C((q.t-.1)/2.7)))),1560,250,220,{k:1,col:'#f0a8ff'})}),(c,q)=>{ const u=C(q.t/(q.d||4)), k=q.t<.8?'pep2':q.t<2.0?'pep3':'pep4', X=700+480*u-60; F(c,k,{...walk(q.t*(q.t<.8?5.4:q.t<2?6.6:8.4),1),x:X,y:1010,s:1.42,dir:.25,look:[.6,-.1],mouth:q.t>2?'grin':'smile',eye:q.t>2.6?'happy':'dot'}); for(const z of [.8,2.0]) if(abs(q.t-z)<.3) K.glow(c,X,620,420*(1-abs(q.t-z)/.3),'255,240,190',.95); schnee(c,100,{v:120,wind:-140}); });
sfx('glanz','p5:32',.5); sfx('glanz','p5:37',.6);
// ---- p6 das Licht
sh('p6',WE({cam:[960,560,1.0,960,520,1.16],ease:'s',tr:['x',.35]}),(c,q)=>{ K.glow(c,960,470,360+30*sin(q.t*2),'255,236,180',.8); schnee(c,120,{v:100,wind:10}); });
sfx('glanz_tief','p6:9',.6);
sh('p6:10',WE({cam:[960,540,1.2,960,520,1.34],ease:'s',tr:['push',.18,1]}),(c,q)=>{ papa(c,{k:'pab',x:1330,y:1010,s:1.5,dir:-.2,look:[-.6,.3],mouth:'smile',R:[80,-190],holdR:c=>P.koffer(c,10,190,.62,{}),hL:{b:'#f3eee0'}}); F(c,'pep4',{x:960,y:1010,s:1.36,look:[.4,-.1],eye:'wide',mouth:q.on('p6:13')>0?'open':'flat',talk:q.on('p6:13')>0&&q.on('p6:17')<0?1:0,brow:-.6,L:[-30,-262],R:[30,-262]}); F(c,'autw',{x:620,y:1010,s:1.2,dir:.2,look:[.7,-.1],mouth:'flat'}); schnee(c,80,{v:100,wind:10}); });
sfx('herzschlag','p6:15',.6);
// ---- p7 der Hund
sh('p6>.2',WE({cam:[960,560,1.0,960,560,1.1],ease:'s',tr:['x',.2]}),(c,q)=>{ K.glow(c,960,470,360,'255,236,180',.8); const t=q.t-.5; if(t>0){ const k=C(t/1.1); dackel(c,960+30*sin(k*9),L(520,640,k),L(.06,.34,k),{lauf:1,p:q.t*24,fr:1,f:1}); } schnee(c,90,{v:100,wind:10}); });
sfx('hund','p6>.7',.5); sfx('hund','p6>1.15',.6);
sh('p7-.1',{bg:'v_hund',cam:[960,560,1.36,960,540,1.03],ease:'o',tr:['push',.16,1]},(c,q)=>{ });
bed('hunde_lauf','p7:1','p7:12',.7); sfx('hund','p7:3',.8);
sh('p7:5',WE({cam:[960,640,1.2,960,660,1.3],tr:['push',.16,1]}),(c,q)=>{ const X=-260+q.t*620; dackel(c,X,960,1.5,{lauf:1,p:q.t*26,fr:0,f:1}); for(let i=0;i<6;i++) dot(c,X-160-i*50,960-((i*37)%70),12-i*1.5,'#fff'); schnee(c,70,{v:100,wind:-80}); });
sh('p7:12',WE({cam:[960,680,1.3,960,680,1.36],tr:['x',.14],shake:t=>t>.75&&t<1.1?14:0}),(c,q)=>{ const u=C((q.t-.5)/.5), X=min(L(300,1040,q.t/1.0),1040+q.t*40); const r=u<=0?0:u<1?u*PI*1.06:PI; if(q.t<2.0) { c.save(); c.translate(X,900-sin(u*PI)*150); c.rotate(r); dackel(c,0,u>0?70:60,1.5,{lauf:u<1?1:0,p:q.t*26,fr:0,f:1,sitz:0,shadow:u>0?0:1}); c.restore(); } else dackel(c,X,960,1.6,{sitz:1,fr:1,f:1}); if(u>=1) for(let i=0;i<5;i++) P.mit(c,X+cos(q.t*3+i*1.26)*150,(q.t<2?730:640)+sin(q.t*3+i*1.26)*26,.6,0,c=>ink(c,poly([0,-30],[9,-9],[30,-9],[13,5],[20,28],[0,13],[-20,28],[-13,5],[-30,-9],[-9,-9]),'#ffd23f',{lw:4})); schnee(c,60,{v:100,wind:-40}); });
sfx('boing','p7:15',.7); sfx('schnee_plumps','p7:17',.6); sfx('hund','p7>.2',.6);
// ---- p8
sh('p8-.3',WE({cam:[960,560,1.2,960,560,1.3],ease:'s',tr:['push',.18,-1]}),(c,q)=>{ const u=smooth(C(q.on('p8:3')/.5)); F(c,'pep4',{x:760,y:1010,s:1.44,dir:.25,look:[.6,.5],eye:'happy',mouth:'grin',tear:1,R:[L(62,140,u),L(-190,-300,u)],holdR:u>.2?c=>ball(c,8,-14,34):undefined}); dackel(c,1200,1000-26*abs(sin(q.t*7)),1.36,{sitz:1,fr:1,f:-1}); herzen(c,1190,520,6,{r:150,h:240,s:.8,col:'#ff6f8f'}); schnee(c,80,{v:100,wind:10}); });
sfx('tusch_klein','p8:6',.5); sfx('hund','p8:6+.3',.8);
sh('p8>.25',WE({cam:[960,560,1.1,960,520,1.3],ease:'s',tr:['x',.35],ohneText:1,fx:(c,q)=>K.glow(c,960,480,300+500*C(q.t/2),'255,240,200',.7)}),(c,q)=>{ const k=C(q.t/2.0), s=L(.86,.40,k), y=L(900,640,k); K.glow(c,960,470,520,'255,244,214',.95); c.save(); c.filter='brightness(.13)'; F(c,'pep4',{...walk(q.t*7,1),x:910+10*sin(q.t*6),y,s,eye:'closed',mouth:'none',shadow:0}); dackel(c,1060+20*sin(q.t*5),y,s*.7,{lauf:1,p:q.t*20,f:1,shadow:0}); c.restore(); const b=(q.t*1.3)%1; ball(c,1000+70*b,y-150*s-sin(b*PI)*130,16*s+5); schnee(c,90,{v:100,wind:10}); });
sfx('klavier_ton','p8>.6',.6); sfx('glanz_tief','p8>1.6',.6);
// ---- p9
sh('p9-.5',WE({cam:[960,520,1.2,960,500,1.36],ease:'s',tr:['x',.35]}),(c,q)=>{ F(c,'autw',{x:760,y:1010,s:1.34,dir:.2,look:q.on('p9:2')>0?[.5,-.4]:[.3,-.1],mouth:'smile',eye:q.on('p9:4')>0?'happy':'dot',tear:1,R:[128,-214]}); papa(c,{k:'pab',x:1130,y:1010,s:1.56,dir:-.2,look:q.on('p9:2')>0?[-.5,.4]:[-.3,-.1],mouth:'smile',eye:q.on('p9:4')>0?'happy':'dot',L:[-134,-176],...BH}); K.glow(c,960,360,600,'255,236,180',.35); schnee(c,90,{v:100,wind:10}); });
sfx('klavier_ton','p9:5',.5);
// ================================================================ q  neues Leben
sh('q1',{bg:'flur',lit:'ktag',tr:['iris',.5,960,540],cam:[960,560,1.6,960,560,1.76],ease:'s',hud:(c,q)=>tag(c,'RETIRED',q.wx(1230),q.wy(430),{k:pop(q.on('q1:5')),fs:88,rot:.06,tx:q.wx(1040),ty:q.wy(540)})},(c,q)=>{ ink(c,P.rr(760,420,400,50,8),'#8a5630',{lw:7}); for(const x of [840,960,1080]) stroke(c,[[x,466],[x,506],[x+16,512]],12,'#d9a53a',.5,.3,8480+x); P.handsch(c,960,600,.8,'#2a2631',-1.5+.04*sin(q.t*2),{schatten:0}); });
sfx('stille_plopp','q1:4',.4);
sh('q1:6',{bg:'strasse_schnee',lit:'spring',cam:[960,540,1.24,960,520,1.36],tr:['push',.18,1]},(c,q)=>{ F(c,'autw',{x:960,y:1040,s:1.56,mouth:'grin',look:[.6,-.3],eye:q.on('q1:13')>0?'happy':'dot',R:[120,-330],L:[-62,-196]}); schnee(c,60,{v:100,wind:10}); });
sfx('glanz','q1:13',.4);
sh('q1:14',{bg:'zimmer',lit:'home',cam:[960,600,1.24,960,600,1.34],tr:['push',.18,1],shake:t=>t<.75?6:0},(c,q)=>{ const g=q.on('q1:18')>-.05; P.tisch(c,960,1040,900,{h:200,tuch:0,col:'#a86f3f'}); P.wecker(c,960,824,1.7,{an:g?0:1}); const d=smooth(C((q.on('q1:16')+.1)/.3)); P.handK(c,L(1700,1010,d),L(150,520,d),.8,'bleich',{...KIN,rot:PI+.5,f:1,krumm:.2}); if(g) asche(c,960,760,q.on('q1:18'),{r:180}); });
bed('wecker','q1:14','q1:18',.7); sfx('welken','q1:18',.5);
sh('q1:19',{bg:'klasse',cam:[960,560,1.2,960,560,1.3],tr:['push',.18,1]},(c,q)=>{ const g=C(q.on('q1:21')/.5); F(c,'autb',{x:860,y:1040,s:1.5,mouth:g>.4?'grin':'flat',eye:g>.4?'happy':'half',look:[.5,.4],R:[150,-250],nolegs:1,shadow:0}); P.pult(c,860,1080,1.7,{}); P.mathe(c,1260,640,.96,{ende:g>.4?1:0,grau:g}); asche(c,1240,620,q.on('q1:21'),{r:160}); });
sfx('welken','q1:21',.5); sfx('ding','q1:22',.4);
sh('q1:23',KU({lit:'lampe',cam:[960,560,1.12,960,560,1.2],tr:['push',.18,1],hud:(c,q)=>{ if(q.on('q1:30')<-.05) sag(c,'AND THE KNEE...',q.wx(1010),q.wy(230),{fs:80,k:1,tx:200,ty:110}); }}),(c,q)=>{ const g=q.on('q1:30')>-.05; kt(c,[['onk',1350,1.36,{dir:-.3,look:[-.6,.1],mouth:g?'none':'open',talk:g?0:1,eye:g?'wide':'dot',L:g?[-60,-196]:[-110,-270+30*sin(q.t*5)]}],['autb',900,1.2,{dir:.3,eye:g?'happy':'half',mouth:g?'grin':'flat',look:[.7,-.1],R:[L(62,190,smooth(C((q.on('q1:29')+.1)/.3))),L(-190,-268,smooth(C((q.on('q1:29')+.1)/.3)))]}]],{}); if(g) asche(c,1200,560,q.on('q1:30'),{r:120}); });
sfx('stille_plopp','q1:30',.6);
// ---- q2 Katze
sh('q2',{bg:'wohnzimmer',lit:'home',cam:[960,600,1.3,960,600,1.4],tr:['page',.35]},(c,q)=>{ katze(c,960,970,1.8,{pos:'sitz',eye:'wide',look:[0,0],name:'ONE',helm:q.on('q2:6')>-.1?1:0}); });
sfx('ding_falsch','q2:4',.4); sfx('klonk','q2:9',.5);
sh('q2:10',{bg:'wohnzimmer',lit:'home',cam:[960,560,1.7,960,560,1.8],tr:['push',.16,1]},(c,q)=>{ const s=q.on('q2:15')>0?1:q.on('q2:13')>0?-1:0; katze(c,900,990,1.8,{pos:'sitz',eye:'wide',look:[s*1,0],name:'ONE',helm:1,hk:s*.2}); });
sfx('schwung_klein','q2:13',.4); sfx('schwung_klein','q2:15',.4);
sh('q2:16',{bg:'wohnzimmer',lit:'home',cam:[960,640,1.4,960,650,1.5],tr:['push',.16,1]},(c,q)=>{ P.schuessel(c,1240,985,1.0,{col:'#5aa8e0',leer:0}); c.save(); ink(c,oval(1240,985-77,92,17,0,.3,8491),'#ffffff',{lw:0,sh:0}); c.restore(); katze(c,900,985,1.6,{pos:'sitz',eye:q.on('q2:18')>0?'zu':'half',look:[.8,.7],name:'ONE',helm:1,rot:.10*smooth(C(q.on('q2:18')/.4))}); });
sfx('schluerf','q2:18',.4);
// ---- q3
sh('q3',{bg:'flur',lit:'ktag',cam:[960,560,1.16,960,560,1.22],tr:['page',.35]},(c,q)=>{ tuer(c,1500,960,330,640,smooth(C(q.on('q3:3')/.5)),c=>{},{col:'#6b3a2a',nr:'',hinten:'#dfeefa'}); papa(c,{k:'pab',x:860,y:1010,s:1.56,dir:.3,look:[.6,.2],mouth:'smile',R:[104,-250],holdR:c=>{ c.save(); c.scale(-1,1); P.sense(c,-6,60,.62,.1); c.restore(); },L:[-110,-260],holdL:c=>P.becher(c,-4,20,.5,'#1 DAD'),hL:{b:'#f3eee0'}}); });
sfx('tuer_auf','q3:3',.5);
sh('q3:6',{bg:'strasse_schnee',lit:'spring',cam:[960,560,1.0,960,560,1.06],tr:['push',.18,1]},(c,q)=>{ const X=560+q.t*90; F(c,'autw',{x:X,y:1010,s:1.24,dir:.2,look:[.6,-.3],mouth:'smile',...walk(q.t*7,1),y:1010}); papa(c,{k:'pab',x:X+330,y:1010,s:1.5,dir:.1,look:[-.4,.3],mouth:'smile',...walk(q.t*5,1),y:1010}); schnee(c,60,{v:100,wind:10}); });
bed('schritte_schnee','q3:6','q3>0',.5);
sh('q3:15',{bg:'strasse_schnee',lit:'spring',cam:[960,600,1.1,960,600,1.2],ease:'s',tr:['push',.18,1]},(c,q)=>{ c.fillStyle='#5c6470'; c.fillRect(-300,880,2600,500); for(let i=0;i<7;i++) ink(c,poly([120+i*280,900],[260+i*280,900],[210+i*280,1080],[40+i*280,1080]),'#eef0f2',{lw:5,sh:0}); const X=700+q.t*80; F(c,'autw',{...walk(q.t*7,1),x:X,y:1010,s:1.24,dir:.2,look:[.4,-.4],mouth:'smile',R:[118,-210],L:[-62,-196]}); papa(c,{k:'pab',...walk(q.t*5,1),x:X+330,y:1010,s:1.5,dir:-.1,look:[-.4,.4],mouth:'smile',L:[-122,-174],R:[62,-196],...BH}); });
sh('q3:22',NU('#cfe4f2','#9fc6dd',{cam:[960,560,1.05,960,560,1.2],ease:'s',tr:['x',.2]}),(c,q)=>{ P.griff(c,960,580,1.24,1,{kind:'#e2564a',kcuff:'#fff6e6'}); for(let i=0;i<5;i++) heart(c,960+(i-2)*190,240,.7*pop(q.on('q3:26')-i*.06),'#ff6f8f'); });
sfx('klavier_ton','q3:26',.4);
// ---- q4
sh('q4',NU('#f7e6bd','#e3c07a',{cam:[960,540,1.0,960,540,1.06],tr:['page',.4],hud:(c,q)=>{ const n=q.on('q4:9'); txt(c,'MADE TOGETHER: '+(n>0?2:0),960,900,100,{k:pop(q.on('q4:6')),col:'#ffd23f'}); }}),(c,q)=>{ mama(c,{k:'mag',x:660,y:830,s:1.2,dir:.2,look:[.6,.1],mouth:'smile',gold:1,R:[104,-214]}); papa(c,{k:'pab',x:1200,y:830,s:1.34,dir:-.2,look:[-.6,.1],mouth:'smile',L:[-104,-214],...BH}); heart(c,935,330,1.4*pop(q.on('q4:9')),'#ff6f8f'); });
sfx('tusch_klein','q4:9',.4);
sh('q4:11',{bg:'huegel_gold',lit:'gold',cam:[960,560,1.16,960,540,1.0],ease:'s',tr:['x',.25],hud:(c,q)=>txt(c,'1.',360,260,240,{k:pop(q.t-.1),col:'#ff8a3a',rot:-.05})},(c,q)=>{ P.laubR(c,34,26,{v:120,s:.4}); });
sfx('glanz_tief','q4:15',.5);
// ---- q5
sh('q5-.15',{bg:'haus',lit:'spring',cam:[960,560,1.0,960,560,1.08],tr:['push',.2,1],hud:(c,q)=>txt(c,'2.',360,260,240,{k:pop(q.t-.1),col:'#8fe07a',rot:-.05})},(c,q)=>{ const X=L(-260,1300,q.t/2.4); F(c,'autb',{x:X,y:1000,s:1.36,dir:.35,look:[.8,0],eye:'wide',mouth:'none',R:[104,-240],...walk(q.t*13,1),y:1000}); P.toast(c,X+44,1000-338*1.36,.52,.2); for(let i=0;i<4;i++) line(c,X-190-i*40,700+i*60,X-300-i*50,700+i*60,8,'rgba(255,255,255,.85)'); for(let i=0;i<6;i++) if(X>i*230-100) blume(c,i*230+40,1010,34*pop((X-i*230+100)/600),['#ff8fb1','#ffd23f','#fff4d6','#c79bff'][i%4],i%4===1?'#e8842f':'#ffd84a',i); });
bed('laufen','q5','q5>.2',.6); sfx('glocke_klein','q5:5',.4);
// ---- q6 der Name
sh('q6-.35',{bg:'haus',lit:'spring',cam:[960,560,1.2,960,560,1.26],tr:['push',.16,1],hud:(c,q)=>sag(c,'AUTUMN! THE BUS IS HERE!',q.wx(1260),q.wy(230),{fs:74,k:pop(q.on('q6')),tx:-230,ty:110})},(c,q)=>{ tuer(c,700,980,340,640,1,c=>{},{col:'#c98a4a',nr:'',hinten:'#ffe9b0'}); mama(c,{x:700,y:1000,s:1.4,dir:.2,look:[.7,.0],mouth:'shout',eye:'dot',talk:1,R:[104,-330],L:[-62,-196]}); });
sfx('hupe','q6:4',.6);
sh('q6>.15',{bg:'haus',lit:'spring',cam:[960,700,1.4,960,700,2.0],ease:'s',tr:['push',.16,1],ohneText:1},(c,q)=>{ P.dose(c,960,900,2.4,{baum:1}); c.save(); c.translate(960,810); c.rotate(-.03); ink(c,P.rr(-190,-46,380,92,10),'#fffdf4',{lw:6}); txt(c,'AUTUMN',0,4,84,{col:'#d2482a',lw:0,font:K.F.brush}); c.restore(); for(let i=0;i<7;i++) P.ahorn(c,960+(i-3)*140,560+30*sin(q.t*2+i),.5*pop(q.t-.4-i*.06),sin(q.t+i)*.4,i/6,{}); });
sfx('klavier_ton','q6>.5',.7); sfx('glanz','q6>.6',.6);
sh('q6>2.2',{bg:'v_schluss',cam:[960,540,1.3,960,540,1.02],ease:'s',tr:['x',.5],ohneText:1},(c,q)=>{ P.laubR(c,14,27,{v:80,s:.32}); });
sfx('tusch','q6>2.3',.5);
sh('q6>6.4',{bg:'v_schluss',cam:[960,540,1.02,960,540,1.05],tr:['x',.4],ohneText:1,fadeOut:.6,fx:(c,q)=>shade(c,.46,'24,12,30'),hud:(c,q)=>{ txt(c,'WHICH HAND WOULD YOU WANT?',960,170,112,{k:pop(q.t-.2),col:'#ffffff',rot:-.01}); txt(c,'LEFT: ENDS THINGS',560,320,74,{k:pop(q.t-.6),col:'#c3b8ff'}); txt(c,'RIGHT: GROWS THINGS',1360,320,74,{k:pop(q.t-.8),col:'#8fe07a'}); }},(c,q)=>{ P.laubR(c,10,28,{v:70,s:.3}); });
