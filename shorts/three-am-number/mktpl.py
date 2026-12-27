s=open('../neu/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import * as EP from './eprops.js';","import * as EP from './eprops.js';\nimport * as ZP from './zprops.js';")
# Kulissen: nur das Kinderzimmer (Villa und Haus sind Requisiten draussen)
i=s.index("set('uhrt',YP.uhr(),UX,0,0);"); j=s.index("\n",i); s=s[:i]+s[j:]
# Figuren
cut("  // ---- Milo (Weste, Schlafanzug), Leo","  // ---------- Requisiten ----------","""  // ---- Milo (Weste, Schlafanzug), Oma im Nachthemd, Chad (cool / Schlafanzug), die Stadt am Tag und nachts
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=add(actor(MI)), mj=add(actor({...MI,shirt:0x7fb6ee,sleeve:0x7fb6ee,dec:'pj',pants:0x7fb6ee,shoes:0xe2483c}));
  const on=add(actor({seed:56,skin:0xf5c8a6,shirt:0xffb3d0,sleeve:0xffb3d0,dec:'pj',skirt:0xffb3d0,hair:'bun',hairC:0xeeeef4,browC:0xb8b8c4,glasses:0x22283a,old:1,lash:1,shoes:0xff7ab0,scale:.96})); on.J.head.add(ZP.wickler());
  const CH={seed:91,skin:0xf6c9a4,hairC:0xf2cb52,browC:0xc79a34,scale:1.0}; const ch=add(actor({...CH,shirt:0x2b2f4a,sleeve:0x2b2f4a,dec:'bolt',decC:'#ffd23e',pants:0x1d2233,shoes:0xffd23e,hair:'short'})), cj=add(actor({...CH,shirt:0x7a4fd0,sleeve:0x7a4fd0,dec:'pj',pants:0x7a4fd0,shoes:0xf2b53a,hair:'messy'}));
  const BA={seed:73,skin:0xf3bf94,hair:'short',hairC:0x5a2f1a,must:0x5a2f1a,scale:1.12}; const ba=add(actor({...BA,shirt:0xffffff,sleeve:0xf3bf94,dec:'apron',pants:0x4a5a78,hat:'chef',shoes:0x3a2a20})), bj=add(actor({...BA,shirt:0xffe9b8,sleeve:0xffe9b8,dec:'pj',pants:0xffe9b8,hat:'chef',shoes:0xc98a4a}));
  const LE={seed:74,skin:0x8d5a3a,hairC:0x2a1a14,glasses:0x22283a,lash:1,scale:1.06}; const le=add(actor({...LE,shirt:0x8a5ac8,sleeve:0x8a5ac8,dec:'pearls',skirt:0x5a3f8a,hair:'bun',shoes:0x3a2a50})), lj=add(actor({...LE,shirt:0xff9ac0,sleeve:0xff9ac0,dec:'pj',pants:0xff9ac0,hair:'bun',hat:'night',hatC:0xff6aa0,shoes:0xff6aa0}));
  const BM={seed:12,skin:0xf0bd96,hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,scale:1.1}; const bm=add(actor({...BM,shirt:0x22263a,dec:'mayor',pants:0x22263a,hat:'top',shoes:0x15161f})), yj=add(actor({...BM,shirt:0x2f9f78,sleeve:0x2f9f78,dec:'pj',pants:0x2f9f78,hat:'night',hatC:0x2f9f78,shoes:0x1f6f54}));
  const BO={seed:44,skin:0x8d5a3a,hairC:0x1c1410,hat:'cap',hatC:0x2f5fb0,scale:1.08}; const bo=add(actor({...BO,shirt:0x2f5fb0,dec:'mail',pants:0x24386e,shoes:0x1f2430})), oj=add(actor({...BO,shirt:0x8fc0ff,sleeve:0x8fc0ff,dec:'pj',pants:0x8fc0ff,shoes:0x2f5fb0}));
  const LI={seed:53,skin:0xffd9b8,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.80,head:1.08}; const li=add(actor({...LI,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e})), ij=add(actor({...LI,shirt:0xffd23e,sleeve:0xffd23e,dec:'pj',pants:0xffd23e,shoes:0xff7ab0}));
  const TO={seed:62,skin:0xf3bf94,hair:'spiky',hairC:0xd9a441,scale:.84}; const to=add(actor({...TO,shirt:0x2f9e5b,dec:'stripes',decC:'#ffffff',pants:0x34508c,shoes:0xffffff})), tj=add(actor({...TO,shirt:0x7fe0b0,sleeve:0x7fe0b0,dec:'pj',pants:0x7fe0b0,shoes:0x2f9e5b}));
  const ki=add(actor({seed:65,skin:0x8d5a3a,shirt:0xffcf33,sleeve:0xffcf33,dec:'bolt',decC:'#e2303c',pants:0x3a4a66,shoes:0xe2303c,hair:'short',hairC:0x1c1410,glasses:0x2f6fd0,scale:.82}));
""")
# Requisiten
cut("  for(const [n,f] of Object.entries({haus:","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({haus:YP.haustuer,vil:ZP.villa,pfa:ZP.pfanne,tel:ZP.handy,tel2:ZP.handy,tel3:ZP.handy,wek:ZP.wecker,mue:ZP.mueslibox,sch0:()=>ZP.schuessel(),sch1:()=>ZP.schuessel(0xff8ab8),hei:ZP.heizung,zyl:ZP.zylinder,glas:ZP.glashut,bri:ZP.brille,ofe:ZP.ofen,topf:ZP.topf,don:ZP.donuts,zug:()=>ZP.lichterzug(),umh:()=>ZP.umhang(1.22,1.75,2.35),um1:()=>ZP.umhang(.80,1.10,2.1,'#3a7ad0','#fff0d0'),sta:ZP.stapel,rin:ZP.ringe,sko:ZP.schneekopf,sko2:ZP.schneekopf,do0:()=>ZP.donut(),do1:()=>ZP.donut(0x6fd0ff),nas:ZP.nase,eib:ZP.eisbrille,nfen:ZP.nachtfenster,sock:ZP.sockel,ente:PP.ente,emu:()=>ZP.schlafmuetze(0xe2483c),bank:bench,knopf:HP.knopfP,decke:MP.decke,kissen:MP.kissen,tisch:()=>PP.tisch(1.15,1.45),wer:YP.wer,spi:FP.spinne??(()=>new THREE.Group()),lat:lampP,konf:()=>YP.konfetti(150)})) pr(n,f());
  for(let i=0;i<6;i++) pr('we'+i,sph(1,mat(0xf4f8ff,{roughness:.95}),20)); for(let i=0;i<7;i++) pr('la'+i,XP.lantern()); for(let i=0;i<7;i++) pr('te'+i,sph(1,mat(0xf7e3b6,{roughness:.9}),20)); { const q=new THREE.Sprite(numMat('400',['#fff6c9','#ffb81f'])); q.renderOrder=5; pr('dz',q); }
  const zahl=(a,n,sc=1.15,y=0,c)=>a.number(String(n),sc,y,c??(n===0?['#e4e9f5','#8a94ae']:n===1?['#fff3cf','#ff8a1f']:n>=400?['#fff6c9','#ffb81f']:n>=100?['#ffe0f2','#ff4fa0']:n>=50?['#e0ffd8','#2fbf5a']:['#dcf3ff','#2f9fe8']));
""")
rep("env:['wnacht']}","env:['wtag']}")
rep("RR.livWin('morn')","RR.livWin(0)")
rep("O.set==='uhrt'||","O.set==='uhrt'||O.set==='feld'||")
rep("SETS.zi.children.forEach(","set('feld',ZP.feld({tree}),FE,0,0); set('fas',YP.fassade(),WX,0,0); SETS.zi.children.forEach(")
rep("FX=1200;","FX=1200,FE=1500;")
open('story.tpl.js','w').write(s); print(len(s))
