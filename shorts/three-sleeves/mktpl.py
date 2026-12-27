s=open('../npc/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("import * as NP from './nprops.js';","import * as NP from './nprops.js';\nimport * as OP from './oprops.js';")
rep("import { buildRooms } from './rooms.js';","import { buildRooms } from './xrooms.js';\nimport { makeSnow } from './kit.js';")
# Stimmungen: Wintertag, Sturm, Sturmabend, danach
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ wtag:[[0,'#2f7fe0'],[.42,'#74bdf2'],[.66,'#cfeafb'],[1,'#f2f9fd']], wgold:[[0,'#5a7fe0'],[.40,'#ffb9a4'],[.62,'#ffdca4'],[1,'#fff2d6']], blizz:[[0,'#7d93bb'],[.42,'#94a9cc'],[.62,'#a3b7d5'],[1,'#b9c9e0']], bnacht:[[0,'#1c2a55'],[.5,'#3d5488'],[1,'#7489b4']], wnacht:[[0,'#0a1440'],[.45,'#27408c'],[.75,'#5a72bc'],[1,'#93a6d8']] });
Object.assign(EN,{ wtag:{hc:0xe2eeff,hg:0xb4c0da,hi:1.0,sc:0xfff0d6,si:2.1,f:.75,fog:0xd4e8f8,cl:.5}, wgold:{hc:0xffe6d2,hg:0xb8a4b4,hi:1.0,sc:0xffc48a,si:2.3,f:.75,fog:0xffdcb8,cl:.5}, blizz:{hc:0xc4d4f0,hg:0x8c9cbc,hi:1.0,sc:0xd4e0ff,si:.9,f:.75,fog:0x9fb3d2,cl:.1}, bnacht:{hc:0x9db4ec,hg:0x5c6c9c,hi:1.0,sc:0xb9ccff,si:.9,f:.65,fog:0x5a6fa2,cl:.05}, wnacht:{hc:0x9ab0f2,hg:0x56649c,hi:1.05,sc:0xc4d4ff,si:1.2,f:.70,fog:0x4a62a8,cl:.05}, stube:{hc:0xffe2c4,hg:0x9a6a58,hi:.95,sc:0xffd8a4,si:1.7,f:.85,fog:0xffe2c4,cl:0}, praxis:{hc:0xffffff,hg:0xc8dcd8,hi:1.0,sc:0xffffff,si:1.8,f:1.0,fog:0xdff2ee,cl:0} }); HI.stube=[[0,'#5a3a4a'],[1,'#8a5a50']]; HI.praxis=[[0,'#bfe4db'],[1,'#e8f8f4']];
const KY=['hi','si','f','cl']""")
cut("  set('mond',NP.mondland(),0,0,0);","  const cam=new THREE","""  const LX=300,DX=400,ZX=500,SX=600; const RR=buildRooms(toLam); RR.sets.liv.position.set(0,0,0); const liv=new THREE.Group(); { const hs=RR.sc.children.filter(o=>o.userData.hand==='liv'); liv.add(RR.sets.liv,RR.fireG,...hs); } RR.sets.liv.visible=true; RR.livWin('morn'); set('liv',liv,LX,0,0); set('zahn',MP.zahn(),DX,0,0); set('zi',FP.raum(0),ZX,0,0); set('spie',FP.spiegel(),SX,0,0);
  const ST=stars(420,5); ST.scale.setScalar(3.6); ST.material.size=4.2; ST.visible=false; out.add(ST);
  // Schnee (zwei Lagen), Sturm, Fenster und Lichterketten
  const snow=makeSnow(620,[1,1,1],7,.16), snow2=makeSnow(120,[1,1,1],9,.3), WI=OP.wind(300); out.add(snow,snow2,WI); const PN=w.W.userData.panes, BL=w.W.userData.bulbs, rq=rng(77), PR_=PN.userData.p.map(()=>rq()), BR_=BL.userData.p.map(()=>rq()); const wm=[0xffc65e,0xffd684,0xffb648].map(h=>new THREE.Color(h)), gK=new THREE.Color(0x1a2760), gT=new THREE.Color(0x7f9cd0), tc=new THREE.Color(); let LK='';
  const lichter=(f,b,nacht)=>{ const ha=PN.userData.halo.geometry.attributes.color, key=f+'|'+nacht; if(LK!==key){ LK=key; PN.userData.p.forEach((p,i)=>{ const q=clamp(f*1.3-PR_[i]*.3); tc.copy(nacht?gK:gT).lerp(wm[i%3],q); PN.setColorAt(i,tc); tc.copy(wm[i%3]).multiplyScalar(q*(nacht?1:.25)); ha.setXYZ(i,tc.r,tc.g,tc.b); }); PN.instanceColor.needsUpdate=true; ha.needsUpdate=true; } const hb=BL.userData.halo.geometry.attributes.color; BL.userData.p.forEach((p,i)=>{ const k=b*(.62+.38*S_(t*5+BR_[i]*40)); tc.copy(BL.userData.col[i]).multiplyScalar(.25+.75*k); BL.setColorAt(i,tc); tc.copy(BL.userData.col[i]).multiplyScalar(k); hb.setXYZ(i,tc.r,tc.g,tc.b); }); BL.instanceColor.needsUpdate=true; hb.needsUpdate=true; };
  const flocken=(k,st)=>{ snow.visible=snow2.visible=k>0; WI.visible=st>0; const d=Math.max(2,cam.position.distanceTo(V)); if(k>0){ const z=clamp(d*1.25,9,110); snow.scale.set(z*1.1,z,z*1.1); snow.position.set(lerp(cam.position.x,V.x,.45),lerp(cam.position.y,V.y,.5)-z*.5,lerp(cam.position.z,V.z,.45)); snow.material.size=.02*z*k; snow2.scale.set(7,8,5); snow2.position.set(lerp(cam.position.x,V.x,4.5/d),lerp(cam.position.y,V.y,4.5/d)-4,lerp(cam.position.z,V.z,4.5/d)); snow2.material.size=.075*k; const v=1+st*2.2; snow.userData.update(t*v); snow2.userData.update(t*2.2*v); } if(st>0){ WI.position.set(lerp(cam.position.x,V.x,.55),lerp(cam.position.y,V.y,.55)-5,lerp(cam.position.z,V.z,.55)); WI.rotation.set(0,Math.atan2(cam.position.x-V.x,cam.position.z-V.z),0); WI.material.opacity=.28+.45*st; WI.userData.live(t,{v:10+15*st,w:clamp(d*1.5,10,30),h:11,d:clamp(d*1.1,6,20),dir:O.wdir??-1}); } };
