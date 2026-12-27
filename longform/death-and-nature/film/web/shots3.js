// Film 6, Kapitel h bis l: der Wunsch, der normale Papa, der ewige Sommer, Mrs. Pepper
import {P,Y,K,D,sh,sfx,bed,F,Hd,katze,dackel,hamster,ball,blt,blume,mixc,vogelK,nest,pilz,du,mama,papa,kt,hin,gluehen,spriess,asche,flaeche,zweiF,reihe,KLA,herz,denk,sag,jahr,rahmen,herzen,kalender,uhr,zeitung,wasser,dunkel,spotl,nebel,regenS,tuer,fenster,tv,walk,idle,bgdraw,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_g.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const KU=o=>({bg:'kueche',lit:'lampe',...o}), HA=o=>({bg:'haus',...o}), FL=o=>({bg:'flur',lit:'ktag',...o}), NU=(a,b,o)=>({bg:null,back:c=>flaeche(c,a,b),...o}), KL=o=>({bg:'klasse',...o}), KR=o=>({bg:'krankenhaus',lit:'kuehll',...o}), LA=o=>({bg:'laden',...o}), VE=o=>({bg:'veranda',lit:'warm',...o}), SZ=o=>({bg:'schlafzimmer',lit:'nachtb',...o});
const KIN={aermel:'#f08a34',cuff:'#d26c1f'};
const ESSEN=(c,o={})=>kt(c,[['mam',420,1.24,{dir:.2,look:[.6,.2],mouth:'flat',L:[-60,-196],R:[60,-196],...o.ma}],['aut',960,1.2,{eye:'half',mouth:'flat',look:[0,.6],L:[-70,-196],R:[70,-196],...o.ki}],['pa',1500,1.44,{dir:-.2,look:[-.4,.4],mouth:'flat',L:[-70,-210],R:[70,-210],...o.pa}]],{k:o.k??1,auf:(c,ty)=>{ for(const x of [430,960,1490]) P.schuessel(c,x,ty+10,.7,{col:'#5aa8e0',dampf:1}); o.auf&&o.auf(c,ty); }});
// ================================================================ h  der Wunsch
sh('h1',KU({tr:['page',.5],cam:[960,560,1.0,960,560,1.08]}),(c,q)=>{ ESSEN(c,{pa:{mouth:'smile',look:[-.5,.2]}}); });
bed('kueche_leise','h1','h3',.6); sfx('schale','h1:4',.4);
sh('h1:5',KU({cam:[960,470,1.5,960,460,1.72],ease:'s',tr:['push',.16,1]}),(c,q)=>{ const t=q.on('h1:8')>0; F(c,'aut',{x:960,y:1080,s:1.66,mouth:t?'sad':'flat',talk:t&&q.on('h1>0')<0?1:0,brow:t?.7:0,look:[t?.5:0,t?.1:.7],eye:'dot',L:[-70,-210],R:[70,-210],shadow:0}); P.tisch(c,960,1130,1700,{h:120,tuch:0,col:'#c08a52'}); });
sfx('streich_leise','h1:8',.4);
sh('h1>.05',KU({cam:[1500,470,1.6,1500,470,1.66],tr:['x',.12]}),(c,q)=>{ ESSEN(c,{pa:{mouth:'flat',eye:q.t>.5?'half':'dot',look:[-.3,L(.1,.9,smooth(C((q.t-.4)/.3)))],L:[-70,-L(262,200,smooth(C((q.t-.45)/.4)))]}}); });
sfx('loeffel_fall','h1>.15',.7);
sh('h2',KU({cam:[960,560,1.0,960,560,1.03],tr:['push',.16,-1]}),(c,q)=>{ ESSEN(c,{ma:{look:[.6,.1],eye:'wide'},pa:{look:[0,.9],eye:'half'}}); });
bed('uhrlauf_langsam','h2','h3',.8);
sh('h2:3',KU({cam:[960,640,1.5,960,660,1.8],ease:'s',tr:['push',.16,1]}),(c,q)=>{ const g=q.on('h2:6'); kt(c,[],{aeste:0,auf:(c,ty)=>{ P.ast(c,860,ty+6,1.5,g<0?.86+.14*C(q.t/1.2):.9,{rot:-.05}); if(g>0){ blt(c,980+g*30,ty-190+g*150,1.0,g*3,'#7cc35a'); } }}); });
sfx('stille_plopp','h2:6',.6);
sh('h3',KU({cam:[1240,560,1.3,1240,560,1.38],tr:['x',.18]}),(c,q)=>{ const u=smooth(C(q.on('h3:2')/.6)); papa(c,{x:1240,y:1020,s:1.62,mouth:'flat',eye:'half',look:[0,.8],L:[L(-70,-24,u),-250],R:[L(70,24,u),-250]}); const w=L(1,.36,u); ink(c,poly([1240-90*w,1020-250*1.62-50],[1240+90*w,1020-250*1.62-50],[1240+90*w,1020-250*1.62+60],[1240-90*w,1020-250*1.62+60]),'#fffdf4',{lw:6}); P.tisch(c,1240,1100,1500,{h:150,tuch:0,col:'#c08a52'}); });
sfx('stoff','h3:2',.5);
sh('h3:5',{bg:'keller',lit:'kab',cam:[960,560,1.08,960,560,1.14],tr:['push',.2,1]},(c,q)=>{ const t=q.t*1.5; papa(c,{x:L(300,900,C(q.t/2)),y:L(900,1000,C(q.t/2)),s:1.5,dir:.3,look:[.4,.6],mouth:'flat',eye:'half',R:[90,-260],holdR:c=>P.sense(c,6,40,.62,.12),...walk(t*4,1),y:L(900,1000,C(q.t/2))}); });
bed('schritte_stein','h3:5','h3:11',.5);
sh('h3:11',{bg:'keller',lit:'kab',cam:[960,500,1.14,1000,480,1.4],ease:'s',tr:['push',.16,1],hud:(c,q)=>{}},(c,q)=>{ const u=smooth(C(q.on('h3:14')/.4)); for(const x of [760,1160]){ line(c,x-34,360,x+34,360,22); line(c,x-34,360,x+34,360,12,'#8a5630'); } schlitten(c,1160,390,1.1); P.sense(c,760,390+500-60*(1-u),.9,.0); if(u<1) papa(c,{x:520,y:1010,s:1.5,dir:.35,look:[.7,-.4],mouth:'flat',eye:'half',R:[140,-330]}); else papa(c,{x:420,y:1010,s:1.5,dir:-.2,look:[.4,-.2],mouth:'flat',eye:'half'}); });
const schlitten=(c,x,y,s)=>{ c.save(); c.translate(x,y); c.scale(s,s); for(const X of [-60,60]) stroke(c,[[X,0],[X,300],[X*.8,350]],16,INK,.5,.3,8301+X); for(const X of [-60,60]) stroke(c,[[X,0],[X,300],[X*.8,350]],7,'#9aa4b0',.5,.3,8301+X); for(let i=0;i<4;i++) ink(c,P.rr(-84,30+i*74,168,46,8),'#c8483a',{lw:6}); c.restore(); };
sfx('klinke','h3:14',.5); sfx('klavier_ton','h3:18',.4);
// ---- h4 Gummihandschuhe
sh('h4',NU('#8fd0c0','#5fb0a4',{cam:[960,560,1.0,960,540,1.16],ease:'s',tr:['page',.4]}),(c,q)=>{ const g=q.on('h4:5')+.15; for(const d of [-1,1]) P.handK(c,960+d*330,860,1.5,g>0?'gummi':'papa',{rot:d*-.08,f:-d,sp:1,aermel:'#2a2736',cuff:'#191622'}); if(g>0&&g<.4) for(const d of [-1,1]) K.lines(c,960+d*330,600,250,360,12,'rgba(255,240,120,.9)',9,.1); });
sfx('gummi','h4:5-.1',.9); sfx('gummi','h4:7',.7);
sh('h4:8',KU({lit:'morgen',cam:[960,520,1.2,960,500,1.4],ease:'s',tr:['push',.18,1]}),(c,q)=>{ papa(c,{k:'pag',x:960,y:1030,s:1.68,mouth:'smile',look:[0,.1],L:[-110,-300],R:[110,-300]}); });
sfx('tusch_klein','h4:8',.5);
sh('h5',HA({lit:'spring',cam:[960,540,1.14,960,520,1.3],ease:'s',tr:['page',.35]}),(c,q)=>{ papa(c,{k:'pan',x:960,y:1020,s:1.66,mouth:'smile',talk:1,look:[.1,.1],L:[-66,-190],R:[96,-280],holdR:c=>P.becher(c,14,20,.62,'#1 DAD')}); });
sfx('tadaa','h5:5',.5);
sh('h6',KU({lit:'lampe',cam:[960,560,1.1,1300,560,1.4],ease:'s',tr:['x',.2]}),(c,q)=>{ kt(c,[['aut',960,1.2,{eye:'half',mouth:'flat',look:[.7,.1]}],['pan',1500,1.44,{dir:-.2,look:[-.2,.7],mouth:'open',L:[-60,-L(210,290,.5+.5*sin(q.t*4))],holdL:c=>{ line(c,0,20,0,-86,12); line(c,0,20,0,-86,5,'#cfd8dd'); }}]],{k:.9,auf:(c,ty)=>{ P.schuessel(c,960,ty+10,.7,{col:'#5aa8e0',dampf:1}); P.schuessel(c,1460,ty+10,.7,{col:'#5aa8e0',dampf:1}); }}); });
sfx('schluerf','h6:5',.5);
sh('h6:7',NU('#f4d98a','#e0b45a',{cam:[960,540,1.0,960,540,1.05],tr:['push',.18,1]}),(c,q)=>{ const z=q.on('h6:10')>0?1:0; const g=[['AT WORK',c=>{ papa(c,{k:'pag',x:0,y:330,s:1.0,mouth:'smile',shadow:0,L:[-90,-300],R:[90,-300]}); }],['AT DINNER',c=>{ papa(c,{k:'pan',x:0,y:330,s:1.0,mouth:'open',shadow:0,L:[-60,-280],R:[60,-196]}); }]]; g.forEach(([t,f],i)=>rahmen(c,560+i*800,480,600,560,[-.04,.04][i],c=>{ c.fillStyle=['#bfe3f2','#f2d2b0'][i]; c.fillRect(-400,-400,800,800); c.save(); c.beginPath(); c.rect(-300,-280,600,560); c.clip(); f(c); c.restore(); },{k:i?pop(q.on('h6:10')):pop(q.t),label:t,fs:58})); });
sfx('klick','h6:7',.5); sfx('klick','h6:10',.5);
sh('h6:13',KU({lit:'morgen',cam:[960,540,1.1,1240,470,1.6],ease:'s',tr:['push',.2,1]}),(c,q)=>{ kalender(c,1380,360,'SEPTEMBER','22',1.25,.02,'#c8322a'); tag(c,'FALL STARTS',1380,640,{k:pop(q.t-.5),fs:66,rot:-.04}); mama(c,{x:820,y:1010,s:1.5,dir:.35,look:[.7,-.4],mouth:'flat',R:[60,-196],L:[-60,-196]}); });
sfx('streich_leise','h6:16',.4);
sh('h6:20',KU({lit:'morgen',cam:[960,440,1.5,960,420,1.76],ease:'s',tr:['x',.2]}),(c,q)=>{ mama(c,{x:960,y:1110,s:1.74,dir:.1,look:[.3,-.1],mouth:q.on('h6:22')>0?'wavy':'flat',eye:'dot',brow:-.4,nest:1}); const g=q.t; blt(c,1240+20*sin(g*2),420+g*130,1.2,g*1.4,'#7cc35a'); });
sfx('ping_traurig','h6:23',.4);
// ================================================================ i  neue Berufe
sh('i1',HA({lit:'spring',cam:[960,560,1.05,960,560,1.14],tr:['iris',.45,960,540]}),(c,q)=>{ papa(c,{k:'pan',x:960,y:1010,s:1.56,mouth:'smile',look:[0,.7],L:[-120,-240],R:[120,-240]}); zeitung(c,960,560,.46,{titel:'JOBS',kopf:'THE DAILY END',fs:190,rot:.02}); });
sfx('papier','i1:2',.6);
sh('i1:7',KR({cam:[960,560,1.05,960,560,1.12],tr:['push',.2,1]}),(c,q)=>{ BETT(c,q,0); });
const BETT=(c,q,t)=>{ [300,760,1220,1680].forEach((x,i)=>{ const u=smooth(C((t-i*.16)/.5)); ink(c,P.rr(x-170,880,340,60,14),'#dfe8ee',{lw:7}); for(const X of [-150,150]) line(c,x+X,930,x+X,1000,14,'#8a94a0'); ink(c,P.rr(x-176,770,40,170,10),'#c3ccd4',{lw:6}); if(u<1&&t<=0){ Hd(c,'pat'+i,x-80,820,1.0,{eye:'closed',mouth:['sad','wavy','flat','sad'][i],look:[0,-.3]}); ink(c,curve([[x-30,846,1],[x+150,830],[x+168,900,1],[x-60,900,1]],true,.7,.6,8310+i),['#8fd0ea','#f2b6c6','#b9e0a0','#ffe08a'][i],{lw:6}); } }); };
sfx('husten','i1:11',.4);
sh('i1:13',KR({cam:[960,560,1.2,960,540,1.32],ease:'s',tr:['push',.16,-1],hud:(c,q)=>txt(c,'BEST DAY EVER',960,150,130,{k:pop(q.on('i1:15')),rot:-.02,col:'#ffd23f'})}),(c,q)=>{ F(c,'arzt',{x:960,y:1130,s:1.6,mouth:'open',eye:'wide',look:[0,0],L:[-110,-320],R:[110,-320]}); K.confetti(c,q.t,40); });
sfx('jubel_klein','i1:16',.7);
sh('i1:23',KR({cam:[960,560,1.05,960,560,1.1],tr:['x',.18]}),(c,q)=>{ BETT(c,q,0); papa(c,{k:'pah',x:L(2150,1450,smooth(C(q.t/1.0))),y:1010,s:1.66,dir:-.35,look:[-.6,.1],mouth:'smile',L:[-104,-330+20*sin(q.t*9)],...walk(q.t*5,q.t<1?1:0),y:1010}); });
bed('schritte_flur','i1:23','i1:25',.5);
sh('i1:26',KR({cam:[960,560,1.05,960,560,1.1],tr:['push',.14,1]}),(c,q)=>{ const t=q.on('i1:28'); BETT(c,q,.01+Math.max(0,t+.2)); [0,1,2,3].forEach(i=>{ const u=C((t+.15-i*.07)/.35), g=q.on('i1:30')-i*.05; const X=[300,760,1220,1680][i]-Math.max(0,g)*900; if(u<=0) Hd(c,'pat'+i,X-80,820,1.0,{eye:'wide',mouth:'o'}); else F(c,'pat'+i,{x:X,y:L(900,1000,u),s:1.16,dir:g>0?-.35:0,look:[g>0?-.8:.6,0],eye:'wide',mouth:'grin',...(g>0?walk(q.t*13,1):{}),y:L(900,1000,u)-(1-u)*30}); }); });
sfx('plopp','i1:28',.6); sfx('plopp','i1:28+.1',.5); bed('laufen','i1:30','i2',.6);
sh('i1:31',KR({cam:[960,540,1.1,960,540,1.16],tr:['push',.16,1],hud:(c,q)=>tag(c,'PATIENTS: 0',q.wx(420),q.wy(240),{k:pop(q.on('i1:32')),fs:96,rot:-.05})}),(c,q)=>{ BETT(c,q,9); papa(c,{k:'pah',x:1240,y:1010,s:1.6,mouth:'flat',look:[-.4,.1],R:[62,-190],L:[-62,-190]}); F(c,'arzt',{x:700,y:1010,s:1.36,dir:.3,look:[.7,-.2],mouth:'grin',eye:'happy',R:[130,-280]}); });
sfx('tuer_zu','i1:32',.4); sfx('grille1','i1>.1',.5);
// ---- i2 Bademeister
const BEACH=(o)=>({bg:'strand',lit:'heiss',...o});
sh('i2',BEACH({cam:[960,560,1.2,960,560,1.3],tr:['page',.4]}),(c,q)=>{ papa(c,{k:'pal',x:960,y:1010,s:1.62,mouth:'smile',look:[.4,-.1],L:[-66,-190],R:[96,-250]}); });
bed('meer','i2','i3',.8); sfx('pfeife','i2:2',.5);
sh('i2:4',BEACH({cam:[960,560,1.0,960,560,1.1],tr:['push',.18,1]}),(c,q)=>{ P.hochsitz(c,520,1000,1.15); papa(c,{k:'pal',x:520,y:1000-430*1.15+60,s:1.0,sit:60,mouth:'flat',look:[.6,.2],shadow:0}); const g=q.on('i2:9'); [['kk2',1080],['onk',1340],['kk4',1600]].forEach(([n,x],i)=>{ F(c,n,{x:x-Math.max(0,q.on('i2:7'))*0,y:1010,s:n==='onk'?1.24:1.1,dir:-.2,look:[-.7,-.4],eye:'wide',mouth:g>0?'wavy':'flat',L:[-60,-196],R:[60,-196]}); }); });
sfx('wind_leise1','i2:5',.6);
sh('i2:11',BEACH({bg:null,back:c=>{ flaeche(c,'#8fd4f0','#c9ecf8'); wasser(c,620,{col:'#3f9fd0',col2:'#8ad0ee',h:600}); },cam:[960,560,1.0,960,560,1.06],tr:['push',.18,1],hud:(c,q)=>txt(c,'DAY '+min(14,1+floor(max(0,q.on('i2:12'))*8)),960,200,170,{k:pop(q.t-.05),col:'#ffd23f'})}),(c,q)=>{ const g=q.on('i2:14'); const x=g>0?L(900,1700,C(g/1.1)):L(620,900,C(q.t/1.2)); c.save(); c.translate(x,700); c.scale(g>0?1.7:-1.7,1.7); ink(c,curve([[-86,24,1],[-50,-34],[10,-104],[52,-128,1],[46,-70],[60,-14],[92,24,1]],true,.8,.4,8320),'#6b7a8c',{lw:7}); stroke(c,[[-130,26],[-70,18],[0,28],[70,18],[130,26]],9,'#fff',.6,.3,8321); c.restore(); if(g>0){ sag(c,'NOPE.',x-20,360,{fs:90,k:pop(g),tx:20,ty:100}); } });
sfx('welle','i2:12',.5); sfx('schwung','i2:14',.5);
// ---- i3 Milch
sh('i3',LA({cam:[960,560,1.0,960,560,1.06],tr:['page',.4]}),(c,q)=>{ papa(c,{k:'pam',x:960,y:1010,s:1.6,mouth:'smile',look:[.2,.1],L:[-110,-290],R:[110,-290]}); });
bed('laden','i3','j1',.6);
sh('i3:4',LA({cam:[960,540,1.3,960,520,1.5],ease:'s',tr:['push',.18,1]}),(c,q)=>{ K.glow(c,960,470,560,'255,226,130',.5); papa(c,{k:'pam',x:960,y:1060,s:1.7,mouth:'smile',eye:'happy',look:[0,0],L:[-60,-300],R:[60,-300]}); P.milch(c,960,1060-262*1.7+120,1.05,{}); });
sfx('glanz','i3:5',.5); sfx('tusch_klein','i3:7',.4);
const REIHEM=(c,t,x0,n)=>{ for(let i=0;i<n;i++){ const x=x0+i*230; P.milch(c,x,900,1.05,{}); if(t-i*.24>0) P.kleb(c,x,760,.8*pop(t-i*.24,.16),['NOV 2','NOV 5','NOV 9','NOV 11','NOV 14','NOV 20','NOV 23','DEC 1'][i%8],((i*7)%5-2)*.03,{kopf:'BEST BY'}); } };
sh('i3:10',LA({cam:[700,620,1.24,1160,620,1.24],ease:'s',tr:['push',.18,1]}),(c,q)=>{ ink(c,P.rr(-200,900,2600,60,6),'#e8eef2',{lw:8}); ink(c,P.rr(-200,960,2600,400,6),'#b9c6d0',{lw:8}); const t=q.on('i3:15'); REIHEM(c,t,330,7); const i=max(0,min(6,t/.24)); P.handK(c,L(330,1710,i/6)+30,L(330,470,abs(cos(t*13)))-30+110,.6,'gummi',{rot:PI,f:1,krumm:.3,aermel:'#f4efe2',cuff:'#dcd4c0'}); });
for(let i=0;i<7;i++) sfx('kleb',`i3:15+${(i*.24).toFixed(2)}`,.6);
sh('i3:21',LA({cam:[960,540,1.24,960,520,1.36],tr:['x',.18]}),(c,q)=>{ const n=q.on('i3:23')>0; papa(c,{k:'pam',x:760,y:1040,s:1.66,dir:.25,look:[.6,.4],mouth:'smile',tilt:.04,R:[130,-250],L:[-62,-196]}); P.milch(c,760+130*1.66+20,1040-250*1.66+130,1.0,{}); const k=pop(q.on('i3:28')); if(k>0){ txt(c,'NOV 9',1340,380,130,{k,rot:.05,col:'#c3b8ff'}); } });
sfx('klavier_ton','i3:30',.4);
sh('i3>.02',LA({cam:[960,560,1.12,960,560,1.16],tr:['push',.14,1],ohneText:0}),(c,q)=>{ papa(c,{k:'pam',x:620,y:1010,s:1.56,dir:.35,look:[.8,.1],mouth:'smile',eye:'dot'}); const u=smooth(C((q.t-.3)/.7)); F(c,'onk',{x:L(1160,1500,u),y:1010,s:1.36,dir:-.35,look:[-.8,-.1],eye:'wide',mouth:'wavy',sweat:1,...walk(q.t*9,u<1?1:0),y:1010}); });
sfx('schritt_klein','i3>.4',.6); sfx('schritt_klein','i3>.7',.6);
// ================================================================ j  nichts hoert auf
sh('j1',HA({lit:'spring',cam:[960,560,1.0,960,560,1.08],tr:['iris',.45,960,540],hud:(c,q)=>{}}),(c,q)=>{ K.sun&&K.sun(c,1640,190,90); F(c,'aut',{x:780,y:1000,s:1.36,mouth:'grin',eye:'happy',L:[-110,-320],R:[110,-320],bob:abs(sin(q.t*6))*26}); mama(c,{x:1240,y:1000,s:1.4,mouth:'grin',eye:'happy',L:[-110,-300],R:[110,-300]}); for(let i=0;i<8;i++) blume(c,120+i*240,1000+(i%3)*20,36,['#ff8fb1','#ffd23f','#fff4d6','#c79bff'][i%4],i%4===1?'#e8842f':'#ffd84a',i); });
bed('voegel','j1','j2',.8);
sh('j1:6',FL({cam:[850,600,1.3,850,600,1.36],tr:['push',.16,1],hud:(c,q)=>tag(c,'DAY 5',q.wx(1270),q.wy(330),{k:pop(q.on('j1:8')),fs:88,rot:.04})}),(c,q)=>{ P.tisch(c,850,960,1120,{h:200,tuch:0,col:'#8a5630'}); [430,640,850,1060,1270].forEach(x=>P.vase(c,x,776,.86,1)); for(let i=0;i<6;i++) K.glow(c,430+i*170,600+20*sin(q.t*3+i),40,'255,240,170',.6); });
sfx('glanz','j1:8',.4);
sh('j1:10',KU({lit:'morgen',cam:[960,620,1.5,960,640,1.6],tr:['push',.16,1],hud:(c,q)=>tag(c,'DAY 9',q.wx(1270),q.wy(470),{k:pop(q.on('j1:12')),fs:88,rot:.04})}),(c,q)=>{ kt(c,[],{aeste:0,auf:(c,ty)=>{ P.schuessel(c,960,ty+14,1.9,{col:'#fdfdf8',leer:2}); for(let i=0;i<9;i++) erdb(c,850+(i%5)*54+(i>4?28:0),ty-150-(i>4?52:0),.9); }}); });
const erdb=(c,x,y,s)=>{ c.save(); c.translate(x,y); c.scale(s,s); ink(c,curve([[0,44],[-38,0],[-30,-30],[30,-30],[38,0]],true,.8,.5,8330+(x|0)),'#e2392f',{lw:5.6}); for(const [a,b] of [[-14,-8],[12,-10],[0,12],[-8,24],[14,14]]) dot(c,a,b,3.2,'#ffe27a'); ink(c,poly([-30,-34],[0,-26],[30,-34],[10,-46],[-10,-46]),'#5cab48',{lw:4.6}); c.restore(); };
sfx('glanz','j1:13',.4);
sh('j1:14',HA({lit:'heiss',cam:[960,560,1.0,960,560,1.05],tr:['x',.18],hud:(c,q)=>txt(c,'DAY '+min(17,10+floor(q.t*4)),960,210,200,{k:pop(q.t),rot:-.03,col:'#ffd23f'})}),(c,q)=>{ katze(c,560,985,1.2,{pos:'sitz',eye:'cool',name:''}); F(c,'aut',{x:1100,y:1000,s:1.3,mouth:'smile',eye:'happy',L:[-60,-196],R:[96,-270],holdR:c=>P.eisw(c,0,0,.9,.06)}); });
bed('grille','j1:14','j2',.6);
// ---- j2 Muecken
sh('j2',FL({cam:[960,560,1.1,960,560,1.16],tr:['page',.35]}),(c,q)=>{ kalender(c,960,480,'OCTOBER',String(1+min(30,floor(q.t*12))),2.0,-.03,'#c8322a'); });
sfx('blatt','j2:1',.5); sfx('blatt','j2:3',.5);
sh('j2:4',HA({lit:'heiss',cam:[960,560,1.0,960,540,1.1],tr:['push',.16,1]}),(c,q)=>{ F(c,'post',{x:560,y:1000,s:1.36,eye:'wide',mouth:'yuck',look:[.2,-.7],L:[-110,-340+30*sin(q.t*14)],R:[110,-340-30*sin(q.t*14)]}); F(c,'aut',{x:1300,y:1000,s:1.3,eye:'half',mouth:'flat',look:[-.4,-.4],R:[96,-290+20*sin(q.t*12)]}); P.schwarm(c,960,420,560,54,.34,4); });
bed('muecke','j2:4','j3',1.0);
sh('j2:11',NU('#d8a860','#b87a3a',{cam:[960,540,1.0,960,540,1.2],tr:['x',.12],shake:t=>4}),(c,q)=>{ P.schwarm(c,960,520,900,130,.42,8); txt(c,'ALL OF THEM',960,520,210,{k:pop(q.t-.05),rot:-.03,col:'#ffd23f'}); });
sfx('schreck','j2:11',.5);
// ---- j3 Stau
const STAU=(c,q,n)=>{ P.band(c,820,{v:0}); for(let i=0;i<n;i++){ const x=1400-(i%11)*116, y=824-floor(i/11)*130; P.baumK(c,x,y,.9+.05*(i%3),1,{}); } };
sh('j3',{bg:null,back:c=>zweiF(c,{deko:0}),cam:[960,560,1.0,960,560,1.05],tr:['push',.2,1]},(c,q)=>{ mama(c,{x:230,y:905,s:1.3,dir:.3,look:[.6,.4],mouth:'wavy',R:[110,-220-24*abs(sin(q.t*8))]}); STAU(c,q,min(36,6+floor(q.t*9))); });
bed('band','j3','j3:6',.6); sfx('buzzer','j3:7',.5);
sh('j3:6',{bg:null,back:c=>flaeche(c,'#8f8a9c','#b7b2c0'),cam:[960,560,1.05,960,560,1.12],tr:['push',.16,1],hud:(c,q)=>{ const g=pop(q.on('j3:9')); if(g>0){ stamp(c,'OUT OF OFFICE',960,300,C((q.on('j3:9')+.08)/.12),{fs:130,col:'#e2392f',rot:-.08}); } }},(c,q)=>{ P.stuhl(c,960,1010,1.8,{vorn:1}); P.sense(c,1280,930,.9,.12); P.mit(c,960,620,1.0,0,c=>{ ink(c,curve([[-90,60,1],[-70,-60],[0,-110],[70,-60],[90,60,1]],true,.7,.6,8340),'#1d1a24',{lw:8}); }); });
sfx('stempel','j3:9',.7);
// ---- j4
sh('j4',{bg:'v_sommer',cam:[960,540,1.3,960,540,1.03],ease:'o',tr:['x',.18]},(c,q)=>{ });
sfx('wuchs','j4:1',.5); sfx('hupe','j4:6',.5);
sh('j4:8',HA({lit:'heiss',cam:[960,560,1.1,960,560,1.18],tr:['push',.18,1],hud:(c,q)=>{ const t=q.t%.62; txt(c,'HIC!',q.wx(1300),q.wy(330),150,{k:t<.45?pop(t,.1):0,rot:.08,col:'#8fd8ff'}); tag(c,'DAY 9',q.wx(420),q.wy(270),{k:pop(q.on('j4:15')),fs:100,rot:-.05}); }}),(c,q)=>{ const h=(q.t%.62)<.14?1:0; F(c,'post',{x:880,y:1000-h*46,s:1.5,eye:h?'wide':'half',mouth:h?'o':'wavy',look:[0,0],L:[-62,-196],R:[62,-196]}); P.mit(c,720,980,1,0,c=>ink(c,poly([-70,-60],[70,-60],[70,20],[-70,20]),'#fffdf4',{lw:6})); });
for(let i=0;i<5;i++) sfx('hicks',`j4:8+${(i*.62).toFixed(2)}`,.7);
sh('j4:17',KL({lit:'grau2',cam:[960,560,1.04,960,560,1.1],tr:['push',.18,1],hud:(c,q)=>tag(c,'STILL TUESDAY',q.wx(1420),q.wy(200),{k:pop(q.on('j4:23')),fs:88,rot:.05})}),(c,q)=>{ F(c,'lehr',{x:520,y:930,s:1.4,dir:.2,look:[.3,.3],mouth:'open',talk:1,eye:'half',L:[-110,-320]}); txt(c,'7 x 8 = ?',960,440,110,{col:'rgba(255,255,255,.9)',lw:0,font:K.F.hand}); reihe(c,1060,1.12,3,[800,1090,1380,1670],{dir:-.2,look:[-.5,-.2],mouth:'flat',eye:'half'},{web:1}); spinnw(c,300,250,1.4); spinnw(c,1700,420,1.0); });
const spinnw=(c,x,y,s)=>{ c.save(); c.translate(x,y); c.scale(s,s); c.strokeStyle='rgba(240,245,250,.75)'; c.lineWidth=3.4; for(let i=0;i<8;i++){ c.beginPath(); c.moveTo(0,0); c.lineTo(cos(i*PI/4)*110,sin(i*PI/4)*110); c.stroke(); } for(const r of [32,62,94]){ c.beginPath(); for(let i=0;i<=8;i++) c[i?'lineTo':'moveTo'](cos(i*PI/4)*r,sin(i*PI/4)*r); c.stroke(); } c.restore(); };
sh('j4:24',KL({lit:'grau2',cam:[960,340,1.6,960,320,1.84],ease:'s',tr:['x',.16]}),(c,q)=>{ c.save(); c.translate(960,310); c.rotate(.03*sin(q.t*3)); ink(c,curve([[-130,90,1],[-96,40],[-78,-60],[0,-116],[78,-60],[96,40],[130,90,1]],true,.7,.6,8350),'#d9a53a',{lw:9}); dot(c,0,108,24,'#8a5f1e'); c.restore(); spinnw(c,1090,250,.9); if(q.on('j4:28')>0) txt(c,'zzz',1200,180,110,{k:pop(q.on('j4:28')),col:'#fff',rot:.1}); });
sfx('stille_plopp','j4:28',.5);
// ---- j5 Kino
const KINO=(c,q,f)=>{ ink(c,P.rr(440,130,1040,560,8),'#f4f6f8',{lw:9,sh:0}); c.save(); c.beginPath(); c.rect(448,138,1024,544); c.clip(); f(c); c.restore(); for(let r=0;r<2;r++) for(let i=0;i<9;i++){ const x=100+i*220+(r?100:0), y=1000+r*90; c.fillStyle=r?'#120c1a':'#1d1526'; c.beginPath(); c.ellipse(x,y-120,62,68,0,0,TAU); c.fill(); c.beginPath(); c.ellipse(x,y+30,112,110,0,0,TAU); c.fill(); } };
sh('j5',{bg:'aula',cam:[960,540,1.0,960,500,1.12],ease:'s',tr:['page',.35],hud:(c,q)=>{ const n=floor(1+399*smooth(C(q.on('j5:4')/1.7))); txt(c,'SAVED THE WORLD: '+n+'x',960,860,92,{k:pop(q.on('j5:3')),col:'#ffd23f'}); }},(c,q)=>{ KINO(c,q,c=>{ flaeche(c,'#ffb14a','#e2564a'); K.rays(c,960,420,18,'rgba(255,255,255,.25)',q.t*.3); const u=(q.t*1.6)%1; F(c,'held',{x:960,y:690-40*sin(u*PI),s:1.1,mouth:'grin',shadow:0,L:[-66,-190],R:[120,-380]}); globK(c,960+170,690-40*sin(u*PI)-400,74); }); });
const globK=(c,x,y,r)=>P.globus(c,x,y,r,0,G.t*.6);
bed('kino_musik','j5','j5:12',.4); sfx('tusch','j5:6',.4);
sh('j5:12',{bg:'aula',cam:[960,460,1.4,960,440,1.6],ease:'s',tr:['push',.16,1]},(c,q)=>{ KINO(c,q,c=>{ c.fillStyle='#120c1a'; c.fillRect(400,100,1200,700); const e=q.on('j5:16'); txt(c,'THE EN',930,400,190,{k:pop(q.on('j5:14')),col:'#fff',font:K.F.old,lw:0}); if(floor(q.t*2.5)%2) line(c,1240,350,1240,460,10,'#fff'); }); });
sfx('klick','j5:16',.5); sfx('klick','j5:17',.5);
sh('j5:18',KU({lit:'lampe',cam:[960,560,1.1,960,560,1.2],tr:['push',.18,1],hud:(c,q)=>{ const g=q.on('j5:21'); sag(c,['MY KNEE...','...AND THEN...','...THE KNEE...','...SO ANYWAY...'][floor(max(0,q.t)*1.5)%4],q.wx(1010),q.wy(230),{fs:80,k:1,tx:200,ty:110}); }}),(c,q)=>{ kt(c,[['onk',1350,1.36,{dir:-.3,look:[-.6,.1],mouth:'open',talk:1,L:[-110,-270+30*sin(q.t*5)]}],['aut',620,1.2,{dir:.2,eye:floor(q.t*1.2)%2?'half':'closed',mouth:'flat',look:[.4,.3],tilt:-.08,L:[-30,-280]}]],{auf:(c,ty)=>{ katze(c,250,ty+6,.8,{pos:'sitz',eye:'zu',name:''}); P.K; }}); spinnw(c,620-120,1000-540,.7); });
bed('gemurmel_mann','j5:18','j6',.7);
// ---- j6 Katze
sh('j6',{bg:'strasse',lit:'heiss',cam:[960,560,1.3,960,560,1.4],tr:['page',.35]},(c,q)=>{ katze(c,960,985,1.7,{pos:'sitz',eye:q.on('j6:3')>0?'wide':'dot',look:[.3,-.3],name:q.on('j6:3')>0?'∞':'FIVE'}); if(q.on('j6:3')>0) K.lines(c,960,600,320,420,12,'rgba(255,240,150,.9)',9,.1); });
sfx('ding','j6:3',.6);
sh('j6:5',{bg:'strasse',lit:'heiss',cam:[960,600,1.0,960,600,1.05],tr:['push',.16,1],shake:t=>t>1.2?5:0},(c,q)=>{ const x=L(-260,2200,(q.t/2.3)), y=985-max(0,sin(C((q.t-.9)/.8)*PI))*330; if(1){ ink(c,poly([700,1000],[1000,860],[1000,1000]),'#c99a62',{lw:8}); } katze(c,x,y,1.3,{pos:'board',eye:'cool',name:'∞',rot:q.t>.9&&q.t<1.7?-.3+(q.t-.9)*.8:0,f:1}); for(let i=0;i<5;i++) line(c,x-220-i*34,y-60-i*30,x-330-i*50,y-60-i*30,8,'rgba(255,255,255,.8)'); });
sfx('schwung','j6:5',.6); bed('rollen','j6:5','k1',.7); sfx('boing','j6:8',.5);
// ================================================================ k  Mama ist muede
sh('k1',SZ({tr:['iris',.45,960,540],cam:[960,560,1.05,960,540,1.16]}),(c,q)=>{ MAMABETT(c,q,{eye:'wide'}); });
const MAMABETT=(c,q,o={})=>{ ink(c,P.rr(500,400,920,420,40),'#8a5630',{lw:9}); ink(c,P.rr(540,440,840,300,26),'#a86f3f',{lw:6,sh:.06}); ink(c,curve([[640,520],[960,480],[1280,520],[1320,660],[1270,790],[960,810],[650,790],[600,660]],true,.8,.6,8359),'#fdfbf4',{lw:8}); mama(c,{x:960,y:1230,s:1.5,eye:o.eye||'wide',mouth:o.mouth||'flat',look:o.look||[0,-.3],shadow:0,muede:1,nest:0}); ink(c,curve([[480,760,1],[700,722],[960,742],[1220,720],[1440,760,1],[1470,1100,1],[450,1100,1]],true,.6,.6,8360),o.col||'#6aa04e',{lw:8}); for(let i=0;i<7;i++) blume(c,560+i*130,850+(i%2)*80,28,['#ff8fb1','#ffd23f','#c79bff'][i%3],i%3===1?'#e8842f':'#ffd84a',i); };
bed('nacht_innen','k1','k1:17',.6); sfx('uhr','k1:3',.4);
sh('k1:7',NU('#cfeeb0','#8fc96a',{cam:[960,560,1.0,960,560,1.1],tr:['push',.18,1]}),(c,q)=>{ for(let i=0;i<13;i++){ const k=C((q.t-i*.13)/.35); P.baumK(c,80+((i*397)%1800),720+((i*131)%330),(1.0+.7*(i%3))*back(k),k,{col:['#5cab48','#7cc35a','#4f9e42'][i%3]}); } if(q.on('k1:10')>0) txt(c,'STILL GROWING',960,220,150,{k:pop(q.on('k1:10')),col:'#fff',rot:-.02}); });
for(let i=0;i<5;i++) sfx('plopp',`k1:7+${(i*.3).toFixed(1)}`,.35);
sh('k1:13',SZ({cam:[960,480,1.6,960,470,1.76],tr:['push',.18,-1],hud:(c,q)=>txt(c,'3:07 AM',1560,200,110,{k:pop(q.t-.1),col:'#ff6f5a'})}),(c,q)=>{ MAMABETT(c,q,{eye:'half',mouth:'wavy',look:[0,0]}); });
sfx('uhr','k1:14',.5);
sh('k1:17',{bg:'haus_schnee',lit:null,cam:[960,560,1.0,960,600,1.14],ease:'s',tr:['x',.4],fx:(c,q)=>shade(c,.18,'20,30,80')},(c,q)=>{ mama(c,{k:'maw',x:960,y:1230,s:1.4,eye:'closed',mouth:'smile',shadow:0,nest:0,win:1,tilt:.06}); ink(c,curve([[-60,1200,1],[-60,840],[300,790],[640,770],[960,742],[1280,772],[1620,796],[1980,840],[1980,1200,1]],true,.7,.8,8361),'#f7fbff',{lw:9,sh:.05}); for(let i=0;i<16;i++) dot(c,120+i*118,900+(i*53)%130,5+i%3,'rgba(150,180,215,.55)'); P.zzz(c,1160,470,1.1); D.schnee(c,130,{v:90,wind:16}); });
sh('k2',NU('#2c2434','#4a3a30',{cam:[960,560,1.0,960,560,1.1],tr:['page',.4]}),(c,q)=>{ P.boden(c,430,{schnee:q.on('k2:11')<0?1:0}); P.kern(c,960,720,1.6,{eye:'zu',muetze:1,schal:1,mund:'smile'}); if(q.t>.4) P.zzz(c,1100,600,1.0); });
bed('wind_leise','k2','k2:16',.5);
sh('k2:8',NU('#2c2434','#4a3a30',{cam:[960,600,1.3,960,640,1.5],ease:'s',tr:['push',.18,1]}),(c,q)=>{ P.boden(c,430,{}); const n=q.on('k2:13'); P.kern(c,960,720,1.6,{eye:'wide',mund:'flat'}); if(n>.2) txt(c,'NOPE.',1280,560,120,{k:pop(n-.2),rot:.05,col:'#fff'}); });
sfx('stille_plopp','k2:14',.5);
sh('k2:16',NU('#f0e2c0','#dcc898',{cam:[960,540,1.05,960,540,1.12],tr:['push',.18,1],hud:(c,q)=>stamp(c,'100% REAL',1400,330,C((q.on('k2:18')+.08)/.12),{fs:120,col:'#e2392f',rot:-.1})}),(c,q)=>{ P.apfel(c,760,560,210,{}); F(c,'lehr',{x:1300,y:1130,s:1.5,dir:-.2,look:[-.6,-.1],mouth:'smile',R:[96,-330],L:[-62,-196]}); });
sfx('stempel','k2:18',.7);
sh('k2:20',NU('#2c2434','#4a3a30',{cam:[960,560,1.0,960,600,1.16],ease:'s',tr:['push',.18,-1]}),(c,q)=>{ const a=q.on('k2:25'), b=q.on('k2:32'); P.boden(c,430,{schnee:a>-.3?1:0}); if(a>-.3) for(let i=0;i<30;i++){ const X=(i*173)%1920, Yv=((i*97+G.t*120)%430); dot(c,X,Yv,8,'#fff'); } P.kern(c,960,720,1.6,{eye:b>0?'zu':a>0?'half':'dot',muetze:a>0?1:0,schal:a>.2?1:0,mund:b>0?'smile':'flat',spross:0}); if(a>0) txt(c,'1. COLD',430,250,130,{k:pop(a),col:'#8fd8ff',rot:-.03}); if(b>0) txt(c,'2. QUIET',1490,250,130,{k:pop(b),col:'#c3b8ff',rot:.03}); });
bed('wind_leise','k2:20','k3',.7); sfx('ping','k2:25',.4); sfx('stille_plopp','k2:32',.5);
sh('k3',KU({lit:'morgen',cam:[960,470,1.6,960,440,1.9],ease:'s',tr:['page',.35]}),(c,q)=>{ mama(c,{x:960,y:1120,s:1.74,eye:'half',mouth:'wavy',look:[0,.1],muede:1,pilz:q.on('k3:1')>0?1:0}); });
sh('k3:5',{bg:'wohnzimmer',lit:'home',cam:[960,560,1.1,960,580,1.24],ease:'s',tr:['push',.18,1]},(c,q)=>{ tv(c,1240,820,420,300,c=>{ c.fillStyle='#8fd0ea'; c.fillRect(-300,-300,900,900); txt(c,'WEATHER',0,-60,60,{col:'#fff',lw:8}); K.sun&&0; },{k:1}); mama(c,{x:700,y:1000,s:1.44,dir:.35,look:[.6,.4],eye:'half',mouth:'smile',muede:1,R:[150,-300],L:[-60,-196]}); P.kanne(c,990,560,.95,{gies:q.on('k3:9')>-.2?1:0,rot:q.on('k3:9')>-.2?.5:0,f:1}); if(q.on('k3:11')>0){ K.lines(c,1240,820,260,360,12,'#ffe27a',9,.1); } });
bed('waschen','k3:8','k3:11',.5); sfx('strom_kurz','k3:11',.8);
// ================================================================ l  Mrs. Pepper
sh('l1',HA({bg:'strasse',lit:'warm',cam:[960,560,1.0,900,560,1.14],tr:['iris',.45,960,540]}),(c,q)=>{ F(c,'aut',{x:420,y:1000,s:1.3,dir:.3,look:[.7,0],mouth:'flat'}); line(c,1400,1000,1400,640,30); line(c,1400,1000,1400,640,18,'#8a5630'); ink(c,P.rr(1190,520,420,150,14),'#f3efe2',{lw:8}); txt(c,'MRS. PEPPER',1400,600,64,{col:'#5a3416',lw:0,font:K.F.brush}); for(const [x,cl] of [[1290,'#ff8fb1'],[1510,'#ffd23f']]) blume(c,x,985,34,cl,cl==='#ffd23f'?'#e8842f':'#ffd84a',x); });
sh('l1:5',VE({cam:[960,520,1.4,960,500,1.6],ease:'s',tr:['push',.18,1],hud:(c,q)=>txt(c,'101',1450,300,240,{k:pop(q.on('l1:9')),rot:.05,col:'#f0a8ff'})}),(c,q)=>{ F(c,'pep',{x:820,y:1060,s:1.6,mouth:'smile',eye:'dot',look:[.1,.1]}); });
sfx('ding','l1:9',.4);
const BANK=(c,o={})=>{ ink(c,P.rr(560,800,800,44,10),'#a86f3f',{lw:8}); for(const x of [600,1320]) ink(c,P.rr(x-14,840,28,170,6),'#8a5630',{lw:7}); ink(c,P.rr(560,640,800,60,10),'#b98050',{lw:7}); for(const x of [580,1340]) ink(c,P.rr(x-12,640,24,170,6),'#8a5630',{lw:6}); };
const PORCH=(c,o={})=>{ BANK(c); F(c,'pep',{x:960,y:1010,s:1.36,sit:100,shadow:0,mouth:'smile',eye:'dot',look:[0,.1],L:[-56,-200],R:[56,-200],...o.pe}); if(o.koffer!==0) P.koffer(c,1290,1010,1.0,{}); if(o.ball!==0) ball(c,740,772,30,.3); };
sh('l1:10',VE({cam:[960,600,1.1,960,620,1.2],tr:['push',.18,1]}),(c,q)=>{ PORCH(c,{koffer:q.on('l1:24')>-.1?1:0,ball:0}); });
bed('voegel','l1:10','l2',.5);
sh('l1:22',VE({cam:[1240,800,1.7,820,740,1.9],ease:'s',tr:['push',.16,1]}),(c,q)=>{ const g=q.on('l1:26'); PORCH(c,{ball:0,pe:{look:[-.4,.5]}}); if(g>-.15) ball(c,740,772-90*abs(sin(min(PI,(g+.15)*6)))*(g<.4?1:0),30,.3); });
sfx('klonk','l1:24',.4); sfx('boing_leise','l1:28',.6);
// ---- l2
sh('l2',VE({cam:[860,580,1.16,860,580,1.24],tr:['x',.2]}),(c,q)=>{ PORCH(c,{pe:{look:[-.7,.1],dir:-.2}}); F(c,'aut',{x:360,y:1000,s:1.3,dir:.3,look:[.7,.1],mouth:q.on('l2:6')>0?'flat':'open',talk:q.on('l2:6')>0?0:1,R:[96,-250]}); });
sh('l2:9',VE({cam:[960,650,1.5,960,640,1.6],tr:['push',.16,1]}),(c,q)=>{ PORCH(c,{pe:{look:[-.6,.0],mouth:'open',talk:q.on('l2:16')<0?1:0}}); });
sh('l2:18',NU('#e9dcc0','#cdb890',{cam:[960,540,1.05,960,540,1.12],tr:['push',.18,1]}),(c,q)=>{ const n=5-min(5,floor(max(0,q.t)*4)); kalender(c,960,470,'TUESDAY','5 WKS',1.9,-.03,'#8a4fb0'); if(q.on('l2:20')>0) txt(c,'LATE',1420,330,190,{k:pop(q.on('l2:20')),col:'#e2392f',rot:.08}); });
sfx('blatt','l2:18',.5); sfx('blatt','l2:20',.5);
sh('l2:24',VE({cam:[960,630,1.7,960,620,1.84],ease:'s',tr:['push',.16,-1]}),(c,q)=>{ PORCH(c,{pe:{look:[.5,.0],mouth:'smile',eye:q.on('l2:26')>0?'happy':'dot'}}); });
sfx('klavier_ton','l2:26',.4);
// ---- l3
sh('l3',VE({cam:[960,640,1.3,960,630,1.4],tr:['x',.25]}),(c,q)=>{ PORCH(c,{pe:{look:[.3,-.2],mouth:'smile'}}); });
sh('l3:8',{bg:null,back:c=>{ flaeche(c,'#1a2350','#3a4a86'); const r=rng(5); for(let i=0;i<60;i++) dot(c,r()*1920,r()*620,2+r()*3,'rgba(255,255,255,.8)'); c.fillStyle='#232a4a'; c.fillRect(-300,900,2600,500); },lit:'laternl',cam:[960,560,1.0,960,560,1.12],ease:'s',tr:['x',.5],hud:(c,q)=>{}},(c,q)=>{ line(c,1330,985,1330,380,30); line(c,1330,985,1330,380,18,'#3a3640'); stroke(c,[[1330,400],[1326,330],[1270,300]],24,INK,.6,.3,8390); stroke(c,[[1330,400],[1326,330],[1270,300]],13,'#3a3640',.6,.3,8390); P.laterne(c,1262,296,1.0,{an:1,rot:0}); K.glow(c,1262,400,460,'255,220,140',.55); P.halt?P.halt(c,640,960,1.2,{}):0; line(c,620,960,620,430,20); line(c,620,960,620,430,10,'#c3ced5'); ink(c,P.rr(470,360,300,150,14),'#5aa8e0',{lw:8}); txt(c,'LAST BUS',620,412,54,{col:'#fff',lw:0}); txt(c,'HOME',620,466,54,{col:'#ffe27a',lw:0}); F(c,'pep',{x:960,y:985,s:1.36,mouth:'smile',eye:'half',look:[.4,-.1],L:[-56,-190],R:[60,-190]}); P.koffer(c,1130,985,.9,{}); });
bed('nacht','l3:8','l4',.7); sfx('klavier_ton','l3:16',.5);
// ---- l4
sh('l4',VE({lit:'goldn',cam:[960,620,1.8,960,610,1.96],ease:'s',tr:['x',.4]}),(c,q)=>{ PORCH(c,{pe:{look:[-.4,.1],mouth:'smile',eye:q.on('l4:4')>0?'happy':'dot',talk:0}}); });
sh('l4:8',VE({lit:'goldn',cam:[960,640,1.5,960,630,1.62],tr:['push',.18,1]}),(c,q)=>{ const s=smooth(C(q.on('l4:10')/.8)); PORCH(c,{pe:{look:[-.4,.4*s],mouth:'smile',eye:s>.3?'half':'dot',tilt:.08*s}}); });
sfx('streich_leise','l4:10',.5);
// ---- l5
sh('l5',VE({lit:'goldn',cam:[960,470,1.44,960,460,1.62],ease:'s',tr:['x',.3]}),(c,q)=>{ const u=smooth(C(q.on('l5:9')/.7)); F(c,'aut',{x:960,y:1080,s:1.66,mouth:'flat',eye:u>.5?'dot':'wide',look:[L(.5,.7,u),L(-.1,.8,u)],L:[-62,-196],R:[L(62,104,u),L(-190,-262,u)]}); });
sh('l5:10',NU('#5a5470','#8a849c',{cam:[960,560,1.0,960,540,1.12],ease:'s',tr:['push',.18,1]}),(c,q)=>{ P.handK(c,960,880,1.8,'schwarz',{...KIN,rot:.03,f:-1}); K.glow(c,960,560,420,'190,190,255',.25+.1*sin(q.t*3)); });
sfx('herzschlag','l5:12',.7); sfx('herzschlag','l5:14',.7); sfx('klavier_ton','l5:15',.5);
