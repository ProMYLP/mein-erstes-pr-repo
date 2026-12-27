// Film 6, Kapitel m und n: was Herbst ist, und das Klatschen
import {P,Y,K,D,sh,sfx,bed,F,Hd,katze,dackel,hamster,ball,blt,blume,mixc,vogelK,nest,pilz,du,mama,papa,kt,hin,gluehen,spriess,asche,flaeche,zweiF,reihe,KLA,herz,denk,sag,jahr,rahmen,herzen,kalender,uhr,zeitung,wasser,dunkel,spotl,nebel,regenS,tuer,fenster,tv,walk,idle,bgdraw,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_g.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const KU=o=>({bg:'kueche',lit:'morgen',...o}), UR=o=>({bg:'urwelt',...o}), HG=o=>({bg:'huegel_gold',lit:'gold',...o}), NU=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o}), LD=o=>({bg:'laden_dschungel',lit:'dschn',...o}), LG=o=>({bg:'laden_gold',lit:'goldn',...o});
const KIN={aermel:'#f08a34',cuff:'#d26c1f'}, PAP={aermel:'#f4efe2',cuff:'#dcd4c0'};
// ================================================================ m  was Herbst ist
sh('m1',KU({lit:'heiss',tr:['iris',.45,960,540],cam:[960,560,1.05,960,540,1.16]}),(c,q)=>{ kalender(c,700,470,'NOVEMBER','9',1.9,-.03,'#c8322a'); const k=q.on('m1:6'); if(k>-.2){ const T=C((k+.2)/.6); c.save(); c.translate(1330,560); ink(c,P.rr(-46,-330,92,560,46),'#fffdf4',{lw:9}); ink(c,oval(0,230,78,78,0,.3,8401),'#e2392f',{lw:9}); ink(c,P.rr(-19,L(180,-270,T),38,L(60,500,T),19),'#e2392f',{lw:0,sh:0}); for(let i=0;i<8;i++) line(c,24,-260+i*58,46,-260+i*58,6); c.restore(); txt(c,'90°F',1590,420,150,{k:pop(k),rot:.05,col:'#ff8a3a'}); } });
sfx('blatt','m1:2',.5); sfx('ping','m1:6',.4);
sh('m1:8',KU({lit:'heiss',cam:[960,560,1.2,960,560,1.28],tr:['push',.18,1],hud:(c,q)=>sag(c,'WHY IS IT STILL SUMMER?',q.wx(760),q.wy(250),{fs:66,k:pop(q.on('m1:13')),tx:-60,ty:110})}),(c,q)=>{ F(c,'aut',{x:640,y:1010,s:1.36,dir:.3,look:[.7,-.2],mouth:q.on('m1:13')>0?'open':'flat',talk:q.on('m1:13')>0?1:0,sweat:1,L:[-62,-196],R:[96,-250]}); mama(c,{x:1230,y:1010,s:1.46,dir:-.25,look:[-.6,.3],eye:'half',mouth:'flat',muede:1}); });
sh('m1:18',KU({lit:'heiss',cam:[1100,540,1.2,1240,500,1.42],ease:'s',tr:['push',.18,-1]}),(c,q)=>{ mama(c,{x:900,y:1010,s:1.5,dir:.35,look:[.8,-.5],eye:'half',mouth:'flat',muede:1}); kalender(c,1420,380,'NOVEMBER','9',1.25,.02,'#c8322a'); });
sfx('streich_leise','m1:20',.4);
sh('m1:24',KU({lit:'heiss',cam:[960,450,1.5,960,430,1.74],ease:'s',tr:['x',.2]}),(c,q)=>{ mama(c,{x:960,y:1110,s:1.72,look:[.05,.2],eye:q.on('m1:31')>0?'half':'dot',mouth:q.on('m1:31')<0?'open':'sad',talk:q.on('m1:31')<0?.7:0,brow:-.5,muede:1}); });
sfx('klavier_ton','m1:28',.5);
// ---- m2 das erste Blatt
sh('m2',KU({cam:[960,560,1.1,960,560,1.16],tr:['x',.2]}),(c,q)=>{ kt(c,[['mam',1290,1.3,{dir:-.25,look:[-.6,.2],mouth:'smile',eye:'half',muede:1,L:[-90,-230]}],['aut',640,1.24,{dir:.25,look:[.6,.1],mouth:'flat',L:[-60,-200],R:[60,-200]}]],{aeste:1}); });
sh('m2:5',UR({lit:'sepia',cam:[960,600,1.05,1060,560,1.24],ease:'s',tr:['x',.5],hud:(c,q)=>jahr?0:0}),(c,q)=>{ P.baumK(c,1330,990,2.5,1,{col:'#5cab48'}); const u=smooth(C(q.on('m2:11')/.6)); papa(c,{x:880,y:1000,s:1.6,dir:.3,look:[.7,L(-.5,-.1,u)],mouth:'flat',R:[L(150,104,u),L(-330,-290,u)],L:[-62,-196]}); const X=880+L(150,104,u)*1.6+18, Yv=1000-L(330,290,u)*1.6-30; blt(c,X,Yv,1.3,.6,'#5cab48'); });
sfx('klavier_ton','m2:7',.4); sfx('plopp','m2:12',.4);
sh('m2:17',UR({lit:'sepia',cam:[960,470,1.44,960,450,1.6],ease:'s',tr:['push',.18,1]}),(c,q)=>{ papa(c,{x:960,y:1100,s:1.76,dir:.1,look:[.35,.45],mouth:'smile',eye:'dot',R:[80,-300],L:[-62,-230]}); blt(c,960+80*1.76+30,1100-300*1.76-40,1.6,.5,'#5cab48'); });
const HB=(c,q,k,o={})=>{ P.handK(c,960,1010,1.5,'papa',{rot:.02,f:1,krumm:.35,aermel:'#2a2736',cuff:'#191622'}); P.ahorn(c,960,430+8*sin(q.t*2),2.5,.05*sin(q.t*1.6),k,{}); };
sh('m2:24',NU('#8a7a94','#b9a8b4',{cam:[960,560,1.0,960,540,1.12],ease:'s',tr:['push',.18,1]}),(c,q)=>{ HB(c,q,0); if(q.on('m2:28')>0){ txt(c,'NOT GRAY?',1480,280,120,{k:pop(q.on('m2:28')),rot:.05,col:'#d9d5e4'}); } });
bed('uhrlauf_langsam','m2:24','m2:32',.4);
sh('m2:32',{bg:null,back:(c,q)=>{ const t=G.t; flaeche(c,'#ffe9a0','#e8a54a'); },cam:[960,540,1.05,960,520,1.3],ease:'s',tr:['x',.2]},(c,q)=>{ const a=q.on('m2:35'),b=q.on('m2:40'),d=q.on('m2:45'); const k=a<-.3?0:b<-.3?.333*smooth(C((a+.3)/.45)):d<-.3?.333+.333*smooth(C((b+.3)/.45)):.667+.333*smooth(C((d+.3)/.45)); K.rays(c,960,430,20,'rgba(255,255,255,.22)',q.t*.2); HB(c,q,k); K.glow(c,960,430,420,'255,220,120',.35); const w=d>-.05?['RED','#d23a2a',d]:b>-.05?['ORANGE','#ef8a2c',b]:a>-.05?['YELLOW','#f5cf3c',a]:null; if(w) txt(c,w[0],1390,330,112,{k:pop(w[2]+.05),rot:.05,col:w[1]}); });
sfx('ping','m2:35',.6); sfx('ping','m2:40',.6); sfx('glanz','m2:45',.8);
sh('m2:46+.35',UR({lit:'gold',cam:[960,470,1.5,960,450,1.7],ease:'s',tr:['push',.18,1],hud:(c,q)=>sag(c,'DO THAT AGAIN.',q.wx(1360),q.wy(250),{fs:80,k:pop(q.on('m2:50')),tx:-190,ty:110})}),(c,q)=>{ mama(c,{x:860,y:1110,s:1.7,dir:.15,look:[.6,.1],eye:'wide',mouth:q.on('m2:50')>0?'grin':'o'}); P.ahorn(c,1290,700,1.3,.2+.05*sin(q.t*3),1,{}); });
sfx('tusch_klein','m2:52',.5);
// ---- m3
sh('m3',{bg:'v_tanz',cam:[960,560,1.34,960,540,1.03],ease:'s',tr:['x',.5]},(c,q)=>{ P.laubR(c,16,5,{v:90,s:.34}); });
sfx('glanz_tief','m3',.5);
sh('m3:9',NU('#ffd98a','#e08a3a',{cam:[960,540,1.0,960,540,1.12],tr:['x',.3]}),(c,q)=>{ P.globus(c,960,500,330,smooth(C((q.t-.2)/1.8)),q.t*.35); P.ring(c,960,500,470,{n:26,s:.34}); });
sfx('streich_lang','m3:11',.4);
// ---- m4
sh('m4',HG({cam:[1040,560,1.24,960,560,1.1],ease:'s',tr:['x',.35]}),(c,q)=>{ mama(c,{k:'mag',x:900,y:1010,s:1.46,dir:.2,look:[.5,-.1],eye:q.on('m4:4')>0?'happy':'dot',mouth:'smile',gold:1}); P.laubR(c,20,7,{v:100,s:.32}); });
sh('m4:8',HG({cam:[960,560,1.1,960,560,1.0],ease:'s',tr:['push',.2,-1]}),(c,q)=>{ mama(c,{k:'mag',x:770,y:1010,s:1.4,dir:.25,look:[.7,-.1],eye:'dot',mouth:'smile',gold:1,R:[104,-214]}); papa(c,{x:1130,y:1010,s:1.56,dir:-.25,look:[-.7,.1],mouth:'smile',L:[-122,-192]}); P.laubR(c,24,9,{v:100,s:.32}); heart(c,950,430,.9*pop(q.on('m4:13')),'#ff6f8f'); });
sfx('klavier_ton','m4:13',.4);
// ---- m5
sh('m5',NU('#bfe6a4','#8fc97a',{cam:[960,560,1.0,960,540,1.1],tr:['x',.2]}),(c,q)=>{ P.handK(c,960,880,1.8,'kind',{...KIN,rot:-.03,f:1}); spriess(c,960,520,q.on('m5:5'),{r:300}); });
sfx('glanz','m5:5',.4);
sh('m5:7',NU('#8f8a9c','#b7b2c0',{cam:[960,560,1.0,960,540,1.1],tr:['push',.2,1]}),(c,q)=>{ P.handK(c,960,880,1.8,'schwarz',{...KIN,rot:.03,f:-1}); asche(c,960,520,q.on('m5:12'),{r:260}); });
sfx('herzschlag','m5:12',.5);
sh('m5:14',KU({cam:[960,500,1.4,960,480,1.7],ease:'s',tr:['x',.2]}),(c,q)=>{ const d=1-smooth(C(q.on('m5:18')/1.6))*.55; F(c,'aut',{x:960,y:1090,s:1.66,eye:'wide',mouth:'o',look:[sin(q.t*3)*.7*d,.7],L:[-40-94*d,-262],R:[40+94*d,-262]}); gluehen(c,960,1090-262*1.66,60+170*(1-d),.95); });
sfx('streich_tief','m5:18',.5); bed('uhrlauf','m5:18','m5>0',.4);
// ================================================================ n  das Klatschen
const MILCHR=(c,x0,n,leer,o={})=>{ for(let i=0;i<n;i++){ const x=x0+i*230; P.milch(c,x,900,1.05,{}); P.kleb(c,x,760,.8,leer?'':'NOV 9',((i*7)%5-2)*.03,{kopf:leer?'':'BEST BY'}); } };
sh('n1',LD({tr:['iris',.5,960,540],cam:[960,560,1.0,960,560,1.12],ease:'s'}),(c,q)=>{ papa(c,{k:'pam',x:1160,y:1000,s:1.44,dir:-.2,look:[-.5,.5],mouth:'flat',eye:'half',L:[-130,-230]}); F(c,'aut',{x:L(140,420,smooth(C(q.t/1.6))),y:1010,s:1.2,dir:.35,look:[.8,-.1],mouth:'flat',...(q.t<1.6?walk(q.t*7,1):{}),y:1010}); });
bed('grille','n1','n2',.8);
sh('n1:14',LD({cam:[700,620,1.24,1000,620,1.24],ease:'s',tr:['push',.18,1]}),(c,q)=>{ ink(c,P.rr(-200,900,2600,60,6),'#e8eef2',{lw:8}); ink(c,P.rr(-200,960,2600,400,6),'#b9c6d0',{lw:8}); MILCHR(c,330,7,1); const t=q.t; const i=min(6,t/.42); P.handK(c,L(330,1710,i/6)+30,470+90*abs(cos(t*7.5)),.6,'gummi',{rot:PI,f:1,krumm:.3,...PAP}); });
for(let i=0;i<5;i++) sfx('kleb',`n1:14+${(i*.42).toFixed(2)}`,.45);
sh('n1:22',LD({cam:[960,560,1.9,960,560,2.2],ease:'s',tr:['push',.16,1]}),(c,q)=>{ P.milch(c,960,820,1.7,{}); P.kleb(c,960,594,1.3,'',.02,{kopf:'BEST BY'}); });
sfx('ping_traurig','n1:25',.6);
// ---- n2
sh('n2',LD({cam:[860,560,1.2,860,550,1.28],tr:['x',.2]}),(c,q)=>{ F(c,'aut',{x:560,y:1020,s:1.36,dir:.3,look:[.8,-.4],mouth:'open',talk:1,L:[-62,-196],R:[62,-196]}); papa(c,{k:'pam',x:1120,y:1010,s:1.56,dir:-.3,look:[-.7,.3],mouth:'flat',eye:'half'}); });
sh('n2:7',LD({cam:[960,480,1.5,960,470,1.62],ease:'s',tr:['push',.18,1]}),(c,q)=>{ papa(c,{k:'pam',x:960,y:1080,s:1.72,mouth:'flat',eye:'half',look:[0,.8],L:[-60,-268],R:[60,-268]}); });
sfx('streich_leise','n2:11',.4);
sh('n3',LD({cam:[960,410,1.9,960,400,2.1],ease:'s',tr:['x',.2]}),(c,q)=>{ papa(c,{k:'pam',x:960,y:1120,s:1.82,mouth:'flat',talk:0,look:[L(.1,-.5,C(q.t/1.2)),.5],eye:'half',brow:-.5}); });
sfx('klavier_ton','n3:2',.4);
// ---- n4 Handschuh aus
sh('n4',LD({cam:[960,500,1.4,960,490,1.52],ease:'s',tr:['push',.18,-1]}),(c,q)=>{ const u=smooth(C(q.on('n4:3')/.5)); F(c,q.on('n4:5')>.05?'autb':'aut',{x:960,y:1080,s:1.66,mouth:'flat',look:[.35,.7],L:[L(-62,20,u),L(-196,-262,u)],R:[L(62,64,u),-262]}); });
sfx('stoff','n4:3',.8);
sh('n4:6',NU('#2c3a4a','#4a5a5c',{cam:[960,560,1.0,960,540,1.1],tr:['x',.16]}),(c,q)=>{ const d=C(q.t/1.0); P.handsch(c,960,L(200,840,d*d),1.3,'#2a2631',.2+q.t*1.6); });
sfx('stille_plopp','n4:8',.6);
sh('n4:9',NU('#3a4460','#6a6f8c',{cam:[960,560,1.0,960,540,1.18],ease:'s',tr:['x',.2]}),(c,q)=>{ P.handK(c,960,880,1.8,'bleich',{...KIN,rot:.03,f:-1,sp:1+.05*sin(q.t*3)}); K.glow(c,960,540,430,'210,215,255',.3); });
sfx('glanz_tief','n4:13',.4);
sh('n4:22',NU('#3a4460','#6a6f8c',{cam:[960,560,1.0,960,550,1.1],tr:['push',.2,1],hud:(c,q)=>{ txt(c,'YOU',560,220,100,{k:pop(q.on('n4:25')),col:'#ffab66'}); txt(c,'HIM',1370,220,100,{k:pop(q.on('n4:27')),col:'#c3b8ff'}); }}),(c,q)=>{ P.handK(c,570,860,1.36,'bleich',{...KIN,rot:-.03,f:-1}); P.handK(c,1370,880,1.72,'papa',{...PAP,rot:.03,f:-1}); });
sfx('klavier_ton','n4:27',.5);
// ---- n5 das Verbotene
sh('n5',LD({cam:[960,520,1.3,960,480,1.62],ease:'s',tr:['push',.2,-1]}),(c,q)=>{ const d=1-smooth(C(q.on('n5:5')/1.3))*.45; F(c,'autb',{x:960,y:1080,s:1.62,eye:'dot',mouth:'flat',look:[0,.1],brow:.6,L:[-40-100*d,-268],R:[40+100*d,-268]}); gluehen(c,960,1080-268*1.62,60+150*(1-d),.95); });
bed('uhrlauf','n5:4','n5>0',.6); sfx('herzschlag','n5:6',.8); sfx('herzschlag','n5:9',.9); sfx('herzschlag','n5:11',1.0);
sh('n5>.02',LD({cam:[1180,460,1.5,1180,440,1.7],ease:'o',tr:['push',.12,1],hud:(c,q)=>sag(c,'NO—',q.wx(850),q.wy(230),{fs:150,k:pop(q.t-.10),tx:180,ty:80})}),(c,q)=>{ papa(c,{k:'pam',x:1180,y:1080,s:1.7,eye:'wide',mouth:'shout',look:[-.5,.1],dir:-.2,L:[-190,-330],R:[110,-250],lean:-.08}); });
sfx('einatmen','n5>.1',.8);
sh('n5>.72',{bg:null,back:c=>flaeche(c,'#1a1420','#1a1420'),cam:[960,540,1.0,960,540,1.0],shake:t=>t>.22&&t<1.0?34*(1-(t-.22)/.78):0,ohneText:1},(c,q)=>{ const d=1-C(q.t/.22); if(q.t<.24){ P.handK(c,960-60-520*d,900,1.5,'kind',{...KIN,rot:.32,f:1}); P.handK(c,960+60+520*d,900,1.5,'bleich',{...KIN,rot:-.32,f:-1}); } else { knallB(c,q.t-.24); } });
const knallB=(c,t)=>{ flaeche(c,'#fff3b8','#ffb84a'); K.rays(c,960,540,26,'rgba(255,255,255,.55)',t*.6); P.knall(c,960,520,t*.6,{t:'CLAP!',r:640,fs:330}); };
sfx('klatsch_gross','n5>.94',1.0); sfx('impact_gold','n5>.95',.9);
sh('n5>1.62',{bg:'v_klatsch',cam:[960,540,1.5,960,540,1.04],ease:'o',tr:['x',.14],ohneText:1,shake:t=>t<.4?14*(1-t/.4):0},(c,q)=>{ P.ring(c,960,540,240+q.t*900,{n:40,s:.44}); });
sfx('streich_lang','n5>1.7',.6);
// ---- n6
sh('n6-.5',LD({lit:'goldn',cam:[960,540,1.5,960,520,1.8],ease:'s',tr:['x',.4]}),(c,q)=>{ const g=smooth(C(q.on('n6:4')/.9)); P.ast(c,760,980,2.0,1,{rot:.1}); P.ahorn(c,1040,560,1.9,.06*sin(q.t*2),g,{}); K.glow(c,1040,560,300*g,'255,214,96',.55); });
sfx('ping','n6:5',.8);
sh('n6:7',{bg:'strasse',lit:'ktag',bgs:['strasse_gold'],cam:[960,600,1.1,960,560,1.0],ease:'s',tr:['push',.2,1]},(c,q)=>{ const k=smooth(C(q.on('n6:9')/1.0)); P.baumK(c,960,1000,2.9,1,{col:mixc('#5cab48','#ef8a2c',k)}); if(k>0) P.laubR(c,Math.floor(20*k),6,{v:130,s:.36}); });
sfx('rauschen','n6:9',.6); sfx('ping','n6:12',.5);
sh('n6:13',{bg:'strasse',lit:'goldn',bgs:['strasse_gold'],cam:[960,560,1.12,960,560,1.0],ease:'s',tr:['x',.2]},(c,q)=>{ const r=smooth(C(q.on('n6:15')/1.5))*1500; P.kreis(c,960,640,r,c=>bgdraw(c,'strasse_gold'),{s:.4}); P.laubR(c,26,8,{v:120,s:.34,a:C(r/900)}); });
sfx('glanz_tief','n6:15',.7); sfx('streich_lang','n6:16',.5);
// ---- n7
sh('n7',LG({cam:[960,560,1.0,960,560,1.1],tr:['x',.3]}),(c,q)=>{ F(c,'autb',{x:660,y:1010,s:1.3,eye:'wide',mouth:'o',look:[.2,-.7],L:[-104,-262],R:[104,-262]}); papa(c,{k:'pam',x:1240,y:1010,s:1.5,eye:'wide',mouth:'o',look:[-.2,-.6],L:[-90,-240],R:[90,-240]}); P.laubR(c,34,10,{v:110,s:.36}); P.leuchtf(c,20,9); });
sh('n7:7',NU('#ffd98a','#d8843a',{cam:[960,540,1.0,960,540,1.1],tr:['push',.2,1]}),(c,q)=>{ const a=pop(q.on('n7:10')+.05), b=q.on('n7:13'); P.laubR(c,16,12,{v:90,s:.34}); if(a>0) P.apfel(c,620,560,190*a,{}); if(b>-.05){ c.save(); c.globalAlpha=C((b+.05)/.3); ink(c,curve([[1080,430],[1180,330],[1320,360],[1450,320],[1560,420],[1500,500],[1300,520],[1130,500]],true,.9,.6,8410),'#8fa0b4',{lw:8}); for(let i=0;i<16;i++){ const y=((i*83+G.t*760)%340); line(c,1130+(i*61)%400,530+y,1124+(i*61)%400,566+y,7,'#bfe4fa'); } c.restore(); } });
sfx('plopp','n7:10',.4); bed('regen','n7:12','n8',.5);
// ---- n8
sh('n8',LG({cam:[900,560,1.2,900,540,1.3],tr:['x',.2]}),(c,q)=>{ F(c,'autb',{x:760,y:1030,s:1.44,dir:.2,look:[.7,-.4],mouth:q.on('n8:3')<0?'open':'smile',talk:q.on('n8:3')<0?1:0,R:[130,-330],L:[-62,-196]}); P.laubR(c,20,13,{v:100,s:.34}); });
sh('n8:5',LG({cam:[900,560,1.24,900,540,1.32],tr:['push',.16,1]}),(c,q)=>{ F(c,'autb',{x:900,y:1030,s:1.44,dir:.1,look:[.5,-.4],mouth:'open',talk:1,L:[-130,-330],R:[62,-196]}); gluehen(c,900-130*1.44,1030-330*1.44,110,.7,'170,240,110'); P.laubR(c,20,14,{v:100,s:.34}); });
sh('n8:8',LG({cam:[960,470,1.2,960,450,1.32],ease:'s',tr:['push',.16,-1]}),(c,q)=>{ F(c,'autb',{x:960,y:1060,s:1.56,look:[0,-.1],mouth:'grin',eye:'dot',L:[-150,-310],R:[150,-310]}); for(let i=0;i<11;i++){ const u=(q.t*.6+i/11)%1, a=PI*(1-u); P.ahorn(c,960+cos(a)*(250+40*sin(a)),1060-330*1.56-sin(a)*370,.42,u*9+i,u,{}); } });
sfx('glanz','n8:10',.6);
// ---- n9
sh('n9',LG({cam:[960,580,1.14,960,560,1.24],tr:['x',.2]}),(c,q)=>{ const u=smooth(C(q.on('n9:4')/.7)); papa(c,{k:'pam',x:960,y:1020,s:1.6,mouth:'flat',look:[.35,L(.9,.4,u)],R:[L(100,86,u),L(-70,-290,u)],L:[-62,-196]}); const X=960+L(100,86,u)*1.6+16, Yv=1020-L(70,290,u)*1.6-22; P.ahorn(c,X,Yv,.62,.3,1,{}); P.laubR(c,16,15,{v:90,s:.32}); });
sh('n9:7',NU('#ffcf86','#c9702f',{cam:[960,560,1.0,960,530,1.2],ease:'s',tr:['push',.18,1]}),(c,q)=>{ P.handK(c,960,1010,1.5,'gummi',{rot:.02,f:1,krumm:.35,...PAP}); P.ahorn(c,960,430+8*sin(q.t*2),2.5,.05*sin(q.t*1.6),1,{}); K.glow(c,960,430,420,'255,190,120',.3); });
sfx('klavier_ton','n9:10',.5);
sh('n10-.45',LG({cam:[960,420,1.8,960,400,2.06],ease:'s',tr:['x',.25]}),(c,q)=>{ const s=q.on('n10'); papa(c,{k:'pam',x:960,y:1120,s:1.8,mouth:s>1.0?'smile':'flat',look:[.35,.5],eye:s>1.1?'happy':'dot',R:[92,-300]}); P.ahorn(c,960+92*1.8+22,1120-300*1.8-40,1.0,.2,1,{}); for(const z of [-1,1]) K.glow(c,960+z*64,1120-404*1.8,60,'255,200,140',.35); });
sfx('klavier_ton','n10:1',.6);
// ---- n11
sh('n11',LG({cam:[960,520,1.36,960,510,1.46],ease:'s',tr:['push',.18,1]}),(c,q)=>{ const u=smooth(C(q.on('n11:4')/1.4)); papa(c,{k:'pam',x:960,y:1060,s:1.66,mouth:'flat',look:[.1,.8],L:[L(-70,-16,min(1,u*2)),-258],R:[56,-258],...(u>.5?{L:[L(-16,-90,(u-.5)*2),-258]}:{}),hR:u>.55?{b:'#f3eee0'}:undefined}); if(u>.5) P.handsch(c,960-L(16,90,(u-.5)*2)*1.66-20,1060-258*1.66+30,.5,'#ffd23f',-1.2,{cuff:'#e0b020',schatten:0}); });
sfx('gummi','n11:6',.7);
sh('n11:8',LG({cam:[960,800,1.5,960,820,1.6],tr:['x',.16]}),(c,q)=>{ for(let i=0;i<2;i++){ const t=q.t-i*.22, d=C(t/.4); if(t>0) P.handsch(c,800+i*320,L(400,930,d*d)-(t>.4?18*abs(sin((t-.4)*9))*max(0,1-(t-.4)*3):0),1.0,'#ffd23f',L(1.8,i?.4:-.3,d),{cuff:'#e0b020'}); } P.laubR(c,10,16,{v:80,s:.32}); });
sfx('stille_plopp','n11:8+.4',.6); sfx('stille_plopp','n11:8+.62',.5);
sh('n11:11-.15',LG({cam:[760,560,1.2,820,560,1.3],ease:'s',tr:['push',.18,1]}),(c,q)=>{ const u=smooth(C(q.on('n11:12')/.6)); F(c,'autb',{x:640,y:1020,s:1.4,dir:.35,look:[.8,-.3],mouth:'flat',R:[L(62,178,u),L(-190,-236,u)],L:[-62,-196]}); papa(c,{k:'pam',x:1240,y:1010,s:1.56,dir:-.3,look:[-.7,.5],mouth:'flat',hL:{b:'#f3eee0'},hR:{b:'#f3eee0'}}); P.laubR(c,12,17,{v:80,s:.32}); });
sh('n11:16',NU('#ffcf86','#c9702f',{cam:[960,560,1.0,960,550,1.1],tr:['x',.2]}),(c,q)=>{ P.handK(c,960,880,1.7,'bleich',{...KIN,rot:.03+.02*sin(q.t*5),f:-1}); });
sfx('herzschlag','n11:17',.8);
// ---- n12
sh('n12',LG({cam:[960,430,1.6,960,410,1.86],ease:'s',tr:['push',.18,1],hud:(c,q)=>txt(c,'4,000,000,000',960,838,104,{k:q.on('n12:5')<0?pop(q.on('n12:1')):0,col:'#ffd23f'})}),(c,q)=>{ papa(c,{k:'pam',x:960,y:1110,s:1.76,mouth:'wavy',look:[-.4,.6],eye:q.on('n12:8')>0?'wide':'dot',brow:-.8,shiver:1,hL:{b:'#f3eee0'},hR:{b:'#f3eee0'}}); });
bed('uhrlauf_langsam','n12','n13',.5);
sh('n12:11',NU('#ffcf86','#c9702f',{cam:[960,560,1.0,960,560,1.16],ease:'s',tr:['push',.2,1]}),(c,q)=>{ const k=smooth(C((q.on('n12:14')+.2)/1.2)); P.griff(c,960,580,1.24,k,{zitter:1-k*.9,arm:'#f4efe2'}); });
sfx('herzschlag','n12:12',.9); sfx('herzschlag','n12>.1',1.0); sfx('herzschlag','n12>.8',.8);
sh('n12>1.15',NU('#3a3040','#2a2230',{cam:[960,560,1.2,960,560,1.26],tr:['x',.2]}),(c,q)=>{ P.griff(c,960,580,1.24,1,{arm:'#f4efe2'}); K.glow(c,960,560,460,'255,240,210',.12); });
// ---- n13, n14
sh('n13-.25',LG({cam:[960,470,1.4,960,460,1.46],ease:'s',tr:['x',.2]}),(c,q)=>{ papa(c,{k:'pam',x:1180,y:1080,s:1.66,dir:-.2,look:[-.5,.6],eye:'wide',mouth:'o',L:[-132,-216],hL:{b:'#f3eee0'},hR:{b:'#f3eee0'}}); F(c,'autb',{x:700,y:1080,s:1.44,dir:.2,look:[.6,.3],eye:'wide',mouth:'flat',R:[176,-250]}); });
sfx('grille1','n13:1',.5);
sh('n14',LG({cam:[960,640,1.5,960,640,1.6],tr:['push',.18,1],hud:(c,q)=>tag(c,'STILL FINE',960,210,{k:pop(q.on('n14:2')),fs:92,rot:-.03})}),(c,q)=>{ P.tisch(c,960,1020,1300,{h:190,tuch:0,col:'#c08a52'}); [['#ff8fb1',620],['#ffd23f',960],['#c79bff',1300]].forEach(([f,x])=>P.topfB(c,x,810,1.0,0,f)); });
sfx('ding','n14:2',.4);
sh('n14:3',LG({cam:[960,520,1.3,960,520,1.36],tr:['push',.16,1]}),(c,q)=>{ uhr(c,960,480,250,2+q.t*.03); });
bed('uhrlauf_langsam','n14:3','n14:5',.9);
sh('n14:5',NU('#ffcf86','#c9702f',{cam:[960,560,1.05,960,560,1.16],ease:'s',tr:['x',.2]}),(c,q)=>{ P.griff(c,960,580,1.24,1,{arm:'#f4efe2'}); });
sfx('klavier_ton','n14:8',.5);
sh('n14:9',LG({cam:[940,430,1.7,940,420,1.84],ease:'s',tr:['push',.18,1]}),(c,q)=>{ const s=q.on('n14:14')>0; papa(c,{k:'pam',x:1190,y:1090,s:1.66,dir:-.2,look:[-.6,.4],eye:s?'happy':'dot',mouth:s?'smile':'flat',L:[-132,-216],hL:{b:'#f3eee0'},hR:{b:'#f3eee0'}}); F(c,'autb',{x:700,y:1090,s:1.5,dir:.2,look:[.6,-.4],eye:s?'happy':'dot',mouth:s?'smile':'flat',R:[176,-250]}); });
sfx('klavier_ton','n14:15',.4);
// ---- n15
sh('n15',LG({cam:[960,560,1.2,960,560,1.3],tr:['x',.25]}),(c,q)=>{ F(c,'autb',{x:960,y:1030,s:1.46,look:[.5,.6],mouth:'flat',eye:'dot',R:[104,-262],L:[-62,-196]}); P.laubR(c,16,18,{v:80,s:.32}); });
sh('n15:10',NU('#ffcf86','#c9702f',{cam:[960,560,1.16,960,560,1.06],ease:'s',tr:['x',.25]}),(c,q)=>{ P.griff(c,960,580,1.24,1,{arm:'#f4efe2'}); P.laubR(c,10,19,{v:70,s:.34}); const g=q.on('n15:21'); for(let i=0;i<5;i++) heart(c,960+(i-2)*190,250-abs(i-2)*-30,.8*pop(g+.9-i*.07),'#ff6f8f'); });
sfx('klavier_ton','n15:14',.5); sfx('glanz','n15:21',.5);
sh('n15:22',LG({cam:[960,560,1.14,960,560,1.0],ease:'s',tr:['x',.25],hud:(c,q)=>tag(c,'MONDAY, 2:14 AM',470,190,{k:pop(q.on('n15:27')),fs:92,rot:.05})}),(c,q)=>{ const X=q.t*60; F(c,'autb',{...walk(q.t*5,1),x:800+X,y:1010,s:1.24,dir:.1,look:[.5,-.4],mouth:'smile',R:[118,-210],L:[-62,-196]}); papa(c,{k:'pam',...walk(q.t*4,1),x:1130+X,y:1010,s:1.5,dir:-.1,look:[-.5,.4],mouth:'smile',L:[-122,-174],R:[62,-196],hL:{b:'#f3eee0'},hR:{b:'#f3eee0'}}); P.laubR(c,22,20,{v:80,s:.32}); });
sfx('tusch_klein','n15:27',.4);