""")
cut("  // ---- der NPC (auch ohne Hose","  // ---------- Requisiten ----------","""  // ---- Milo (ohne und mit Pullover), Oma (warm, vereist, im gemeinsamen Pullover) und die Stadt
  const {ROT,CREME,BLAU,GELB,TUERK,GRUEN,ROSA,LILA}=OP;
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor(MI)), mp=OP.anzieh(add(actor(MI)),{bild:'drei',drei:1});
  const spg=new THREE.Group(); spg.position.set(SX,0,0); spg.scale.z=-1; cast.add(spg); const mr=OP.anzieh(actor(MI),{bild:'drei',drei:1}); X.push(mr); spg.add(mr.g);
  const OM={seed:56,skin:0xf5c8a6,shirt:0x8a6fc0,sleeve:0x8a6fc0,dec:'pearls',skirt:0x6a4fa0,hair:'bun',hairC:0xeeeef4,browC:0xb8b8c4,glasses:0x22283a,old:1,lash:1,shoes:0xe2303c,scale:.98};
  const om=add(actor(OM)), ok=OP.vereist(add(actor({...OM,skin:0xb4d0f0,hand:0xb4d0f0}))), op=OP.anzieh(add(actor({...OM,seed:3})),{}); op.pu.an({T:0,R:0}); op.J.armR.visible=false; const oq=OP.anzieh(add(actor({...OM,seed:3,skin:0xb4d0f0,hand:0xb4d0f0})),{}); OP.vereist(oq); oq.pu.an({T:0,R:0}); oq.J.armR.visible=false;
  const g2=add(actor({...OM,seed:57,skin:0xc98a5c,shirt:0xe2574c,sleeve:0xe2574c,skirt:0xa83a40,hairC:0xd9d9e4,glasses:0xe2303c,scale:.96})), g3=add(actor({...OM,seed:58,skin:0xffd9b8,shirt:0x2fa87a,sleeve:0x2fa87a,skirt:0x1f7a58,hair:'bob',hairC:0xf4ecdc,glasses:0x2f6fd0,scale:.94}));
  const CO={seed:61,skin:0xc98a5c,shirt:0x2f6fd0,sleeve:0x2f6fd0,dec:'stripes',decC:'#ffffff',pants:0x2f6fd0,shoes:0xffffff,hair:'short',hairC:0x1d1418,hat:'cap',hatC:0xe2303c,must:0x1d1418,scale:1.14}; const co=add(actor(CO)); co.J.spine.add(OP.pfeife(),OP.handtuch());
  const LI={seed:53,skin:0xffd9b8,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e,hair:'pig',hairC:HC,lash:1,freckles:1,scale:.80,head:1.1}; const KL={w:1.24,h:1.18,d:.80};
  const li=OP.anzieh(add(actor(LI)),{c:ROSA,bild:'krone',...KL}); const goldz=(a)=>{ const z=at(rbox(.135,.125,.05,glow(0xffcf2a,.55),.03),.055,.225,.425); a.J.head.add(z); a.zahn=z; z.visible=false; return a; }; goldz(li);
  const BO={seed:44,skin:0x8d5a3a,shirt:0x2f5fb0,dec:'mail',pants:0x24386e,shoes:0x1f2430,hairC:0x1c1410,hat:'cap',hatC:0x2f5fb0,scale:1.08}; const bo=OP.anzieh(add(actor(BO)),{c:BLAU,c2:GELB,bild:'run',...KL}); { const q=OP.tasche(); q.position.set(.78,.10,.10); bo.J.spine.add(q); }
  const TO={seed:62,skin:0xf3bf94,shirt:0x2f9e5b,dec:'plain',pants:0x34508c,shoes:0xffffff,hair:'spiky',hairC:0xd9a441,scale:.90}; const to=OP.anzieh(add(actor(TO)),{c:GRUEN,bild:'schirm',...KL});
  const bm=OP.anzieh(add(actor({seed:12,skin:0xf0bd96,shirt:0x22263a,dec:'mayor',pants:0x22263a,hat:'top',hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.1})),{c:LILA,bild:'stern',...KL});
  const bn=OP.anzieh(add(actor({seed:12,skin:0xf0bd96,shirt:0x22263a,dec:'mayor',pants:0x22263a,hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.1})),{c:LILA,bild:'stern',...KL});
  const za=add(actor({seed:63,skin:0xe5a577,shirt:0xffffff,sleeve:0xffffff,dec:'plain',pants:0x9fd8f0,shoes:0xffffff,hair:'bun',hairC:0x3a2018,lash:1,glasses:0x22283a,scale:1.06}));
  const ba=OP.anzieh(add(actor({seed:64,skin:0xf6c39a,shirt:0x19a9a0,pants:0x3a4a66,shoes:0x5a3a2a,hair:'short',hairC:0x5a2f1a,must:0x5a2f1a,scale:1.06})),{c:TUERK,bild:'banane',...KL});
  const mu=add(actor({seed:54,skin:0xffd3ae,shirt:0x2fa87a,dec:'apron',skirt:0x34508c,hair:'side',hairC:HC,lash:1,shoes:0xe2303c,scale:1.08}));
  // Schluss: alle in einem Pullover mit elf Aermeln (Oma: nur ein Arm drin)
  const LG={c:TUERK,bild:'seite',seite:'seite',w:1.66,h:1.26,d:1.62}; const F=[[MI,'wal'],[LI],[TO],[BO],[CO],[OM]].map(([q,b],i)=>OP.anzieh(add(actor({...q,seed:3})),{...LG,...(b?{bild:b}:{})})); goldz(F[1]); F[1].zahn.visible=true; F[5].pu.an({R:0}); F[5].J.head.add(OP.taucher());
