s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as OP from './oprops.js';\nimport * as UP from './uprops.js';")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const WX=400,TX=1100,FX=1200,SX=1500;
  set('kla',FP.klasse(),TX,0,0); set('taf',FP.tafelwand(),FX,0,0); { const wo=LP.wohn(); const alt=wo.userData.bild; alt.parent.remove(alt); const b=UP.opabild(); b.position.set(1.35,5.55,-3.10); wo.add(b); set('woh',wo,WX,0,0); }
  set('str',UP.strasse({house:(i,c)=>house(8.2,7+(i%3)*1.2,6,c[0],{roof:c[1]}),tree:(i)=>tree(1.25)}),SX,0,0);
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo (heute, mit vier Jahren), Oma (heute, vor sechs Jahren), Baecker, Buergermeister, Wachen, Chad, Lehrerin, Leute
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor(MI)), kl=add(actor({...MI,shirt:0xffd23e,sleeve:0xffd23e,dec:'stripes',decC:'#ff8427',shoes:0xe2483c,scale:.60,head:1.22}));
  const OM={seed:56,skin:0xf5c8a6,shirt:0x8a6fc0,sleeve:0x8a6fc0,dec:'pearls',skirt:0x6a4fa0,hair:'bun',hairC:0xeeeef4,browC:0xb8b8c4,glasses:0x22283a,old:1,lash:1,shoes:0xe2303c,scale:.98};
  const om=add(actor(OM)), oj=add(actor({...OM,shirt:0x3fa88a,sleeve:0x3fa88a,skirt:0x2f7f6a,hairC:0xc4c4d0,browC:0x9a9aa8,scale:1.0})), on=add(actor({...OM,shirt:0xffb3d0,sleeve:0xffb3d0,dec:'pj',skirt:0xffb3d0,shoes:0xff7ab0}));
  const ba=add(actor({seed:73,skin:0xf3bf94,hair:'short',hairC:0x5a2f1a,must:0x5a2f1a,scale:1.12,shirt:0xffffff,sleeve:0xf3bf94,dec:'apron',pants:0x4a5a78,hat:'chef',shoes:0x3a2a20}));
  const bm=add(actor({seed:12,skin:0xf0bd96,shirt:0x22263a,dec:'mayor',pants:0x22263a,hat:'top',hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.1}));
  const WA={skin:0xc98a5c,shirt:0x1c2030,sleeve:0x1c2030,dec:'suit',pants:0x1c2030,shoes:0x101218,scale:1.22}; const w1=add(actor({...WA,seed:81,hair:'short',hairC:0x1c1410})), w2=add(actor({...WA,seed:82,skin:0xf0bd96,hair:'bun',hairC:0x8a4a20,lash:1})); for(const a of [w1,w2]){ const b=NP.sonnenbrille(); b.position.set(0,.49,.47); a.J.head.add(b); }
  const ch=add(actor({seed:91,skin:0xf6c9a4,hairC:0xf2cb52,browC:0xc79a34,scale:1.0,shirt:0x2b2f4a,sleeve:0x2b2f4a,dec:'bolt',decC:'#ffd23e',pants:0x1d2233,shoes:0xffd23e,hair:'short'}));
  const le=add(actor({seed:74,skin:0x8d5a3a,hairC:0x2a1a14,glasses:0x22283a,lash:1,scale:1.06,shirt:0x8a5ac8,sleeve:0x8a5ac8,dec:'pearls',skirt:0x5a3f8a,hair:'bun',shoes:0x3a2a50}));
  const li=add(actor({seed:53,skin:0xffd9b8,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.80,head:1.08,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e})), to=add(actor({seed:62,skin:0xf3bf94,hair:'spiky',hairC:0xd9a441,scale:.84,shirt:0x2f9e5b,dec:'stripes',decC:'#ffffff',pants:0x34508c,shoes:0xffffff})), ki=add(actor({seed:65,skin:0x8d5a3a,shirt:0xffcf33,sleeve:0xffcf33,dec:'bolt',decC:'#e2303c',pants:0x3a4a66,shoes:0xe2303c,hair:'short',hairC:0x1c1410,glasses:0x2f6fd0,scale:.82}));
  const bo=add(actor({seed:44,skin:0x8d5a3a,hairC:0x1c1410,hat:'cap',hatC:0x2f5fb0,scale:1.08,shirt:0x2f5fb0,dec:'mail',pants:0x24386e,shoes:0x1f2430}));
  const bb=add(actor({seed:99,skin:0xffd9b8,shirt:0xffffff,sleeve:0xffffff,dec:'pj',pants:0xffffff,shoes:0xffe27a,hair:null,scale:.46,head:1.75}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({sw:UP.sandwich,sw2:UP.sandwich,ho:UP.hochzeit,vit:UP.vitrine,tas:UP.opatasse,ball:UP.ball,bret:()=>UP.brett(),dose:UP.brotdose,dek:UP.deckel,dek2:UP.deckel,wag:UP.wagenK,las:PP.laster,ente:()=>PP.ente(1),bank:bench,knopf:HP.knopfP,tisch:()=>PP.tisch(1.15,1.45),tisch2:()=>PP.tisch(1.0,1.2),helm:()=>HP.bauhelm(),ki0:()=>MP.kissen(),ki1:()=>MP.kissen(),ki2:()=>MP.kissen(),decke:()=>MP.decke(),brot:()=>RP.brot(),pult:()=>FP.pult(),
    tK:()=>EP.tafel((c,W,H)=>{ c.fillStyle='#fff'; c.font='900 128px Poppins'; c.fillText('READING',W/2,H*.32); c.fillStyle='#ffe27a'; c.font='700 96px Caveat'; c.fillText('page 12',W/2,H*.60); }), schl:()=>grp(at(rbox(.42,.36,.14,mat(0xf2b53a,{roughness:.35}),.05),0,0,0),at((()=>{ const o=new THREE.Mesh(new THREE.TorusGeometry(.15,.035,10,20,PI),mat(0xcfd6e2,{roughness:.3})); return o; })(),0,.18,0),at(rbox(.07,.12,.02,mat(0x3a2a10),.01),0,-.02,.075)),
    ta0:()=>grp(at(cyl_(.34,.26,.42,0xffd23e),0,.21,0)),ta1:()=>grp(at(cyl_(.44,.34,.30,0x5fb8e8),0,.15,0)),ta2:()=>grp(at(cyl_(.30,.24,.50,0xff7ab0),0,.25,0)),ta3:()=>grp(at(cyl_(.38,.30,.26,0x7fd07a),0,.13,0)), tuer:()=>EP.tuerK()})) pr(n,f());
  for(let i=0;i<16;i++) pr('kn'+i,UP.knopf(i===9?1:0)); const KN=(a,i,o={})=>{ const g=onJ(a,'spine','kn'+i,o.x??0,o.y??.44,o.z??.345,(o.k??1)*(a.o.scale<.7?1.15:1),o.rx??0,o.ry??0,o.rz??0); g.userData.live(o.d??0,o.leer??0,o.li??.22,o.ke??1); return g; };
""")
# Stimmung: Wohnzimmer, Erinnerung (warm), Abend
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ stube:[[0,'#ffe2c4'],[1,'#fff2dc']], einst:[[0,'#5fa0e8'],[.42,'#a8d4f4'],[.62,'#ffe9c0'],[1,'#fff4dc']], spaet:[[0,'#3a4fb8'],[.40,'#c87aa8'],[.62,'#ffb070'],[1,'#ffe0a8']] });
Object.assign(EN,{ stube:{hc:0xfff2e0,hg:0xc8b0a0,hi:1.1,sc:0xffe8c8,si:2.0,f:1.25,fog:0xffe8d0,cl:0}, einst:{hc:0xfff4e4,hg:0xb8a888,hi:1.25,sc:0xffdfa8,si:3.0,f:1.5,fog:0xfbead0,cl:.55}, spaet:{hc:0xffd0c0,hg:0x8a7098,hi:1.15,sc:0xffb070,si:2.4,f:1.2,fog:0xe8a898,cl:.3} });
const KY=['hi','si','f','cl']""")
# alte Helfer des Ei-Shorts entfernen (Tafel mit Ei), Klasse neu
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
""")
open('story.tpl.js','w').write(s); print(len(s))
# ---- Ergaenzungen: fehlende Requisiten, Ente mit Knopf, Zurueckspulen am Schluss
s=open('story.tpl.js').read()
rep("tuer:()=>EP.tuerK()})) pr(n,f());","tuer:()=>EP.tuerK(),fin:()=>UP.finger(),hnd:()=>UP.hand(),kar:()=>UP.kiste(),hockE:UP.hocker,schr:UP.schrank,bettg:UP.bett,rol:UP.rolle})) pr(n,f());")
rep("  for(let i=0;i<26;i++){ const s=halo(0xfff2cf,.1,.7); pr('sb'+i,s); }","""  // Knopf der Ente (haengt vor der Brust) und Ente mit Knopf
  const KN_e=(e,o={})=>{ const g=P.kn13; g.visible=true; e.updateWorldMatrix(true,false); const q=new THREE.Quaternion(); e.getWorldQuaternion(q); g.position.copy(new THREE.Vector3(0,.27,.375).applyMatrix4(e.matrixWorld)); g.quaternion.copy(q).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(-.12,0,0))); g.scale.setScalar(e.scale.x*.44*(o.k??1)); g.userData.live(o.d??0,o.leer??0,o.li??.35,1); return g; };
  const enteK=(x,z,ry,s,o={})=>{ const e=prop('ente',x,o.y??0,z,ry,s); KN_e(e,o); return e; };
  for(let i=0;i<26;i++){ const s=halo(0xfff2cf,.1,.7); pr('sb'+i,s); }""")
rep("  const draw=(g,tt)=>{ t=tt;","  const RW=T.end-1.50; const draw=(g,tt)=>{ let rwk=0; if(tt>=RW){ const k=clamp((tt-RW)/1.42); rwk=k<1?1:0; tt=RW*Math.pow(1-k,1.35); } t=tt;")
rep("    a.fn(clamp(sT/(end-a.t)),sT);\n","    a.fn(clamp(sT/(end-a.t)),sT); if(rwk){ O.rew=1; O.flash=0; O.tag=null; O.zahl=null; }\n")
open('story.tpl.js','w').write(s); print(len(s))
