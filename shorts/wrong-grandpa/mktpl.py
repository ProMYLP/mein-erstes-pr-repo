s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as ADP from './adprops.js';\nimport * as UP from './uprops.js';\nimport * as AU from './auprops.js';\nimport * as ZU from './zuprops.js';\nimport * as PA from './paprops.js';\n")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const KX=400,WX=800,BX=1200,FX=1900,GX=1500;
  set('hof',AU.hof(),GX,0,0); set('kue',ADP.kuech(),KX,0,0); set('post',PA.post(),WX,0,0); set('zim',PA.schlafz(),BX,0,0); set('fro',PA.pfront(),FX,0,0);
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo (Alltag, Schlafanzug), Mama, langer Opa, eigener Opa (klein und rund), Postbote, Postbeamter, Nachbar, Oma
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94}; const m=add(actor(MI)), mp=add(actor({...MI,shirt:0x8fc4f0,sleeve:0x8fc4f0,dec:'pj',pants:0x8fc4f0,shoes:0xe8573f}));
  const ma=add(actor({seed:54,skin:0xffd3ae,shirt:0x2fa87a,dec:'apron',skirt:0x34508c,hair:'side',hairC:HC,lash:1,shoes:0xe2303c,scale:1.08}));
  const lo=add(actor({seed:27,skin:0xf0c4a2,shirt:0x6a2f7a,sleeve:0x6a2f7a,dec:'suit',pants:0x3c3f66,shoes:0x1d1a28,hair:'grey',hairC:0xf4f4f8,browC:0xc8c8d4,old:1,hat:'top',hand:0xffffff,lb:2.9,la:2.0,lw:.80,aw:.86,scale:1.0}));
  const op=add(actor({seed:36,skin:0xf2c3a0,shirt:0x5a9a4a,sleeve:0x5a9a4a,dec:'cardigan',pants:0x7a5a3a,shoes:0x3a2a20,hair:'grey',hairC:0xf4f4f8,browC:0xc8c8d4,must:0xf4f4f8,glasses:1,old:1,hat:'flat',scale:.80,head:1.10}));
  const oq=add(actor({seed:36,skin:0xf2c3a0,shirt:0x5a9a4a,sleeve:0x5a9a4a,dec:'cardigan',pants:0x7a5a3a,shoes:0x3a2a20,hair:'grey',hairC:0xf4f4f8,browC:0xc8c8d4,must:0xf4f4f8,glasses:1,old:1,scale:.80,head:1.10}));
  const bo=add(actor({seed:44,skin:0x8d5a3a,hairC:0x1c1410,hat:'cap',hatC:0x2f5fb0,scale:1.08,shirt:0x2f5fb0,dec:'mail',pants:0x24386e,shoes:0x1f2430}));
  const cl=add(actor({seed:19,skin:0xf3c6a0,hairC:0x8a8a98,hair:'short',glasses:1,must:0x8a8a98,scale:1.05,shirt:0x2f62ae,sleeve:0xffffff,dec:'mail',pants:0x24386e,shoes:0x1f2430}));
  const nb=add(actor({seed:78,skin:0xc98a5c,shirt:0xf2a03d,sleeve:0xf2a03d,dec:'plaid',pants:0x4a5a7a,shoes:0x3a2a20,hair:'grey',hairC:0xffffff,old:1,scale:1.0}));
  const gm=add(actor({seed:31,skin:0xf4c8a6,shirt:0xff8fb0,sleeve:0xff8fb0,dec:'pearls',skirt:0x8a4a7a,hair:'bun',hairC:0xe8e8f0,browC:0xb8b8c4,old:1,glasses:1,lash:1,blush:1,shoes:0xe2303c,scale:.90}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  for(const [n,f] of Object.entries({kist:PA.kistP,kist2:PA.kistP,eti:PA.etikett,marke:PA.marke,foto:PA.foto,zwirb:PA.zwirb,bauch:PA.bauchO,ket:PA.ket,ket2:PA.ket,schl:PA.schlange,strk:PA.strahlK,tas:PA.becher,kam:()=>PA.kamm(0x2f7fe0),kam2:()=>PA.kamm(0xe2303c),ham:PA.hammer,zb1:()=>PA.zahnb(0x2f9e5b),zb2:()=>PA.zahnb(0xe2303c),sch1:PA.schaum,sch2:PA.schaum,ballf:PA.ballF,rad:PA.rad,beine:PA.beineF,kar:PA.karren,dck:PA.deckeB,stift:ZU.stift,lampe:ZU.lampe,buch:()=>XP.book('THE','TINY','KING','#2f6fd0'),
    tisch:()=>PP.tisch(1.15,1.5),mund:PA.mund,latz:PA.latz,gu1:PA.guck,gu2:PA.guck,deliv:PA.deliv,stem:ADP.stempelh,mond:AU.mond,pan:()=>PR.pancakes(5),tel1:()=>ADP.teller(.52),tel1b:()=>ADP.teller(.52),hnd:()=>UP.hand(0xf2c3a0,0x5a9a4a),hock:()=>ADP.stuhl(0xe8573f,.34,.85),st_a:()=>ADP.stuhl(0xb8743c,.80,.95),st_b:()=>ADP.stuhl(0xb8743c,.80,.95),knopf:HP.knopfP,schu:GP.bowl,loef:GP.spoon,strau:YP.strauss,koff:AU.koffer,bk:AU.kasten,kon:()=>YP.konfetti(60)})) { const q=f(); if(q) pr(n,q); }
  for(let i=0;i<6;i++) pr('no'+i,PA.noteT(i)); for(let i=1;i<=5;i++) pr('kk'+i,PA.karteK(i)); for(let i=0;i<8;i++) pr('we'+i,ZU.strich()); for(let i=0;i<3;i++){ const q=new THREE.Sprite(numMat('Z',['#ffffff','#a8c8ff'])); q.renderOrder=6; pr('zz'+i,q); }
""")
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ hoch:[[0,'#2a7be0'],[.45,'#62b4f4'],[.72,'#bfe4fa'],[1,'#e8f6ff']], stube:[[0,'#ffe2c4'],[1,'#fff2dc']], amtl:[[0,'#c8d8e8'],[1,'#e8f0f6']], abendg:[[0,'#5a78c8'],[.40,'#e8a088'],[.62,'#ffc878'],[1,'#ffe8b8']], morgen:[[0,'#5fa8f0'],[.5,'#a8d8f8'],[1,'#fff2d0']], nachtw:[[0,'#0c1238'],[.5,'#1c2a66'],[1,'#3a4a90']], zimn:[[0,'#141c4e'],[1,'#2a3570']], zimt:[[0,'#cfe4ff'],[1,'#fff2dc']], traur:[[0,'#5f86b8'],[.5,'#9fb8cc'],[1,'#d8dcd8']] });
Object.assign(EN,{ hoch:{hc:0xe0f0ff,hg:0xa8c0a0,hi:1.35,sc:0xfff0d2,si:2.9,f:1.6,fog:0xc8e6f8,cl:.6}, stube:{hc:0xfff2e0,hg:0xc8b0a0,hi:1.1,sc:0xffe8c8,si:2.0,f:1.25,fog:0xffe8d0,cl:0}, amtl:{hc:0xf6f4ff,hg:0xb8a898,hi:1.15,sc:0xfff0dc,si:2.0,f:1.2,fog:0xe8ecf0,cl:0}, abendg:{hc:0xffd8b8,hg:0x9a8078,hi:1.12,sc:0xffb868,si:2.6,f:1.25,fog:0xf4c49a,cl:.4}, morgen:{hc:0xe8f2ff,hg:0xb0b8a0,hi:1.3,sc:0xffeac0,si:2.8,f:1.5,fog:0xd8ecf4,cl:.5}, nachtw:{hc:0x8fa4e8,hg:0x4a5070,hi:.80,sc:0xa8bcff,si:1.0,f:.85,fog:0x2a3570,cl:.1}, zimn:{hc:0x9ab0f0,hg:0x5a5880,hi:.72,sc:0xb0c0ff,si:.75,f:.75,fog:0x3a4680,cl:0}, zimt:{hc:0xfff6e8,hg:0xc8b8a8,hi:1.15,sc:0xffeec8,si:2.2,f:1.3,fog:0xf4ecd8,cl:0}, traur:{hc:0xdce8f8,hg:0x98a098,hi:1.15,sc:0xf0e8d8,si:1.7,f:1.3,fog:0xb8c8d4,cl:.8} });
const KY=['hi','si','f','cl']""")
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
  const onCam=(n,x,y,z,s=1,rx=0,ry=0,rz=0)=>{ const o=P[n]; o.visible=true; cam.updateMatrixWorld(); o.position.set(x,y,z).applyMatrix4(cam.matrixWorld); o.quaternion.copy(cam.quaternion).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(s); return o; };
  const wehe=(L)=>L.forEach(([x,y,z,a,b=.5,c=1],i)=>{ if(i<8){ const q=prop('we'+i,x,y,z,0); q.scale.set(a,a*b,a*c); } });
""")
open('story.tpl.js','w').write(s); print(len(s))
