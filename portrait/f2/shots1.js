// Short 13 "You told everyone your mom is a pilot. Then her foot landed." (Hochkant; Welt 1920x1080, sichtbar 607 breit bei Zoom 1)
import {P,K,D,O,sh,sfx,bed,F,Hd,kfuss,flick,fall,abendbrot,zehen,rist,finger,breite,stopp,spurS,dachBein,wolkenB,uhr,walk,idle,ziel,wimpel,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_f.js';
import * as A from './abo.js';
const {txt,tag,pop,heart,shade,stamp,confetti,lines}=K, L=lerp, C=clamp;
const KS=o=>({bg:'kueche_ab',lit:'still',...o}), KA=o=>({bg:'kueche_ab',lit:'kab',...o}), SP=o=>({bg:'sportplatz',lit:'day',...o});
const kf=(c,q,o={})=>kfuss(c,q,{x:960,s:.86,w:600,h:150,...o});
const SO={socke:1,offen:1};
const gebunden=(c,m,k,x,o={})=>{ F(c,m,{x:x+62,y:985,s:1.0,dir:-.15,look:[-.3,.3],mouth:'smile',L:[-70,-330],R:[60,-196],...o}); F(c,k,{x:x-70,y:985,s:.78,dir:.15,look:[.4,-.4],mouth:'grin',L:[-54,-190],R:[70,-300],...o}); for(const [w,f] of [[9,INK],[5,'#dcb67c']]) for(let i=0;i<3;i++) stroke(c,[[x-60,934+i*11],[x-6,940+i*11],[x+56,934+i*11]],w,f); };
// ================================================================ v1  die Luege
sh('v1',{bg:'p_pilot',cam:[960,560,1.03,960,585,1.09],ease:'o'},()=>{});
sfx('wusch','v1',.4); bed('klasse','v1','g4-.2',.4);
sh('v1:11',{bg:'p_pilot',cam:[960,640,1.5,960,632,1.62],ease:'o',shake:t=>t<.2?6:0},()=>{});
sfx('geige','v1:11',.5);
sh('v1:13',{bg:'p_pilot',cam:[960,330,1.5,960,300,1.72],ease:'o',shake:t=>t<.4?18:2,hud:(c,q)=>tag(c,'MOM',540,1120,{k:pop(q.on('v1:16')-.05),fs:150,rot:-.04,tx:540,ty:860})},()=>{});
sfx('stampf','v1:13',.9); sfx('plopp','v1:16',.6);
// ================================================================ g4  Dreibeinlauf
sh('g4',SP({tr:['push',.25,1],cam:[960,560,1.0,960,560,1.08],hud:(c,q)=>txt(c,'LAST RACE',540,230,170,{k:pop(q.on('g4:1')),rot:-.03,mw:980})}),(c,q)=>{ F(c,'lehr',{x:930,y:985,s:1.24,dir:.2,look:[.5,0],mouth:'open',L:[-60,-196],R:[96,-396],holdR:c=>{ line(c,0,20,0,-110,8,'#c98a4e'); ink(c,poly([0,-110],[96,-84],[0,-56]),'#e2392f',{lw:5}); }}); });
bed('menge','g4','g9>.1',.5); sfx('pfeife','g4:1',.5);
sh('g4:7',SP({tr:['push',.18,1],cam:[940,580,1.02,980,590,1.12]}),(c,q)=>{ gebunden(c,'mu1','ki1',800); gebunden(c,'mu2','ki2',1112); });
sfx('jubel_klein','g4:8',.4);
sh('g4:16',SP({cam:[960,600,1.0,960,600,1.34],ease:'s'}),(c,q)=>{ const w=sin(q.t*1.6)*.06; F(c,'du',{x:960,y:985,s:1.08,dir:0,look:[q.t>1.2?0:.8,q.t>1.2?.7:0],eye:'dot',mouth:'flat',brow:-.7,wind:.2,L:[-50,-186],R:[72,-216]}); const X=960+72*1.08,Y=985-216*1.08; P.seil(c,[[X-8,Y-20],[X+6,Y+40],[X+20+w*160,Y+120],[X+10+w*240,Y+190],[X+44+w*220,Y+206]],13); });
sfx('wind_leise','g4:16',.5); sfx('traurig','g4:19',.4);
// ================================================================ g5  es wird dunkel
sh('g5',SP({tr:['x',.14],cam:[960,560,1.0,960,560,1.08],hud:(c,q)=>{ const u=smooth(C((q.on('g5:1'))/.9)); shade(c,.60*u,'10,12,40'); }}),(c,q)=>{ const u=C(q.on('g5:1')/.7); [['mu1',770,1.0],['mu3',1160,1.0]].forEach(([n,x,s],i)=>F(c,n,{x,y:975,s,dir:0,look:[0,L(0,-1,u)],eye:u>.3?'wide':'dot',mouth:u>.3?'o':'smile',L:[-56,-190],R:[56,-190]})); F(c,'du',{x:960,y:985,s:1.02,dir:0,look:[0,L(.6,-1,u)],eye:'dot',mouth:u>.6?'o':'flat',L:[-54,-190],R:[56,-190]}); const s=C(q.on('g5:3')/.9); if(s>0){ c.save(); c.globalAlpha*=.5*s; c.fillStyle='#0a0c26'; c.beginPath(); c.ellipse(960,1000,400*s,60*s,0,0,TAU); c.fill(); c.restore(); } });
sfx('grummeln','g5:1',.6);
// ================================================================ g6  zwei plus eins
sh('g6',SP({cam:[960,560,1.0,960,560,1.08],shake:t=>t<.5?26*(1-t/.5):0,hud:(c,q)=>{ const a=q.on('g6:2'),b=q.on('g6:7'),d=q.on('g6:10'); txt(c,'2',150,250,260,{k:pop(a)}); txt(c,'+1',430,250,260,{k:pop(b)}); txt(c,'=3',830,250,300,{k:pop(d),col:'#7be36a'}); }}),(c,q)=>{ const t=q.t+.05; P.fuss(c,{x:1070,y:985,s:.86,len:1500,...SO,hoch:fall(t)/.86,zeh:[q.on('g6:7')>0?.4+.4*sin(q.t*7):0,0,0,0,0]}); if(t<1.6) P.staub(c,t,1070,1000,520); F(c,'du',{x:744,y:985,s:.96,dir:.35,look:[.8,-.5],eye:'wide',mouth:q.on('g6:7')>0?'grin':'o',L:[-54,-190],R:[56,-190]}); });
sfx('stampf','g6',1); sfx('ding','g6:2',.5); sfx('ding','g6:7',.5); sfx('jubel_klein','g6:10',.6);
// ================================================================ g7  gewonnen
sh('g7',{bg:'p_rennen',tr:['x',.1],cam:[960,540,1.12,960,540,1.0],ease:'o',shake:t=>t<.3?8:1,hud:(c,q)=>txt(c,'1st!',540,250,290,{k:pop(q.on('g7:1')),rot:.06})},()=>{});
sfx('fanfare','g7',.8); sfx('jubel','g7:1',.7);
sh('g7:2',SP({cam:[960,560,1.0,960,560,1.04],shake:t=>t>1.05&&t<1.5?26:0}),(c,q)=>{ const u=smooth(C((q.t-.25)/.85)),x=L(560,1130,u),h=sin(u*PI)*380; ziel(c,1010,960,.72,u>.6?1:0); if(u>0&&u<1) lines(c,x,760-h,230,420,18,'rgba(255,255,255,.75)',11); P.fuss(c,{x,y:985-h,s:.62,len:2600,...SO,schatten:u>0&&u<1?0:1}); F(c,'du',{x:x-170,y:985-h-(u>0&&u<1?30:0),s:.66,shadow:0,rot:u>0&&u<1?-.7+u*.5:0,dir:.4,look:[.8,0],eye:u>0&&u<1?'closed':'happy',mouth:'grin',wind:u>0&&u<1?-1:0,L:[-110,-370],R:[110,-370]}); if(u>=1) P.staub(c,q.t-1.1,1130,1000,420); });
sfx('wusch','g7:2+.25',.8); sfx('stampf','g7:2+1.1',1);
// ================================================================ g8  die Turnhalle
sh('g8',SP({tr:['push',.18,1],cam:[960,620,1.02,960,640,1.14]}),(c,q)=>{ const y=930; ink(c,poly([640,y],[700,y-90],[1260,y-90],[1330,y]),'#8a9ab0',{lw:9,sh:.1}); for(let i=0;i<7;i++) line(c,690+i*100,y-6,740+i*84,y-84,5,'rgba(20,30,50,.4)'); spurS(c,985,y-44,1.35,{col:'#4a566e',flach:.22}); F(c,'lehr',{x:752,y:1000,s:1.06,dir:.3,look:[.7,.4],eye:'wide',mouth:'flat',L:[-60,-196],R:[60,-196]}); D.zettel(c,'GYM',1096,640,{w:250,h:140,fs:108,k:pop(q.on('g8:4')+.15),tape:0,rot:.12}); line(c,1096,720,1096,880,13); line(c,1096,720,1096,880,7,'#a9774a'); });
sfx('fail','g8:3',.4); sfx('brett','g8:4',.5);
// ================================================================ v2  Abo: vor der ganzen Schule
sh('v2',SP({tr:['push',.18,1],cam:[960,540,1.0,960,540,1.05]}),(c,q)=>{ const t=q.on('v2:0')-.40,d=t<0?easeIn(C((t+.34)/.34)):1; shade(c,.12); P.fuss(c,{x:1120,y:985,s:.80,len:1500,...SO,zeh:[.3+.3*sin(q.t*6)]}); F(c,'du',{x:800,y:985,s:1.02,dir:.1,look:[.3,.7],eye:t>0?'happy':'dot',mouth:'grin',L:[-54,-190],R:[L(110,116,d),L(-390,-318,d)+A.pr(t)*8]}); A.knopf(c,975,664,.60,{k:pop(q.t+.06),press:A.pr(t),done:t>.06?t-.06:-1}); });
sfx('klickabo','v2:0+.40',.6);
sh('v2:3',SP({cam:[960,560,1.0,960,560,1.08],shake:t=>t>.35&&t<1.3?14:0,hud:(c,q)=>{ const a=q.t-.3; P.MAMATXT(c,'HI,',540,250,pop(a,.18),{fs:260}); P.MAMATXT(c,'SWEETIE!',540,480,pop(a-.2,.18),{fs:220}); }}),(c,q)=>{ const w=q.t>.35?1-C((q.t-.35)/2.2)*.6:0; [['ki1',735,.80,.3],['mu2',1190,1.0,-.3]].forEach(([n,x,s,d],i)=>F(c,n,{x,y:985,s,dir:d,look:[d*2,-.6],eye:'wide',mouth:'o',wind:w*(i?-1:1),lean:(i?1:-1)*.12*w,L:[-60,-196],R:[60,-196]})); F(c,'du',{x:960,y:995,s:1.12,dir:0,look:[0,.6],eye:q.t>.9?'closed':'dot',mouth:'teeth',blush:1,sweat:1,L:q.t>.9?[-22,-330]:[-54,-190],R:q.t>.9?[26,-336]:[56,-190]}); });
sfx('mama','v2:3+.3',.8);
sh('v2:13',SP({tr:['x',.14],cam:[940,640,1.18,930,650,1.32],ease:'s'}),(c,q)=>{ K.glow(c,960,600,520,'255,235,150',.4); P.fuss(c,{x:1080,y:985,s:1.0,len:1500,...SO,zeh:[.25+.1*sin(q.t*4)]}); F(c,'du',{x:826,y:985,s:1.0,dir:.45,look:[.5,-.3],eye:'happy',mouth:'smile',lean:.14,L:[86,-262],R:[120,-306]}); heart(c,880,420-26*C(q.t/1.6),1.0*pop(q.t-.4),'#ff4a5c'); heart(c,1000,360-34*C(q.t/1.6),.7*pop(q.t-.7),'#ff4a5c'); });
sfx('herz','v2:14',.6);
// ================================================================ g9  der beste Tag - und dann lacht jemand
sh('g9',SP({tr:['push',.2,1],cam:[960,560,1.0,960,560,1.14],ease:'s',fx:c=>confetti(c,960,380,G.t%6,40)}),(c,q)=>{ K.glow(c,960,480,560,'255,235,150',.5); P.fuss(c,{x:1060,y:985,s:.80,len:1500,...SO,zeh:[.1+.1*sin(q.t*5),0,0,0,0]}); F(c,'du',{x:920,y:985-150,s:.86,sit:50,shadow:0,dir:0,look:[0,-.2],eye:'happy',mouth:'grin',L:[-112,-372],R:[112,-372],holdR:c=>{ ink(c,curve([[-40,-86,1],[40,-86,1],[26,-20],[0,-6],[-26,-20]],true,.5,.5,7461),'#ffd93b',{lw:6}); ink(c,P.rr(-20,-4,40,18,4),'#8a5a36',{lw:5}); }}); });
sfx('jubel','g9:4',.6); sfx('glitzer','g9:6',.4);
sh('g9:11',SP({cam:[960,600,1.24,960,590,1.44],ease:'s'}),(c,q)=>{ const l=q.on('g9:13'); F(c,'bub',{x:960,y:985,s:1.24,dir:-.3,look:[-.8,0],eye:l>0?'happy':'half',mouth:l>0?'open':'smirk',bob:l>0?abs(sin(q.t*13))*9:0,R:[40,-210],L:l>0?[-138,-290]:[-60,-196]}); });
sfx('lachen_eins','g9:13',.8);
sh('g9:15',SP({cam:[960,560,1.2,960,560,1.0],ease:'o',hud:(c,q)=>{ [[230,220,-.1],[560,330,.03],[860,200,.1]].forEach(([x,y,r],i)=>txt(c,'HA HA',x,y,150,{k:pop(q.on('g9:17')-i*.12),rot:r,col:'#fff'})); }}),(c,q)=>{ [['mu1',720,1.06,960],['stud',1200,1.02,960],['ki1',850,.86,985],['bub',1000,1.0,985],['ki2',1130,.86,990]].forEach(([n,x,s,y],i)=>F(c,n,{x,y,s,dir:-.05,look:[0,0],eye:'happy',mouth:'open',bob:abs(sin(q.t*12+i*1.3))*10,L:i%2?[-130,-290]:[-56,-190],R:i%2?[44,-210]:[46,-216]})); });
sfx('lachen_alle','g9:15',.8);
sh('g9:19',SP({lit:'grau',tr:['x',.14],cam:[960,580,1.0,960,600,1.2],ease:'s',hud:(c,q)=>{ txt(c,"HIS MOM'S",540,220,170,{k:pop(q.on('g9:19')),rot:-.03,col:'#ffd9d0'}); txt(c,'A FOOT!',540,390,190,{k:pop(q.on('g9:22')),rot:.02,col:'#ffd9d0'}); }}),(c,q)=>{ [['bub',742,1.0,.35],['ki2',1178,.84,-.3]].forEach(([n,x,s,d],i)=>F(c,n,{x,y:985,s,dir:d,look:[d*2.2,0],eye:'happy',mouth:'open',bob:abs(sin(q.t*12+i))*10,...(d>0?{L:[-56,-190],R:[126,-284]}:{R:[56,-190],L:[-126,-284]})})); F(c,'du',{x:960,y:1000,s:1.06,dir:0,look:[q.t%1.2<.6?-.7:.7,.1],eye:'dot',mouth:'sad',brow:-1,L:[-48,-184],R:[48,-184]}); });
bed('lachen_leise','g9:19','g9>.4',.6);
sh('g9:25',SP({lit:'grau',cam:[960,600,1.45,960,560,1.9],ease:'s',hud:(c,q)=>{ txt(c,'A BIG,',540,190,150,{k:pop(q.on('g9:28')),rot:.03,col:'#ffd9d0'}); txt(c,'SMELLY FOOT!',540,330,150,{k:pop(q.on('g9:29')),rot:.03,col:'#ffd9d0',mw:960}); }}),(c,q)=>{ F(c,'du',{x:960,y:985,s:1.04,dir:0,look:[0,.8],eye:'dot',mouth:'sad',brow:-1,tear:q.on('g9:28')>0?1:0,L:[-48,-184],R:[48,-184]}); });
sfx('traurig','g9:28',.5);
// ================================================================ h1  vier Worte
sh('h1',KS({tr:['x',.4],cam:[960,570,1.0,960,580,1.1],hud:(c,q)=>stopp(c,480,540,230,150,pop(q.on('h1:4')),{rot:-.03,col:'#ffd23f'})}),(c,q)=>{ kf(c,q,{x:1020,f:{dreck:.8}}); P.eimer(c,1190,1010,.56,{schaum:1}); F(c,'du',{x:760,y:985,s:.94,dir:.1,look:[.2,.8],eye:'half',mouth:'sad',brow:-.5,L:[-46,-182],R:[46,-182]}); });
bed('nacht_leise','h1','v3:13',.5);
sh('h1:10',KS({cam:[860,610,1.35,850,600,1.56],ease:'s'}),(c,q)=>{ kf(c,q,{x:1080,f:{dreck:.8}}); F(c,'du',{x:830,y:985,s:1.02,dir:.4,look:[.7,q.t>.8?-.4:.6],eye:'dot',mouth:'flat',brow:-.6,L:[-46,-182],R:[46,-182]}); });
sh('h1:14',KS({tr:['x',.2],cam:[960,600,1.12,970,590,1.24]}),(c,q)=>{ kf(c,q,{x:1080,s:.95,f:{dreck:.5}}); const wd=[['————',0],['————',1],['————',2],['————',3]]; F(c,'du',{x:830,y:985-60,s:1.0,shadow:0,dir:.4,look:[.7,-.3],eye:'half',mouth:'flat',brow:-.6,L:[-46,-182],R:[142,-300+sin(q.t*14)*10]}); ink(c,P.rr(766,924,130,70,6),'#c08a54',{lw:7}); });
sfx('finger','h1:16',.6);
sh('h1:22',{bg:null,lit:'still',cam:[960,540,1.0,960,535,1.05]},(c,q)=>{ rist(c,[''],1,{hand:0,dreck:.5,hg:'#1a1e38',hg2:'#2e2a40'}); for(let i=0;i<4;i++){ const u=smooth(C((q.t-.08-i*.16)/.22)); if(u>0){ const x=960,y=230+i*140,b=150; line(c,x-b*u,y,x+b*u,y,20,'#5a2f1c'); line(c,x-b*u,y,x+b*u,y,10,'#fffdf4'); } } });
for(let i=0;i<4;i++) sfx('finger_kurz','h1:22+'+(.08+i*.16).toFixed(2),.4);
sh('h2',{bg:null,lit:'still',tr:['x',.14],cam:[960,540,1.02,960,530,1.12],ease:'s'},(c,q)=>{ const T=['PLEASE',"DON'T",'COME','BACK'],k=T.map((_,i)=>C((q.on('h2:'+i)+.05)/.28)),fs=168; rist(c,[''],1,{hand:0,dreck:.4,hg:'#1a1e38',hg2:'#2e2a40'}); let last=null; T.forEach((t,i)=>{ const a=t.slice(0,Math.round(t.length*k[i])),b=breite(c,t,fs),y=170+i*158; if(a) txt(c,a,960-b/2,y,fs,{al:'left',font:K.F.brush,col:'#fffdf4',ol:'#5a2f1c',lw:24}); if(k[i]>0&&k[i]<1) last=[960-b/2+breite(c,a,fs),y+24]; }); if(last) finger(c,last[0]+10,last[1]+sin(q.t*20)*8,1.1,{}); });
sfx('finger','h2',.7); sfx('finger','h2:2',.7);
// ================================================================ h3  keine Zehe
sh('h3',KS({tr:['x',.2],cam:[860,600,1.35,850,585,1.52]}),(c,q)=>{ kf(c,q,{x:1090,f:{dreck:.5}}); F(c,'du',{x:830,y:985,s:1.05,dir:.3,look:[.7,.5],eye:'dot',mouth:'flat',brow:-.7,L:[-46,-182],R:[46,-182]}); });
sh('h3:2',KS({cam:[960,640,1.0,960,700,1.4],ease:'s'}),(c,q)=>{ shade(c,.2,'10,14,40'); zehen(c,[0,0,0,0,0],{y:1000,s:.80,f:{dreck:.5,len:1700}}); });
sh('h3:6',KS({cam:[960,560,1.6,960,545,1.8]}),(c,q)=>{ F(c,'du',{x:960,y:985,s:1.08,dir:.1,look:[.3,q.on('h3:8')>0?.9:.5],eye:'dot',mouth:'sad',brow:-1,tear:q.on('h3:8')>.1?1:0,L:[-46,-182],R:[46,-182]}); });
sfx('herzschlag','h3:4',.5); sfx('traurig','h3:8',.4);
// ================================================================ h4  sie geht
sh('h4',KS({tr:['x',.2],cam:[960,620,1.05,960,500,1.05],ease:'s'}),(c,q)=>{ const u=smooth(C((q.on('h4:1'))/2.2)); kf(c,q,{x:1010,f:{dreck:.8,hoch:u*1300}}); F(c,'du',{x:760,y:985,s:.94,dir:.3,look:[.7,L(.4,-1,u)],mouth:'flat',brow:-.8,L:[-46,-182],R:[46,-182]}); });
sfx('knarren','h4:2',.4); sfx('wind_leise','h4:4',.5);
sh('h4:6',KS({tr:['x',.2],cam:[960,560,1.0,960,560,1.1],ease:'s',hud:(c,q)=>stopp(c,240,540,480,190,pop(q.on('h4:9')-.05,.3),{rot:-.04})}),(c,q)=>{ kf(c,q,{fuss:0}); F(c,'du',{x:960,y:985,s:.98,dir:0,look:[0,.7],eye:'half',mouth:'sad',brow:-.8,L:[-46,-182],R:[46,-182]}); });
sfx('uhr','h4:9',.5);
// ================================================================ v3  am naechsten Abend
sh('v3',KA({tr:['x',.3],cam:[960,560,1.0,960,560,1.08],ease:'s'}),(c,q)=>{ flick(c,960,560); uhr(c,960,330,84,8); abendbrot(c,q,{x:940,k:1,halt:1,brille:2,dad:{look:[.5,-.9],mouth:'flat',brow:-.6},du:{look:[.2,-1],mouth:'sad',brow:-.8}}); });
sfx('uhr','v3',.5); bed('uhr_tick','v3','v3:8',.5);
sh('v3:8',{bg:'gasse_nacht',lit:'nachtst',tr:['x',.16],cam:[966,470,1.0,966,380,1.6],ease:'s',hud:(c,q)=>txt(c,'?',800,330,300,{k:pop(q.on('v3:12')),rot:.08})},(c,q)=>{ const g=O.gasse_nacht; dachBein(c,{bein:0,loch:1}); const u=back(C((q.t-.15)/.3)); if(u>0){ c.save(); c.beginPath(); c.rect(g.x-400,-400,800,400+g.y+18); c.clip(); Hd(c,'du',g.x+6,g.y+L(90,-44,u),.66,{look:[0,-.95],mouth:'sad',eye:'dot',brow:-.9,tear:q.t>.9?1:0}); c.restore(); } });
sfx('traurig','v3:12',.5);
sh('v3:13',{bg:'p_rennen',bgs:['film_fuss'],tr:['push',.16,1],cam:[960,540,1.04,960,540,1.08],back:c=>shade(c,.55,'8,10,30'),hud:(c,q)=>A.ende(c,q.t,q.on('v3:17'),'film_fuss',{zeit:'12:03'})},()=>{});
sfx('karte_ende','v3:13',.7); sfx('tippen','v3:17',.7);