""")
cut("  pr('dra',DP.drache()); pr('hu',NP.huhn(1));","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({pul:()=>OP.pulli(),lang:OP.lang,dop:OP.doppel,box:()=>OP.boxh(),box2:()=>OP.boxh(),box3:()=>OP.boxh(),ring_:()=>OP.ring(),halt:OP.halte,fs:OP.fallschirm,kn0:()=>OP.knaeuel(),kn1:()=>OP.knaeuel(TUERK),kn2:()=>OP.knaeuel(GELB),na0:PP.nadeln,na1:PP.nadeln,na2:PP.nadeln,ente:()=>PP.ente(1),muetze:()=>GP.pomhat(0xffcf33),ban:OP.bananeP,bank:bench,bank2:bench,mega:LP.megafon,thron:OP.thron,krone:OP.krone,gew:()=>OP.gewicht(),helm:HP.bauhelm,kis0:MP.kissen,kis1:MP.kissen,stern:OP.stern,tier:()=>snowman(0x35a860,1),haken:OP.garderobe,sbt:()=>OP.schildP([['SUBSCRIBE',.36,150,'#ffffff'],['2 ARMS OR LESS',.76,84,'#ffe27a']]),fern:OP.fernglas,keks:()=>GP.cookie(1),lat:lampP,wal:OP.walfisch,zyl:OP.zylinder,tauch:OP.taucher})) pr(n,f());
  for(const n of ['seil0','seil1']) pr(n,PR.cyl(.04,.04,1,mat(0xe8d6ac,{roughness:1}),6));
  for(let i=0;i<6;i++) pr('co'+i,GP.cookie(1)); for(let i=0;i<8;i++) pr('br'+i,OP.brief()); for(let i=0;i<5;i++) pr('sf'+i,OP.flocke()); for(let i=0;i<8;i++){ const o=sph(1,mat(0xf4f8ff,{roughness:.95}),20); pr('we'+i,o); } for(const [n,f] of Object.entries(HP.HUNDE)) if(['bulle','dackel','husky','chi','dalma'].includes(n)) pr('d_'+n,f());
""")
cut("  // Drache, Huhn: Platz + Bewegung","  // Arm zeigt auf einen Punkt","""  // Hund: q = Bewegung, siehe tier().live
  const hund=(n,o={},q={})=>{ const g=prop('d_'+n,o.x??0,o.y??0,o.z??0,0,o.s??1); g.rotation.order='YXZ'; g.rotation.set(o.rx??0,o.ry??0,o.rz??0); g.userData.live(t,q); return g; };
  // dritter Aermel: haengt und schlenkert.  o.d=[x,z,ex,ez] feste Haltung
  const haeng=(J,k=1,d=[.02,.20,0,.10])=>{ if(!J.arm3) return; J.arm3.rotation.set(d[0]+.05*S_(t*3.1)*k,0,d[1]+.07*S_(t*2.6+1)*k); J.elb3.rotation.set(d[2]+.05*S_(t*3.7)*k,0,d[3]+.10*S_(t*3.3+.5)*k); };
  const Mi=(o={})=>{ mp.pu.an({}); mp.J.armL.visible=mp.J.armR.visible=true; const J=use(mp,o); haeng(J,o.hk??1,o.d); return J; };
  // Handschuh, Ente, Kekse im dritten Aermel
  const inA=(a,n,y=-.02,k=1,rx=0,ry=0,rz=0,x=0,z=0)=>onJ(a,'hand3',n,x,y,z,k,rx,ry,rz);
  // zwei Leute in einem Pullover.  o: x,y,z,ry,pose,k ; mm/om Stimmung Milo/Oma ; ml/ol Blick ; mt/ot spricht ; am/ao Arme
  const DD=.60; const Zwei=(o={})=>{ const c=C_(o.ry??0), s=S_(o.ry??0); mp.pu.an({T:0,D:0}); const q={x:o.x??0,z:o.z??0,y:o.y??0,ry:o.ry??0,pose:o.pose,k:o.k,nob:o.nob,fg:o.fg,s:o.s}; const Jm=use(mp,{...q,x:q.x-DD*c,z:q.z+DD*s,mood:o.mm??'happy',look:o.ml,talk:o.mt,nb:o.mnb,hx:o.mhx,hy:o.mhy,hz:o.mhz,arm:o.am}); const G=o.kalt!=null?oq:op; if(o.kalt!=null) oq.eis.an(o.kalt); const Jo=use(G,{...q,x:q.x+DD*c,z:q.z-DD*s,mood:o.om??'kind',look:o.ol,talk:o.ot,nb:o.onb,hx:o.ohx,hy:o.ohy,hz:o.ohz,arm:o.ao}); const g=onJ(mp,'spine','dop',DD/.94,1.12,0,1/.94*(o.dk??1)); if(o.fg) O.fg.push(g); if(o.dsx) g.scale.x*=o.dsx; if(o.box!==0){ const b=onJ(G,'handL','box',0,.16,0,1.0); if(o.fg) O.fg.push(b); } return [Jm,Jo,g]; };
  // Ente steckt im dritten Aermel; der Aermel als Windsack im Sturm
  const du=(o={})=>{ mp.g.updateMatrixWorld(true); const g=inA(mp,'ente',o.y??-.10,o.k??1.02,PI-.95+(o.rx??0),o.ry??0,0); g.rotateZ(.10*S_(t*(o.v??7))); return g; };
  const sack=(k=1)=>[.10*S_(t*23)*k,1.36+.14*S_(t*17)*k,.10*S_(t*19)*k,.16+.22*S_(t*21+1)*k];
  // stricken wie ein Weltmeister
  const strick=(a,i,v=1)=>{ const J=a.J, w=S_(t*30*v+i*2), w2=C_(t*30*v+i*2); J.armL.rotation.set(-.72+.05*w,0,-.10); J.armR.rotation.set(-.72-.05*w,0,.10); J.elbL.rotation.set(-1.02+.16*w,0,-.62); J.elbR.rotation.set(-1.02-.16*w,0,.62); const g=onJ(a,'spine','na'+i,.02*w2,.42+.02*w,.94,.95,.10,0,.05*w); return g; };
  // Sturm: k Staerke
  const sturm=(k=1,o={})=>{ O.env=[o.env??'blizz']; O.fogN=o.n??5; O.fogF=o.f??46; O.sturm=k; O.wdir=1; O.schnee=o.sch??1.2; O.win=1; O.shk=(o.shk??.006)*k; };
  const seil=(n,a,b)=>{ const o=P[n], d=b.clone().sub(a); o.visible=true; o.position.copy(a).addScaledVector(d,.5); o.quaternion.setFromUnitVectors(V3(0,1,0),d.clone().normalize()); o.scale.set(1,d.length(),1); return o; };
  const O_={};
  // Schneehaufen um die Beine
  const wehe=(L)=>L.forEach(([x,y,z,a,b=.5,c=1],i)=>{ if(i<8){ const q=prop('we'+i,x,y,z,i); q.scale.set(a,a*b,a*c); } });
  const stube=(o={})=>{ O.set='liv'; O.env=['stube']; O.focus=[LX+(o.fx??0),o.fz??0]; O.rad=o.rad??8; O.sun=o.sun??[-6,9]; O.sh=o.sh??13; O.face=o.face??.45; O.feuer=o.feuer??1; };
""")
# Nachbarn der Regie: Winterlicht, Schnee, Stube
rep("O={fg:[],tags:[],inch:[],vl:[],nm:[],chat:[],env:['tag']};","O={fg:[],tags:[],inch:[],vl:[],nm:[],chat:[],env:['wtag']}; ")
rep("setEnv(...O.env);","""setEnv(...O.env); { const aus=!O.set||O.set==='W', nn=['wnacht','bnacht'].includes(O.env[0]), sp=nn||O.env[0]==='blizz'; if(aus){ lichter(O.win??(sp?1:.35),O.bulb??1,sp); w.xt.userData.lights.material.opacity=.7+.25*S_(t*6); flocken(O.schnee??1,O.sturm??0); } else { snow.visible=snow2.visible=WI.visible=false; if(O.set==='liv'){ RR.fire(t,O.feuer??1); if(!pl.intensity&&(O.feuer??1)>0) lightAt(V3(LX,2.0,-2.9),(O.feuer??1)*(30+6*S_(t*17)+5*S_(t*29+1)),0xff9a4a); } } }""")
rep("Object.values(SETS).forEach(o=>o.visible=false); pl.intensity=0;","Object.values(SETS).forEach(o=>o.visible=false); if(li.zahn) li.zahn.visible=false; pl.intensity=0;")
rep("for(const L of [O.tags,O.inch,O.vl,O.nm])","if(O.zl) O.zl.forEach(q=>{ const v=cV.set(q[0],q[1],q[2]), d=v.distanceTo(cam.position); v.project(cam); q[5]=(v.x*.5+.5)*1080; q[6]=(-v.y*.5+.5)*1920; q[7]=960/(Math.tan(cam.fov*Math.PI/360)*d); }); for(const L of [O.tags,O.inch,O.vl,O.nm])")
s=s.replace("import { buildWorld,bench,lampP,house,tree,bush } from './world.js';","import { buildWorld,bench,lampP,house,tree,bush,snowman } from './world.js';")
open('story.tpl.js','w').write(s); print(len(s))
