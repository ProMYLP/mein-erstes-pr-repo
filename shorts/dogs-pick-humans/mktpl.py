s=open('../wasch/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("import { buildWorld,bench,lampP,house } from './world.js';","import { buildWorld,bench,lampP,house,tree,bush } from './world.js';")
rep("import * as RP from './rprops.js';","import * as RP from './rprops.js';\nimport * as HP from './hprops.js';")
rep(" warm:[[0,'#ffdca8'],[1,'#fff2d6']] };"," warm:[[0,'#ffdca8'],[1,'#fff2d6']], leer:[[0,'#5a5490'],[1,'#c08a88']], gold:[[0,'#4a78dc'],[.36,'#ffb890'],[.60,'#ffd894'],[1,'#fff0c4']], regen:[[0,'#3a4766'],[.5,'#667a98'],[1,'#93a6ba']], schnee:[[0,'#86a9d6'],[.5,'#c4d9ef'],[1,'#f0f6fc']], glut:[[0,'#3a2f86'],[.30,'#c4566e'],[.50,'#ff9a4e'],[.62,'#ffd070'],[1,'#ffe9a8']] };")
rep(" warm:{hc:0xfff0d8,hg:0xe0bc92,hi:1.2,sc:0xffd79a,si:2.9,f:1.45,fog:0xffe6c0,cl:.4} };"," warm:{hc:0xfff0d8,hg:0xe0bc92,hi:1.2,sc:0xffd79a,si:2.9,f:1.45,fog:0xffe6c0,cl:.4}, leer:{hc:0xb0acdc,hg:0x6a5468,hi:.72,sc:0xffb582,si:1.7,f:.72,fog:0xb48a90,cl:.2}, gold:{hc:0xffe6cc,hg:0xa88a78,hi:1.15,sc:0xffc07a,si:3.0,f:1.25,fog:0xffcf9c,cl:.5}, regen:{hc:0xb4c4dc,hg:0x6a7484,hi:1.0,sc:0xc4d4ec,si:.9,f:1.0,fog:0x7f92aa,cl:.1}, schnee:{hc:0xe4eeff,hg:0xb8c0d0,hi:1.1,sc:0xf0f4ff,si:1.4,f:1.2,fog:0xdfe9f5,cl:.3}, glut:{hc:0xffc8b0,hg:0x8a5a70,hi:.85,sc:0xffa45a,si:3.2,f:.8,fog:0xf2965c,cl:.5} };")
cut("  const KA=300,TA=350,","  const cam=new THREE","  set('halle',HP.halle(),0,0,0); set('treppe',HP.treppe(house,tree,bush,lampP),0,0,0); const hs=SETS.halle.userData, ts=SETS.treppe.userData; const ST=stars(420,5); ST.scale.setScalar(3.6); ST.material.size=4.2; ST.visible=false; out.add(ST);\n")
cut("  const ohrP=(a)=>","  // ---------- Requisiten ----------","""  const {HX,HZ,stY,stZ,SH,SD,RAMP,rampY}=HP;
  const tg=(a,L,w=.50,x=-.23,y=.68)=>{ a.tags=L.map(([n,g,alt,col])=>{ const q=HP.tag(n,g,w,alt??0,col); q.position.set(x,y,.325); q.rotation.z=.05; a.J.spine.add(q); return q; }); return a; };
  // ---- Milo (11, und klein), Kinder, Riese, Hausmeister
  const MO={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1}; const m=tg(add(actor({...MO,hair:'messy',scale:.94})),[['MILO',11],['MILO',6],['MILO',8],['MILO',10]]);
  const mk=tg(add(actor({...MO,seed:4,hair:'short',hairC:0x6a3c18,scale:.66,head:1.2})),[['MILO',6]]);
  const gi=tg(add(actor({seed:53,skin:0xffd9b8,shirt:0xff7ab8,sleeve:0xffffff,dec:'plain',pants:0xffffff,skirt:0xff7ab8,shoes:0xe2303c,hair:'pig',hairC:0x8a4b22,lash:1,freckles:1,scale:.66,head:1.2})),[['ROSE',6,0,'#d8362f']]);
  const ki=tg(add(actor({seed:59,skin:0x8d5a3a,shirt:0x2f9e5b,dec:'hoodie',pants:0x2b3a55,hair:'afro',hairC:0x1d1418,scale:.68,head:1.16})),[['BEN',6]]);
  const kl=tg(add(actor({seed:51,skin:0xffd9b8,shirt:0xe2453c,dec:'stripes',pants:0x3a66a8,shoes:0xffffff,hair:'spiky',hairC:0xd9a441,scale:.63,head:1.22})),[['LEO',6]]);
  const k1=tg(add(actor({seed:71,skin:0xe5a577,shirt:0x18b7a6,dec:'stripes',pants:0x2b3a55,hair:'side',hairC:0x1d1418,lash:1,scale:.67,head:1.18})),[['MIA',6,0,'#d8362f']]), k2=tg(add(actor({seed:72,skin:0xc98a5c,shirt:0x7a4fd0,dec:'hoodie',pants:0x3b4256,hair:'short',hairC:0x2a1c14,scale:.68,head:1.18})),[['SAM',6]]), k3=tg(add(actor({seed:73,skin:0xf3bf94,shirt:0xf2b134,dec:'plaid',pants:0x34508c,hair:'bob',hairC:0xb04a1f,lash:1,freckles:1,scale:.65,head:1.2})),[['ZOE',6,0,'#d8362f']]), k4=tg(add(actor({seed:74,skin:0xffcfa8,shirt:0x2f7fe0,dec:'plain',pants:0x5b4a3a,hair:'spiky',hairC:0x4a2c18,scale:.66,head:1.2})),[['MAX',6]]);
  const ri=tg(add(actor({seed:61,skin:0xe9b48c,shirt:0x3f9a5a,sleeve:0xe9b48c,dec:'plain',pants:0x3b4256,shoes:0x7a4a2e,hair:'short',hairC:0x2a1c14,scale:1.72,head:.80})),[['TINY',10]],.46);
  const wa=tg(add(actor({seed:81,skin:0xf0bd96,shirt:0x5f8fbe,sleeve:0x5f8fbe,dec:'plain',pants:0x34506e,hair:'grey',hairC:0xd8d8de,must:0xd8d8de,old:1,shoes:0x2a2024,scale:1.12})),[['WALTER',6,2]],.60,.17,.66);
""")
cut("  for(const [n,f] of Object.entries({tonne:","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries(HP.HUNDE)) pr('d_'+n,f());
  for(const [n,f] of Object.entries({zs10:()=>HP.stufenschild(10),zs20:()=>HP.stufenschild(20),zs30:()=>HP.stufenschild(30),wagen:HP.wagen,ak0:()=>HP.aufkleber(.8),ak1:()=>HP.aufkleber(.8),ak2:()=>HP.aufkleber(.8),ak3:()=>HP.aufkleber(.8),akA:()=>HP.aufkleber(.8,1),tgA:()=>HP.tagAlt(1),tgN:()=>HP.tag('MILO',6,1),wu0:HP.wurstP,wu1:HP.wurstP,wu2:HP.wurstP,ka0:()=>HP.karte('0'),ka1:()=>HP.karte('0'),ka2:()=>HP.karte('0'),messe:HP.messe,besen:HP.besen,brett:HP.brett,gestell:HP.gestell,stock:HP.stock,ham0:HP.hammer,bh0:()=>HP.bauhelm(),bh1:()=>HP.bauhelm(),bh2:()=>HP.bauhelm(0xe2303c),srampe:HP.schildRampe,zu:HP.zuSchild,kb0:()=>HP.korbP(),kb1:()=>HP.korbP(0xd9a05a),kb2:()=>HP.korbP(0xc96f4a),lupe:HP.lupeZahn,ente:()=>PP.ente(1),schnee:HP.schneefall,regen:HP.regenP,sonne:HP.sonneP,knopf:HP.knopfP,uhr:()=>LP.uhrG(.85),
    wk0:()=>HP.kette([[-.44,1.02,-.05],[-.40,.80,.34],[-.16,.56,.46],[.16,.56,.46],[.40,.80,.34],[.44,1.02,-.05]],.36,.10),wk1:()=>HP.kette([[.40,.02,.24],[.62,-.10,.34],[.60,-.42,.36],[.74,-.74,.34]],.36,.10),wk2:()=>HP.kette([[-.40,.02,.24],[-.62,-.10,.34],[-.60,-.42,.36],[-.74,-.74,.34]],.36,.10),wk3:()=>HP.kette([[-.02,0,0],[-.30,-.28,.10],[-.16,-.66,.12],[-.46,-.98,.08]],.40,.11)})) pr(n,f());
  { const g=new THREE.Group(); const b=new THREE.Mesh(new THREE.SphereGeometry(.30,24,16),mat(0xe2303c,{roughness:.5})); pr('fun',new THREE.Sprite(new THREE.SpriteMaterial({map:PR.cv(128,128,(c)=>{ c.fillStyle='#ffffff'; c.beginPath(); for(let i=0;i<8;i++){ const a=i*PI/4,q=i%2?9:62; c.lineTo(64+C_(a)*q,64+S_(a)*q); } c.closePath(); c.fill(); }),transparent:true,depthWrite:false,depthTest:false,fog:false,toneMapped:false}))); P.fun.renderOrder=8; b.castShadow=true; g.add(b); for(const a of [0,1]){ const t=new THREE.Mesh(new THREE.TorusGeometry(.302,.035,8,36),mat(0xffd23e)); t.rotation.y=a*PI/2; g.add(t); } bake(g); pr('ball',g); }
""")
cut("  // Lehrer: q = Luken, Schwaenze, dritter Arm","  const V=new THREE.Vector3(); let sT=0;","""  // Hund: q = Bewegung, siehe tier().live
  const hund=(n,o={},q={})=>{ const g=prop('d_'+n,o.x??0,o.y??0,o.z??0,0,o.s??1); g.rotation.order='YXZ'; g.rotation.set(o.rx??0,o.ry??0,o.rz??0); g.userData.live(t,q); return g; };
  const anMaul=(g,n,ox=0,oy=0,oz=0,k=1,rx=0,ry=0,rz=0)=>{ const o=P[n],H=g.userData.J.H; o.visible=true; const p=g.userData.maul(), q=new THREE.Quaternion(); H.getWorldQuaternion(q); const d=new THREE.Vector3(ox,oy,oz).applyQuaternion(q); o.position.copy(p).add(d); o.quaternion.copy(q).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(k); return o; };
  // Schild im Maul: k = 0 genau von der Kante gesehen (nach view() aufrufen), k = 1 von vorn
  const zettel=(g,o={})=>{ const p=anMaul(g,'tgA',o.ox??0,o.oy??-.13,o.oz??-.02,o.k??.60); const H=g.userData.J.H, up=new THREE.Vector3(0,1,0).applyQuaternion(H.getWorldQuaternion(new THREE.Quaternion())); const d=p.position.clone().sub(cam.position).normalize(); up.addScaledVector(d,-up.dot(d)*.0).normalize(); const a=(1-(o.q??.10))*PI/2; const n=d.clone().negate(); n.addScaledVector(up,-n.dot(up)).normalize(); const s=new THREE.Vector3().crossVectors(up,n).normalize(); const z=n.clone().multiplyScalar(C_(a)).addScaledVector(s,S_(a)), x=new THREE.Vector3().crossVectors(up,z); p.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,up,z)); p.rotateZ(o.rz??.10); return p; };
  const anKopf=(g,n,ox=0,oy=0,oz=0,k=1)=>{ const o=P[n],H=g.userData.J.H; o.visible=true; H.updateWorldMatrix(true,false); o.position.copy(new THREE.Vector3(ox,oy,oz).applyMatrix4(H.matrixWorld)); H.getWorldQuaternion(o.quaternion); o.scale.setScalar(k); return o; };
  // Hund auf der Treppe: n = Stufe (mit Kommastellen), Blick nach oben
  const linY=(z)=>-SH*(z/SD-1); const stufe=(n)=>{ const z=stZ(n)+.12; return [linY(z),z]; };
  const steig=(name,n,o={},q={})=>{ const [y,z]=stufe(n); return hund(name,{x:o.x??0,y:y+(o.dy??0),z,ry:PI+(o.ry??0),rx:-RAMP*(o.k??.96),s:o.s},q); };
  // Huepfen: h Huepfer pro Sekunde -> [Stufe, Phase]
  const huepf=(n0,s,h=1.6)=>{ const p=s*h, i=Math.floor(p), f=p-i; const e=smooth(clamp((f-.10)/.55)); return [n0+i+e,f]; };
""")
i=s.index("  const gooseAt=("); j=s.index("  // Sprung vor Schreck",i); s=s[:i]+s[j:]
rep("if(O.set){ w.W.visible","hs.tuer(O.tuer??0,O.tuer2??O.tuer??0); hs.lampen(O.la??1); hs.fenster(...(O.fe??[0xffffff,.30])); ts.tuer(O.ttuer??0); ts.lampen(O.tla??0); ts.rampe(O.rampe); ts.fall(O.rfall??0); ts.schnee(O.schnee); ts.hell.material.color.setHex(O.hellc??0xffdf9a); if(O.set){ w.W.visible")
rep("a.face(o.mood??'happy',","if(a.tags) a.tags.forEach((q,i)=>q.visible=i===(o.tag??0)); a.face(o.mood??'happy',")
rep("a.sw.visible=!!o.sw;","a.sw.visible=!!o.sw;") if s.count("a.sw.visible=!!o.sw;")==1 else None
open('story.tpl.js','w').write(s); print(len(s))
