s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as UP from './uprops.js';\nimport * as ADP from './adprops.js';\nimport * as ZP from './zprops.js';\nimport { sign } from './world.js';")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const KX=400,GX=1500;
  set('gas',ADP.gasse(),GX,0,0); set('kue',ADP.kuech(),KX,0,0);
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo, Opa (heute, nachts, vor 30 Jahren), Tommy mit sechs, Baecker, Frau vom Laden, Passantin, die anderen Opas, Umzug
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor(MI)), ms=add(actor({...MI,shirt:0x8fc0f0,sleeve:0x8fc0f0,dec:'pj',pants:0x8fc0f0,shoes:0xe2483c}));
  const OP={seed:31,skin:0xf0bd96,hair:'grey',hairC:0xf0f0f4,must:0xf0f0f4,old:1,hat:'flat',shirt:0xe0a02c,sleeve:0xe0a02c,dec:'cardigan',pants:0x4a5266,shoes:0x5a3a22,scale:1.06};
  const op=add(actor(OP)), on=add(actor({...OP,shirt:0xb4d0f0,sleeve:0xb4d0f0,dec:'pj',pants:0xb4d0f0,shoes:0xc4463c})), oj=add(actor({...OP,hair:'short',hairC:0x6b4a34,must:0x6b4a34,old:0}));
  const ty=add(actor({seed:73,skin:0xf3bf94,hair:'messy',hairC:0x5a2f1a,shirt:0x3f8fd8,sleeve:0xffffff,dec:'stripes',decC:'#ffffff',pants:0xc4463c,shoes:0xffffff,scale:.68,head:1.16}));
  const tk=add(actor({seed:73,skin:0xf3bf94,hair:'messy',hairC:0x5a2f1a,shirt:0x3f8fd8,sleeve:0xffffff,dec:'stripes',decC:'#ffffff',pants:0xc4463c,shoes:0xffffff,hat:'chef',scale:.68,head:1.16}));
  const ba=add(actor({seed:73,skin:0xf3bf94,hair:'short',hairC:0x5a2f1a,must:0x5a2f1a,scale:1.12,shirt:0xffffff,sleeve:0xf3bf94,dec:'apron',pants:0x4a5a78,hat:'chef',shoes:0x3a2a20}));
  const fr=add(actor({seed:33,skin:0xffd3ae,hair:'bun',hairC:0xb5512a,glasses:0x7a2f5a,lash:1,shirt:0xf078b0,sleeve:0xf078b0,dec:'apron',skirt:0x8a3a6a,shoes:0x5a2f4a,scale:1.05}));
  const ku=add(actor({seed:36,skin:0xc98a5c,hair:'afro',hairC:0x2a1a14,lash:1,shirt:0x2fa8a0,sleeve:0x2fa8a0,dec:'pearls',skirt:0xffd23e,shoes:0xe2303c,scale:1.04}));
  const g1=add(actor({seed:21,skin:0xf6c9a4,hair:'grey',hairC:0xffffff,must:0xffffff,old:1,glasses:0x22283a,shirt:0xe2483c,sleeve:0xffffff,dec:'vest',pants:0x3a4a66,shoes:0x3a2a20,scale:1.04})), g2=add(actor({seed:22,skin:0xd99a6a,hair:'grey',hairC:0xe8e8ec,beard:1,old:1,shirt:0x2f7fa8,dec:'plaid',pants:0x6a5038,shoes:0x3a2a20,scale:1.10})), g3=add(actor({seed:24,skin:0xffd9b8,hair:'grey',hairC:0xffffff,must:0xffffff,old:1,hat:'night',shirt:0xa890e8,sleeve:0xa890e8,dec:'pj',pants:0xa890e8,shoes:0x7a5ac0,scale:1.0})), g4=add(actor({seed:25,skin:0x8d5a3a,hair:'grey',hairC:0xf0f0f4,must:0xf0f0f4,old:1,shirt:0x3f9a62,sleeve:0x3f9a62,dec:'cardigan',pants:0x3a4a66,shoes:0x2a1a14,scale:1.06}));
  const li=add(actor({seed:53,skin:0xffd9b8,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.80,head:1.08,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e})), ki=add(actor({seed:65,skin:0x8d5a3a,shirt:0xffcf33,sleeve:0xffcf33,dec:'bolt',decC:'#e2303c',pants:0x3a4a66,shoes:0xe2303c,hair:'short',hairC:0x1c1410,glasses:0x2f6fd0,scale:.82}));
  const UM={shirt:0xe2303c,sleeve:0xe2303c,dec:'suit',pants:0xffffff,shoes:0x15161f,hat:'top'}; const u1=add(actor({...UM,seed:41,skin:0xf3bf94,hair:'short',hairC:0x5a3a22,must:0x5a3a22,scale:1.10})), u2=add(actor({...UM,seed:42,skin:0x8d5a3a,hair:'short',hairC:0x1c1410,scale:1.06}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries(HP.HUNDE)) if(['dackel','chi','pudel','gold'].includes(n)) pr('d_'+n,f());
  for(const [n,f] of Object.entries({sch0:()=>ADP.hals(['KNOWS','40 JOKES']),sch1:()=>ADP.hals(['GOOD','WITH DOGS']),sch2:()=>ADP.hals(['NAPS']),sch3:()=>ADP.hals(['SORRY']),sch4:()=>ADP.hals(['JUST','VISITING']),sch5:()=>ADP.hals(['MAKES','SOUP']),karte:ADP.karte,stmp:ADP.stempelh,bun:()=>ADP.brotg(),bun2:()=>ADP.brotg(),bunL:()=>ADP.brotg({leer:1}),neb:ADP.nebel,fl0:()=>ADP.lichtfleck(0),fl1:()=>ADP.lichtfleck(1),kart:ADP.karton,stnd:ADP.stand,ble0:()=>ADP.blech(4),ble1:()=>ADP.blech(4),
    te0:()=>ADP.teller(),te1:()=>ADP.teller(),te2:()=>ADP.teller(),te3:()=>ADP.teller(),te4:()=>ADP.teller(),te5:()=>ADP.teller(),te6:()=>ADP.teller(),te7:()=>ADP.teller(),milo:()=>ADP.faehnchen('MILO'),cha0:()=>ADP.stuhl(0xb8743c),cha1:()=>ADP.stuhl(0xc4583c),cha2:()=>ADP.stuhl(0x4f8fb0),cha3:()=>ADP.stuhl(0xb8743c),cha4:()=>ADP.stuhl(0xd9a441),cha5:()=>ADP.stuhl(0x5a9f6a),li0:()=>ADP.lichter(),li1:()=>ADP.lichter(),tafl:()=>ADP.tafelL(),
    trom:ADP.trommel,trop:ADP.trompete,ballo:ADP.ballon,wim0:()=>ADP.wimpel(),wim1:()=>ADP.wimpel(),wim2:()=>ADP.wimpel(),meh0:()=>ADP.mehl(),meh1:()=>ADP.mehl(),knopf:HP.knopfP,konf:()=>YP.konfetti(170),tisch:()=>PP.tisch(1.5,1.42),tasse:PP.tasse,tasse2:PP.tasse,lampe:XP.lantern,tasc:()=>AP.tasche(.60,.62,0xe8c890,.26),zett:()=>AP.brettR(),twand:ADP.tuerwand})) pr(n,f());
  for(let i=0;i<3;i++){ const q=new THREE.Sprite(numMat('Z',[['#ffffff','#a8c8ff']][0])); q.renderOrder=6; pr('zz'+i,q); } for(const [k,f] of [['1',['#ffffff','#a8d8ff']],['2',['#ffffff','#a8d8ff']],['3?',['#fff6c9','#ff9a1f']]]){ const q=new THREE.Sprite(numMat(k,f)); q.renderOrder=6; pr('nz'+k[0],q); } { const q=new THREE.Sprite(numMat('KNOCK',['#fff6c9','#ffb01f'])); q.renderOrder=6; pr('kn0',q); const r=new THREE.Sprite(numMat('KNOCK',['#fff6c9','#ffb01f'])); r.renderOrder=6; pr('kn1',r); }
""")
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ hoch:[[0,'#2a7be0'],[.45,'#62b4f4'],[.72,'#bfe4fa'],[1,'#e8f6ff']], stube:[[0,'#ffe2c4'],[1,'#fff2dc']], nachtw:[[0,'#1a2358'],[1,'#3a4a90']], abendg:[[0,'#5a78c8'],[.40,'#e8a088'],[.62,'#ffc878'],[1,'#ffe8b8']], einst:[[0,'#5fa0e8'],[.42,'#a8d4f4'],[.62,'#ffe9c0'],[1,'#fff4dc']], schale:[[0,'#ffe9c4'],[1,'#fff6e0']], spaet:[[0,'#3a4fb8'],[.40,'#c87aa8'],[.62,'#ffb070'],[1,'#ffe0a8']] });
Object.assign(EN,{ hoch:{hc:0xe0f0ff,hg:0xa8c0a0,hi:1.35,sc:0xfff0d2,si:2.9,f:1.6,fog:0xc8e6f8,cl:.6}, stube:{hc:0xfff2e0,hg:0xc8b0a0,hi:1.1,sc:0xffe8c8,si:2.0,f:1.25,fog:0xffe8d0,cl:0}, nachtw:{hc:0x93a6ff,hg:0x3a3f78,hi:.92,sc:0xc4d2ff,si:1.15,f:.72,fog:0x26306c,cl:0}, abendg:{hc:0xffd8b8,hg:0x9a8078,hi:1.12,sc:0xffb868,si:2.6,f:1.25,fog:0xf4c49a,cl:.4}, einst:{hc:0xfff4e4,hg:0xb8a888,hi:1.25,sc:0xffdfa8,si:3.0,f:1.5,fog:0xfbead0,cl:.55}, schale:{hc:0xfff4dc,hg:0xe0b880,hi:1.55,sc:0xfff0c8,si:1.7,f:1.1,fog:0xffe9c4,cl:0}, spaet:{hc:0xffd0c0,hg:0x8a7098,hi:1.15,sc:0xffb070,si:2.4,f:1.2,fog:0xe8a898,cl:.3} });
const KY=['hi','si','f','cl']""")
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
  const hund=(n,o={},q={})=>{ const g=prop('d_'+n,o.x??0,o.y??0,o.z??0,0,o.s??1); g.rotation.order='YXZ'; g.rotation.set(o.rx??0,o.ry??0,o.rz??0); g.userData.live(t,q); return g; };
  const onCam=(n,x,y,z,s=1,rx=0,ry=0,rz=0)=>{ const o=P[n]; o.visible=true; cam.updateMatrixWorld(); o.position.set(x,y,z).applyMatrix4(cam.matrixWorld); o.quaternion.copy(cam.quaternion).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(s); return o; };
""")
open('story.tpl.js','w').write(s); print(len(s))
