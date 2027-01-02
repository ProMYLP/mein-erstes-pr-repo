s=open('../ei/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("import { buildRooms } from './rooms.js';","import * as YP from './yprops.js';\nimport * as ADP from './adprops.js';\nimport * as BP from './bprops.js';\nimport * as OP from './oprops.js';\nimport * as AU from './auprops.js';\nimport * as ZP from './zprops.js';\nimport * as ZU from './zuprops.js';\n")
cut("  const TX=1100,FX=1200;","  const ST=stars(420,5);","""  const KX=400,WX=800,GX=1500;
  set('gl',ZU.gleis(),GX,0,0); set('amt',ZU.amt(),WX,0,0); set('kue',ADP.kuech(),KX,0,0);
""")
cut("  // ---- Milo, Gus, Ruby, Tommy, Leo, Kim, Direktorin, Mama","  // ---------- Requisiten ----------","""  // ---- Milo, Papa (gutes Hemd / Alltag), Mama (Lokfuehrerin), Bahnchef, Chad, Kinder, Fahrgaeste
  const MI={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94}; const m=add(actor(MI));
  const DA={seed:9,skin:0xf2b98e,hair:'messy',hairC:HC,scale:1.20,shirt:0xffffff,sleeve:0xffffff,dec:'plain',pants:0x34405e,shoes:0x5a3420,must:0x5d3718}; const da=add(actor(DA));
  const MA={seed:54,skin:0xffd3ae,shirt:0x24468a,sleeve:0x24468a,dec:'coat',decC:'#ffc933',skirt:0x1c3468,hair:'side',hairC:HC,lash:1,shoes:0xe2303c,scale:.98}; const ma=add(actor(MA));
  const bo=add(actor({seed:12,skin:0xf0bd96,shirt:0x1f3a6e,sleeve:0x1f3a6e,dec:'coat',decC:'#ffc933',pants:0x15213f,hat:'cap',hatC:0x1f3a6e,hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.14}));
  const ch=add(actor({seed:91,skin:0xf6c9a4,hairC:0xf2cb52,browC:0xc79a34,scale:1.0,shirt:0x2b2f4a,sleeve:0x2b2f4a,dec:'bolt',decC:'#ffd23e',pants:0x1d2233,shoes:0xffd23e,hair:'short'}));
  const li=add(actor({seed:53,skin:0xffd9b8,hair:'pig',hairC:0xd98a2f,lash:1,freckles:1,scale:.80,head:1.08,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e})), to=add(actor({seed:62,skin:0xf3bf94,hair:'spiky',hairC:0xd9a441,scale:.84,shirt:0x2f9e5b,dec:'stripes',decC:'#ffffff',pants:0x34508c,shoes:0xe2303c}));
  const om=add(actor({seed:31,skin:0xf4c8a6,shirt:0x9a6ad0,sleeve:0x9a6ad0,dec:'pearls',skirt:0x5f4a9a,hair:'bun',hairC:0xe4e4ec,browC:0xb8b8c4,old:1,glasses:1,lash:1,shoes:0x4a3a6a,scale:.92}));
  const p1=add(actor({seed:71,skin:0x8d5a3a,shirt:0x3a3f52,sleeve:0x3a3f52,dec:'suit',pants:0x2c3142,shoes:0x15161f,hair:'short',hairC:0x1c1410,glasses:1,scale:1.08})), p2=add(actor({seed:73,skin:0xffdcb8,shirt:0xffb93e,sleeve:0xffffff,dec:'stripes',decC:'#ffffff',skirt:0x2f9e8b,hair:'bob',hairC:0xb0502a,lash:1,shoes:0xffffff,scale:1.0})), p3=add(actor({seed:77,skin:0xc98a5c,shirt:0x4fb0c8,sleeve:0x4fb0c8,dec:'cardigan',pants:0x6a5a48,shoes:0x3a2a20,hair:'grey',hairC:0xffffff,must:0xffffff,old:1,scale:1.02}));
""")
cut("  const TF=(f)=>()=>EP.tafel(f);","  for(let i=0;i<26;i++){ const s=halo","""  const SP_=(L,o)=>()=>ZU.schildP(L,o);
  for(const [n,f] of Object.entries({zug:ZU.zug,sta:ZU.stashun,ente:PP.ente,ente2:PP.ente,mue:ZU.muetzE,mue2:ZU.muetzE,son:NP.sonnenbrille,kra:()=>EP.krawatte(0xe2303c),kra2:()=>EP.krawatte(0x2f7fe0),knopf:HP.knopfP,karte:ZU.karteZ,bk1:bench,weck:()=>ZU.weckS(3.0),weck0:()=>ZU.weckS(0),ei0:()=>ZU.eimer(0xe2303c),ei1:()=>ZU.eimer(0x2f7fe0),ei2:()=>ZU.eimer(0xffc933),pin:()=>ZU.pinsel(0xe2303c),roll:()=>ZU.rolle(10.5,2.2),lamp:ZU.lampe,gk:ZU.gkarte,koff:AU.koffer,
    s_hi:SP_(['HI ANNA!'],{w:2.3,h:.95,col:'#e2303c'}),s_zahn:SP_(['MILO LOST','A TOOTH!'],{w:2.3,h:1.35}),s_ente:SP_(['WE HAVE A','DUCK NOW'],{w:2.3,h:1.35}),s_miss:SP_(['I MISS','YOU'],{w:2.3,h:1.45,col:'#e2303c'}),s_dear:SP_(['DEAR ANNA, HOW WAS YOUR DAY?','MINE WAS OK. FIRST I GOT UP','AND THEN I MADE COFFEE AND','THEN MILO ASKED ME WHERE HIS','OTHER SOCK WAS AND I SAID','THAT IS A VERY GOOD QUESTION,','BECAUSE WHERE DO THEY ALL GO','AND THEN THE DUCK CAME IN AND'],{w:2.5,h:1.7}),s_leer:SP_([''],{w:2.3,h:1.35}),s_plan:SP_(['NEXT TRAIN','5:14 - 5:25','(TAKE YOUR TIME)'],{w:2.5,h:1.6,col:'#2f6fd0'}),
    taf:ZU.tafel_,kl0:()=>ZU.klecks(0xe2303c),kl1:()=>ZU.klecks(0x2f7fe0),kl2:()=>ZU.klecks(0xffc933),stift:ZU.stift,s_stat:SP_(['STATION'],{w:2.3,h:.9}),strau:YP.strauss,preis:()=>EP.schild(['$9.99'],.42,.24,'#ffe27a','#c4302c','#c4302c')})) { const q=f(); if(q) pr(n,q); }
  for(let i=0;i<4;i++) pr('pk'+i,ZU.postk(i)); for(let i=0;i<9;i++) pr('co'+i,GP.cookie(.62)); for(let i=0;i<8;i++) pr('we'+i,ZU.strich());
  for(let i=1;i<=4;i++){ const q=new THREE.Sprite(numMat(String(i),i===4?['#fff6c9','#ff5a3f']:['#ffffff','#ffd21f'])); q.renderOrder=6; pr('nz'+i,q); } for(let i=0;i<3;i++){ const q=new THREE.Sprite(numMat('Z',['#ffffff','#a8c8ff'])); q.renderOrder=6; pr('zz'+i,q); }
""")
rep("const KY=['hi','si','f','cl']","""Object.assign(HI,{ hoch:[[0,'#2a7be0'],[.45,'#62b4f4'],[.72,'#bfe4fa'],[1,'#e8f6ff']], stube:[[0,'#ffe2c4'],[1,'#fff2dc']], amtl:[[0,'#c8d8e8'],[1,'#e8f0f6']], abendg:[[0,'#5a78c8'],[.40,'#e8a088'],[.62,'#ffc878'],[1,'#ffe8b8']], einst:[[0,'#5fa0e8'],[.42,'#a8d4f4'],[.62,'#ffe9c0'],[1,'#fff4dc']], spaet:[[0,'#3a4fb8'],[.40,'#c87aa8'],[.62,'#ffb070'],[1,'#ffe0a8']] });
Object.assign(EN,{ hoch:{hc:0xe0f0ff,hg:0xa8c0a0,hi:1.35,sc:0xfff0d2,si:2.9,f:1.6,fog:0xc8e6f8,cl:.6}, stube:{hc:0xfff2e0,hg:0xc8b0a0,hi:1.1,sc:0xffe8c8,si:2.0,f:1.25,fog:0xffe8d0,cl:0}, amtl:{hc:0xf2f6ff,hg:0xb0a898,hi:1.15,sc:0xfff0dc,si:2.0,f:1.2,fog:0xdfe8f0,cl:0}, abendg:{hc:0xffd8b8,hg:0x9a8078,hi:1.12,sc:0xffb868,si:2.6,f:1.25,fog:0xf4c49a,cl:.4}, einst:{hc:0xfff4e4,hg:0xb8a888,hi:1.25,sc:0xffdfa8,si:3.0,f:1.5,fog:0xfbead0,cl:.55}, spaet:{hc:0xffd0c0,hg:0x8a7098,hi:1.15,sc:0xffb070,si:2.4,f:1.2,fog:0xe8a898,cl:.3} });
const KY=['hi','si','f','cl']""")
cut("  // Tafelseite: Ei auf dem roten Stuhl","  // Arm zeigt auf einen Punkt","""  const RN=(i,k)=>{ const v=Math.sin(i*127.1+k*311.7)*43758.5453; return v-Math.floor(v); };
  const onCam=(n,x,y,z,s=1,rx=0,ry=0,rz=0)=>{ const o=P[n]; o.visible=true; cam.updateMatrixWorld(); o.position.set(x,y,z).applyMatrix4(cam.matrixWorld); o.quaternion.copy(cam.quaternion).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(s); return o; };
  const wehe=(L)=>L.forEach(([x,y,z,a,b=.5,c=1],i)=>{ if(i<8){ const q=prop('we'+i,x,y,z,0); q.scale.set(a,a*b,a*c); } });
""")
open('story.tpl.js','w').write(s); print(len(s))
