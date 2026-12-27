s=open('../strick/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import * as DP from './dprops.js';","import * as DP from './dprops.js';\nimport * as YP from './yprops.js';")
rep("te=(id)=>LN[id].t1;","te=(id)=>LN[id].t1, ts=(id)=>LN[id].t0;")
# Kulissen: Wohnzimmer, Kinderzimmer, Klassenzimmer, Tafelwand, Turmuhr, Hauswand
rep("const LX=300,DX=400,ZX=500,SX=600;","const LX=300,ZX=500,UX=700,WX=800,TX=1100,FX=1200;")
cut("set('zahn',MP.zahn(),DX,0,0);","\n","set('zi',FP.raum(0),ZX,0,0); SETS.zi.children.forEach(o=>{ if(Math.abs(o.position.x-4.6)<.01&&Math.abs(o.position.y-5.8)<.01) o.scale.setScalar(.0001); }); set('uhrt',YP.uhr(),UX,0,0); set('fas',YP.fassade(),WX,0,0); set('kla',FP.klasse(),TX,0,0); set('taf',FP.tafelwand(),FX,0,0);")
# Figuren
cut("  // ---- Milo (ohne und mit Pullover)","  // ---------- Requisiten ----------","""  // ---- Milo (Weste, Schlafanzug), Leo, Brautpaar, Baecker mit Riesenarmen, Lehrerin und die Stadt
  const hu=(a,i,y=.99,x=0,z=-.02)=>{ const h=YP.phut(i); h.position.set(x,y,z); h.rotation.z=(i%3-1)*-.13; a.J.head.add(h); a.ph=h; h.visible=false; return a; };
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const m=hu(add(actor(MI)),1,1.10), mj=add(actor({...MI,shirt:0x7fb6ee,sleeve:0x7fb6ee,dec:'pj',pants:0x7fb6ee,shoes:0xf4f4f8}));
  const LE={seed:41,skin:0xb87a4a,shirt:0x19b9b0,sleeve:0x19b9b0,dec:'hoodie',pants:0x34508c,shoes:0xffcf33,hair:'afro',hairC:0x221611,scale:.96}; const l=hu(add(actor(LE)),2,1.22);
  const br=add(actor({seed:71,skin:0xffd9b8,shirt:0xffffff,sleeve:0xffffff,dec:'pearls',skirt:0xffffff,hair:'bob',hairC:0x9a4f2a,lash:1,shoes:0xffffff,scale:1.02})); br.J.head.add(at(YP.schleier(),0,1.04,0));
  const gr=hu(add(actor({seed:72,skin:0xf0bd96,shirt:0x2a2f4a,sleeve:0x2a2f4a,dec:'suit',pants:0x2a2f4a,hair:'side',hairC:0x3a2418,shoes:0x15161f,scale:1.12})),4,1.06);
  const ba=add(actor({seed:73,skin:0xf3bf94,shirt:0xffffff,sleeve:0xf3bf94,dec:'apron',pants:0x4a5a78,hat:'chef',hair:'short',hairC:0x5a2f1a,must:0x5a2f1a,shoes:0x3a2a20,scale:1.12})); ba.J.armL.scale.set(1.9,1.12,1.9); ba.J.armR.scale.set(1.9,1.12,1.9);
  const le=add(actor({seed:74,skin:0x8d5a3a,shirt:0x8a5ac8,sleeve:0x8a5ac8,dec:'pearls',skirt:0x5a3f8a,hair:'bun',hairC:0x2a1a14,glasses:0x22283a,lash:1,shoes:0x3a2a50,scale:1.06}));
  const om=hu(add(actor({seed:56,skin:0xf5c8a6,shirt:0x3a86d8,sleeve:0x3a86d8,dec:'cardigan',skirt:0x2a5aa0,hair:'bun',hairC:0xeeeef4,browC:0xb8b8c4,glasses:0x22283a,old:1,lash:1,shoes:0xe2303c,scale:.96})),0,1.30,0,-.10);
  const bm=add(actor({seed:12,skin:0xf0bd96,shirt:0x22263a,dec:'mayor',pants:0x22263a,hat:'top',hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.1}));
  const li=hu(add(actor({seed:53,skin:0xffd9b8,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.80,head:1.08})),6,1.04);
  const to=hu(add(actor({seed:62,skin:0xf3bf94,shirt:0x2f9e5b,dec:'stripes',decC:'#ffffff',pants:0x34508c,shoes:0xffffff,hair:'spiky',hairC:0xd9a441,scale:.84})),5,1.12);
  const ki=hu(add(actor({seed:65,skin:0x8d5a3a,shirt:0xffcf33,sleeve:0xffcf33,dec:'bolt',decC:'#e2303c',pants:0x3a4a66,shoes:0xe2303c,hair:'short',hairC:0x1c1410,glasses:0x2f6fd0,scale:.82})),3,1.04);
  const bo=add(actor({seed:44,skin:0x8d5a3a,shirt:0x2f5fb0,dec:'mail',pants:0x24386e,shoes:0x1f2430,hairC:0x1c1410,hat:'cap',hatC:0x2f5fb0,scale:1.08}));
""")
# Requisiten
cut("  for(const [n,f] of Object.entries({pul:","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({haus:YP.haustuer,konf:()=>YP.konfetti(150),wel:YP.welle,wk0:YP.wunder,wk1:YP.wunder,str:YP.strauss,piz:YP.pizza,pk:YP.pkarton,stk0:YP.stueck,stk1:YP.stueck,stk2:YP.stueck,pad0:()=>YP.pad(),pad1:()=>YP.pad(0xe2303c),tv:YP.fernseher,wer:YP.wer,kal:()=>YP.kalJ('JAN','1'),torte:()=>FP.torte(3),bank:bench,knopf:HP.knopfP,decke:MP.decke,kissen:MP.kissen,tisch:()=>PP.tisch(1.15,1.45),fz:()=>YP.zettel([['I.O.U.',.18,120,'#e2303c'],['$50',.50,230,'#2f8f50'],['- Milo',.82,100]]),bru:()=>YP.zettel([['FRACTIONS',.14,90,'#2f6fd0'],['3/4 + 1/8',.42,130],['= 7/8',.68,140,'#2f8f50'],['A+',.90,90,'#e2303c']],'#fffaf0',1.5,1.8),klein:()=>FP.stuhl(0xe2303c),tafA:()=>EP.tafel((c,W,H)=>{ c.fillStyle='#fff'; c.font='900 118px Poppins'; c.fillText('3RD GRADE',W/2,H*.30); c.font='900 84px Poppins'; c.fillStyle='#ffe27a'; c.fillText('(AGAIN)',W/2,H*.60); }),mega:LP.megafon,lat:lampP})) pr(n,f());
  for(let i=0;i<6;i++) pr('we_'+i,sph(1,mat(0xf4f8ff,{roughness:.95}),20)); for(let i=0;i<6;i++) pr('fo'+i,YP.foto(i)); for(let i=0;i<5;i++) pr('fw'+i,YP.feuerwerk(5+i));
""")
rep("import * as YP from './yprops.js';","import * as YP from './yprops.js';\nimport * as EP from './eprops.js';")
# use(): Pullover-Reste raus, Partyhut an/aus
cut("a.id0??=a.st.id; if(!a.st.rac)","a.g.position.set(o.x??0,","if(a.ph) a.ph.visible=!!o.ph; ")
rep("if(0){ a.cape.visible=o.cape??![m,l].includes(a); if(a.cape.visible) a.cape.userData.live(t,{lift:o.lift??(o.pose==='run'?1.0:o.pose==='walk'?.34:.15),wind:o.wind??(o.pose==='run'?1:.35),seed:a.seed}); } ","")
# alles, was nur der Pullover-Short brauchte
cut("  // Hund: q = Bewegung","  // Sturm: k Staerke","")
cut("  const seil=(n,a,b)=>","  // Schneehaufen um die Beine","  const O_={};\n")
cut("  // Haltungen mischen, Drache am Kopf","  const V=new THREE.Vector3(); let sT=0;","")
rep("if(li.zahn) li.zahn.visible=false; ","")
# Die Turmuhr steht im Freien (Sterne, Schnee)
rep("const aus=!O.set||O.set==='W', nn=","const aus=!O.set||O.set==='W'||O.set==='uhrt'||O.set==='fas', nn=")
rep("env:['wtag']}","env:['wnacht']}")
rep("  const O_={};\n","  const O_={}; const shT=(id)=>{ const [a,k]=id.split('#'); return wt(a,+(k??0))-.05; };\n")
open('story.tpl.js','w').write(s); print(len(s))
