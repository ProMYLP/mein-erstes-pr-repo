// Film 7, Kapitel q bis s: Theo, die Busse, Ready, Schluss
import {P,Y,K,D,O,Z,sh,sfx,bed,F,Hd,katze,fig,oma,kid,du,hinter,lauer,versteck,flaeche,wandR,kappa,jiang,yaga,troll,werwolf,dkopf,mann,sack,sackauf,gurke,tasche,buchzu,buchauf,notiz,haufen,schuhe,schuheO,augen,magnet,magnetG,tuerK,busO,regelK,kartoffeln,handt,kuchen,sofa,omaS,deckeS,karo,bettN,zelt,kellert,KT_,tischT,sackkinder,OMAS,loeffel,tuer,fenster,nebel,lampeK,dunkel,spotl,sag,jahr,rahmen,herzen,uhr,arm,armW,denk,wasser,stern,walk,idle,bgdraw,cover,sepia,mit,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_w.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const RR=(x,y,w,h,r=8)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
const KW=o=>({bg:'kueche',lit:'abendk',...o}), HT=o=>({bg:'haus_tag',lit:null,...o}), ZZ=o=>({bg:'zimmer_zwei',lit:'betten',...o});
// Koepfe in den beiden gemalten Betten (links du, rechts Theo)
const KINDER=(c,q,L0,y,s,o={})=>L0.forEach(([n,x],i)=>F(c,sackkinder[n%sackkinder.length],{x,y:y-(i%2)*14,s,mouth:'flat',look:[C((960-x)/700,-1,1),.1],...o}));
// ================================================================ q  Theo
sh('q1',KW({pre:1.2,cam:[760,640,1.5,780,640,1.7],ease:'s',tr:['x',.4]}),(c,q)=>{ const t=q.t, k=easeOut(C((t-.5)/1.1)); K.glow(c,520,860,420,'255,236,170',.5); mit(c,400,940,1.05,PI/2-.12,c=>sackauf(c,0,150,1,{b:1.1,innen:'#fff0c0'},null)); if(k>0) F(c,'theo',{x:L(620,880,k),y:1000,s:.94,...walk(t*5,.8*(1-(k>=1?1:0))),mouth:'flat',look:[sin(t*2)*.6,.1],browUp:4}); });
bed('spieluhr','q1-.8','q3>0',.6); sfx('glanz_tief','q1-.8',.5);
sh('q1:6-.03',KW({cam:[960,640,1.35,960,620,1.55],hud:(c,q)=>txt(c,'5',1400,330,300,{k:pop(q.on('q1:7')-.02),rot:.06})}),(c,q)=>{ F(c,'theo',{x:960,y:1010,s:1.36,mouth:'flat',look:[.2,-.2],browUp:4,L:[-60,-190],R:[60,-190]}); });
sfx('ping','q1:7',.35);
sh('q1:8-.03',KW({cam:[960,680,2.3,960,720,2.6]}),(c,q)=>{ F(c,'theo',{x:960,y:1200,s:2.2,mouth:'flat',look:[0,.8],L:[-90,-196],R:[90,-196],lean:sin(q.t*4)*.03}); });
sfx('ente','q1:13',.4);
sh('q1:16-.03',KW({cam:[960,560,1.05,960,560,1.12]}),(c,q)=>{ KINDER(c,q,[[0,170],[1,340],[4,520],[7,1420],[9,1590],[12,1760]],930,.84,{mouth:'smile'}); F(c,'theo',{x:L(800,1060,C(q.t/1.6)),y:1010,s:1.0,...walk(q.t*7,.9),dir:.3,look:[sin(q.t*4)*.8,-.3],mouth:'flat',brow:-.4}); });
sh('q1:20-.03',KW({cam:[960,700,1.45,960,720,1.55]}),(c,q)=>{ const k=back(C(q.t/.35)); F(c,'theo',{x:960,y:1090-10*k,s:1.1,mouth:'flat',lean:.5,tilt:.35,look:[.8,.3],brow:-.3,L:[-90,-130],R:[90,-100],nolegs:1,shadow:0}); P.tisch(c,960,960,1100,{h:330,tuch:0,col:'#a8743e'}); });
sfx('hausschuh','q1:21',.25);
sh('q1:25-.03',KW({cam:[330,560,1.6,350,560,1.7]}),(c,q)=>{ const k=back(C(q.t/.35)); F(c,'theo',{x:L(300,520,k),y:960,s:1.06,mouth:'flat',tilt:.2,look:[-.6,.1],brow:-.4,dir:-.4}); cover(c,'kueche',[-20,-20],[330,-20],[330,470],[410,500],[424,780],[440,860],[300,930],[-20,930]); });
sfx('hausschuh','q1:26',.4);
sh('q1:30-.03',KW({cam:[1040,580,1.1,1100,580,1.2]}),(c,q)=>{ const x=L(720,1500,C(q.t/1.7)); oma(c,{x:1130,y:960,s:1.16,lo:0,look:[C((x-1130)/200,-1,1),.5],mouth:'o',eye:'wide',brow:-.8,L:[-34,-262],R:[34,-262]}); F(c,'theo',{x,y:1020,s:1.0,...walk(q.t*7,.9),dir:.5,look:[.6,-.3],mouth:'flat',brow:-.5}); });
bed('schritte_klein','q1:16','q1>.1',.5); sfx('klavier_ton','q1:33',.5);
// ---- q2, q3
sh('q2',KW({cam:[960,600,1.6,960,585,1.8]}),(c,q)=>{ F(c,'theo',{x:960,y:1040,s:1.5,mouth:'open',talk:1,brow:-.8,look:[-.2,-.4],L:[-60,-190],R:[60,-190]}); });
sfx('klavier_ton','q2:1',.4);
sh('q3',KW({cam:[1130,480,1.7,1130,460,2.0],ease:'s'}),(c,q)=>{ oma(c,{x:1130,y:1040,s:1.4,lo:0,look:[-.5,.4],mouth:'wavy',brow:-1,eye:'dot',tear:1,L:[-30,-262],R:[20,-268]}); });
sfx('schniefen','q3:4',.35);
sh('q3:6-.03',{bg:null,back:c=>flaeche(c,'#3a4468','#1e2440'),cam:[960,540,1.0,960,540,1.08],tr:['x',.25]},(c,q)=>{ const g=q.on('q3:9'); F(c,'oma',{x:620,y:1010,s:1.4,lo:0,mouth:'sad',brow:-.6,look:[.5,.3],L:[-34,-262],R:[34,-262]}); F(c,'theo',{x:1320,y:1010,s:1.14,mouth:'flat',look:[-.5,-.3],brow:-.3}); txt(c,'83',620,230,240,{k:pop(q.on('q3:7'))}); txt(c,'5',1320,300,240,{k:pop(q.on('q3:15')-(0))}); line(c,960,140,960,1000,6,'rgba(255,255,255,.25)'); });
sfx('ping_traurig','q3:15',.4);
// ---- q4 die Decke
sh('q4',KW({cam:[1130,620,1.3,1130,680,1.4],tr:['x',.25]}),(c,q)=>{ const k=smooth(C((q.on('q4:2')+.1)/.6)); oma(c,{x:1130,y:1000,s:1.24,lo:0,sit:L(0,124,k),nolegs:k>.7?1:0,shadow:1,look:[-.5,.2],mouth:'wavy',brow:-.5,L:[-60,-190],R:[60,-190]}); if(q.on('q4:6')>-.1) mit(c,1130,1000,1.24,0,c=>deckeS(c,{h:-40})); F(c,'theo',{x:700,y:1000,s:1.0,dir:.4,look:[.6,.1],mouth:'flat',brow:-.4}); });
sfx('diele','q4:2',.4); sfx('stoff','q4:7',.6);
sh('q4:10-.05',{bg:'v_decke',cam:[1180,560,1.35,960,545,1.02],ease:'s',tr:['x',.35]},()=>{});
sfx('klavier_ton','q4:11',.5); sfx('klavier_ton','q4:15',.5); sfx('donner_leise','q4:20',.35);
// ---- q5 er sieht sie lange an
sh('q5',KW({pre:1.0,cam:[960,560,1.7,960,545,1.9],tr:['x',.4]}),(c,q)=>{ F(c,'theo',{x:960,y:1040,s:1.5,mouth:'flat',brow:-.3,look:[.3,-.3],L:[-60,-190],R:[60,-190],tilt:.06*sin(C(q.t/2)*PI)}); });
sh('q5:4-.03',KW({cam:[1130,480,1.8,1130,455,2.15],ease:'s'}),(c,q)=>{ const u=q.t, k=smooth(C((u-.7)/.7))*(1-smooth(C((u-2.3)/.6))); const G2=(n,o)=>F(c,n,{x:1130,y:1040,s:1.4,look:[-.3,.3],mouth:'wavy',brow:-.8,tear:1,L:[-60,-190],R:[60,-190],...o}); G2('oma',{lo:0}); if(k>0){ c.save(); c.globalAlpha=k; G2('rose',{}); c.restore(); } });
sfx('klavier_ton','q5:5',.5); sfx('glanz_tief','q5:6',.4);
sh('q5>.12',KW({cam:[960,520,2.2,960,510,2.4],ohneText:1}),(c,q)=>{ F(c,'theo',{x:960,y:1040,s:1.5,mouth:q.t>.35?'o':'flat',eye:'wide',look:[.2,-.2],browUp:q.t>.35?8:2,L:[-60,-190],R:[60,-190]}); });
// ---- q6, q7, q8
sh('q6',KW({cam:[940,560,1.4,960,550,1.55]}),(c,q)=>{ const g=q.on('q6:1'); F(c,'theo',{x:800,y:1010,s:1.24,dir:.4,look:[.6,-.2],mouth:'open',talk:1,browUp:5,L:[-60,-190],R:g>0?[150,-300]:[60,-190]}); oma(c,{x:1180,y:1010,s:1.24,lo:0,sit:124,nolegs:1,dir:-.3,look:[-.6,.1],mouth:g>.3?'o':'wavy',brow:-.5,tear:1,L:[-60,-190],R:[60,-190]}); mit(c,1180,1010,1.24,0,c=>deckeS(c,{h:-40})); });
sfx('ping','q6:2',.35);
sh('q6:3-.03',KW({cam:[1180,520,2.0,1180,510,2.2]}),(c,q)=>{ oma(c,{x:1180,y:1010,s:1.24,lo:0,sit:124,nolegs:1,dir:-.2,look:[-.6,.1],mouth:q.t>.5?'smile':'o',brow:-.4,tear:1,L:[-60,-190],R:[60,-190]}); });
sh('q7',KW({cam:[1100,540,1.7,1100,530,1.9]}),(c,q)=>{ oma(c,{x:1160,y:1010,s:1.24,lo:0,sit:124,nolegs:1,dir:-.3,look:[-.6,.1],mouth:q.on('q7:2')>.2?'smile':'open',talk:q.on('q7:2')>.2?0:1,eye:'dot',brow:-.2,tear:1,L:[-60,-190],R:[34,-262]}); F(c,'theo',{x:820,y:1010,s:1.24,dir:.4,look:[.6,-.1],mouth:q.on('q7:2')>0?'grin':'flat',eye:q.on('q7:2')>.1?'happy':'dot'}); });
sfx('klavier_ton','q7:2',.5);
sh('q8',KW({pre:.5,lit:'deckel',cam:[960,600,1.25,960,640,1.5],ease:'s',tr:['x',.4]}),(c,q)=>{ const k=C((q.on('q8:2')+.2)/.7); if(k<1) F(c,'theo',{x:L(520,800,k),y:1010,s:1.0,sit:60*k,lean:.4*k,...walk(q.t*7,.7),dir:.5,look:[.6,.1],mouth:'smile'}); zelt(c,1040,1010,1.12,{h:430},c=>{ if(k>=.8){ c.save(); c.globalAlpha=C((k-.8)*5); for(const [x,s,r] of [[-96,1.0,0],[90,1.24,0]]){ c.fillStyle='rgba(110,40,30,.42)'; c.beginPath(); c.ellipse(x,-150,62*s,60*s,0,0,TAU); c.fill(); c.beginPath(); c.ellipse(x,-30,86*s,76*s,0,PI,0); c.fill(); } c.beginPath(); c.arc(96,-240,30,0,TAU); c.fill(); c.restore(); } }); if(k>=1) herzen(c,1040,470,3); });
sfx('stoff','q8:2',.6); sfx('klavier_ton','q8:5',.5);
sh('q8>.35',KW({lit:'deckel',cam:[1040,700,1.5,1040,700,1.7],ohneText:1}),(c,q)=>{ zelt(c,1040,1010,1.12,{h:430},c=>{ for(const [x,s] of [[-96,1.0],[90,1.24]]){ c.fillStyle='rgba(110,40,30,.42)'; c.beginPath(); c.ellipse(x+(x<0?1:-1)*24*smooth(C(q.t/.8)),-150,62*s,60*s,0,0,TAU); c.fill(); c.beginPath(); c.ellipse(x,-30,86*s,76*s,0,PI,0); c.fill(); } c.beginPath(); c.arc(90-24*smooth(C(q.t/.8)),-240,30,0,TAU); c.fill(); }); });
bed('spieluhr','q7','r1-.3',.55);
// ================================================================ r  Die Omas kommen
const JAHRE=[[4,'1432',300],[1,'1688',700],[0,'1804',1120],[2,'1871',1560]];
sh('r1',KW({pre:1.0,cam:[960,560,1.0,960,560,1.06],tr:['page',.4],hud:(c,q)=>txt(c,'310',960,160,220,{k:pop(q.on('r1:3'))})}),(c,q)=>{ for(let i=0;i<16;i++) F(c,sackkinder[(i*5+2)%18],{x:90+i*116,y:850+(i%2)*20,s:.62,mouth:'flat',look:[sin(i)*.4,-.1]}); for(let i=0;i<12;i++) F(c,sackkinder[(i*7)%18],{x:110+i*155,y:1010+(i%2)*24,s:.82,mouth:'flat',look:[sin(i*2)*.4,-.2]}); });
sfx('stille_plopp','r1:5',.4); bed('kinder_leise','r1','r1:12',.4);
sh('r1:12-.03',{bg:null,back:c=>flaeche(c,'#8c9ab8','#5f6c8c'),cam:[960,540,1.0,960,540,1.08],tr:['x',.25]},(c,q)=>{ JAHRE.forEach(([n,j,x],i)=>{ const k=pop(q.t-.1-i*.28,.2); if(k<=0) return; F(c,sackkinder[n],{x,y:980,s:1.24*k,mouth:'sad',brow:-.7,look:[0,-.1]}); tag(c,j,x,250,{k,fs:80,rot:(i%2?1:-1)*.03}); }); });
sfx('klavier_ton','r1:14',.5); sfx('ping_traurig','r1:18',.4);
sh('r2',KW({cam:[960,580,1.15,960,590,1.28]}),(c,q)=>{ oma(c,{x:960,y:1000,s:1.24,lo:0,nolegs:1,shadow:0,look:[.1,.8],mouth:'flat',brow:.4,L:[-100,-210],R:[74+sin(q.t*24)*8,-212]}); P.tisch(c,960,1020,1460,{tuch:0}); const ty=P.TY(1020); ink(c,RR(900,ty-12,230,20,3),'#fffaf0',{lw:6}); const n=min(61,floor(q.t*26)); for(let i=0;i<n;i++) D.brief(c,340+(i%2)*10+floor(i/21)*170-(i>41?0:0),ty-6-(i%21)*15,(i%3-1)*.05,.72); });
bed('stift_lauf','r2','r2:4',.6); sfx('stempel','r2:3',.4);
sh('r2:4-.03',{bg:null,back:c=>flaeche(c,'#8a6a4a','#6a4a32'),cam:[960,560,1.0,960,560,1.1],tr:['x',.2],hud:(c,q)=>txt(c,'61 LETTERS',960,180,150,{k:pop(q.on('r2:4')-.05)})},(c,q)=>{ tuerK(c,960,470,1.18,{ohne:[]}); });
for(let i=0;i<4;i++) sfx('papier_kurz','r2:4+'+(i*.18).toFixed(2),.35);
// ---- r3 neun Busse
sh('r3',HT({pre:.9,cam:[960,600,1.0,960,600,1.08],tr:['push',.25,1],hud:(c,q)=>txt(c,'4 DAYS LATER',960,150,130,{k:pop(q.t-.3)})}),(c,q)=>{ const B=[['#ffc52e',0],['#e2574a',.35],['#5ab0e0',.7]]; for(let r=2;r>=0;r--) for(let i=0;i<3;i++){ const d=(2-r)*.5+i*.28, k=easeOut(C((q.t-d-.3)/.9)); busO(c,L(2700,430+i*560+r*40,k),L(1010,760,r/2),L(.86,.46,r/2),{col:['#ffc52e','#e2574a','#5ab0e0','#8fd06a','#f59ac0','#c9a0f0','#ffa04a','#7ad8c8','#f4e08a'][r*3+i],steht:k>=1?1:0}); } });
bed('busse','r3-.5','r3:12',.7); sfx('hupe','r3:5',.6); sfx('hupe','r3:8',.4);
sh('r3:12-.03',{bg:'v_omas',cam:[960,600,1.5,960,545,1.0],ease:'o',lit:null,shake:3},()=>{});
sfx('tusch','r3:18',.6); bed('omas_marsch','r3:12','r4',.6);
[['oj','r3:19','#f7c4cc'],['oc','r3:21','#ffd98a'],['oi','r3:23','#bfe6b8']].forEach(([n,a,col],i)=>sh(a+'-.05',{bg:null,back:c=>{ flaeche(c,col,col); K.rays(c,960,560,18,'rgba(255,255,255,.28)',.2*i); },cam:[960,540,1.05,960,530,1.2]},(c,q)=>{ F(c,n,{x:960,y:1040,s:1.6,mouth:'grin',eye:'happy',L:[-60,-190],R:[110,-330+sin(q.t*9)*14]}); txt(c,['JAPAN','CHINA','IRELAND'][i],[440,440,500][i],[300,300,250][i],[170,170,132][i],{k:pop(q.t-.03),rot:-.07}); }));
for(const a of ['r3:19','r3:21','r3:23']) sfx('stempel',a,.4);
sh('r3:25-.05',{bg:null,back:c=>flaeche(c,'#cfe0f6','#9ab8dc'),cam:[960,540,1.05,960,540,1.15]},(c,q)=>{ for(let i=0;i<5;i++) mit(c,240+i*360,900,1.35*pop(q.t-i*.05,.16),sin(q.t*7+i)*.05,c=>tasche(c,0,0,1,{gurke:i===2})); });
sh('r3:27-.05',{bg:null,back:c=>flaeche(c,'#ffd9e4','#f5a8c0'),cam:[960,540,1.05,960,540,1.15]},(c,q)=>{ for(let i=0;i<5;i++) mit(c,240+i*360,880,1.5*pop(q.t-i*.05,.16),0,c=>kuchen(c,0,0,1)); });
sh('r3:29-.05',{bg:null,back:c=>flaeche(c,'#8fb89e','#5f8a72'),cam:[960,540,1.05,960,540,1.12]},(c,q)=>{ [[7,'BOW LOWER.'],[12,'HOLD YOUR BREATH.'],[23,'SORT THE PEAS.'],[38,'PLAY THE RECORDER.'],[61,'BECAUSE I SAID SO.']].forEach(([n,t],i)=>regelK(c,n,t,C((q.t-i*.07)/.2),{x:[500,1420,960,480,1440][i],y:[260,300,560,850,840][i],s:.74,fs:60,rot:(i%3-1)*.06})); });
for(const a of ['r3:25','r3:27','r3:29']) sfx('plopp',a,.4);
// ---- r4 ein Blick reicht
sh('r4',{bg:'waldrand',lit:'waldd',cam:[960,560,1.0,960,560,1.08],tr:['x',.2]},(c,q)=>{ const g=q.on('r4:12'), k=g>0?C(g/.22):0; versteck(c,'troll',L(500,250,k),1010,.64,{lx:1}); versteck(c,'wolf',L(640,330,k),1040,.94,{lx:1}); versteck(c,'yaga',L(1310,1640,k),1010,1.0,{lx:-1}); versteck(c,'jiang',L(1480,1760,k),1040,.94,{lx:-1}); hinter(c,'waldrand','l1','r1'); if(k>=1) lauer(c,[[330,560,.8],[300,760,.6],[1700,560,.8],[1740,740,.6]],960); });
sfx('omas_ruf','r4:3',.5); sfx('schwung','r4:12',.6); sfx('streich_gruselig','r4:6',.4);
// ---- r5 jedes Kind hat eine Oma
sh('r5',HT({lit:'gold',cam:[960,560,1.0,960,560,1.08],tr:['x',.25]}),(c,q)=>{ const Q=[[0,'oj',230],[1,'og',610],[7,'on',1000],[9,'oin',1390],[12,'os',1740]]; Q.forEach(([k,o,x],i)=>{ F(c,o,{x:x+70,y:980,s:1.0,mouth:'smile',eye:'happy',look:[-.5,.4],L:[-110,-200],R:[60,-190]}); F(c,sackkinder[k],{x:x-70,y:990,s:.8,mouth:'grin',look:[.5,-.5],R:[60,-250],L:[-60,-190]}); if(q.on('r5:4')>i*.08) heart(c,x+4,420+sin(q.t*4+i)*10,.9*pop(q.on('r5:4')-i*.08)); }); });
sfx('jubel_klein','r5:4',.4); bed('voegel','r5','s1-1',.4);
sh('r5:8-.03',HT({lit:'gold',cam:[960,620,1.25,960,620,1.35],hud:(c,q)=>txt(c,'2',960,200,260,{k:pop(q.on('r5:12'))})}),(c,q)=>{ F(c,'or',{x:640,y:990,s:1.24,mouth:'smile',eye:'happy',dir:.3,look:[.5,.4],R:[150,-200],L:[-60,-190]}); F(c,'oi',{x:1280,y:990,s:1.24,mouth:'smile',eye:'happy',dir:-.3,look:[-.5,.4],L:[-150,-200],R:[60,-190]}); F(c,'krit',{x:960,y:1000,s:.8,mouth:'grin',eye:q.on('r5:12')>0?'happy':'dot',look:[0,-.4],L:[-140,-270],R:[140,-270]}); });
sfx('metall','r5:9',.3); sfx('ding','r5:12',.5);
sh('r5:13-.03',HT({lit:'gold',cam:[960,560,1.6,960,560,1.75],hud:(c,q)=>sag(c,'PLEASE, MY LADIES.',1330,250,{fs:78,k:pop(q.t-.1),tx:-300,ty:160})}),(c,q)=>{ F(c,'krit',{x:900,y:1010,s:1.3,mouth:'smile',look:[.3,-.6],lean:-.24,tilt:-.1,L:[26,-226],R:[-120,-190],eye:q.t>.7?'happy':'dot'}); });
// ================================================================ s  Schluss
sh('s1',{bg:'keller',lit:'kellern',pre:1.1,cam:[960,560,1.0,1100,620,1.3],ease:'s',tr:['page',.4]},(c,q)=>{ sack(c,1130,640,1.0,{wackel:.6+.5*abs(sin(q.t*2)),rot:0}); shd(c,1130,1020,170,14,.35); });
bed('keller','s1-.8','s2',.4); sfx('stoff','s1:5',.4);
sh('s1:10-.03',{bg:'keller',lit:'kellern',cam:[1260,760,1.7,1260,770,1.85]},(c,q)=>{ sack(c,1100,640,1.0,{wackel:.6}); shd(c,1100,1020,170,14,.35); });
sh('s1:14-.03',{bg:'keller',lit:'kellern',cam:[1100,640,1.35,1100,640,1.5]},(c,q)=>{ sack(c,1160,640,1.05,{wackel:.4}); shd(c,1160,1034,180,14,.35); du(c,{x:800,y:1010,s:1.12,k:'kidp',dir:.4,look:[.6,.0],mouth:'flat',R:[L(60,190,C(q.t/.4)),-280],L:[-60,-190],holdL:c=>Z.laterne?Z.laterne(c,-8,34,.6):0}); K.glow(c,740,860,360,'255,206,120',.45); if(q.on('s1:19')>0) K.tick(c,1160,470,2.2*pop(q.on('s1:19')),'#3fae4a'); });
sfx('greifen','s1:17',.5); sfx('ding','s1:19',.4);
sh('s2',{bg:'huegel_tag',lit:null,cam:[1100,520,1.2,1120,480,1.4],tr:['x',.25]},(c,q)=>{ troll(c,{x:1330,y:960,s:.82,look:[.2,-.8],mund:'schief',brow:-.4,arm:['knie','kinn'],sitz:1,stein:q.on('s2:12')>0?1:0}); });
bed('voegel','s2','s3',.5);
sh('s2:7-.03',{bg:'huegel_tag',lit:null,cam:[1200,420,1.5,1200,440,1.3],ease:'s'},(c,q)=>{ const k=smooth(C((q.t)/.7)); K.rays(c,300,60,18,`rgba(255,240,170,${.5*k})`,q.T*.1); const S=o=>troll(c,{x:1330,y:960,s:.82,look:[.2,-.8],mund:'schief',brow:-.4,arm:['knie','kinn'],sitz:1,...o}); S({}); if(k>0){ c.save(); c.beginPath(); c.rect(600,-100,1500,L(0,1200,k)); c.clip(); S({stein:1}); c.restore(); } });
sfx('stein','s2:9',.8);
sh('s2:14-.03',{bg:'v_troll',cam:[960,540,1.25,960,545,1.0],ease:'o',lit:null},()=>{});
sfx('kamera','s2:14',.6); sfx('kamera','s2>.1',.5);
// ---- s3 der Brieftraeger
sh('s3',{bg:'veranda',lit:'ktag',cam:[960,560,1.05,960,560,1.14],tr:['push',.2,1],hud:(c,q)=>txt(c,'TUESDAY',400,170,110,{k:pop(q.on('s3:2')),rot:-.04})},(c,q)=>{ const g=q.on('s3:8'); jiang(c,{x:1230,y:990,s:1.16,hop:g>-.1?q.t*1.4:0,zettel:1,eye:'dot',mouth:'flat',look:[-.4,0]}); F(c,'kpost',{x:860,y:990,s:1.2,dir:-.2,look:[-.3,.1],mouth:'flat',eye:'half',R:[150,-260],L:[-60,-190],cold:.2}); du(c,{x:430,y:1000,s:1.0,k:'kid',dir:.4,look:[.6,-.1],mouth:'grin'}); });
sfx('tuerglocke','s3:3',.4); sfx('huepf','s3:8+.3',.6);
sh('s3:10-.03',{bg:'veranda',lit:'ktag',cam:[1000,400,1.8,1000,380,2.2],ease:'s'},(c,q)=>{ jiang(c,{x:1000,y:1040,s:1.5,hop:0,zettel:0,eye:'dot',mouth:'flat',look:[0,-.8]}); zettelJ(c,1000,1040-(318+8+.98*90)*1.5-66); mit(c,1180,560,1,.12,c=>{ ink(c,RR(-52,-62,104,124,3),'#fff6df',{lw:5}); ink(c,RR(-40,-50,80,100,2),'#e2473f',{lw:0,sh:0}); txt(c,'61¢',0,4,40,{col:'#fff6df',lw:0}); }); });
sfx('ping','s3:13',.4);
const zettelJ=(c,x,y)=>ZK(c,x,y,2.5,.05,{w:84,h:76,fs:12.6,t:'IF FOUND\nPLEASE RETURN\nTO ROSE'});
// ---- s8 der gruene Mann
sh('s8',{bg:'kueche_tag',lit:'ktag',cam:[960,580,1.05,960,580,1.14],tr:['x',.2]},(c,q)=>{ kappa(c,{x:960,y:960,s:1.16,wasser:.9,mouth:'smile',eye:'happy',look:[0,.4],shadow:0,L:[-70,-240+sin(q.t*12)*8],R:[80,-250-sin(q.t*12)*8]}); P.tisch(c,960,1030,1300,{h:200,tuch:0,col:'#a8743e'}); const ty=1030-226; for(let i=0;i<8;i++) mit(c,1360,ty-2-i*22,1,0,c=>ink(c,oval(0,0,112,16,0,.3,8261+i),'#f4f7fb',{lw:5.6,sh:.06})); mit(c,960,ty+8,1.3,0,c=>P.schuessel(c,0,0,1.3,{leer:1})); for(let i=0;i<7;i++){ const u=(q.t*.6+i/7)%1; c.strokeStyle=`rgba(255,255,255,${.9*(1-u)})`; c.lineWidth=5; c.beginPath(); c.arc(880+i*28,ty-60-u*190,13+(i%3)*8,0,TAU); c.stroke(); } });
bed('waschen','s8','s8>.1',.6); sfx('glas_leise','s8:7',.4);
sh('s8:10-.03',{bg:'kueche_tag',lit:'ktag',cam:[960,380,1.5,960,400,1.35]},(c,q)=>{ P.gluehlampe?.(c,1340,300,1.8,q.on('s8:12')>0?1:0); if(q.on('s8:12')>0) K.glow(c,1340,330,460,'255,236,150',.6); kappa(c,{x:880,y:1040,s:1.4,wasser:.9,mouth:'smile',look:[.6,-.4],L:[-60,-190],R:[130,-330]}); });
sfx('klick','s8:12',.6);
// ---- s4, s5 zwei Woerter streichen, eins schreiben
const SEITE=(c,q,k1,k2)=>buchauf(c,960,560,1.9,{f:c=>{ for(let i=0;i<9;i++){ txt(c,'NOT YET.',-240,-212+i*52,38,{col:'rgba(35,48,90,.45)',lw:0,font:K.F.brush}); } txt(c,'JANUARY 2',240,-190,44,{col:'#8a2a4a',lw:0,font:K.F.brush}); txt(c,'NOT YET.',240,-70,84,{col:'#23305a',lw:0,font:K.F.brush}); if(k1>0) stroke(c,[[90,-62],[90+300*C(k1),-78]],12,'#c22f25'); if(k2>0){ c.save(); c.beginPath(); c.rect(40,0,410*C(k2),200); c.clip(); txt(c,'READY.',240,100,112,{col:'#c22f25',lw:0,font:K.F.brush}); c.restore(); } }});
const STIFT=(c,x,y)=>{ armW(c,'oma',x+30,y+50,1.6,[x+620,y+760]); mit(c,x,y,1.3,.45,c=>{ ink(c,RR(-8,-120,16,104,6),'#c22f25',{lw:5}); ink(c,poly([-8,-16],[8,-16],[0,8]),'#f3dcb0',{lw:4,sh:0}); }); };
sh('s4',ZZ({pre:.9,cam:[960,560,1.05,960,560,1.12],tr:['x',.35]}),(c,q)=>{ oma(c,{x:960,y:1010,s:1.24,lo:0,look:[0,.7],mouth:'smile',L:[-60,-190],R:[60,-250],holdR:c=>buchzu(c,-40,-30,.66,-.05)}); });
bed('nacht_innen','s4','s11>2',.35); sfx('stoff','s4:3',.4);
sh('s4:12-.05',{bg:null,back:c=>flaeche(c,'#3a2a44','#241a30'),cam:[1100,540,1.1,1240,520,1.5],ease:'s'},(c,q)=>{ const k=C((q.on('s4:13'))/.6); SEITE(c,q,k,0); STIFT(c,960+1.9*(90+300*k),560+1.9*(-62-16*k)); });
sfx('stift','s4:13',.7);
sh('s4:16-.03',{bg:null,back:c=>flaeche(c,'#3a2a44','#241a30'),cam:[1240,600,1.5,1300,640,1.7]},(c,q)=>{ const k=C((q.on('s4:17')-.1)/1.1); SEITE(c,q,1,k); STIFT(c,960+1.9*(90+300*k),560+1.9*(100+sin(q.t*24)*12)); });
bed('stift_lauf','s4:17','s4>.5',.6);
sh('s5',{bg:null,back:c=>flaeche(c,'#f6efdc','#efe4c8'),cam:[960,540,1.0,960,540,1.12]},(c,q)=>{ for(let i=0;i<9;i++) line(c,-20,80+i*130,1940,80+i*130,4,'rgba(80,110,170,.3)'); txt(c,'READY.',960,560,430,{col:'#c22f25',lw:0,font:K.F.brush,rot:-.04}); });
sfx('klavier_ton','s5',.6); sfx('tusch_klein','s5:0',.6);
sh('s5>.12',ZZ({cam:[960,480,1.6,960,465,1.8]}),(c,q)=>{ du(c,{x:820,y:1040,s:1.3,k:'kidp',dir:.3,look:[.5,-.2],mouth:'smile',eye:'dot',tear:1,browUp:5}); oma(c,{x:1190,y:1040,s:1.36,lo:0,dir:-.3,look:[-.5,.2],mouth:'smile',eye:'happy'}); });
// ---- s6 bis s11 das zweite Bett
sh('s6',ZZ({pre:.3,cam:[960,560,1.0,1090,560,1.2],ease:'s',tr:['x',.4]}),(c,q)=>{ BETT2(c,{eye:'dot',mouth:'smile',look:[.5,0]},{eye:'dot',mouth:'smile',look:[-.5,.1]}); });
const BETT2=(c,a={},b={})=>{ bettN(c,560,1040,1.0,{karo:{a:'#3a5aa8',b:'rgba(230,240,255,.5)'}},c=>Hd(c,'kidp',0,-318,.92,a)); bettN(c,1360,1040,1.0,{},c=>Hd(c,'theo',0,-306,.86,b)); };
sh('s6:6-.03',ZZ({cam:[1330,690,1.8,1330,680,2.0],hud:(c,q)=>tag(c,'GREAT-UNCLE',520,300,{k:pop(q.on('s6:8')),fs:104,tx:820,ty:470})}),(c,q)=>BETT2(c,{eye:'dot',mouth:'smile',look:[.5,0]},{eye:q.on('s6:10')>0?'happy':'dot',mouth:'grin',look:[-.4,-.1]}));
sfx('ping','s6:8',.4);
sh('s6:12-.03',ZZ({cam:[960,560,1.2,960,560,1.3]}),(c,q)=>{ du(c,{x:700,y:1020,s:1.2,k:'kidp',dir:.3,look:[.6,.1],mouth:'smirk',backL:1,backR:1,L:[-30,-190],R:[30,-190],browUp:4}); F(c,'theo',{x:1200,y:1020,s:1.1,dir:-.3,look:[-.6,-.2],mouth:'smile'}); });
sh('s7',ZZ({cam:[960,560,1.25,960,600,1.4]}),(c,q)=>{ du(c,{x:660,y:1020,s:1.2,k:'kidp',dir:.4,look:[.6,.3],mouth:'open',talk:1,R:[150,-230],L:[-60,-190]}); F(c,'theo',{x:1200,y:1020,s:1.1,dir:-.3,look:[-.5,.6],mouth:'flat'}); schuhe(c,960,1010,.62,{f:q.on('s7:9')>0?-1:1,col:'#c84a50'}); });
sfx('schuh','s7:9',.5);
sh('s9',ZZ({cam:[1200,560,2.0,1200,550,2.2],hud:(c,q)=>sag(c,'WHY?',330,300,{fs:150,k:pop(q.t-.05),tx:330,ty:140})}),(c,q)=>{ F(c,'theo',{x:1200,y:1020,s:1.3,dir:-.2,look:[-.4,-.5],mouth:'open',browUp:7}); });
sfx('ping','s9:0',.5);
sh('s10',ZZ({cam:[820,480,1.8,820,470,1.95]}),(c,q)=>{ du(c,{x:820,y:1040,s:1.36,k:'kidp',dir:.4*smooth(C(q.t/.4)),look:[.8*smooth(C(q.t/.4)),-.2],mouth:'flat',browUp:4}); });
sh('s10:4-.03',ZZ({cam:[1080,470,1.8,1080,460,1.95]}),(c,q)=>{ const k=smooth(C((q.t-.1)/.4)); oma(c,{x:1080,y:1040,s:1.4,lo:0,dir:-.4*k,look:[-.8*k,.1],mouth:k>.9?'smirk':'flat',browUp:4}); });
sfx('stille_plopp','s10:4',.4);
sh('s11',ZZ({cam:[960,500,1.4,960,490,1.55],hud:(c,q)=>txt(c,'BECAUSE I SAID SO.',960,170,150,{k:pop(q.t-.12,.16),rot:-.02})}),(c,q)=>{ du(c,{x:760,y:1040,s:1.24,k:'kidp',mouth:'flat',brow:.6,talk:1,look:[.1,.1]}); oma(c,{x:1140,y:1040,s:1.36,lo:0,mouth:'flat',brow:.6,talk:1,look:[-.1,.1]}); });
sfx('tusch','s11:0',.6);
// ---- drei Paar Schuhe
sh('s11>.25',{bg:null,ohneText:1,back:c=>{ c.fillStyle='#8a5a3c'; c.fillRect(-20,-20,1960,1120); for(let i=0;i<9;i++) line(c,-20,i*130+20,1940,i*130+20,7,'rgba(50,24,14,.6)'); for(const [x,y] of [[300,20],[900,150],[1500,280],[500,410],[1200,540],[250,670],[1650,800],[800,930]]) line(c,x,y,x,y+130,6,'rgba(50,24,14,.5)'); },lit:'abendk',cam:[960,540,1.25,900,540,1.05],ease:'s',tr:['x',.3]},(c,q)=>{ ink(c,RR(-60,90,250,900,8),'#7d4a30',{lw:12}); ink(c,RR(-20,160,170,340,8),'#8f5738',{lw:7}); ink(c,RR(-20,580,170,340,8),'#8f5738',{lw:7}); dot(c,150,545,22,INK); dot(c,150,545,14,'#e0b84a'); txt(c,'DOOR',86,40,70,{col:'#fff6df'}); schuheO(c,1010,220,1.7,-PI/2,{col:'#b0486a'}); schuheO(c,1010,560,1.4,-PI/2,{col:'#8a2a2a'}); const k=back(C((q.t-.6)/.5)); schuheO(c,1010,870,1.0,L(PI/2,-PI/2,k),{col:'#c84a50'}); });
sfx('schuh','s11>1.1',.6); sfx('klavier_ton','s11>1.3',.6);
// ---- Familienbild und Frage
const FOTO=(c,q)=>{ const t=q.T; troll(c,{x:420,y:850,s:.62,look:[.4,.3],mund:'schief',brow:-.2,arm:['knie','kinn'],sitz:1,stein:1}); huette(c,1560,800,.5,{licht:1}); yaga(c,{x:1560,y:900,s:.72,mouth:'smirk',eisen:0}); kappa(c,{x:1330,y:930,s:.84,wasser:.9,mouth:'smile',eye:'happy',R:[110,-330+sin(t*7)*14],holdR:c=>D.tasse(c,{x:8,y:6,s:.4})}); jiang(c,{x:1130,y:925,s:.86,zettel:1,eye:'dot',mouth:'flat',hop:0}); F(c,'docv',{x:760,y:925,s:1.0,mouth:'smile',R:[60,-190],L:[-100,-330+sin(t*6)*14]}); werwolf(c,{x:560,y:985,s:.72,look:[.3,.2],mund:'hechel',brow:-.2,sitz:1,ohr:.3,arme:'haengt',eye:'lieb',wedel:1}); reiterF(c); oma(c,{x:960,y:990,s:1.08,lo:0,eye:'happy',mouth:'smile'}); du(c,{x:800,y:1030,s:.92,mouth:'grin',eye:'happy',glanz:.5,R:[60,-190],L:[-60,-190]}); F(c,'theo',{x:1120,y:1035,s:.84,mouth:'grin',eye:'happy',L:[-60,-190],R:[110,-330+sin(t*8)*16]}); };
const reiterF=c=>{ zaunF(c); };
const zaunF=c=>{ dkopf(c,1760,880,.9,{mouth:'smile',look:[-.5,.1]}); };
sh('s11>2.75',HT({ohneText:1,lit:'gold',cam:[960,600,1.16,960,590,1.04],ease:'s',tr:['x',.45]}),FOTO);
sfx('kamera','s11>4.4',.6); sfx('tadaa','s11>3.0',.5);
sh('s11>5.6',HT({ohneText:1,lit:'gold',cam:[960,590,1.04,960,585,1.07],tr:['x',.4],fadeOut:.6,fx:(c,q)=>shade(c,.46,'24,12,30'),hud:(c,q)=>{ txt(c,"WHAT'S THE WEIRDEST RULE",960,150,112,{k:pop(q.t-.2),col:'#ffffff',rot:-.01}); txt(c,'YOUR GRANDMA HAD?',960,280,112,{k:pop(q.t-.5),col:'#ffd93b',rot:-.01}); }}),FOTO);
import {zettelK as ZK} from './cast_w.js'; import {huette} from './dinge_w.js';
