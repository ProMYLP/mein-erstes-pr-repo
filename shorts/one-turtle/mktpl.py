s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as OP from './oprops.js';\nimport * as UP from './uprops.js';\nimport * as TP from './tprops.js';\nimport { sign } from './world.js';")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const SX=1500,BX=1900,KX=2300,GX=2700;
  setSeg(1); set('str',TP.haupt({house,tree,lampP,bush,sign}),SX,0,0); set('kar',TP.karte({house,tree}),KX,0,0); setSeg(3); set('bea',TP.strand(),BX,0,0); { const e=PP.erde(); set('glb',e,GX,0,0,0); e.userData.K.add(e.userData.sp=TP.spur()); }
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo, Papa (heute und mit sieben), Buergermeister, Baecker, Chad, Kinder, Lehrerin, Brautpaar, Fahrer
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor(MI));
  const DB={seed:9,skin:0xf2b98e,hair:'messy',hairC:HC,scale:1.1,shirt:0x3f9a62,dec:'plaid',pants:0x3a5a8c,shoes:0x7a4a2e,must:0x5d3718};
  const da=add(actor(DB)), kd=add(actor({seed:9,skin:0xf2b98e,hair:'messy',hairC:HC,browC:HC,scale:.64,head:1.20,shirt:0xffe6a8,sleeve:0xf2b98e,dec:'stripes',decC:'#e2703a',pants:0xe2453c,shoes:0xf2b98e,freckles:1}));
  const bm=add(actor({seed:12,skin:0xf0bd96,shirt:0x22263a,dec:'mayor',pants:0x22263a,hat:'top',hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.1}));
  const ba=add(actor({seed:73,skin:0xf3bf94,hair:'short',hairC:0x5a2f1a,must:0x5a2f1a,scale:1.12,shirt:0xffffff,sleeve:0xf3bf94,dec:'apron',pants:0x4a5a78,hat:'chef',shoes:0x3a2a20}));
  const ch=add(actor({seed:91,skin:0xf6c9a4,hairC:0xf2cb52,browC:0xc79a34,scale:1.0,shirt:0x2b2f4a,sleeve:0x2b2f4a,dec:'bolt',decC:'#ffd23e',pants:0x1d2233,shoes:0xffd23e,hair:'short'}));
  const le=add(actor({seed:74,skin:0x8d5a3a,hairC:0x2a1a14,glasses:0x22283a,lash:1,scale:1.06,shirt:0x8a5ac8,sleeve:0x8a5ac8,dec:'pearls',skirt:0x5a3f8a,hair:'bun',shoes:0x3a2a50}));
  const li=add(actor({seed:53,skin:0xffd9b8,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.80,head:1.08,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e})), to=add(actor({seed:62,skin:0xf3bf94,hair:'spiky',hairC:0xd9a441,scale:.84,shirt:0x2f9e5b,dec:'stripes',decC:'#ffffff',pants:0x34508c,shoes:0xffffff})), ki=add(actor({seed:65,skin:0x8d5a3a,shirt:0xffcf33,sleeve:0xffcf33,dec:'bolt',decC:'#e2303c',pants:0x3a4a66,shoes:0xe2303c,hair:'short',hairC:0x1c1410,glasses:0x2f6fd0,scale:.82}));
  const br=add(actor({seed:71,skin:0xffd9b8,shirt:0xffffff,sleeve:0xffffff,dec:'pearls',skirt:0xffffff,hair:'bob',hairC:0x9a4f2a,lash:1,shoes:0xffffff,scale:1.02})), gr=add(actor({seed:78,skin:0xc98a5c,shirt:0x22263a,sleeve:0x22263a,dec:'suit',pants:0x22263a,shoes:0x101218,hair:'short',hairC:0x1c1410,scale:1.10}));
  const tr=add(actor({seed:44,skin:0xf3bf94,shirt:0xf2b134,dec:'plain',pants:0x5b4a3a,hat:'cap',hatC:0x2f9e5b,hair:'short',hairC:0x5a3a22,must:0x5a3a22,scale:1.14}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  const stopp=(sk)=>()=>{ const q=mat(sk,{roughness:.85}), g=grp(at(rbox(.46,.42,.19,q,.08),0,0,0),at(rbox(.44,.30,.30,q,.08),0,-.24,-.03)); for(let i=0;i<4;i++) g.add(at(rbox(.105,.36-[.05,0,.01,.08][i],.15,q,.05),-.172+i*.115,.34-[.02,0,.005,.04][i],0)); const d=rbox(.13,.32,.15,q,.05); d.position.set(-.28,.06,.02); d.rotation.z=.62; g.add(d); return bake(g); };
  for(const [n,f] of Object.entries({kr:()=>TP.kroete(),kb:()=>TP.kroete({kopf:1.35,sd:.4}),stau:()=>TP.stau(96),men:()=>TP.menge(110),mini:()=>TP.minis(104),ei:()=>TP.eier(104),sofa:()=>TP.sofa(),nam:()=>TP.nschild(),sth:stopp(0xf2b98e),stm:stopp(0xf6c39a),stk:stopp(0xf2b98e),pho:TP.foto,mo0:TP.moewe,mo1:TP.moewe,mo2:TP.moewe,wis:TP.wischer,coc:TP.cockpit,ente:()=>PP.ente(1),zae:TP.zaehler,las:PP.laster,gold:()=>SP.auto(0xf2b53a),rot:()=>SP.auto(0xe8392f),bla:()=>SP.auto(0x2f7fe0),knopf:HP.knopfP,ban:()=>PP.banner(['JUST MARRIED','(STILL STUCK)'],4.4,1.5,'#ffffff','#e2336f',3.7),schl:YP.schleier,str2:YP.strauss,konf:()=>YP.konfetti(150),sNT:()=>{ const g=grp(at(cyl_(.10,.10,2.6,0x8a5632),0,1.3,0)); const q=sign('NEXT TOWN',4.4,1.15,'#1f7a4a'); q.position.y=2.9; g.add(q); return g; },kap:DP.polizei,buch:()=>XP.book('SEA','TURTLES','Vol. 1','#1f6f8a'),tas:()=>PP.tasse(0xffffff,0),brot:()=>RP.brot(),brot2:()=>RP.brot(),bril:NP.sonnenbrille,fah:()=>{ const g=grp(at(cyl_(.03,.03,1.5,0xb98a52),0,.75,0)); const q=TP.pappe(['104'],1.0,.62,'#ffffff','#e0302a'); q.position.set(.52,1.22,.02); g.add(q); return g; },schau:()=>{ const g=grp(at(cyl_(.05,.05,1.5,0xb98a52),0,.75,0)); const q=TP.pappe(['DO NOT','DIG!'],1.7,1.1,'#ffd23e','#e0302a'); q.position.set(0,1.5,.04); g.add(q); return g; },stirn:()=>grp(at(cyl_(.52,.52,.03,0x000000),0,0,0)),flam:()=>SP.guertel?SP.guertel():grp()})) pr(n,f());
  P.flam.visible=false; for(let i=0;i<7;i++){ const q=new THREE.Sprite(numMat(['HONK!','BEEP!','HOOONK','HONK!','TOOT!','BEEP BEEP','HONK!'][i],[['#fff6c9','#ffb01f'],['#ffd9d0','#ff4a3a'],['#ffffff','#ff8a2a']][i%3])); q.renderOrder=6; pr('ho'+i,q); }
""")
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ einst:[[0,'#5fa0e8'],[.42,'#a8d4f4'],[.62,'#ffe9c0'],[1,'#fff4dc']], spaet:[[0,'#3a4fb8'],[.40,'#c87aa8'],[.62,'#ffb070'],[1,'#ffe0a8']], stern:[[0,'#070b2a'],[.42,'#141f5c'],[.60,'#2f3f8c'],[1,'#5a68b4']], frueh:[[0,'#3f7fd8'],[.40,'#9ac4f0'],[.60,'#ffd8b0'],[1,'#fff0d8']] });
Object.assign(EN,{ einst:{hc:0xfff4e4,hg:0xb8a888,hi:1.25,sc:0xffdfa8,si:3.0,f:1.5,fog:0xfbead0,cl:.55}, spaet:{hc:0xffd0c0,hg:0x8a7098,hi:1.15,sc:0xffb070,si:2.4,f:1.2,fog:0xe8a898,cl:.3}, stern:{hc:0xa8b8ff,hg:0x6a70b8,hi:1.30,sc:0xdfe8ff,si:1.75,f:1.05,fog:0x2f3f8c,cl:.1}, frueh:{hc:0xf4f0ff,hg:0xb0a088,hi:1.25,sc:0xffd8a8,si:2.9,f:1.45,fog:0xf6e2d0,cl:.5} });
const KY=['hi','si','f','cl']""")
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
  // etwas fest vor die Kamera setzen
  const onCam=(n,x,y,z,s=1,rx=0,ry=0,rz=0)=>{ const o=P[n]; o.visible=true; cam.updateMatrixWorld(); o.position.set(x,y,z).applyMatrix4(cam.matrixWorld); o.quaternion.copy(cam.quaternion).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(s); return o; };
""")
rep("a.J.head.visible=true;","a.J.head.visible=true; a.J.handL.visible=a.J.handR.visible=true;")
open('story.tpl.js','w').write(s); print(len(s))
