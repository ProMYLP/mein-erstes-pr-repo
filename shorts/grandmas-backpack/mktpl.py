s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as OP from './oprops.js';\nimport * as BP from './bprops.js';")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const WX=400,BX=1700;
  set('woh',LP.wohn(),WX,0,0); set('busi',BP.businnen(),BX,0,0);
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo (mit und ohne Rucksack), Oma, Chad, Kinder, Brieftraeger
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xe2483c,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor({...MI,pack:0x2f7de0})), mo=add(actor(MI)), mh=add(actor({...MI,pack:0x2f7de0,pants:0x5a8f4a}));
  const OM={seed:56,skin:0xf5c8a6,shirt:0xe86a9a,sleeve:0xe86a9a,dec:'cardigan',skirt:0x7a4a9a,hair:'bun',hairC:0xeeeef4,browC:0xb8b8c4,glasses:0x22283a,old:1,lash:1,shoes:0xf7f8fc,scale:.98};
  const om=add(actor(OM));
  const ch=add(actor({seed:91,skin:0xf6c9a4,hairC:0xf2cb52,browC:0xc79a34,scale:1.0,shirt:0x2b2f4a,sleeve:0x2b2f4a,dec:'bolt',decC:'#ffd23e',pants:0x1d2233,shoes:0xffd23e,hair:'short'}));
  const li=add(actor({seed:53,skin:0xffd9b8,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.86,head:1.06,shirt:0x9a5ae0,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0x9a5ae0,shoes:0xffd23e})), to=add(actor({seed:62,skin:0xf3bf94,hair:'spiky',hairC:0xd9a441,scale:.88,shirt:0x2f9e5b,dec:'stripes',decC:'#ffffff',pants:0x34508c,shoes:0xffffff})), ki=add(actor({seed:65,skin:0x8d5a3a,shirt:0xffcf33,sleeve:0xffcf33,dec:'bolt',decC:'#e2303c',pants:0x3a4a66,shoes:0xe2303c,hair:'short',hairC:0x1c1410,glasses:0x2f6fd0,scale:.86}));
  const bo=add(actor({seed:44,skin:0x8d5a3a,hairC:0x1c1410,hat:'cap',hatC:0x2f5fb0,scale:1.08,shirt:0x2f5fb0,dec:'mail',pants:0x24386e,shoes:0x1f2430}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({ruc:()=>BP.rucksack(),ruc2:()=>BP.rucksack(0xff9ac4,0x7fe0c8,'YOU'),kna:BP.knaeuel,pin:BP.pinguin,sbr:BP.sbrille,fli:BP.flieger,tra:()=>BP.trampolin(),poe:BP.poempel,fis:BP.fisch,hos:()=>BP.hosen(),sce:BP.schere,was:()=>BP.strahl(),spr:BP.spritze,kio:BP.kiosk,stu:BP.stufen,scu:BP.schaukel,sl0:()=>BP.schleife(),sl1:()=>BP.schleife(),fbr:BP.fbrille,slu:BP.schluessel,sei:BP.seil,sse:BP.springseil,
    fal:OP.fallschirm,schirm:()=>GP.brolly(),reg:()=>HP.regenP(260),bus:FP.bus,knopf:HP.knopfP,bush0:()=>bush(1.5),bush1:()=>bush(1.35),bank:bench,lamp:lampP,tisch2:()=>PP.tisch(1.0,1.2),coin:()=>grp(rr_(cyl_(.16,.16,.05,0xffc93c),PI/2)),blatt:()=>grp(at(rbox(.34,.02,.20,0x7cc45a,.01),0,0,0)),
    rad:()=>grp(rr_(cyl_(.46,.46,.24,0x23262f),PI/2),rr_(cyl_(.18,.18,.27,0xffc93c),PI/2)),
    uhrP:()=>{ const q=new THREE.Mesh(new THREE.CircleGeometry(1.0,48),new THREE.MeshStandardMaterial({map:PR.cv(512,512,(c)=>{ c.fillStyle='#fffdf4'; c.beginPath(); c.arc(256,256,254,0,7); c.fill(); c.strokeStyle='#22283a'; c.lineWidth=22; c.beginPath(); c.arc(256,256,240,0,7); c.stroke(); c.lineCap='round'; for(let i=0;i<12;i++){ const a=i*PI/6; c.lineWidth=i%3?10:20; c.beginPath(); c.moveTo(256+C_(a)*188,256+S_(a)*188); c.lineTo(256+C_(a)*212,256+S_(a)*212); c.stroke(); } c.lineWidth=26; c.beginPath(); c.moveTo(256,256); c.lineTo(372,256); c.stroke(); c.lineWidth=18; c.strokeStyle='#e2303c'; c.beginPath(); c.moveTo(256,256); c.lineTo(256,92); c.stroke(); c.fillStyle='#22283a'; c.beginPath(); c.arc(256,256,22,0,7); c.fill(); }),roughness:.8})); q.position.set(0,4.4,.16); return grp(at(cyl_(.10,.14,3.6,0x2d3447),0,1.8,0),at(cyl_(.30,.36,.25,0x2d3447),0,.12,0),rr_(at(cyl_(1.12,1.12,.30,0x2d3447),0,4.4,0),PI/2),q); }})) pr(n,f());
  // Blumentuch / Brille haften an Koepfen; Pinguin mit Extras
  const PINL={}; const pin=(x,y,z,ry=0,s=1,o={})=>{ const g=prop('pin',x,y,z,ry,s); g.userData.live(o); if(o.br){ const q=P.sbr; q.visible=true; g.updateWorldMatrix(true,true); const K=g.userData.K; q.position.copy(new THREE.Vector3(0,.31,.50).applyMatrix4(K.matrixWorld)); const Q=new THREE.Quaternion(); K.getWorldQuaternion(Q); q.quaternion.copy(Q); q.scale.setScalar(s); } return g; };
""")
rep("const cyl_=(a,b,h,c)=>PR.cyl(a,b,h,c,18);","const cyl_=(a,b,h,c)=>PR.cyl(a,b,h,c,18); const rr_=(o,x=0,y=0,z=0)=>{ o.rotation.set(x,y,z); return o; };")
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ stube:[[0,'#ffe2c4'],[1,'#fff2dc']], hoch:[[0,'#2a7be0'],[.45,'#62b4f4'],[.72,'#bfe4fa'],[1,'#e8f6ff']] });
Object.assign(EN,{ stube:{hc:0xfff2e0,hg:0xc8b0a0,hi:1.1,sc:0xffe8c8,si:2.0,f:1.25,fog:0xffe8d0,cl:0}, hoch:{hc:0xe0f0ff,hg:0xa8c0a0,hi:1.35,sc:0xfff0d2,si:2.9,f:1.6,fog:0xc8e6f8,cl:.6} });
const KY=['hi','si','f','cl']""")
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
""")
open('story.tpl.js','w').write(s); print(len(s))
