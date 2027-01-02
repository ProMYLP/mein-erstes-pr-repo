// Short 19 "Your dad is invisible. And by Friday, you have to draw him." (Hochkant; Welt 1920x1080, sichtbar 607 breit bei Zoom 1)
import {P,Y,K,D,O,Z,sh,sfx,bed,F,Hd,katze,fig,flaeche,stern,denk,sag,tuer,rahmen,herzen,uhr,walk,idle,sofa,mit,kind,mama,papa,papaK,hutP,kbild,figur,zeigF,rahmenF,mehl,mehlf,mehlw,mehlb,staub,farbe,farbkl,wort,kuehls,reihe,KLA,G,CAST,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_m.js';
import * as A from './abo.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp, RR=(x,y,w,h,r=8)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
const KU=o=>({bg:'kueche',lit:'kmorgen',...o}), WO=o=>({bg:'wohn',lit:'wohna',...o}), FL=o=>({bg:'flur',lit:'hell',...o}), KL=o=>({bg:'klasse',lit:'schulk',...o}), FA=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o});
const TAG=(c,s,k)=>{ if(k<=0) return; mit(c,540,330,k*1.5,-.03,c=>{ ink(c,RR(-250,-74,500,150,14),'#fffaf0',{lw:9,sh:.05}); ink(c,RR(-250,-74,500,36,14),'#d8413a',{lw:7,sh:0}); txt(c,s,0,26,84,{k:1,col:'#3a2a6a',lw:0}); }); };
const papw=(c,o)=>F(c,'papw',{x:1090,y:1010,s:1.45,mouth:'smile',look:[.7,-.05],dir:.3,...o});
const kidT=(c,o={})=>{ O.tisch(c,o.tx??720,1050,420,{h:200}); F(c,'du8m',{x:o.tx??760,y:834,s:1.0,mouth:'o',eye:'wide',look:[.8,.1],dir:.4,...o}); };
const mehlboden=c=>mehlb(c,1000,985,620,70);
const papG=(c,q,o={})=>{ papw(c,{x:960,y:1380,s:2.25,dir:.1,look:[.3,0],L:[-62,-186],R:[62,-186],...o}); staub(c,40); };
const haustuer=(c,k,f)=>tuer(c,800,900,330,660,k,f||(c=>{ c.fillStyle='#8fd0f0'; c.fillRect(620,200,380,720); }),{col:'#c8433a'});
// ================================================================ r1  der unsichtbare Papa
sh('r1',{bg:'p_unsicht',cam:[960,540,1.0,960,470,1.16],ease:'s'},()=>{});
sfx('ping_tief','r1:3',.6);
sh('r1:4-.05',KL({cam:[960,560,1.0,960,540,1.08],tr:['push',.16,1],hud:(c,q)=>TAG(c,'FRIDAY',pop(q.on('r1:6')))}),(c,q)=>{ const e=q.on('r1:10'); kind(c,{x:1120,y:1040,s:1.34,dir:-.3,look:[-.7,.1],mouth:'wavy',eye:'half',L:[-120,-300],R:[62,-186]}); mit(c,840,560,1,-.04,c=>{ c.fillStyle='rgba(20,8,10,.28)'; c.fillRect(-166,-206,340,430); ink(c,RR(-170,-215,340,430,6),'#fffdf6',{lw:9,sh:.03}); if(e>0){ c.save(); c.beginPath(); c.rect(-165,-210,330*C(e/.7),420); c.clip(); mit(c,0,-30,1,0,c=>{ stroke(c,[[-120,-40],[-60,-52],[60,-52],[120,-40],[60,-26],[-60,-26],[-120,-40]],9,'#8a4a1e'); stroke(c,[[-62,-52],[-54,-130],[0,-112],[54,-130],[62,-52]],9,'#8a4a1e'); txt(c,'?',0,90,190,{k:1,col:'#d92c22',lw:0}); }); c.restore(); } }); });
sfx('kalenderblatt','r1:6',.7); sfx('stift','r1:10',.6);
// ================================================================ r4  die Ohren
sh('r4',KL({cam:[960,560,1.0,960,500,1.2],ease:'s',tr:['push',.16,1]}),(c,q)=>{ reihe(c,940,1.0,2,[700,1230],{look:[0,0],mouth:'grin',eye:'happy'}); const w=q.on('r4:4'); kind(c,{x:960,y:1060,s:1.7,mouth:'flat',eye:'half',dir:0,look:[0,0],ohr:L(1,1.10,back(C(w/.3))),ohrw:w>0?1:0}); for(const s of [-1,1]) K.arrow(c,960+s*232,120,960+s*214,262,C((w+.05)/.25),'#ffd93b',13); });
sfx('zoom','r4:3',.5); sfx('boing','r4:4',.6); bed('kinder_lachen','r4:5','r4:9',.5);
sh('r4:9-.05',FA('#c98f5a','#a86a3c',{cam:[960,540,1.0,960,540,1.08],tr:['x',.14]}),(c,q)=>{ const a=q.on('r4:13'); mit(c,960,418,.88,-.02,c=>{ c.fillStyle='rgba(12,6,8,.34)'; c.fillRect(-262,-362,548,760); ink(c,RR(-274,-380,548,760,6),'#fffdf6',{lw:10,sh:.04}); c.fillStyle='#bfe3f2'; c.fillRect(-246,-352,492,640); c.fillStyle='#8fce5a'; c.fillRect(-246,170,492,118); c.save(); c.beginPath(); c.rect(-246,-352,492,640); c.clip(); mama(c,{x:-128,y:268,s:.98,gs:'happy',schl:'horch'}); papa(c,{x:136,y:268,s:1.0}); F(c,'du8',{x:4,y:300,s:.78,mouth:'flat',eye:'dot',L:[-60,-186],R:[62,-186]}); c.restore(); txt(c,'MY FAMILY',0,334,58,{k:1,col:'#3a2a6a',lw:0}); }); txt(c,'?',852,246,180,{k:pop(a),rot:-.1}); txt(c,'?',1082,246,180,{k:pop(a-.2),rot:.1}); });
sfx('pop','r4:13',.5); sfx('pop','r4:13+.2',.5);
// ================================================================ g1  blaue Farbe
sh('g1',FA('#4f6fb8','#33488a',{cam:[960,540,1.0,960,540,1.1],tr:['push',.18,1],hud:(c,q)=>txt(c,'STEP 1: DAD',540,280,150,{k:pop(q.t),rot:-.02})}),(c,q)=>{ mit(c,960,600,pop(q.t-.15)*.82,sin(q.T*3)*.03,c=>papaK(c,0,0,2.1,{})); const k=C((q.t-.5)/.4); if(k>0){ c.save(); c.strokeStyle='#d8322c'; c.lineWidth=15; c.beginPath(); c.arc(960,600,262,-1.2,-1.2+TAU*k); c.stroke(); c.restore(); } });
sfx('kreis','g1+.5',.7);
sh('g1:5-.03',FL({cam:[960,560,1.0,960,540,1.1],hud:(c,q)=>TAG(c,'TUESDAY',pop(q.t))}),(c,q)=>{ kind(c,{x:980,y:1010,s:1.4,mouth:'smirk',brow:.6,dir:.2,R:[110,-240],L:[-104,-400],holdR:c=>mit(c,0,10,.80,sin(q.T*5)*.06,c=>{ c.translate(0,206); farbe(c,0,0,1); })}); });
sfx('kalenderblatt','g1:5',.7); sfx('blech','g1:7',.5);
sh('g1:11-.03',FL({cam:[950,540,1.0,920,500,1.14]}),(c,q)=>{ haustuer(c,.12); const k=easeOut(C((q.on('g1:15')+.5)/.5)); farbe(c,L(930,800,k),L(450,236,k),.86,{rot:sin(q.T*9)*.05*(1-k*.6)}); O.stuhl(c,1010,980,1.3,{}); kind(c,{x:1000,y:832,s:1.08,dir:-.4,look:[-.6,-.7],mouth:'yuck',L:[L(-60,-160,k),L(-420,-500,k)],R:[62,-190],fl:[-20,0],fr:[20,0]}); });
sfx('blech','g1:15',.6);
sh('g1:20-.03',FL({cam:[1060,560,1.1,1060,560,1.2]}),(c,q)=>{ const a=q.on('g1:22')>.1; F(c,'du8',{x:1060,y:1010,s:1.36,eye:a?'happy':'dot',mouth:a?'gap':'smirk',look:[-.9,-.1],dir:-.4,L:[-30,-330],R:[30,-330],bob:-abs(sin(q.T*9))*4}); });
sfx('kicher_kind','g1:21',.6); bed('uhrlauf','g1:20','g1:23',.6);
sh('g1:23-.03',{bg:'haus',lit:'hell',cam:[900,600,1.05,960,600,1.2]},(c,q)=>{ const k=C(q.t/2.6); F(c,'pos8',{x:L(680,1000,k),y:930,s:1.06,...walk(q.T*8,1.1),dir:.4,mouth:'o',look:[.6,0],R:[84,-300],holdR:c=>mit(c,12,-20,.8,.1,c=>{ ink(c,RR(-50,-34,100,68,5),'#fffdf6',{lw:6}); line(c,-48,-32,0,8,4); line(c,48,-32,0,8,4); })}); for(let i=0;i<3;i++) txt(c,'♪',L(680,1000,k)+70+i*40,400-((q.T*70+i*60)%150),56,{k:1,col:'#fffdf4'}); });
bed('pfeif_brief','g1:23','g1:30',.6); bed('schritte_stein','g1:23','g1:30',.6);
sh('g1>-.02',FL({cam:[930,560,1.0,930,550,1.06],shake:(t,on)=>t<.35?18*(1-t/.35):0,hud:(c,q)=>wort(c,'SPLASH!',600,260,190,pop(q.t),{rot:.05,col:'#5aa8ff'})}),(c,q)=>{ haustuer(c,1,c=>{ c.fillStyle='#8fd0f0'; c.fillRect(560,200,480,400); c.fillStyle='#7ac04a'; c.fillRect(560,600,480,300); }); for(const [x,y,r] of [[640,330,80],[1000,280,70],[690,640,60],[1040,560,80],[760,900,110],[950,960,70]]) farbkl(c,x,y,r*easeOut(C(q.t/.2)),{fl:y>800?.35:1}); F(c,'posb',{x:800,y:890,s:1.16,mouth:q.t>.7?'flat':'o',eye:q.t>.7?'half':'wide',look:[.7,0],L:[-110,-300],R:[110,-300]}); if(q.t<.35) mit(c,800,380,1.0,PI+.2,c=>farbe(c,0,-160,1,{leer:1})); else mit(c,L(800,1010,C((q.t-.35)/.4)),L(400,970,easeIn(C((q.t-.35)/.4))),.9,PI/2,c=>farbe(c,0,80,1,{leer:1})); kind(c,{x:1160,y:1010,s:1.06,dir:-.5,look:[-.8,-.1],eye:'wide',mouth:q.t>.7?'wavy':'o',L:[-40,-390],R:[40,-390]}); });
sfx('platsch','g1>0',1.0); sfx('blech','g1>.4',.9);
// ================================================================ g3  Mehl
sh('g3',KU({cam:[960,600,1.0,960,600,1.1],tr:['push',.16,1],shake:(t,on)=>{ const g=on('g3:3'); return g>0&&g<.35?13*(1-g/.35):0; },hud:(c,q)=>{ TAG(c,'THURSDAY',pop(q.t)); txt(c,'5 POUNDS',540,640,150,{k:pop(q.on('g3:6')),rot:.04}); }}),(c,q)=>{ const z=q.on('g3:3')+.05, y=L(-300,0,easeIn(C((z+.24)/.26))); O.tisch(c,960,1080,1500,{h:200,tuch:0}); mehl(c,960,856+y,1.8); if(z>0) mehlw(c,960,850,z,190,{n:9,dauer:1.2}); });
sfx('kalenderblatt','g3',.7); sfx('mehl_plumps','g3:3+.05',1.0); sfx('pop','g3:6',.5);
sh('g3:8-.03',KU({cam:[960,600,1.0,950,550,1.1]}),(c,q)=>{ const k=C((q.t-.1)/.7); O.tisch(c,920,1050,520,{h:200}); mehl(c,750,838,.84); kind(c,{x:L(1180,960,k),y:L(1010,838,back(k))-sin(k*PI)*60,s:1.08,dir:-.3,mouth:'wavy',look:[-.4,.2],L:[-100,-300],R:[100,-300],fl:[-26,k<1?-30:0],fr:[26,0]}); });
sfx('stuhl','g3:8+.2',.5);
sh('g3:14-.05',KU({cam:[960,600,1.0,960,560,1.16],ease:'s'}),(c,q)=>{ const k=C(q.t/.35); tuer(c,960,900,330,650,k,c=>{ c.fillStyle='#ffe2a0'; c.fillRect(780,200,380,720); },{col:'#3f86e2'}); if(q.t>.12) papa(c,{x:960,y:L(905,960,C(q.t/1.2)),s:L(1.08,1.26,C(q.t/1.2)),...walk(q.T*7,.9),dir:0}); for(let i=0;i<3;i++) txt(c,'♪',1110+i*44,470-((q.T*70+i*60)%150),56,{k:1,col:INK,lw:0}); });
sfx('tuer_auf','g3:14',.8); bed('schritte_langsam','g3:14','g3:18',.7);
sh('g3:18-.03',KU({cam:[960,540,1.0,970,540,1.06]}),(c,q)=>{ const z=q.on('g3:20'); papa(c,{x:1110,y:1000,s:1.34,dir:-.1,L:[-62,-190],R:[62,-190],huty:z>.3?14:0}); O.tisch(c,700,1050,430,{h:200}); kind(c,{x:750,y:836,s:1.0,dir:.5,look:[.8,.2],mouth:'open',brow:.6,L:[170,-500],R:[206,-486],lean:.14}); const kip=C((z+.15)/.35); mit(c,L(900,1010,kip),L(290,200,kip),1.2,L(0,2.75,kip),c=>mehl(c,0,90,1,{leer:C(z/1.3)})); mehlf(c,1090,250,960,C(z/.55),{w:110}); if(z>.25) mehlw(c,1090,820,z-.25,L(240,800,C((z-.25)/1.2)),{n:40,dauer:9}); });
bed('mehl_rieseln','g3:20','g3>.4',1.0); sfx('mehl_wolke','g3:20+.35',1.0);
// ================================================================ g4  da steht dein Papa
sh('g4-.55',{bg:'p_mehl',cam:[960,520,1.0,960,500,1.14],ease:'s'},()=>{});
sh('g4:8-.03',KU({cam:[1000,560,1.0,990,540,1.1],ease:'s'}),(c,q)=>{ mehlboden(c); papw(c,{mouth:'none',eye:'closed',noblink:1,L:[-62,-186],R:[62,-186]}); kidT(c,{mouth:'none',eye:'wide'}); const a=1-C(q.t/1.9); c.fillStyle=`rgba(255,253,246,${.9*a})`; c.fillRect(-60,-60,2060,1200); mehlw(c,1060,560,.7+q.t*1.5,460,{n:36,dauer:4.4}); staub(c,90); });
sfx('streich_leise','g4:8',.5);
sh('g4:16-.05',KU({cam:[960,620,1.05,960,540,1.3],ease:'o'}),(c,q)=>{ mehlboden(c); papw(c,{x:960,dir:.1,look:[.1,0],eye:q.on('g4:18')>-.05?'dot':'closed',noblink:1,mouth:q.on('g4:18')>.5?'smile':'flat',L:[-62,-186],R:[62,-186]}); staub(c,70); K.glow(c,960,520,620,'255,240,190',.25); });
sfx('glanz','g4:17',.9);
// ================================================================ g5  Nase, Falten, Ohren
sh('g5',KU({cam:[960,800,1.4,960,520,1.3],ease:'s'}),(c,q)=>{ mehlboden(c); papw(c,{x:960,dir:.2,look:[.3,0],L:[-62,-186],R:[62,-186]}); staub(c,60); });
sh('g5:5-.03',KU({cam:[960,480,1.0,960,460,1.16],hud:(c,q)=>txt(c,'CROOKED NOSE',540,236,128,{k:pop(q.on('g5:7')),rot:-.03})}),(c,q)=>{ papG(c,q); K.arrow(c,1150,620,1016,500,C((q.on('g5:7')-.1)/.25),'#ffd93b',13); });
sfx('kreide_strich','g5:7+.1',.6);
sh('g5:10-.03',KU({cam:[960,500,1.2,960,510,1.4]}),(c,q)=>{ papG(c,q,{mouth:q.on('g5:17')>0?'grin':'smile'}); for(const s of [-1,1]) K.arrow(c,960+s*210,400,960+s*124,500,C((q.on('g5:11')-(s>0?.12:0))/.25),'#ffd93b',11); });
sfx('kreide_strich','g5:11',.6); sfx('kreide_strich','g5:11+.12',.6); sfx('lacher_papa','g5:18',.5);
sh('g5:19-.03',KU({cam:[960,470,1.14,960,500,1.0],ease:'o',hud:(c,q)=>txt(c,'THE BIGGEST\nEARS',540,250,150,{k:pop(q.on('g5:22')),rot:-.02})}),(c,q)=>{ const z=q.on('g5:24'); papG(c,q,{s:1.62,y:1160,dir:0,look:[0,0],mouth:'smile',tilt:z>0?sin(z*26)*.06*(1-C(z/.7)):0}); });
sfx('zoom','g5:23',.5); sfx('mehl_leise','g5:24+.1',.6);
sh('g6',FA('#f2c36a','#e0923f',{cam:[960,540,1.0,960,540,1.06]}),(c,q)=>{ K.rays(c,960,560,20,'rgba(255,255,255,.16)'); const z=q.on('g6:4'), w=z>0?sin(z*24)*.07*(1-C(z/.8)):0; Hd(c,'papw',960,300,1.5,{dir:0,mouth:'smile',eye:'dot',look:[0,.4],tilt:w}); Hd(c,'du8m',960,690,1.4,{dir:0,mouth:'o',eye:'wide',look:[0,-.7],tilt:-w}); for(const s of [-1,1]) K.arrow(c,960+s*196,436,960+s*196,556,C(z/.25),'#ffd93b',13); });
sfx('autotuer','g6:4',.9); sfx('autotuer','g6:5',.9);
// ================================================================ r2  Abo: ein Ohr drueckt
sh('r2',FA('#3fa0a8','#236a78',{cam:[960,560,1.0,960,560,1.06],tr:['push',.16,1]}),(c,q)=>{ K.rays(c,960,560,20,'rgba(255,255,255,.12)'); const t=q.on('r2:0')-.46,d=t<0?easeIn(C((t+.34)/.34)):1,hh=A.pr(t); papw(c,{x:1108,y:1030,s:1.34,dir:-.2,look:[-.4,.6],mouth:t>0?'grin':'smile',L:[-104,L(-420,-262,d)+hh*8],R:[62,-186]}); F(c,'du8m',{x:814,y:1030,s:1.2,dir:.2,look:[.4,.6],mouth:t>0?'gap':'smile',eye:t>0?'happy':'dot',L:[-62,-186],R:[104,L(-440,-300,d)+hh*8]}); A.knopf(c,960,690,.64,{k:pop(q.t+.06),press:hh,done:t>.06?t-.06:-1}); });
sfx('klickabo','r2:0+.46',.38);
sh('r2:8-.04',KL({cam:[960,560,1.0,960,500,1.24],ease:'s',tr:['x',.14]}),(c,q)=>{ const z=q.on('r2:9'), h=q.on('r2:11'); kind(c,{x:960,y:1060,s:1.6,mouth:h>0?'wavy':'flat',eye:'dot',look:[0,-.4],dir:0,L:h>-.2?[-30,-520]:[-62,-186],R:h>-.2?[30,-520]:[62,-186]}); mit(c,960,1060-1.6*(486+(h>.35?0:0)),1.6,h>0&&h<.4?sin(h*40)*.05:0,c=>{ const y=h>.0?0:L(-320,0,easeIn(C((h+.3)/.3))); mit(c,0,y,1,0,c=>{ ink(c,curve([[-84,30],[-80,-44],[0,-84],[80,-44],[84,30],[0,16]],true,.7,.6,9981),'#3f86e2',{lw:6.4}); ink(c,oval(0,-88,20,20),'#ffd93b',{lw:5}); }); }); });
sfx('schwung','r2:9',.4); sfx('pop_tief','r2:11',.5); sfx('boing','r2:11+.25',.6);
// ================================================================ g7  du winkst
sh('g7',KU({cam:[800,560,1.1,800,470,1.5],ease:'s',tr:['push',.16,1]}),(c,q)=>{ kidT(c,{tx:800,x:800,mouth:'wavy',eye:'wide',brow:-.6,look:[.7,.1],tear:q.t>.8?1:0,L:[-52,-190],R:[52,-190]}); staub(c,40); });
sh('g7:10-.03',KU({cam:[970,560,1.0,970,540,1.08]}),(c,q)=>{ mehlboden(c); papw(c,{x:1112,y:1010,s:1.34,look:[.8,-.05],L:[-62,-186],R:[62,-186]}); kidT(c,{x:770,mouth:'gap',eye:'dot',R:[100+sin(q.t*11)*26,-430],L:[-52,-190]}); staub(c,50); });
sfx('stoff','g7:12',.4); bed('kuehl_brumm','g7','r3',.6);
sh('g8',KU({cam:[1000,540,1.0,1000,500,1.16]}),(c,q)=>{ mehlboden(c); papw(c,{x:1040,L:[-62,-186],R:[62,-186]}); Z.handK(c,760+sin(q.T*8)*30,790,1.0,'#fbeedd',{rot:.1+sin(q.T*8)*.16,aermel:'#ffe48a'}); staub(c,40); });
sfx('ping_traurig','g8:3',.5);
// ================================================================ h1  der Kuehlschrank
sh('h1',KU({cam:[1040,480,1.3,1050,470,1.42]}),(c,q)=>{ papw(c,{x:1040,L:[-62,-186],R:[62,-186],mouth:'smile'}); staub(c,30); });
sh('h1:2-.03',KU({cam:[960,560,1.0,970,555,1.05]}),(c,q)=>{ mehlboden(c); kuehls(c,1166,985,.92,{k:0}); papw(c,{x:800,y:1010,s:1.34,dir:.7,look:[1,0],L:[-62,-186],R:[62,-186]}); const k=C((q.on('h1:6'))/.3); if(k>0){ c.save(); c.setLineDash([20,16]); c.strokeStyle='#ffd93b'; c.lineWidth=9; c.beginPath(); c.moveTo(900,460); c.lineTo(900+k*120,460); c.stroke(); c.restore(); } });
sfx('pop','h1:7',.5);
sh('h1:8-.03',KU({cam:[960,560,1.0,965,550,1.06]}),(c,q)=>{ const b=q.on('h1:13')>-.05; mehlboden(c); kuehls(c,1166,985,.92,{k:0}); papw(c,{x:800,y:1010,s:1.34,dir:.7,look:[1,0],talk:1,mouth:'smile',L:[-62,-186],R:[104,-260]}); sag(c,b?"YOU'RE SO\nQUIET.":'IS THAT YOU?',940,b?190:176,{fs:62,k:pop(b?q.on('h1:13')+.02:q.on('h1:8')),tx:-90,ty:b?150:160}); });
sfx('pop','h1:8',.5); sfx('kuehl_ruck','h1:15+.25',.8);
// ================================================================ r3  Schluss
sh('r3',KU({cam:[760,540,1.1,760,470,1.5],ease:'s',tr:['push',.16,1]}),(c,q)=>{ const z=q.on('r3:4'); kidT(c,{tx:760,x:760,mouth:'wavy',eye:'wide',brow:-.7,look:[.7,0],tear:z>0?1:0,R:[L(100,62,C(z/.4)),L(-430,-186,C(z/.4))],L:[-52,-190]}); staub(c,40); });
sfx('ping_tief','r3:4',.6);
sh('r3:7-.05',KU({bgs:['film_med'],tr:['push',.16,1],cam:[960,540,1.04,960,540,1.08],back:c=>shade(c,.55,'8,10,34'),hud:(c,q)=>A.ende(c,q.t,q.on('r3:11'),'film_med',{zeit:'13:38'})}),()=>{});
sfx('karte_ende','r3:7',.55); sfx('tippen','r3:11+.1',.7);
