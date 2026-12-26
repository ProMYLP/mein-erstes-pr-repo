// Yao Bikuni, Kapitel 7 und 8: die Suppe, der Deckel
import {Y,K,D,O,sh,sfx,bed,F,Hd,stern,wasser,denk,sag,jahr,ktisch,bank,sitz,stufen,stufeY,liege,traegt,mitSuppe,essen,tuerUnten,poch,wand,KD,namen,schildnah,suppeNah,funken,blatt,puff,HUEFT,ZU,karte,rahmen,herzen,uhr,arm,walk,idle,bgdraw,regen,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_y.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const keuch=q=>({bob:abs(sin(q.t*4.4))*7,mouth:floor(q.t*2.8)%2?'o':'open'});
// ================================================================ h1 Pause auf der Treppe
const treppe=(c,q,o={})=>{ const h=O.haus; stufen(c,h.x,h.y,h.w,h.h,o); };
sh('h1',{bg:'haus',lit:'day',tr:['x',.6],pre:.5,cam:[960,560,1.0,960,545,1.1],hud:(c,q)=>txt(c,'79',430,250,300,{k:pop(q.on('h1:3')-.03),rot:-.04})},(c,q)=>{ const h=O.haus, u=smooth(C((q.on('h1:6')+.1)/.5)); treppe(c,q); F(c,'yao',{x:1130,y:stufeY(h.y,h.h,3),s:1.08,dir:-.3,look:[-.6,.6],mouth:'smile',L:[-34,-208],R:[40,-204]}); if(u<.5){ F(c,'du79',{x:870,y:stufeY(h.y,h.h,0),s:1.2,dir:.2,look:[.4,-.5],eye:'half',brow:-.6,sweat:1,lean:.05,L:[-54,-186],R:[84,-204],fl:[-18,0],fr:[24,-46],...keuch(q)}); Y.stock(c,870+96,stufeY(h.y,h.h,0)-6,.92,.04); arm(c,'du79',870,stufeY(h.y,h.h,0),1.2,[84,-212],{dir:.2}); } else { F(c,'du79',{x:850,y:stufeY(h.y,h.h,0)+4,s:1.2,sit:96,dir:.05,look:[.1,0],eye:'half',brow:-.6,sweat:1,fl:[-34,0],fr:[34,0],L:[-52,-128],R:[52,-128],...keuch(q)}); Y.stock(c,985,stufeY(h.y,h.h,0)-4,.9,.12); } });
bed('garten','h1','h2',.5); sfx('keuch','h1:6',.8);
sh('h1:11',{bg:'haus',lit:'day',cam:[960,620,1.45,960,640,1.6],hud:(c,q)=>{ const h=O.haus; for(let i=0;i<4;i++) txt(c,i+1,q.wx(h.x+h.w/2+30),q.wy(h.y-(i+.5)*h.h),104,{k:pop(q.on('h1:11')+.1-i*.2,.22)}); }},(c,q)=>{ const h=O.haus; treppe(c,q); F(c,'du79',{x:850,y:stufeY(h.y,h.h,0)+4,s:1.2,sit:96,dir:.1,look:[.3,.4],eye:'half',mouth:'flat',brow:-.4,fl:[-34,0],fr:[34,0],L:[-52,-128],R:[52,-128]}); Y.stock(c,985,stufeY(h.y,h.h,0)-4,.9,.12); });
for(let i=0;i<4;i++) sfx('ping_h'+(i+1),'h1:11'+(i?'+'+(i*.2-.1).toFixed(1):'-.1'),.5);
// ================================================================ h2 beim Arzt
const praxis=(c,q,o={})=>{ liege(c,700,985,620,200); F(c,'du79n',{x:760,y:985,s:1.34,sit:160,kappe:0,fl:[-26,-34],fr:[26,-34],dir:.1,look:[.3,.2],mouth:'flat',L:[-60,-160],R:[60,-160],...o.du}); };
sh('h2',{bg:'arzt',lit:'day',tr:['push',.25,1],cam:[960,560,1.08,900,560,1.22]},(c,q)=>{ F(c,'yao',{x:1540,y:985,s:1.36,dir:-.3,look:[-.8,.1],mouth:'flat',L:[-30,-212],R:[34,-206]}); praxis(c,q,{du:{look:[.5,-.2]}}); const dx=1030; F(c,'dok',{x:dx,y:985,s:1.4,dir:-.35,look:[-.7,.4],mouth:'flat',tilt:-.05,L:[-150,-222],R:[54,-190]}); const B=[dx-160*1.4,985-226*1.4]; ink(c,oval(B[0],B[1],22,22,0,.3,5601),'#cfd6da',{lw:5}); });
bed('praxis','h2','h4',.4);
sh('h2:6',{bg:'arzt',lit:'day',cam:[1010,500,1.7,1010,470,1.95],hud:(c,q)=>{ const T=q.t, B=[.25,.55,2.0,2.3,3.75,4.05]; let z=0; B.forEach(b=>{ const u=T-b; if(u>0&&u<.3) z=max(z,1-u/.3); }); heart(c,400,560,3.2*(1+.28*z),'#e2473f'); const P=[]; for(let i=0;i<=60;i++){ const u=T-2.2+i/60*2.2; let y=0; B.forEach((b,j)=>{ const e=u-b; if(e>-.06&&e<.12) y-=(j%2?46:90)*(1-abs(e-.03)/.09); }); P.push([170+i*7.6,800+y]); } stroke(c,P,17,INK,.2,0,5603); stroke(c,P,8,'#ff8a78',.2,0,5603); }},(c,q)=>{ F(c,'dok',{x:1160,y:985,s:1.4,dir:-.4,look:[-.7,.5],eye:'half',mouth:'flat',brow:-.5,tilt:-.08,L:[-140,-222],R:[54,-190]}); });
for(const [w,g] of [['h2:6+.11',.9],['h2:6+1.86',.75],['h2:6+3.61',.6]]) sfx('herzschlag',w,g);
sh('h2:13',{bg:'arzt',lit:'day',cam:[1080,540,1.25,1120,520,1.42],hud:(c,q)=>tag(c,'GRANDDAUGHTER',q.wx(1330),q.wy(210),{k:pop(q.on('h2:22')-.05),fs:84,rot:.03,tx:q.wx(1400),ty:q.wy(330)})},(c,q)=>{ F(c,'dok',{x:930,y:985,s:1.4,dir:.4,look:[.8,.1],eye:'half',mouth:floor(q.t*7)%2?'o':'flat',brow:-.6,tilt:.07,L:[-54,-190],R:[52,-366]}); F(c,'yao',{x:1380,y:985,s:1.38,dir:-.3,look:[-.6,.2],eye:q.on('h2:20')>0?'wide':'dot',mouth:'flat',brow:-.6,L:[-30,-212],R:[34,-206]}); });
sfx('fluester','h2:16',.6);
// ---- h3 du hast keine Enkelin
sh('h3',{bg:'arzt',lit:'grau',tr:['x',.3],cam:[960,480,1.8,960,445,2.3],ease:'s'},(c,q)=>{ F(c,'yao',{x:960,y:985,s:1.4,dir:-.1,look:[-.2,.5],eye:'half',mouth:'sad',brow:-1,tear:C((q.t-.7)/1.2)*.8,L:[-30,-212],R:[34,-206]}); });
// ================================================================ h4 Kuehlschrank
sh('h4',{bg:'kueche_nacht',lit:'kuehl',tr:['x',.7],pre:.6,cam:[960,560,1.0,1000,560,1.12]},(c,q)=>{ F(c,'yao',{x:1040,y:985,s:1.36,dir:.3,look:[.6,.2],eye:'half',mouth:'flat',brow:-.5,L:[-34,-208],R:[40,-204]}); });
bed('kuehl_brumm','h4','h5',.6);
sh('h4:8',{bg:'kueche_nacht',lit:'kuehl',cam:[960,480,1.7,960,450,1.95],fx:(c,q)=>{ const g=c.createLinearGradient(1920,0,500,0),k=C(q.on('h4:9')/.5); g.addColorStop(0,`rgba(225,240,255,${.42*k})`); g.addColorStop(1,'rgba(225,240,255,0)'); c.fillStyle=g; c.fillRect(-80,-80,2100,1260); }},(c,q)=>{ F(c,'yao',{x:900,y:985,s:1.42,dir:.35,look:[.7,.3],eye:'half',mouth:'flat',brow:-.7,L:[-34,-208],R:[140,-250]}); });
sfx('kuehl_auf','h4:9',.8);
sh('h4:12',{cam:[960,620,1.05,960,690,1.6],ease:'s',tr:['push',.2,1],back:(c,q)=>{ const k=smooth(C((q.on('h4:13')+.05)/.9)); Y.kuehl(c,{gk:k,ds:{gl:k*(.8+.2*sin(q.t*3))}}); K.nightbg(c,.55,'#6a78b8'); if(k>.3) Y.leucht(c,960,740,520,.4*k); }},()=>{});
sfx('glas_schieb','h4:13',.9); sfx('unheimlich','h4:15',.5);
// ---- h5 und dann Suppe
sh('h5',{bg:'stube_nacht',tr:['x',.4],cam:[960,560,1.0,960,500,1.32],ease:'s',fx:(c,q)=>funken(c,960,380,340,9,3)},(c,q)=>{ const k=smooth(C((q.on('h5:1')+.1)/.6)); c.save(); c.translate(0,(1-k)*-40); suppeNah(c,q,{gl:.35+.65*C(q.t/1.2)}); c.restore(); });
sfx('schuessel','h5:1+.3',.8); sfx('glanz','h5:3',.6); bed('nacht_innen','h5','i8',.55);
// ---- h6 Mama, was ist das
sh('h6',{bg:'stube_nacht',lit:'suppe',tr:['x',.3],cam:[960,570,1.05,900,570,1.18]},(c,q)=>essen(c,{du:{mouth:q.on('h6:2')>-.05&&q.on('h6:4')<.3?'open':'flat',eye:'wide',brow:-.7,look:[.8,-.1],R:[104,-232]},ma:{mouth:'smile',eye:'dot',look:[-.8,0]}}));
sh('h6:5',{bg:'stube_nacht',lit:'suppe',cam:[1420,560,1.7,1420,540,1.9],hud:(c,q)=>txt(c,'SOUP.',620,470,230,{k:pop(q.on('h6:7')-.03,.22),col:'#6fe9ff'})},(c,q)=>essen(c,{ma:{dir:-.2,look:[-.5,0],mouth:'grin',eye:'dot'}}));
sfx('plopp','h6:7',.5);
sh('h6:8',{bg:'stube_nacht',lit:'suppe',cam:[620,570,1.5,680,590,1.7]},(c,q)=>essen(c,{du:{mouth:q.on('h6:10')>-.05&&q.on('h6:12')<.3?'open':'flat',eye:'wide',brow:-1,look:[.8,.6],lean:-.05,L:[-52,-150],R:[70,-150]}}));
sh('h6:13',{bg:'stube_nacht',lit:'suppe',cam:[1420,560,1.8,1420,535,2.05],hud:(c,q)=>txt(c,'GOOD SOUP.',455,215,132,{k:pop(q.on('h6:16')-.03,.22),col:'#6fe9ff'})},(c,q)=>essen(c,{ma:{dir:-.1,look:[-.3,0],mouth:'teeth',eye:'happy',sweat:1,tilt:sin(q.t*20)*.008}}));
sfx('plopp','h6:16',.5);
// ================================================================ h7 jetzt verstehst du alles
sh('h7',{bg:'stube_nacht',lit:'suppe',tr:['x',.25],cam:[960,470,1.7,960,440,2.5],ease:'s'},(c,q)=>{ F(c,'du79n',{x:960,y:985,s:1.45,kappe:0,dir:0,look:[0,.1],eye:'wide',mouth:q.on('h7:4')>0?'o':'flat',brow:-1,L:[-70,-150],R:[70,-150]}); });
sfx('spannung','h7',.6);
sh('h7:8',{cam:[960,560,1.05,960,560,1.2],back:c=>{ c.fillStyle='#131724'; c.fillRect(-80,-80,2100,1260); }},(c,q)=>{ Y.dose(c,960,880,3.6,{gl:.7}); });
sfx('schlag_tief','h7:9',.8);
sh('h7:10',{cam:[960,600,1.05,960,640,1.2],back:(c,q)=>tuerUnten(c,q,{ts:[q.on('h7:11'),q.on('h7:11')-.24],licht:.9,schatten:1,w:.5})},()=>{});
sfx('schlag_tief','h7:11',.8);
sh('h7:12',{bg:'garten_nacht',lit:'nacht',cam:[1200,640,1.25,1300,700,1.5],ease:'s'},(c,q)=>{ const g=O.garten_nacht; Y.kamelie(c,g.fx-430,g.fy+20,1.35,{sd:4,schild:'HARU'}); Y.erde(c,g.fx,g.fy,1.5); });
sfx('schlag_tief','h7:14',.8);
sh('h7:19',{bg:'garten_nacht',lit:'nacht',tr:['x',.3],cam:[1300,700,1.5,1380,720,1.95],ease:'s',fx:c=>K.glow(c,O.garten_nacht.fx,O.garten_nacht.fy-60,420,'190,210,255',.3)},(c,q)=>{ const g=O.garten_nacht; Y.erde(c,g.fx,g.fy,1.5); Y.mit(c,g.fx+250,g.fy+10,.62,0,()=>{ ink(c,poly([-70,-90],[70,-90],[52,0],[-52,0]),'#b5562f',{lw:8}); }); Y.kamelie(c,g.fx+250,g.fy-40,.42,{sd:6}); Y.mit(c,g.fx-6,g.fy+6,1.2,.02,()=>{ const k=back(C((q.on('h7:21')+.1)/.35)); if(k<=0) return; c.scale(1,k); line(c,0,0,0,-120,13); line(c,0,0,0,-120,7,'#7a5238'); ink(c,Y.rr(-96,-206,192,96,8),'#e9cf9a',{lw:7}); txt(c,'YOU?',0,-156,74,{col:'#4a2a1a',lw:0,font:K.F.brush}); }); });
// ================================================================ h8 fuer immer 79
const loeffelstueck=(c,x,y,s)=>{ line(c,x+40*s,y+30*s,x+260*s,y+190*s,26*s); line(c,x+40*s,y+30*s,x+260*s,y+190*s,14*s,'#a8623a'); ink(c,oval(x,y,74*s,48*s,.4,.4,5605),'#a8623a',{lw:7}); Y.stueck(c,x-4*s,y-34*s,.72*s,{fl:1}); };
sh('h8',{bg:'stube_nacht',lit:'suppe',tr:['x',.3],cam:[960,500,1.6,980,480,1.8]},(c,q)=>{ F(c,'du79n',{x:860,y:985,s:1.45,kappe:0,dir:.3,look:[.8,.3],eye:'wide',mouth:'wavy',brow:-.9,L:[-60,-150],R:[60,-150]}); loeffelstueck(c,1160,500+sin(q.t*2)*6,1.0); });
sh('h8:7',{bg:'haus',lit:'day',tr:['x',.25],cam:[960,600,1.3,960,600,1.42],back:(c,q)=>{ const u=q.t*1.1; c.fillStyle=`rgba(20,30,90,${.30+.30*sin(u*TAU)})`; c.fillRect(-80,-80,2100,1260); },hud:(c,q)=>{ const Z=['2126','2526','2826','79 FOREVER'], j=min(3,floor(max(0,q.t-.05)/.42)); if(j<3) txt(c,Z[j],420,330,230,{k:1,col:'#fff'}); else { txt(c,'79',420,270,300,{k:1}); txt(c,'FOREVER',420,480,128,{k:1}); } }},(c,q)=>{ const h=O.haus; treppe(c,q); F(c,'du79',{x:960,y:stufeY(h.y,h.h,0)+4,s:1.2,sit:96,dir:0,look:[0,0],eye:'half',mouth:'flat',brow:-.5,fl:[-34,0],fr:[34,0],L:[-52,-128],R:[52,-128]}); Y.stock(c,1100,stufeY(h.y,h.h,0)-4,.9,.12); });
sfx('uhrlauf','h8:7',.7);
sh('h8:11',{bg:'haus',lit:null,cam:[960,560,1.1,960,580,1.3],back:c=>shade(c,.4,'30,16,14'),hud:(c,q)=>{ const k=q.on('h8:13'); txt(c,'CRACK',q.wx(1330),q.wy(390),170,{k:pop(k+.02,.2),rot:.1,col:'#ff8a78'}); }},(c,q)=>{ const k=q.on('h8:13'), z=k>0&&k<.4?noise(q.T*40,2)*8*(1-k/.4):0; c.save(); c.translate(z,z*.5); ink(c,curve([[-120,420,1],[420,380],[860,410],[1010,520],[980,640],[860,660],[420,640],[-120,700,1]],true,.5,.8,5607),'#5f6470',{lw:12,sh:.12}); ink(c,curve([[790,560,1],[1000,470],[1060,600],[1030,860],[1040,1200,1],[800,1200,1],[810,860]],true,.5,.8,5609),'#5f6470',{lw:12,sh:.12}); ink(c,Y.rr(850,470,150,120,16),'#7f8896',{lw:8}); for(const [a,b,e,f] of [[850,490,1000,570],[1000,490,850,570]]) line(c,a,b,e,f,5,'rgba(30,30,40,.5)'); ink(c,curve([[430,300,1],[640,310],[800,372],[830,440],[760,480],[640,440],[420,460,1]],true,.5,.6,5611),'#eec29a',{lw:10}); for(let i=0;i<3;i++) stroke(c,[[730+i*18,376+i*26],[800+i*10,408+i*22],[806,436+i*16]],6,'rgba(120,60,30,.7)'); c.restore(); const p=.5+.5*sin(q.t*7); c.strokeStyle=`rgba(255,80,60,${.5+.4*p})`; c.lineWidth=12; for(const r of [150,200]){ c.beginPath(); c.arc(930,550,r+p*18,-1.2,.6); c.stroke(); } });
sfx('knacks','h8:13',.9);
// ================================================================ h9 bitte
sh('h9',{bg:'stube_nacht',lit:'suppe',tr:['x',.35],cam:[1200,570,1.25,1400,560,1.6],ease:'s'},(c,q)=>essen(c,{ma:{dir:-.35,look:[-.8,.1],eye:'dot',mouth:q.k>.6?'sad':'flat',brow:-1,shiver:.7,L:[-120,-160],R:[52,-150]},du:{mouth:'flat',look:[.9,-.1]}}));
sh('h9:12',{bg:'stube_nacht',lit:'suppe',cam:[960,470,1.9,960,440,2.4],ease:'s',hud:(c,q)=>txt(c,'please.',960,860,170,{k:pop(q.on('h9:14')-.03,.4),col:'#e8fbff',font:K.F.brush,lw:26})},(c,q)=>{ F(c,'yao',{x:960,y:985,s:1.42,dir:-.05,look:[-.1,0],eye:'dot',mouth:q.on('h9:14')>0&&q.on('h9:14')<.5?'o':'sad',brow:-1,tear:.35+.6*C(q.t/2),L:[-26,-226],R:[26,-226]}); });
sfx('herz','h9:14',.4);
// ---- h10 vierzehn Baeume
sh('h10',{bg:'garten_nacht',lit:'nacht',tr:['x',.4],cam:[960,560,1.05,960,560,1.16],fx:c=>regen(c,70,-40,2000,-40,1100,1500),hud:(c,q)=>{ const n=C((q.on('h10:1')+.1)/1.3)*14; txt(c,max(1,Math.ceil(n)),1660,230,250,{k:n>0?1:0,col:'#fff'}); }},(c,q)=>{ const n=C((q.on('h10:1')+.1)/1.3)*14; for(let i=0;i<14;i++){ const k=C(n-i), r=i<7?0:1; if(k>0) Y.kamelie(c,190+(i%7)*255+r*120,790+r*150,(.72+r*.14)*back(k),{sd:i+1,schild:''}); } F(c,'yao',{x:960,y:1010,s:1.24,sit:70,dir:.15,look:[.3,.8],eye:'half',mouth:'sad',brow:-1,tear:.6,L:[-40,-150],R:[60,-170]}); Y.schaufel(c,1052,1000,.7,.12); });
sfx('graben','h10:1',.7); sfx('graben','h10:2+.3',.6); bed('regen','h10','h10:6',.6);
sh('h10:6',{bg:'stube_nacht',lit:'suppe',tr:['x',.35],cam:[960,540,1.5,960,520,1.8],ease:'s'},(c,q)=>{ F(c,'yao',{x:1060,y:985,s:1.42,sit:60,dir:-.15,look:[-.2,.8],eye:'closed',mouth:'sad',brow:-1,tear:.9,tilt:-.1,L:[-70,-150],R:[60,-150]}); F(c,'du79n',{x:700,y:985,s:1.36,sit:60,kappe:0,dir:.35,look:[.8,.1],eye:'dot',mouth:'flat',brow:-.8,L:[-50,-150],R:[132,-176]}); });
sfx('weinen_leise','h10:7',.5);
// ================================================================ i  Der Deckel
sh('i1',{bg:'stube_nacht',lit:'lampe',tr:['x',.6],pre:.6,cam:[960,560,1.2,960,560,1.42],ease:'s'},(c,q)=>{ const u=smooth(C((q.on('i1:1')+.1)/.6)); traegt(c,'du79n',{x:960,y:1010,s:1.42,kappe:0,dir:0,look:[0,.8],eye:'half',mouth:'flat',brow:-.4},c=>Y.dose(c,0,L(60,0,u),.86,{schatten:0,gl:.2}),{y:170,L:[-104,-196],R:[104,-196]}); });
sfx('holz_leise','i1:2',.6);
sh('i1:6',{cam:[960,560,1.0,960,520,1.16],tr:['x',.25],back:c=>{ c.fillStyle='#1c1712'; c.fillRect(-80,-80,2100,1260); K.glow(c,960,420,900,'255,190,110',.38); }},(c,q)=>{ Y.dose(c,1000,930,3.3,{auf:smooth(C((q.on('i1:8')+.05)/.8)),gl:0}); });
sfx('dose_auf','i1:8',.8);
sh('i1:11',{cam:[960,500,1.0,960,500,1.1],tr:['x',.3],back:c=>{ c.fillStyle='#1c1712'; c.fillRect(-80,-80,2100,1260); }},(c,q)=>{ namen(c,960,470,1,{n:0}); const k=C(q.t/2.4), X=L(200,1700,k); c.save(); c.globalCompositeOperation='lighter'; const g=c.createRadialGradient(X,460,30,X,460,460); g.addColorStop(0,'rgba(255,210,140,.34)'); g.addColorStop(1,'rgba(255,210,140,0)'); c.fillStyle=g; c.fillRect(160,40,1600,860); c.restore(); });
sfx('kratzen','i1:14',.6);
// ---- i2 Namen, die du kennst
const DK=c=>{ c.fillStyle='#1c1712'; c.fillRect(-80,-80,2100,1260); K.glow(c,960,440,1100,'255,190,110',.3); };
const UNTEN=c=>{ const g=c.createLinearGradient(0,850,0,960); g.addColorStop(0,'rgba(24,15,12,0)'); g.addColorStop(1,'rgba(24,15,12,.93)'); c.fillStyle=g; c.fillRect(0,850,1920,230); };
const LICHT=(c,q)=>{ c.save(); c.globalCompositeOperation='multiply'; const x=960+sin(q.T*1.1)*60, g=c.createRadialGradient(x,430,260,x,430,1150); g.addColorStop(0,'rgba(255,240,215,1)'); g.addColorStop(1,'rgba(110,80,80,1)'); c.fillStyle=g; c.fillRect(-80,-80,2100,1260); c.restore(); };
sh('i2',{cam:[600,250,2.0,620,250,2.15],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:C((q.on('i2:0')+.1)/.7)+C((q.on('i2:4'))/.6)}));
sfx('kratzen','i2:1',.6); sfx('kratzen','i2:4',.6);
sh('i2:6',{bg:'garten_nacht',lit:null,tr:['push',.22,1],cam:[960,540,1.06,1000,550,1.16],fx:c=>K.nightbg(c,.75,'#7f8fd0')},(c,q)=>schildnah(c,q,q.on('i2:10')>.1?'HANA':'TARO',1));
sfx('holz_leise','i2:7',.5);
sh('i2:14',{cam:[960,500,1.0,960,500,1.08],tr:['x',.25],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:2+C((q.t-.05)/1.1)*12}));
sfx('kratzen_viel','i2:14',.7);
sh('i2:17',{tr:['push',.22,1],cam:[960,540,1.0,960,530,1.08],back:c=>{ c.fillStyle='#33241f'; c.fillRect(-80,-80,2100,1260); K.glow(c,960,500,1100,'70,235,215',.22); }},(c,q)=>{ [['alt1','1326'],['alt3','1398'],['alt7','1688']].forEach(([n,j],i)=>{ const k=C((q.t+.1-i*.42)/.22); karte(c,430+i*530,500,[-.03,.025,-.02][i],easeOut(k),'#2f3f52',()=>{ K.glow(c,20,120,300,'70,235,215',.5); F(c,n,{shadow:0,x:-130,y:430,s:1.12,dir:.3,look:[.7,.6],eye:'wide',mouth:'wavy',brow:-.9,L:[-54,-190],R:[40,-190]}); F(c,'yao',{shadow:0,x:150,y:430,s:1.1,dir:-.3,look:[-.7,.2],eye:'dot',mouth:'smile',L:[-54,-180],R:[54,-180]}); Y.suppe(c,10,250,.5,{schatten:0,dampf:0}); },j); }); });
sfx('karte','i2:17',.6); sfx('karte','i2:19',.6); sfx('karte','i2:21',.6);
// ---- i3 Antworten
const zeile=(c,i)=>{ const sp=i<7?0:1, X=960-716+sp*735, Z=470-338+(i%7)*68+36; stroke(c,[[X-10,Z],[X+300,Z+5],[X+660,Z-2]],6,'rgba(255,217,59,.85)'); };
sh('i3',{cam:[960,500,1.08,960,480,1.2],tr:['x',.25],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:14,a:C((q.on('i3:5'))/.9)*14}));
sfx('kratzen_viel','i3:5',.6);
sh('i3:8',{hud:UNTEN,cam:[590,245,2.2,600,245,2.35],back:DK,fx:LICHT},(c,q)=>{ namen(c,960,470,1,{n:14,a:14}); if(q.on('i3:11')>-.1) zeile(c,0); });
sh('i3:14',{hud:UNTEN,cam:[590,350,2.2,600,350,2.35],back:DK,fx:LICHT},(c,q)=>{ namen(c,960,470,1,{n:14,a:14}); if(q.on('i3:17')>-.1) zeile(c,3); });
sh('i3:20',{hud:UNTEN,cam:[590,540,2.2,600,540,2.35],back:DK,fx:LICHT},(c,q)=>{ namen(c,960,470,1,{n:14,a:14}); if(q.on('i3:23')>-.1) zeile(c,6); });
for(const w of ['i3:11','i3:17','i3:23']) sfx('kratzen',w,.5);
sh('i3:26',{hud:UNTEN,cam:[1340,250,2.1,1360,250,2.6],ease:'s',back:DK,fx:LICHT},(c,q)=>{ const k=C((q.on('i3:31')+.1)/2.0); namen(c,960,470,1,{n:14,a:8+k}); });
sfx('kratzen','i3:31',.6); sfx('kratzen','i3:34',.6);
// ---- i4 der Brief
sh('i4',{hud:UNTEN,cam:[960,560,1.15,782,640,1.68],ease:'s',tr:['x',.2],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:14,a:14,brief:.22*C((q.on('i4:7')+.1)/.8)}));
sfx('kratzen','i4:7',.6);
sh('i4:9',{bg:'stube_nacht',lit:'lampe',cam:[960,520,1.5,960,490,1.72],hud:(c,q)=>txt(c,'15?',q.wx(1230),q.wy(330),190,{k:pop(q.on('i4:13')+.05,.25),rot:.06})},(c,q)=>{ const u=smooth(C((q.on('i4:13')+.1)/.3)); F(c,'du79n',{x:900,y:985,s:1.44,kappe:0,dir:.05,look:[.1,u?-.1:.6],eye:'wide',mouth:'o',brow:-.8,L:[-60,-170],R:[L(60,14,u),L(-170,-250,u)]}); });
// ---- i5 ist doch nur Suppe
sh('i5',{hud:UNTEN,cam:[782,650,1.68,786,664,1.72],tr:['x',.25],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:14,a:14,brief:.22+.78*C(q.t/3.2)*.5}));
sfx('kratzen_viel','i5:1',.5);
sh('i5:5',{tr:['push',.2,1],cam:[960,480,1.0,960,470,1.06],back:c=>{ c.fillStyle='#4a342c'; c.fillRect(-80,-80,2100,1260); K.glow(c,960,440,1100,'255,190,110',.3); },hud:(c,q)=>txt(c,'NO.',960,860,230,{k:pop(q.on('i5:8')-.03,.2),col:'#ff8a78'})},(c,q)=>wand(c,99,{f:i=>i<14?({dir:sin(q.t*8+i)*.4,mouth:'flat',eye:'half',brow:.5}):{}}));
sfx('stempel','i5:8',.6);
sh('i5:9',{bg:'garten_nacht',lit:'nacht',tr:['x',.35],cam:[960,560,1.02,960,560,1.14],hud:(c,q)=>{ const n=15+floor(C((q.on('i5:20'))/1.2)*22); txt(c,n,1600,230,250,{k:q.on('i5:20')>0?1:0,col:'#fff'}); }},(c,q)=>{ for(let i=0;i<16;i++){ const r=i<8?0:1; Y.kamelie(c,110+(i%8)*245+r*110-q.t*14,780+r*130,.72+r*.14,{sd:i+1,schild:i===12?'':'?'}); } F(c,'du79n',{x:900,y:1000,s:1.3,kappe:0,dir:.1,look:[.2,.1],eye:'half',mouth:'sad',brow:-1,L:[-54,-186],R:[78,-216],sweat:1}); Y.schaufel(c,1004,1000,1.02,.05); arm(c,'du79n',900,1000,1.3,[80,-220],{dir:.1}); });
sfx('graben','i5:21',.6);
// ---- i6 vielleicht bist du schlauer
sh('i6',{bg:'stube_nacht',lit:'lampe',tr:['x',.35],cam:[960,560,1.08,1000,550,1.2]},(c,q)=>{ F(c,'haru',{x:560,y:985,s:1.4,sit:40,nolegs:1,shadow:0,dir:.2,look:[.4,.7],eye:'half',mouth:'flat',L:[-60,-150],R:[70+sin(q.t*13)*7,-160+cos(q.t*15)*4],holdR:c=>{ line(c,0,12,16,-70,9); line(c,0,12,16,-70,4,'#aab4ba'); }}); ktisch(c,700,980,900,{h:176}); Y.mit(c,650,790,.62,-.04,()=>{ ink(c,Y.rr(-160,-30,320,44,14),'#1e1b22',{lw:8}); ink(c,Y.rr(-146,-42,292,22,8),'#7a1f1c',{lw:6}); }); [['BURY IT',330],['BURN IT',500],['HIDE IT',670]].forEach(([t,y],i)=>{ const k=pop(q.t-.15-i*.5,.25); Y.zettel(c,t,1400+(i%2)*30,y-40,{fs:96,w:480,h:140,rot:(i-1)*.03,k}); if(k>0) K.cross(c,1630+(i%2)*30,y-40,1.5,C((q.t-.45-i*.5)/.25)); }); });
sfx('falsch','i6:3',.5); sfx('falsch','i6:5',.5); sfx('falsch','i6:7',.5);
sh('i6:9',{bg:'stube_nacht',lit:'lampe',cam:[960,500,1.6,960,480,1.8],hud:(c,q)=>txt(c,'ME?',q.wx(1210),q.wy(350),170,{k:pop(q.on('i6:11'),.25),rot:.06})},(c,q)=>{ F(c,'du79',{x:930,y:985,s:1.44,dir:0,look:[sin(q.t*2)*.7,-.3],eye:'half',mouth:'wavy',brow:-.7,L:[-54,-186],R:[34,-352]}); });
sh('i6:14',{cam:[900,690,1.3,782,760,1.7],ease:'s',tr:['x',.3],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:14,a:14,brief:1,leer:C(q.t/.8)}));
// ---- i7 Platz fuer einen Namen
sh('i7',{cam:[782,772,1.7,762,790,1.8],back:DK,fx:LICHT},(c,q)=>namen(c,960,470,1,{n:14,a:14,brief:1,leer:.7+.3*sin(q.t*3)}));
sfx('glanz','i7:5',.4);
sh('i7:7',{bg:'garten_nacht',lit:'nacht',tr:['x',.6],cam:[1300,690,1.6,1380,730,2.0],ease:'s',fx:c=>K.glow(c,O.garten_nacht.fx,O.garten_nacht.fy-60,420,'190,210,255',.34)},(c,q)=>{ const g=O.garten_nacht; Y.erde(c,g.fx,g.fy,1.5); });
// ---- i8 es klopft
sh('i8',{bg:'stube_nacht',lit:'suppe',tr:['x',.4],pre:.4,cam:[960,570,1.05,960,570,1.18],shake:(t,on)=>on('i8:4')>.1&&on('i8:4')<.5?6:0},(c,q)=>{ const u=q.on('i8:4')>.2; essen(c,{du:{dir:u?-.3:.2,look:u?[-1,-.1]:[.5,.6],eye:u?'wide':'half',mouth:u?'o':'flat',brow:u?-1:0},ma:{dir:u?-.55:-.3,look:u?[-1,-.1]:[-.7,.3],eye:u?'wide':'half',mouth:u?'o':'flat',brow:u?-1:0}}); });
sh('i8:5-.75',{cam:[960,560,1.05,960,650,1.5],ease:'s',back:(c,q)=>tuerUnten(c,q,{ts:[q.t-.05,q.t-.4,q.t-.75],licht:1,schatten:1,w:.5}),fx:(c,q)=>poch(c,[q.t-.05,q.t-.4,q.t-.75],960,520,1)},()=>{});
sfx('pochen3','i8:5-.70',1); sfx('unheimlich','i8:5',.7);
