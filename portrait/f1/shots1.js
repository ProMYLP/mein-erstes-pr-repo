// Short 12 "A giant foot comes through your ceiling every night. It's your mom." (Hochkant; Welt 1920x1080, sichtbar 607 breit bei Zoom 1)
import {P,K,D,O,sh,sfx,bed,F,Hd,kfuss,flick,fall,putzen,zehen,rist,stopp,dachBein,wolkenB,rahmen,herzen,fliegen,idle,hammer,brokkoli,fenster,scherben,zaehler,sepia,holz,seite,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_f.js';
import * as A from './abo.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const KL=o=>({bg:'kueche_ab',lit:'loch',...o}), KT=o=>({bg:'kueche_tag',lit:'ktag',...o});
const schw=(s=.66,o={})=>c=>P.schwamm(c,0,-8,s,0,{schaum:1,...o});
const kf=(c,q,o={})=>kfuss(c,q,{x:960,s:.86,w:600,h:150,...o});            // Fuss mitten im Hochkant-Bild
const hau=(q,v=9)=>({R:[104,-300+max(0,sin(q.t*v))*-96],holdR:c=>{ c.rotate(.5+.7*(1-max(0,sin(q.t*v)))); hammer(c); }});
const dachflick=(c,x,y,n,s=1)=>{ const r=rng(23); P.mit(c,x,y,s,0,()=>{ ink(c,oval(0,0,330,64,0,3,7201),'#1b1420',{lw:8,sh:0}); for(let i=0;i<n;i++){ c.save(); c.translate((r()-.5)*260,-26+i*14); c.rotate((r()-.5)*.22); ink(c,P.rr(-240,-17,480,34,4),['#d8a56a','#c08a54','#e2b47c','#b97f4c'][i%4],{lw:6}); for(const q of [-1,1]) dot(c,q*215,0,5); c.restore(); } }); };
const satoTasse=(c,o={})=>{ const {x=0,y=0,s=1}=o; D.tasse(c,{x,y,s,dampf:o.dampf}); P.mit(c,x,y,s,0,()=>txt(c,'SATO',-2,-46,33,{col:'#b3202a',lw:0})); };
const du=(c,x,s,o={})=>F(c,'du',{x,y:985,s,dir:.2,look:[.6,-.4],mouth:'smile',L:[-54,-190],R:[56,-190],...o});
const dad=(c,x,s,o={})=>F(c,'dad',{x,y:985,s,dir:-.2,look:[-.6,-.4],mouth:'smile',L:[-60,-196],R:[60,-196],...o});
// ================================================================ u1  der Fuss kommt
sh('u1',{bg:'p_fuss',cam:[960,560,1.04,960,585,1.1],ease:'o',shake:t=>t<.35?10:1.2,fx:(c,q)=>P.regenN&&0},()=>{});
sfx('krach','u1-.05',.8); sfx('holzkrach','u1',.5);
sh('u1:4',KL({pre:.1,cam:[960,560,1.0,960,560,1.06],shake:t=>{ const u=t-q0; return u>0&&u<.7?26*(1-u/.7):0; }}),(c,q)=>{ const u=q.t-q0; kf(c,q,{t:u,f:{dreck:1}}); const j=u>0?-abs(sin(u*11))*60*Math.exp(-u*5):0, e=u>0?'closed':'dot'; dad(c,1190,.92,{y:985+j,shadow:0,look:[-.5,-.9],eye:e,mouth:u>0?'teeth':'flat'}); du(c,748,.86,{y:985+j*1.2,shadow:0,look:[.4,-1],eye:e,mouth:u>0?'grin':'flat'}); });
const q0=.42;
sfx('krach','u1:4+.42',.9); sfx('wusch','u1:4+.2',.6);
sh('u1:9',KL({cam:[960,585,1.12,960,600,1.24],shake:t=>t<.2?6:1}),(c,q)=>{ kf(c,q,{f:{dreck:1,wackel:1}}); dad(c,1180,.92,{look:[-.7,-.8],mouth:'smile',eye:'half',L:[-92,-250],holdL:schw()}); du(c,752,.86,{look:[.05,.1],dir:0,eye:'half',mouth:'flat',R:[60,-250],holdR:schw(.6)}); fliegen(c,960,420,3); });
sfx('knarz_zeh','u1:9+.3',.4);
// ================================================================ a2  das ist deine Mama
sh('a2',KL({tr:['x',.12],cam:[905,640,1.24,900,650,1.34],ease:'o'}),(c,q)=>{ kf(c,q,{s:1.05,f:{dreck:.8,zeh:[.5*pop(q.t-.1),0,0,0,0]}}); du(c,790,.98,{dir:.45,look:[.5,-.3],eye:'happy',mouth:'grin',lean:.10,L:[70,-250],R:[118,-300]}); heart(c,880,400-24*C(q.t/1.2),.8*pop(q.t-.2),'#ff4a5c'); tag(c,'MOM',1010,480,{k:pop(q.on('a2:2')+.06),fs:92,rot:.05,tx:985,ty:640}); });
sfx('herz','a2+.2',.5); sfx('plopp','a2:2',.6);
// ================================================================ a3  nie ihr Gesicht gesehen
sh('a3',{bg:'stadt_nacht',lit:'nachtst',tr:['x',.2],cam:[600,690,1.9,600,470,1.0],ease:'s',hud:(c,q)=>txt(c,'?',540,230,330,{k:pop(q.on('a3:4')-.1,.3)})},(c,q)=>{ P.fuss(c,{x:O.stadt_nacht.hx,y:O.stadt_nacht.hy+80,s:.36,len:3600,dreck:.6}); wolkenB(c,90,8,1.3,'#b9c3e2',16); });
sfx('wusch','a3',.4); sfx('traurig','a3:4',.4);
sh('a3:5',KL({tr:['push',.2,1],cam:[960,570,1.06,960,590,1.16]}),(c,q)=>{ kf(c,q,{f:{dreck:1,wackel:1.3}}); dad(c,1190,.92,{look:[-.7,.1],L:[-92,-250],holdL:schw()}); du(c,748,.86,{look:[.7,.1],R:[62,-196]}); P.eimer(c,836,1000,.42,{schaum:1}); tag(c,'LEFT FOOT',960,330,{k:pop(q.on('a3:10')+.05),fs:84,rot:-.04,tx:960,ty:560}); });
sfx('knarz_zeh','a3:7',.5); sfx('plopp','a3:10',.6);
// ================================================================ a4  Wash it
sh('a4',KL({pre:.08,cam:[960,560,1.03,960,560,1.14],shake:t=>t<1.1?20*(1-t/1.1):0,hud:(c,q)=>{ P.MAMATXT(c,'WASH',540,290,pop(q.on('a4:0')+.08,.2),{fs:300}); P.MAMATXT(c,'IT.',540,560,pop(q.on('a4:1')+.04,.2),{fs:300}); }}),(c,q)=>{ const w=1-C(q.t/1.2); kf(c,q,{f:{dreck:1}}); dad(c,1190,.92,{eye:'closed',mouth:'teeth',wind:1.2*w,lean:.16*w,L:[-60,-230],R:[80,-250]}); du(c,748,.86,{eye:'closed',mouth:'grin',wind:1.4*w,lean:-.22*w,L:[-90,-300],R:[80,-300]}); });
sfx('mama','a4',1); bed('mama_tief','a4','a4>.1',.6);
// ================================================================ a5  zehn Minuten
sh('a5',KL({tr:['x',.12],cam:[960,600,1.1,960,615,1.2],hud:(c,q)=>stopp(c,600*(1-C((q.on('a5:2')-.05)/1.0)),540,250,170,pop(q.on('a5:2')+.12),{rot:-.04})}),(c,q)=>{ const v=30,a=sin(q.t*v)*20,b=cos(q.t*v)*14; kf(c,q,{f:{dreck:.6,schaum:.6}}); dad(c,1204,.92,{mouth:'teeth',brow:.5,sweat:1,L:[-116+a*.8,-196+b],holdL:c=>P.schwamm(c,-6,-6,.7,0,{schaum:1,col:'#8fd0f2'})}); du(c,742,.86,{mouth:'teeth',brow:.5,sweat:1,R:[122+b*.6,-214+a],holdR:c=>P.schwamm(c,6,-6,.7,0,{schaum:1})}); P.blasen(c,960,960,9,{b:560,h:760}); });
bed('schrubben','a5','a5:4',.7); bed('uhrlauf','a5:2','a5:4',.5);
sh('a5:4',KL({cam:[960,580,1.08,960,550,1.14]}),(c,q)=>{ const w=q.t-.1; kf(c,q,{weg:max(0,w),f:{schaum:.3,nass:1}}); const u=C(w/.3),v=-.5*u*(1-C(w-.6)); dad(c,1190,.92,{look:[-.6,L(.2,-1,u)],mouth:'o',wind:v,L:[-92,-262],holdL:schw()}); du(c,748,.86,{look:[.5,L(.2,-1,u)],mouth:'o',wind:v,R:[88,-262],holdR:schw(.6)}); });
sfx('wusch','a5:4+.1',.8);
sh('a5:7',{bg:'gasse_nacht',lit:'nachtst',cam:[966,480,1.05,966,400,1.5],ease:'s'},(c,q)=>{ const g=O.gasse_nacht; dachBein(c,{bein:0,loch:1}); for(const [n,dx,s,t] of [['dad',-62,.62,.2],['du',70,.52,.34]]){ const u=back(C((q.t-t)/.3)); if(u<=0) continue; c.save(); c.beginPath(); c.rect(g.x-400,-400,800,400+g.y+18); c.clip(); Hd(c,n,g.x+dx,g.y+L(90,-40*s-6,u),s,{look:[0,-.9],mouth:n==='du'?'smile':'flat',eye:n==='dad'?'half':'dot'}); c.restore(); } });
sfx('plopp','a5:7+.2',.5); sfx('plopp','a5:7+.34',.5);
// ================================================================ d1  Mister Sato
sh('d1',{bg:'gasse',lit:'day',tr:['push',.25,1],cam:[960,600,1.0,960,600,1.08],hud:(c,q)=>stopp(c,420,540,210,150,pop(q.on('d1:3')-.02),{rot:.04,col:'#ffd23f'})},(c,q)=>{ const u=smooth(C(q.t/1.7)),x=L(380,900,u),v=1-C((q.t-1.5)/.3); dachBein(c,{n:'gasse',bein:0,loch:1,licht:0}); P.mit(c,x,985,.94,0,()=>{ P.leiter(c,-250,-250,560,1,1.5); P.rad2(c,0,0,1.18,{roll:9*v}); }); F(c,'sato',{x:x-34,y:985-66,s:1.03,sit:60,shadow:0,dir:.3,look:[.7,-.2],mouth:'smile',eye:q.t>1.6?'happy':'dot',L:[60,-206],R:[104,-206],bob:sin(q.t*12)*2*v}); });
sfx('klingel','d1+.5',.6);
sh('d1:7',{bg:'dach',lit:'day',tr:['push',.18,1],cam:[930,640,1.06,930,650,1.16]},(c,q)=>{ dachflick(c,1010,850,floor(C((q.t+.4)/1.7)*4)+1,.86); const f=max(0,sin(q.t*9)); F(c,'sato',{x:770,y:905,s:1.12,dir:.35,look:[.8,.4],mouth:'grin',L:[-64,-190],...hau(q)}); if(f>.85) for(const a of [-.8,-.2,.5]) line(c,942+cos(a)*30,800+sin(a)*30,942+cos(a)*70,800+sin(a)*70,7,'#ffd93b'); });
bed('hammern','d1:7','d1:10',.7);
sh('d1:10',KT({cam:[960,560,1.1,960,600,1.3],tr:['x',.14]}),(c,q)=>{ kf(c,q,{fuss:0,tag:1}); F(c,'sato',{x:960,y:985,s:1.3,dir:0,look:[0,-.2],eye:'happy',mouth:'grin',L:[-60,-196],R:[52,-290],holdR:c=>satoTasse(c,{x:6,y:40,s:1.3*pop(q.t-.05),dampf:1})}); });
sfx('ding','d1:12',.5);
sh('d1:15',{bg:'dach',lit:'day',tr:['push',.16,-1],cam:[960,620,1.0,960,630,1.06],hud:(c,q)=>zaehler(c,3000*easeOut(C((q.t-.1)/1.9)),540,300,190,1,{nach:q.on('d1:23')>.1?'+':'',breit:'3,000+'})},(c,q)=>{ const n=floor(q.t*5)%3; dachflick(c,960,860,2+n,.9); for(let i=0;i<2;i++){ const x=[752,1170][i],f=i?1:-1; F(c,'sato',{x,y:925,s:.98,shadow:0,dir:-f*.35,look:[-f*.7,.4],mouth:['grin','teeth'][i],sweat:1,...(f<=0?{L:[-64,-190],...hau({t:q.t+i*.23},13)}:{R:[64,-190],L:[-104,-300+max(0,sin(q.t*13+1))*-96],holdL:c=>{ c.scale(-1,1); c.rotate(.5+.7*(1-max(0,sin(q.t*13+1)))); hammer(c); }})}); } });
bed('hammern','d1:15','d1:25',.8); bed('uhrlauf','d1:17','d1:24',.4);
sh('d1:25',{bg:null,tr:['x',.14],cam:[960,540,1.0,960,530,1.08],back:c=>holz(c,'#6b4632','#4a2f22')},(c,q)=>rahmen(c,960,430,500,620,-.03,(c,w,h)=>{ c.fillStyle='#cfe3ea'; c.fillRect(-w/2,-h/2,w,h); c.fillStyle='#b9a98a'; c.fillRect(-w/2,h*.28,w,h); P.rad2(c,60,h*.40,.72,{}); F(c,'sato',{x:-130,y:h*.42,s:.86,shadow:0,dir:.2,look:[.4,0],mouth:'flat',eye:'half',L:[-60,-196],R:[104,-240]}); K.tag(c,'OLD',130,-220,{k:1,fs:70}); sepia(c,.66); },{}));
sfx('kamera','d1:25+.1',.5);
sh('d1:31',{bg:'fluss',lit:'day',tr:['x',.14],cam:[950,600,1.12,950,605,1.18]},(c,q)=>{ const S=1.0, x=L(400,950,easeOut(C(q.t/1.0))); K.glow(c,960,300,900,'255,240,190',.3); P.boot(c,x,800,S,{name:'MY OTHER ROOF',flip:0}); const y=800-150*S+sin(G.t*1.6)*4+6; F(c,'sato',{x:x-60,y:y-62,s:.64,shadow:0,sit:20,nolegs:1,dir:.1,look:[0,0],eye:'happy',mouth:'grin',L:[-96,-330],R:[92,-270],holdR:c=>{ ink(c,poly([-34,-64],[34,-64],[8,-4],[-8,-4]),'#ffb52e',{lw:5}); line(c,0,-4,0,28,6); line(c,10,-62,34,-100,6,'#e2392f'); }}); });
bed('motorboot','d1:31','u2',.6); sfx('moewe','d1:33',.5);
// ================================================================ u2  Abo: der grosse Zeh drueckt
sh('u2',KL({tr:['push',.18,1],cam:[960,540,1.0,960,540,1.05],shake:t=>{ const u=t-(t2()); return u>0&&u<.4?16*(1-u/.4):0; }}),(c,q)=>{ const t=q.on('u2:0')-.38, d=t<0?easeIn(C((t+.34)/.34)):1; shade(c,.18); A.knopf(c,960,668,.62,{k:pop(q.t+.06),press:A.pr(t),done:t>.06?t-.06:-1}); P.fuss(c,{x:1100,y:L(-120,622,d)+(t>0?10*Math.exp(-t*9)*sin(t*40):0),s:.62,len:1700,dreck:.4,schatten:0,zeh:[t>0?.25:.8,0,0,0,0]}); });
let _q2=null; const t2=()=>.42;
sfx('klickabo','u2:0+.38',.6); sfx('stampf','u2:0+.36',.5);
sh('u2:3',{bg:'zimmer_ab',lit:'zimmer',pre:.08,cam:[960,560,1.0,960,560,1.06],shake:t=>{ const u=t-t3; return u>0&&u<.6?24*(1-u/.6):0; }},(c,q)=>{ const u=q.t-t3; kfuss(c,q,{x:1070,s:.72,w:520,h:130,t:u,f:{dreck:.3}}); const j=u>0?-abs(sin(u*10))*70*Math.exp(-u*5):0; F(c,'du',{x:770,y:985+j,s:1.05,shadow:0,dir:u>0?.3:0,look:u>0?[.8,-.3]:[0,.7],eye:u>.9?'half':u>0?'wide':'dot',mouth:u>.9?'flat':u>0?'o':'smile',brow:u>.9?.5:null,L:[-16,-230],R:[30,-232],holdR:c=>{ if(u<.02||1) P.mit(c,-20,-4,1,-.04,()=>{ ink(c,poly([-62,-44],[0,-32],[62,-44],[62,34],[0,46],[-62,34]),'#ffd23f',{lw:6}); line(c,0,-32,0,46,5); }); }}); if(u>.9) K.sign?K.tag(c,'PLEASE KNOCK!',978,300,{k:pop(u-.9),fs:70,rot:.04,tx:1062,ty:640}):0; });
const t3=1.05;
sfx('krach','u2:3+1.05',.9); sfx('fail','u2:3+2.1',.4); sfx('plopp','u2:3+1.95',.6);
// ================================================================ d6  nur zwei Worte
sh('d6',{bg:null,tr:['push',.2,1],cam:[960,540,1.0,960,530,1.08],back:c=>{ holz(c,'#6b4632','#4a2f22'); K.glow(c,960,500,700,'255,200,130',.22); }},(c,q)=>{ P.mit(c,960,410,1,-.02,()=>{ c.fillStyle='rgba(10,4,4,.45)'; c.fillRect(-248,-320,520,690); ink(c,P.rr(-262,-340,524,690,12),'#8c2f3a',{lw:10}); ink(c,P.rr(-240,-322,484,650,6),'#fff8e6',{lw:6,sh:.04}); txt(c,"MOM'S",0,-250,92,{col:'#2b2220',lw:0}); txt(c,'DICTIONARY',0,-160,84,{col:'#2b2220',lw:0,mw:440}); line(c,-190,-104,190,-104,5,'rgba(120,80,40,.6)'); ['1.  WASH','2.  IT'].forEach((t,i)=>txt(c,t,-196,-24+i*120,92,{col:'#1f7f9a',lw:0,al:'left',k:pop(q.on('d6:4')-.05-i*.3)})); txt(c,'(THE END)',0,240,74,{col:'#9a8f86',lw:0,k:pop(q.on('d6:6')+.1),font:K.F.hand}); }); });
sfx('blatt','d6',.6); sfx('stift','d6:4',.6); sfx('stift','d6:4+.3',.6); sfx('plopp','d6:6+.1',.4);
sh('d6:7',{bg:'stadt_tag',lit:'day',tr:['x',.14],cam:[1140,560,1.0,1140,540,1.08],shake:(t,on)=>{ const u=on?on('d6:9'):t-1.2; return u>0&&u<1.1?26*(1-u/1.1):0; },hud:(c,q)=>{ const a=q.on('d6:9'); if(a>-.05){ P.MAMATXT(c,'GOOD',540,300,pop(a+.05,.18),{fs:280}); P.MAMATXT(c,'MORNING',540,530,pop(a-.12,.18),{fs:206}); } scherben(c,q.on('d6:11')-.30,54,{x:540,b:1080,y:1000,h:900}); }},(c,q)=>{ const a=q.on('d6:9'); if(a>0) for(let i=0;i<4;i++){ const u=(a*1.4+i*.25)%1; c.strokeStyle=`rgba(255,255,255,${.7*(1-u)})`; c.lineWidth=12; c.beginPath(); c.ellipse(1140,120,120+u*900,70+u*800,0,0,PI); c.stroke(); } });
sfx('mama','d6:9',.9); sfx('scherben','d6:11',.9);
sh('d6:12',{bg:'gasse',lit:'day',tr:['x',.14],cam:[960,560,1.0,960,560,1.06]},(c,q)=>{ [['omi',800,850,.86],['dad',1120,850,.92],['stud',800,470,.86],['vers',1120,470,.9]].forEach(([n,x,y,s],i)=>{ const k=pop(q.t-.05-i*.15,.25); F(c,n,{x,y,s,shadow:0,dir:0,look:[0,0],mouth:n==='vers'?'flat':'smile',eye:n==='vers'?'half':'dot',noarms:1,nolegs:1}); if(k>0){ fenster(c,x,y-215*s,.98*k,{col:'rgba(191,227,244,.75)',neu:1,rot:(i%2?.03:-.03)}); } }); });
for(let i=0;i<4;i++) sfx('plopp','d6:12+'+(.1+i*.15).toFixed(2),.45);
// ================================================================ d7  Zehen-Sprache
const JA=(c,q,z,o={})=>{ kf(c,q,{x:986,s:.86,f:{dreck:.3,zeh:z}}); du(c,1186,.9,{y:1010,dir:-.25,look:[-.7,.3],...o}); };
sh('d7',KL({tr:['x',.14],cam:[900,600,1.2,880,580,1.34]}),(c,q)=>{ const u=back(C((q.on('d7:5')+.1)/.3)); kf(c,q,{x:1040,f:{dreck:.7}}); F(c,'du',{x:800,y:985,s:1.12,dir:.2,look:u>.5?[.5,-.6]:[.7,-.2],mouth:u>.5?'grin':'smile',L:[-54,-190],R:[L(54,100,u),L(-190,-372,u)]}); if(u>.3){ const X=800+100*1.12,Z=985-372*1.12; line(c,X,Z,X+4,Z-70*u,19); line(c,X,Z,X+4,Z-70*u,10,'#f6d0a8'); K.glow(c,X+4,Z-76,90,'255,230,140',.6*u); } });
sfx('ding','d7:5',.5);
sh('d7:6',{bg:null,cam:[960,540,1.0,960,530,1.06]},(c,q)=>rist(c,['HI','MOM!'],C((q.t-.1)/.95),{fs:210,y0:330}));
sfx('finger','d7:6',.7);
sh('d7:11',KL({cam:[940,700,1.24,940,710,1.36]}),(c,q)=>{ const z=q.t>.3?.35+.35*sin(q.t*8):0; kf(c,q,{x:1020,s:.95,f:{dreck:.5,zeh:[z,z*.8,z*.7,z*.6,z*.5]}}); F(c,'du',{x:770,y:985,s:.95,dir:.4,look:[.8,.2],mouth:'grin',eye:'wide',L:[-54,-190],R:[80,-330]}); });
sfx('knarz_zeh','d7:12',.7);
sh('d7:14',KL({cam:[960,600,1.06,960,610,1.12],hud:(c,q)=>txt(c,'YES',540,300,330,{k:pop(q.on('d7:17')-.02),col:'#7be36a',rot:-.05})}),(c,q)=>JA(c,q,[back(C((q.on('d7:15')+.05)/.25)),0,0,0,0]));
sfx('knarz_zeh','d7:15',.7); sfx('ding','d7:17',.6);
sh('d7:18',KL({cam:[960,600,1.06,960,610,1.12],hud:(c,q)=>txt(c,'NO',540,300,350,{k:pop(q.on('d7:21')-.02),col:'#ff6a5a',rot:.05})}),(c,q)=>JA(c,q,[back(C((q.on('d7:18')+.05)/.25)),back(C((q.on('d7:19')+.05)/.25)),0,0,0],{mouth:'flat'}));
sfx('knarz_zeh','d7:18+.1',.7); sfx('knarz_zeh','d7:19',.6); sfx('ping_tief','d7:21',.7);
// ================================================================ d8  Brokkoli
sh('d8',{bg:null,tr:['x',.14],cam:[960,540,1.0,960,530,1.06]},(c,q)=>rist(c,['GOOD','DAY?'],C((q.on('d8:2')+.1)/1.1),{fs:200,y0:330,dreck:.2}));
sfx('finger','d8:2',.7);
sh('d8:8',KL({cam:[960,600,1.06,960,610,1.12],hud:(c,q)=>txt(c,'YES',540,300,330,{k:pop(q.on('d8:9')),col:'#7be36a',rot:-.05})}),(c,q)=>JA(c,q,[back(C((q.t-.1)/.22)),0,0,0,0],{eye:'happy',mouth:'grin'}));
sfx('ding','d8:9',.6); sfx('knarz_zeh','d8:8',.6);
sh('d8:10',{bg:null,tr:['x',.12],cam:[960,540,1.0,960,530,1.06]},(c,q)=>rist(c,['GO TO','BED?'],C((q.on('d8:12')+.1)/1.3),{fs:200,y0:330,dreck:.2}));
sfx('finger','d8:12',.7);
sh('d8:19',KL({cam:[960,600,1.06,940,620,1.16],hud:(c,q)=>txt(c,'YES',540,300,330,{k:pop(q.on('d8:20')),col:'#7be36a',rot:.05})}),(c,q)=>{ const u=C((q.t-.4)/.3); JA(c,q,[back(C((q.t-.08)/.22)),0,0,0,0],{look:[-.6,L(.2,.8,u)],eye:u>.5?'half':'dot',mouth:u>.5?'sad':'flat',lean:.05*u,bob:10*u}); });
sfx('fail','d8:20+.2',.4); sfx('knarz_zeh','d8:19',.6);
sh('d8:21',{bg:null,tr:['x',.12],cam:[960,540,1.0,960,530,1.06]},(c,q)=>{ rist(c,['BROCCOLI','???'],C((q.on('d8:23')+.1)/1.3),{fs:128,y0:300,dreck:.2}); brokkoli(c,L(500,760,easeOut(C(q.t/.35))),1000,2.3,.16+sin(q.t*7)*.04); });
sfx('finger','d8:23',.7);
sh('d8:30',{bg:'p_zehen',pre:.05,cam:[960,540,1.0,960,560,1.1],ease:'o',shake:t=>t>.2&&t<.6?10:1,hud:(c,q)=>[0,1,2,3,4].forEach(i=>txt(c,'YES',[170,350,545,735,915][i],[330,200,300,190,320][i],[150,130,150,130,150][i],{k:pop(q.t-.08-i*.11,.2),col:'#7be36a',rot:(i-2)*.05}))},()=>{});
for(let i=0;i<5;i++) sfx('ding','d8:30+'+(.08+i*.11).toFixed(2),.45); sfx('geige','d8:31',.5);
// ================================================================ u3  wo ist der Rest?
sh('u3',{bg:null,tr:['x',.16],cam:[960,540,1.0,960,530,1.08]},(c,q)=>rist(c,['WHERE IS','THE REST','OF YOU?'],C((q.t-.35)/2.5),{fs:128,y0:250,dreck:.15}));
sfx('finger','u3+.5',.6); sfx('finger','u3:7',.6);
sh('u3:7',KL({cam:[960,620,1.12,960,420,1.0],ease:'s'}),(c,q)=>{ kf(c,q,{f:{dreck:.2}}); F(c,'du',{x:790,y:985,s:1.0,dir:.2,look:[.4,-1],eye:'wide',mouth:'flat',L:[-54,-190],R:[56,-190]}); txt(c,'?',1010,330,260,{k:pop(q.on('u3:9')),rot:.08}); });
sfx('traurig','u3:9',.5);
sh('u3:12',{bg:'p_fuss',bgs:['film_fuss'],tr:['push',.16,1],cam:[960,540,1.04,960,540,1.08],back:c=>shade(c,.55,'8,10,30'),hud:(c,q)=>A.ende(c,q.t,q.on('u3:16'),'film_fuss',{zeit:'12:03'})},()=>{});
sfx('karte_ende','u3:12',.7); sfx('tippen','u3:16',.7);
