s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as UP from './uprops.js';\nimport * as ADP from './adprops.js';\nimport * as BP from './bprops.js';\nimport * as OP from './oprops.js';\nimport * as AU from './auprops.js';\nimport * as ZP from './zprops.js';\nimport { sign } from './world.js';")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const KX=400,WX=800,GX=1500;
  set('hof',AU.hof(),GX,0,0); set('kue',ADP.kuech(),KX,0,0); set('woh',LP.wohn(),WX,0,0);
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo, kleiner Bruder (4), Mama (Schuerze / Regenmantel), Papa
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor(MI));
  const LE={seed:57,skin:0xf6c39a,hair:'messy',hairC:0x9a6230,freckles:1,shirt:0xe2483c,sleeve:0xffffff,dec:'stripes',decC:'#ffffff',pants:0x2f6fd0,shoes:0xffd23e,scale:.62,head:1.20}; const le=add(actor(LE));
  const MA={seed:54,skin:0xffd3ae,shirt:0x2fa87a,dec:'apron',skirt:0x34508c,hair:'side',hairC:HC,lash:1,shoes:0xe2303c,scale:1.08}; const ma=add(actor(MA)), mc=add(actor({...MA,shirt:0xf0b43c,sleeve:0xf0b43c,dec:'coat',decC:'#d8942a'}));
  const da=add(actor({seed:9,skin:0xf2b98e,hair:'messy',hairC:HC,scale:1.1,shirt:0x3f9a62,dec:'plaid',pants:0x3a5a8c,shoes:0x7a4a2e,must:0x5d3718}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({ruc:()=>BP.rucksack(0x2f9e5b,0xffd23e,'BYE'),teddy:XP.teddy,bk:AU.kasten,brok:AU.brok,mond:AU.mond,halt:AU.halt,sock:AU.socke,fern:AU.fernb,loef:GP.spoon,zetW:AU.zettelW,rech:AU.rechnung,koff:AU.koffer,schn:AU.schnecke,rucS:()=>BP.rucksack(0x8a3ac0,0xffd23e,'BYE'),zahl:AU.tafelZ,pf0:()=>AU.pfuetze(1.1),pf1:()=>AU.pfuetze(.8),pf2:()=>AU.pfuetze(1.4),
    schirm:()=>GP.brolly(),reg:()=>HP.regenP(420),reg2:()=>HP.regenP(260),fgl:OP.fernglas,fgl2:OP.fernglas,fgl3:OP.fernglas,knopf:HP.knopfP,tisch:()=>PP.tisch(1.5,1.42),tasse:PP.tasse,cha0:()=>ADP.stuhl(0xb8743c),cha1:()=>ADP.stuhl(0xc4583c),fsm:()=>YP.fernseher(),zeitg:AU.zeitD,mil0:()=>ADP.teller()})) pr(n,f());
  for(let i=0;i<3;i++){ const q=new THREE.Sprite(numMat('Z',[['#ffffff','#a8c8ff']][0])); q.renderOrder=6; pr('zz'+i,q); } for(let i=1;i<=11;i++){ const q=new THREE.Sprite(numMat(String(i),i===11?['#fff6c9','#ff9a1f']:['#ffffff','#a8d8ff'])); q.renderOrder=6; pr('nz'+i,q); } { const q=new THREE.Sprite(numMat('!',['#fff6c9','#ff5a3f'])); q.renderOrder=6; pr('ausr',q); }
""")
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ hoch:[[0,'#2a7be0'],[.45,'#62b4f4'],[.72,'#bfe4fa'],[1,'#e8f6ff']], stube:[[0,'#ffe2c4'],[1,'#fff2dc']], nachtw:[[0,'#1a2358'],[1,'#3a4a90']], abendg:[[0,'#5a78c8'],[.40,'#e8a088'],[.62,'#ffc878'],[1,'#ffe8b8']], einst:[[0,'#5fa0e8'],[.42,'#a8d4f4'],[.62,'#ffe9c0'],[1,'#fff4dc']], schale:[[0,'#ffe9c4'],[1,'#fff6e0']], spaet:[[0,'#3a4fb8'],[.40,'#c87aa8'],[.62,'#ffb070'],[1,'#ffe0a8']], regen:[[0,'#6f84a4'],[.5,'#9fb0c8'],[1,'#ccd6e0']], regenn:[[0,'#1a2446'],[1,'#3a4a76']] });
Object.assign(EN,{ hoch:{hc:0xe0f0ff,hg:0xa8c0a0,hi:1.35,sc:0xfff0d2,si:2.9,f:1.6,fog:0xc8e6f8,cl:.6}, stube:{hc:0xfff2e0,hg:0xc8b0a0,hi:1.1,sc:0xffe8c8,si:2.0,f:1.25,fog:0xffe8d0,cl:0}, nachtw:{hc:0x93a6ff,hg:0x3a3f78,hi:.92,sc:0xc4d2ff,si:1.15,f:.72,fog:0x26306c,cl:0}, abendg:{hc:0xffd8b8,hg:0x9a8078,hi:1.12,sc:0xffb868,si:2.6,f:1.25,fog:0xf4c49a,cl:.4}, einst:{hc:0xfff4e4,hg:0xb8a888,hi:1.25,sc:0xffdfa8,si:3.0,f:1.5,fog:0xfbead0,cl:.55}, schale:{hc:0xfff4dc,hg:0xe0b880,hi:1.55,sc:0xfff0c8,si:1.7,f:1.1,fog:0xffe9c4,cl:0}, spaet:{hc:0xffd0c0,hg:0x8a7098,hi:1.15,sc:0xffb070,si:2.4,f:1.2,fog:0xe8a898,cl:.3}, regen:{hc:0xc8d6ea,hg:0x7a8494,hi:1.22,sc:0xdce6f4,si:1.0,f:1.1,fog:0xaebccc,cl:.9}, regenn:{hc:0x93a8e0,hg:0x3a4068,hi:.98,sc:0xb8c8f4,si:.8,f:.80,fog:0x2c3862,cl:0} });
const KY=['hi','si','f','cl']""")
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
  const hund=(n,o={},q={})=>{ const g=prop('d_'+n,o.x??0,o.y??0,o.z??0,0,o.s??1); g.rotation.order='YXZ'; g.rotation.set(o.rx??0,o.ry??0,o.rz??0); g.userData.live(t,q); return g; };
  const onCam=(n,x,y,z,s=1,rx=0,ry=0,rz=0)=>{ const o=P[n]; o.visible=true; cam.updateMatrixWorld(); o.position.set(x,y,z).applyMatrix4(cam.matrixWorld); o.quaternion.copy(cam.quaternion).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(s); return o; };
""")
open('story.tpl.js','w').write(s); print(len(s))
