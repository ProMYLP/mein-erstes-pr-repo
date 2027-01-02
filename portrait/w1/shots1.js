// Short 16 "Your grandma has weird rules. Every one of them stops a monster." (Hochkant; Welt 1920x1080, sichtbar 607 breit bei Zoom 1)
import {P,Y,K,D,O,Z,sh,sfx,bed,F,Hd,katze,fig,oma,kid,du,mitGurke,hinter,lauer,versteck,flaeche,kappa,schaleK,jiang,zettelK,gurke,tasche,notiz,pfahlschild,regelK,sieben,nebel,sag,herzen,arm,armW,denk,platsch,stern,walk,idle,mit,G,INK,TAU,W,H,sin,cos,abs,min,max,floor,PI,clamp,lerp,smooth,easeOut,easeIn,back,noise,rng,curve,oval,poly,ink,stroke,line,dot,shd} from './hilf_w.js';
import * as A from './abo.js';
const {txt,tag,pop,heart,shade,stamp}=K, L=lerp, C=clamp;
const KU=o=>({bg:'kueche',lit:'kab',...o}), FL=o=>({bg:'flur',lit:'kab',...o}), WW=o=>({bg:'waldweg',lit:'waldn',...o}), UF=o=>({bg:'ufer',lit:'ufern',...o}), NE=o=>({bg:'nebel',lit:'nebeln',...o}), RO=o=>({bg:null,back:c=>flaeche(c,'#d23a2e','#8f1f24'),...o});
const RR=(x,y,w,h,r=6)=>{ const p=new Path2D(); p.roundRect(x,y,w,h,r); return p; };
const REG=(c,nr,t,k,o={})=>regelK(c,nr,t,k,{x:556,y:330,s:1.16,fs:62,...o});
const BUCH=['#c8453a','#3f7a5a','#3a5aa0','#d8a03a'];
// ================================================================ z1  Oma trainiert dich
sh('z1',{bg:'p_training',capY:800,cam:[960,610,1.18,960,545,1.02],ease:'o'},()=>{});
sfx('streich_leise','z1',.4); sfx('fluester','z1:3',.4);
sh('z1:8',WW({tr:['push',.18,1],cam:[960,560,1.0,960,580,1.12],ease:'s'}),(c,q)=>{ const t=q.t; lauer(c,[[716,520,.95],[1206,500,.95],[782,330,.6],[1150,300,.6],[700,760,.7],[1222,740,.7]].slice(0,floor(C((t+.1)/.9)*6.99)),960); nebel(c,800,.22,6,'170,220,240'); K.glow(c,960,620,380,'255,230,150',.4); du(c,{x:960,y:1040,s:1.32,eye:'happy',mouth:'grin',L:[-66,-190],R:[96,-262+sin(t*7)*10],holdR:mitGurke(.3,.66),tilt:sin(t*3)*.06}); });
for(let i=0;i<6;i++) sfx('plopp','z1:8+'+(.05+i*.13).toFixed(2),.3+.03*i);
sfx('ping','z1:11',.4);
// ================================================================ b5  verbeugen
sh('b5',FL({tr:['push',.2,1],cam:[960,560,1.0,960,560,1.05],hud:(c,q)=>REG(c,7,'IF SOMEBODY BOWS,\nBOW LOWER.',C((q.t-.05)/.3))}),(c,q)=>{ const a=.55*smooth(C(q.on('b5:2')/.35)), b=.98*smooth(C(q.on('b5:4')/.35)); oma(c,{x:744,y:1000,s:.98,dir:.6,look:[.4,.4],mouth:'flat',lo:0,lean:a,tilt:a*.6,L:[-30,-190],R:[60,-150]}); kid(c,{x:1176,y:1016,s:.86,dir:-.6,look:[-.4,.5],mouth:'flat',lean:-b,tilt:-b*.55,L:[-60,-150],R:[30,-180]}); });
sfx('schwung_klein','b5:2',.4); sfx('schwung','b5:4',.5);
sh('b5:6',FL({cam:[960,560,1.04,960,600,1.14]}),(c,q)=>{ const a=.95+.06*sin(q.t*5); oma(c,{x:1122,y:890,s:1.0,dir:-.35,look:[-.5,.6],mouth:'smirk',lo:0,L:[-60,-190],R:[60,-190]}); kid(c,{x:1170,y:1050,s:1.12,dir:-.6,look:[-.4,.6],mouth:'wavy',lean:-a,tilt:-a*.3,L:[-60,-150],R:[30,-180],sweat:1,front:(c,{hd})=>mit(c,hd[0]-60,hd[1]-92,.78,-.95,c=>{ for(let i=0;i<4;i++) ink(c,RR(-100+i*5+sin(q.t*9+i)*4,-40-i*42,196,40),BUCH[i],{lw:6}); }) }); });
sfx('diele','b5:9',.4); sfx('uff','b5:13',.4);
// ================================================================ b7  Zettel
sh('b7',KU({tr:['push',.18,1],cam:[960,560,1.0,960,570,1.08],hud:(c,q)=>REG(c,19,'IF SOMETHING GETS LOST,\nPUT A NOTE ON IT.',C((q.t-.05)/.3),{fs:55})}),(c,q)=>{ kid(c,{x:960,y:960,s:1.18,mouth:'smile',look:[0,.7],eye:'dot',L:[-86,-260],R:[70,-250],nolegs:1,shadow:0,tilt:-.04}); P.tisch(c,960,920,1300,{tuch:0}); notiz(c,914,668,.82,-.05,{t:q.on('b7:7')>.3?'IF FOUND\nPLEASE RETURN\nTO ROSE':'IF FOUND\nPLEASE',fs:40}); mit(c,1000+sin(q.t*14)*22,648+cos(q.t*9)*9,1.2,.5,c=>{ ink(c,RR(-9,-130,18,110),'#e2473f',{lw:5}); ink(c,poly([-9,-20],[9,-20],[0,8]),'#f3dcb0',{lw:4,sh:0}); }); });
sfx('stift','b7:6',.6); sfx('stift','b7:8',.5);
sh('b7:10',FL({tr:['x',.12],cam:[960,560,1.06,960,560,1.16]}),(c,q)=>{ mit(c,960,980,1.6,0,c=>{ shd(c,0,0,110,12,.28); for(const [w,col] of [[20,INK],[11,'#7a4a2a']]) stroke(c,[[0,-420],[0,-40],[26,-6],[58,-24]],w,col); ink(c,curve([[0,-430,1],[-46,-300],[-60,-120],[-34,-96,1],[0,-110],[34,-96,1],[60,-120],[46,-300]],true,.5,.6,8031),'#3a7ad0',{lw:7}); for(const x of [-20,20]) stroke(c,[[0,-424],[x,-280],[x*.8,-108]],4,'rgba(10,30,80,.5)'); }); notiz(c,960,600,.86*back(C((q.on('b7:16')+.12)/.25)),.08,{fs:40}); });
sfx('kleb','b7:16-.1',.6);
sh('b7:17-.03',FL({tr:['push',.14,1],cam:[960,600,1.06,960,620,1.18]}),(c,q)=>{ katze(c,960,985,1.9,{pos:'sitz',eye:q.on('b7:21')>0?'half':'dot',mund:'flat',look:[0,.2]}); if(q.on('b7:21')>-.1) notiz(c,962,640,.46*back(C((q.on('b7:21')+.1)/.2)),-.06,{fs:40}); });
sfx('kleb','b7:21-.05',.6); sfx('miau','b7:21+.15',.4);
sh('b7:22-.02',KU({tr:['push',.14,1],cam:[960,540,1.12,960,520,1.30]}),(c,q)=>{ const g=q.on('b7:25'); kid(c,{x:960,y:1060,s:1.46,mouth:'flat',eye:g>.05?'half':'dot',look:[0,g>0?-.6:.1],front:(c,{hd})=>{ if(g>-.12) zettelK(c,hd[0]+2,hd[1]-78,1.36*back(C((g+.12)/.2)),.05,{w:74,h:72,fs:14.6}); }}); });
sfx('kleb','b7:25-.05',.7);
// ================================================================ z2  Abo mit dem Kochloeffel
sh('z2',KU({tr:['push',.2,1],cam:[960,540,1.0,960,540,1.05],shake:(t,on)=>{ const g=on('z2:0')-.40; return g>0&&g<.25?16*(1-g/.25):0; }}),(c,q)=>{ const t=q.on('z2:0')-.40, d=t<0?easeIn(C((t+.30)/.30)):1-.72*smooth(C((t-.18)/.3)); oma(c,{x:930,y:1010,s:1.30,mouth:'flat',brow:.55,lo:0,look:[.1,.5],L:[-60,-190],R:[60,-190]}); shade(c,.10); A.knopf(c,960,690,.62,{k:pop(q.t+.06),press:A.pr(t),done:t>.06?t-.06:-1}); const u=L(-1.15,.22,d); mit(c,1236,400,1,u*1.0,c=>{ Y.loeffelH(c,-60,300,2.0,.20); }); armW(c,'oma',L(1290,1232,d),L(300,372,d),1.5,[1700,500]); });
sfx('klickabo','z2:0+.40',.5); sfx('holzhaken','z2:0+.40',.45);
sh('z2:6',KU({cam:[960,500,1.24,960,480,1.50],ease:'o',shake:t=>t<.3?9*(1-t/.3):0,hud:(c,q)=>{ txt(c,'BECAUSE',540,210,210,{k:pop(q.t-.02,.16),rot:-.03}); txt(c,'I SAID SO.',540,420,190,{k:pop(q.on('z2:7')-.02,.16),rot:-.02}); }}),(c,q)=>{ oma(c,{x:960,y:1090,s:1.38,dir:.05,look:[0,.05],mouth:'flat',brow:.6,lo:0,L:[-60,-190],R:[60,-190],talk:1}); });
sfx('tusch','z2:6',.5);
// ================================================================ z3  durch den Wald
sh('z3',WW({tr:['x',.3],cam:[960,440,1.40,960,560,1.02],ease:'o'}),(c,q)=>{ const t=q.t; lauer(c,[[716,560,.85],[1204,540,.85],[790,620,.55],[1136,610,.55]].slice(0,floor(C((t-.3)/1.2)*4.99)),960); nebel(c,760,.22,6,'170,220,240'); du(c,{x:960,y:L(716,770,t/2.4),s:L(.36,.44,t/2.4),geh:t*7.5,mouth:'o'}); if(t>.2) K.note(c,1030+t*18,560-t*30,.62,'#fff2c0'); });
sfx('eule','z3+.2',.5); bed('nacht','z3','d9>0',.6); sfx('glocke_uhr','z3+.05',.4);
sh('z3:7',WW({cam:[960,560,1.0,960,580,1.10]}),(c,q)=>{ const t=q.t; versteck(c,'troll',1300,880,.56,{lx:-1}); versteck(c,'wolf',676,900,.72,{lx:1}); hinter(c,'waldweg','l2','r2'); du(c,{x:960,y:1040,s:1.16,geh:t*7,mouth:'o',eye:'happy',holdL:c=>tasche(c,0,196,.56,{schatten:0})}); K.note(c,1060+sin(t*3)*8,470-(t*90)%170,.95,'#fff2c0'); K.note(c,1120,520-(t*90+80)%170,.8,'#ffd23f'); nebel(c,1020,.2,6,'170,220,240'); });
bed('schritte_gras','z3:7','z3>0',.5); sfx('pfeifen','z3:7',.45);
// ================================================================ d  Kappa am Fluss
sh('d1',UF({tr:['page',.4],cam:[960,560,1.0,960,570,1.08],ease:'s'}),(c,q)=>{ const g=q.on('d1:3'), k=easeOut(C(g/.9)); c.save(); c.beginPath(); c.rect(-20,-20,1960,868); c.clip(); kappa(c,{x:1096,y:L(1380,1020,k),s:1.1,wasser:.8,look:[-.6,.1],dir:-.3,mouth:'flat',L:[-104,-232],R:[104,-232],shadow:0}); c.restore(); for(const s of [-1,1]) if(k>.1) mit(c,1096+s*118,838,1,0,c=>{ for(let i=-1;i<2;i++) ink(c,oval(i*18,0,11,24,i*.3,.4,8101+i),'#6fbf5a',{lw:5}); }); platsch(c,1096,840,g,1.3); du(c,{x:796,y:1030,s:.96,dir:.3,look:[.6,0],mouth:g>.4?'o':'smile',eye:g>.4?'wide':'dot',holdL:c=>tasche(c,0,118,.6,{schatten:0,gurke:1})}); });
bed('fluss','d1','e1',.55); sfx('platsch','d1:4',.7); sfx('streich_leise','d1:3',.4); bed('tropfen_bett','d1:5','d1:20',.5);
sh('d1:9-.03',UF({tr:['x',.12],cam:[960,560,1.05,960,430,1.42],ease:'s',hud:(c,q)=>{ if(q.on('d1:20')>-.12) tag(c,'WATER',560,210,{k:pop(q.on('d1:20')+.12),fs:130,tx:545,ty:400}); }}),(c,q)=>{ kappa(c,{x:960,y:1060,s:1.42,wasser:.85+.05*sin(q.t*4),look:[0,q.on('d1:14')>0?-.8:.1],mouth:'flat',L:[-90,-220],R:[90,-220]}); for(let i=0;i<6;i++){ const k=(q.t*1.3+i/6)%1; dot(c,850+i*44,560+k*k*420,6*(1-k*.4),'rgba(150,225,255,.8)'); } });
sfx('plopp','d1:10',.4); sfx('ping','d1:18',.4);
sh('d3',UF({tr:['push',.16,1],cam:[960,560,1.0,960,580,1.08],hud:(c,q)=>REG(c,7,'IF SOMEBODY BOWS,\nBOW LOWER.',C((q.t-.02)/.2),{haken:C((q.on('d3:3')-.05)/.25)})}),(c,q)=>{ const a=.5*smooth(C((q.t+.1)/.3)), b=.98*smooth(C((q.on('d3:2')+.08)/.3)); kappa(c,{x:726,y:1000,s:.92,wasser:.74,look:[.5,.4],dir:.5,mouth:'o',lean:a,tilt:a*.55,schR:.1,L:[-30,-170],R:[50,-170],eye:'wide'}); du(c,{x:1210,y:1010,s:.88,dir:-.6,look:[-.4,.5],mouth:'smile',lean:-b,tilt:-b*.55,L:[-60,-150],R:[30,-180]}); });
sfx('schwung','d3:2',.5); sfx('ding','d3:3+.05',.5);
sh('d5-.10',{bg:'p_kappa',tr:['x',.10],cam:[960,470,1.30,960,545,1.02],ease:'o'},()=>{});
sfx('gluckern','d5:1',.8); sfx('platsch','d5:3',.6); bed('tropfen_bett','d5:5','d5:9',.6);
sh('d5:9',{bg:null,back:c=>flaeche(c,'#234a5c','#16303e'),tr:['push',.16,1],cam:[960,540,1.0,960,535,1.08]},(c,q)=>{ const g=q.on('d5:13'), v=1-smooth(C(g/.8)); txt(c,'POWER',960,130,120,{k:pop(q.t),rot:-.02}); schaleK(c,960,420,2.7,v,0); mit(c,950,630,.86,0,c=>{ ink(c,RR(-290,-85,560,170,26),'#2a2f3a',{lw:11}); ink(c,RR(272,-39,34,78,10),'#2a2f3a',{lw:9}); if(v>.03) ink(c,RR(-270,-65,520*v,130,14),v>.55?'#5fd06a':v>.25?'#ffd23f':'#ff5a4a',{lw:0,sh:.05}); if(v<.05&&(floor(q.t*5)%2)) txt(c,'0 %',-10,0,120,{col:'#ff5a4a'}); }); });
sfx('strom_aus','d5:13+.2',.7);
sh('d9',WW({tr:['push',.18,1],cam:[960,560,1.0,960,550,1.08]}),(c,q)=>{ versteck(c,'kappa',1262,900,.56,{lx:-1,p:{eye:'happy',mouth:'smile',brow:0},zit:0}); du(c,{x:930,y:1050,s:1.14,mouth:'smile',eye:'dot',look:[.2,-.7],tilt:.05,geh:q.t*6}); denk(c,960,250,470,330,c=>{ kappa(c,{x:0,y:150,s:.60,wasser:.9,mouth:'smile',eye:'happy',shadow:0}); herzen(c,0,-10,3); },{x:1010,k:pop(q.on('d9:2')+.1)}); });
sfx('denkblase','d9:2',.4); sfx('ding','d9:6',.4);
// ================================================================ e  der huepfende Vampir
sh('e1',NE({tr:['page',.35],cam:[960,560,1.0,960,570,1.14],ease:'s'}),(c,q)=>{ const u=q.on('e1:3')*1.5; jiang(c,{x:960,y:L(800,880,C(q.t/2)),s:L(.52,.66,C(q.t/2)),hop:max(0,u),zettel:0,eye:'half',mouth:'flat'}); nebel(c,800,.55,9,'190,235,220'); nebel(c,1010,.35,7,'190,235,220'); });
bed('wind_leise','e1','z4',.5); for(let i=0;i<3;i++) sfx('huepf','e1:3+'+(i*.667+.42).toFixed(2),.6);
sh('e1:6-.03',NE({cam:[960,640,1.12,960,570,1.0],ease:'s'}),(c,q)=>{ jiang(c,{x:960,y:1010,s:1.38,hop:q.t*1.5,zettel:0,eye:'half',mouth:'flat'}); nebel(c,1030,.4,8,'190,235,220'); });
for(let i=0;i<4;i++) sfx('huepf','e1:6+'+(i*.667+.36).toFixed(2),.75);
sh('e1:14-.03',RO({tr:['x',.14],cam:[960,560,1.0,960,550,1.08],hud:(c,q)=>stamp(c,'JIANGSHI',540,230,C((q.on('e1:17')+.1)/.22),{fs:150,col:'#2a3a7a',rot:-.08})}),(c,q)=>{ K.rays(c,960,560,18,'rgba(255,210,90,.18)',q.T*.2); jiang(c,{x:960,y:1040,s:1.40,hop:q.t*1.5,zettel:0,eye:'half',mouth:'teeth'}); });
sfx('gong_gross','e1:14',.5); sfx('stempel','e1:17-.05',.6);
sh('e1:20-.03',NE({cam:[960,520,1.16,960,500,1.30]}),(c,q)=>{ jiang(c,{x:960,y:1080,s:1.50,hop:0,zettel:0,eye:'closed',mouth:'flat',tilt:sin(q.t*5)*.08,dir:sin(q.t*3)*.5}); txt(c,'?',1130,240,150,{k:pop(q.on('e1:22')),rot:.1,col:'#fff6df'}); });
sfx('ping_traurig','e1:22',.3);
sh('e1:24-.03',NE({cam:[960,570,1.0,960,560,1.08]}),(c,q)=>{ const g=q.on('e1:27'); jiang(c,{x:1140,y:990,s:1.06,hop:0,zettel:0,eye:'closed',mouth:'flat',dir:-.6,tilt:-.1+sin(q.T*16)*.02}); du(c,{x:792,y:1050,s:1.02,dir:.3,look:[.6,0],mouth:'open'}); for(let i=0;i<5;i++){ const k=((q.t*.6+i/5)%1); c.save(); c.globalAlpha=(1-k)*.9*C(g*3+.3); const X=846+k*220, Yy=620-k*30, S=.62; ink(c,curve([[X-40*S,Yy-20*S],[X,Yy-50*S],[X+60*S,Yy-10*S],[X+20*S,Yy+40*S],[X-36*S,Yy+30*S]],true,.9,3,8151+i),'#f4fffb',{lw:0,sh:0}); c.restore(); } if(g>0) for(let i=0;i<3;i++) line(c,1064-i*14,560+i*30,1030-i*14,554+i*34,6,'rgba(255,255,255,.85)'); });
sfx('einatmen','e1:29',.5); bed('atem_leise','e1:24','e1>.2',.4);
sh('e6',NE({tr:['push',.16,1],cam:[960,480,1.12,960,430,1.36],ease:'s'}),(c,q)=>{ const g=q.on('e6:4'), k=smooth(C((g+.35)/.35)); jiang(c,{x:960,y:1060,s:1.5,hop:0,zettel:g>0?1:0,eye:'wide',mouth:'o',look:[0,-.7]}); const S=1.5, hy=1060-(318+8+.98*90)*S; if(g<.5) armW(c,'kidr',L(780,950,k)-max(0,g)*300,L(700,hy+10,k),1.9,[300,1260]); if(g<=0) zettelK(c,L(780,960,k),L(690,hy-40,k),1.5,.1,{w:74,h:72,fs:14.6}); if(g>0&&g<.4) K.lines(c,960,hy-40,110,170,12,`rgba(255,246,190,${1-g/.4})`,8); });
sfx('kleb','e6:4',.9); sfx('impact_gold','e6:4+.05',.4);
sh('e7-.05',{bg:'p_vampir',capY:930,tr:['x',.12],cam:[960,400,1.5,960,545,1.02],ease:'o'},()=>{});
sfx('strom_aus','e7:1',.5); sfx('stille_plopp','e7:1',.5);
sh('e7:2-.03',RO({tr:['push',.16,1],cam:[960,560,1.0,960,560,1.07]}),(c,q)=>{ K.rays(c,820,500,18,'rgba(255,210,90,.16)',q.T*.2); jiang(c,{x:826,y:1000,s:1.12,hop:0,zettel:0,spruch:1,eye:'half',mouth:'flat',noblink:1}); F(c,'oc',{x:1130,y:1030,s:.98,dir:-.4,look:[-.7,-.1],mouth:'smile',eye:q.on('e7:6')>0?'happy':'dot',R:[70,-250],L:[-120,-330]}); if(q.on('e7:8')>-.1) mit(c,1130,300,pop(q.on('e7:8')+.1),0,c=>K.tick(c,0,0,2.0,'#7be05a')); });
sfx('gong_klein','e7:2',.5); sfx('ding','e7:8',.4);
sh('e7:10-.03',RO({cam:[960,500,1.0,960,500,1.10]}),(c,q)=>{ const g=q.on('e7:16'); K.rays(c,960,450,20,`rgba(255,226,120,${.16+.14*C(g*2)})`,q.T*.5); zettelK(c,960,150,4.5,-.02+sin(q.t*3)*.01,{zauber:1}); for(let i=0;i<7;i++){ const a=i*.9+q.t*1.4; stern(c,960+cos(a)*236,440+sin(a)*330,18+6*sin(q.t*7+i),'#ffe27a'); } });
sfx('glanz','e7:16',.6); sfx('glanz_tief','e7:14',.4);
sh('e8',NE({tr:['push',.16,-1],cam:[960,520,1.10,960,400,1.62],ease:'s'}),(c,q)=>{ jiang(c,{x:960,y:1060,s:1.5,hop:0,zettel:0,eye:'dot',mouth:'flat',look:[0,-.8],brow:-.5}); zettelK(c,960,1060-(318+8+.98*90)*1.5-66,2.5,.05,{w:84,h:76,fs:13.2,t:'IF FOUND\nPLEASE RETURN\nTO ROSE'}); });
sfx('ping','e8:1',.4); sfx('ping_traurig','e8:7',.35);
// ================================================================ z4  Zwei weg, fuenf uebrig
sh('z4',WW({tr:['push',.18,1],cam:[960,560,1.0,960,560,1.06],hud:(c,q)=>sieben(c,540,330,1.03,2,q.t*2.2,{unbekannt:1})}),(c,q)=>{ lauer(c,[[716,640,.95],[1204,620,.95],[790,500,.6],[1140,480,.6],[960,560,.5]],960); nebel(c,780,.22,6,'170,220,240'); du(c,{x:960,y:1050,s:1.10,geh:q.t*7,mouth:'o',eye:'happy',holdL:c=>tasche(c,0,196,.56,{schatten:0})}); nebel(c,1020,.2,6,'170,220,240'); });
sfx('ding','z4:1',.6); sfx('streich_gruselig','z4:2',.4); bed('schritte_gras','z4','z4:5',.45);
sh('z4:5',WW({bgs:['film_wald'],tr:['push',.16,1],cam:[960,540,1.04,960,540,1.08],back:c=>shade(c,.5,'8,10,34'),hud:(c,q)=>A.ende(c,q.t,q.on('z4:9'),'film_wald',{zeit:'15:47'})}),()=>{});
sfx('karte_ende','z4:5',.7); sfx('tippen','z4:9',.7);
