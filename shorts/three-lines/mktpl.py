s=open('../malen/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("import * as KP from './kprops.js';","import * as HP from './hprops.js';\nimport * as NP from './nprops.js';")
cut("  const KX=600;","  const cam=new THREE","  set('mond',NP.mondland(),0,0,0); set('zi',FP.raum(1),0,0,5); const ST=stars(420,5); ST.scale.setScalar(3.6); ST.material.size=4.2; ST.visible=false; out.add(ST);\n")
cut("  // ---- Milo, Schwester, Mama","  // ---------- Requisiten ----------","""  // ---- der NPC (auch ohne Hose, als Astronaut, als Zombie), Mia (klein, erwachsen) und die Spieler
  const NPC={seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94};
  const np=add(actor(NPC)), nb=NP.boxer(add(actor({...NPC,pants:0xf6c39a})));
  const as=hut(add(actor({...NPC,shirt:0xf4f6fb,sleeve:0xf4f6fb,pants:0xf4f6fb,shoes:0xff8427,dec:'stripes',decC:'#ff8427',hand:0xe4e8f2})),PP.helmglas());
  const zo=add(actor({...NPC,skin:0x8fc46a,sleeve:0xd8c8a0,pants:0x3a4a66,shoes:0x5a4a3a,hairC:0x4a3420,browC:0x4a3420,blush:0,freckles:0}));
  const ohr=(a,c=0xff6fb5)=>{ const g=new THREE.Group(); for(const s of [-1,1]){ const o=new THREE.Mesh(new THREE.ConeGeometry(.19,.34,4),mat(c)); o.position.set(s*.30,1.10,.06); o.rotation.set(0,PI/4,-s*.18); o.castShadow=true; g.add(o); } g.add(at(rbox(1.02,.08,.20,mat(c),.03),0,.93,.06)); a.J.head.add(g); return a; };
  const MIA={seed:21,skin:0xd99a6c,shirt:0x7a5cff,sleeve:0x7a5cff,dec:'hoodie',pants:0x2b3a55,shoes:0xffd23e,hair:'pony',hairC:0x3a2018,lash:1,pack:0xffd23e,scale:.84,head:1.08};
  const mi=ohr(add(actor(MIA))), ma=add(actor({...MIA,pack:null,dec:'stripes',decC:'#ffd23e',glasses:0x22283a,scale:1.10,head:1}));
  const p1=add(actor({seed:31,skin:0xffd9b8,shirt:0xe2303c,sleeve:0xe2303c,dec:'bolt',pants:0x22283a,shoes:0xffffff,hair:'spiky',hairC:0xffd23e,scale:1.0})); { const b=NP.sonnenbrille(); b.position.set(0,.49,.47); p1.J.head.add(b); }
  const p2=add(actor({seed:32,skin:0x8d5a3a,shirt:0x2f7de0,sleeve:0x2f7de0,dec:'hoodie',pants:0x22283a,shoes:0xffffff,hair:'short',hairC:0x1d1418,hat:'cap',hatC:0x2fbf71,scale:1.06}));
  const p3=(()=>{ const a=add(actor({seed:33,skin:0xf6c39a,shirt:0xc3ccdd,sleeve:0xaab5ca,dec:'plain',pants:0x8e9ab4,shoes:0x8e9ab4,hair:null,scale:1.06})); a.J.head.add(DP.helm(0x2f6fd0)); return a; })();
  const p4=add(actor({seed:34,skin:0xffd3ae,shirt:0x18b7a6,sleeve:0x18b7a6,dec:'heart',pants:0xffffff,skirt:0x18b7a6,shoes:0xffd23e,hair:'pig',hairC:0xff6fb5,browC:0xb03a78,lash:1,scale:.94}));
  const p5=add(actor({seed:35,skin:0xc98a5c,shirt:0xf2b134,sleeve:0xf2b134,dec:'plaid',pants:0x34508c,shoes:0xe2303c,hair:'afro',hairC:0x35c26a,browC:0x1f7a40,scale:.98}));
""")
cut("  pr('dra',DP.drache());","  for(let i=0;i<26;i++){ const s=halo","""  pr('dra',DP.drache()); pr('hu',NP.huhn(1));
  for(const [n,f] of Object.entries({ex:()=>NP.ausruf(),wu:()=>NP.wuerfel(),ka:NP.kammP,sch:NP.schnabelP,taf:()=>NP.tafelQ([['NEW QUEST',.15,96,'#8a4a1a'],['SUBSCRIBE!',.46,170,'#e2303c'],['REWARD:  1 CHICKEN',.79,78,'#2a1a12']]),tor:NP.tor,hs:()=>NP.himmelschrift([['THIS  GAME',.24,150,'#ffffff'],['SHUTS DOWN TODAY',.68,150,'#ffe25a']]),tru:NP.truhe,g0:()=>NP.grab(),g1:()=>NP.grab('OUCH'),g2:()=>NP.grab('BRB'),g3:()=>NP.grab(),arm:()=>NP.armlos(0x8fc46a,0xd8c8a0),fl:()=>NP.flagge('OUR MOON'),pc:NP.pc,kart:NP.kart,bri:NP.brilleF,spiess:NP.spiess,schi:()=>NP.pappschild(),je:()=>NP.jeans(),stu:()=>FP.stuhl(0x7a5cff),px:()=>NP.pixel(90),ente:()=>PP.ente(1),hose:()=>SP.hose(0x3a66a8),feu:DP.feuer,feu2:()=>DP.feuer(26),sw0:DP.schwert3,erde:PP.erde,tis:()=>PP.tisch(1.15,1.5),bo:()=>XP.book(),fbow:()=>GP.brolly(),hel:()=>PP.helmglas()})) pr(n,f());
  for(let i=0;i<14;i++) pr('mz'+i,LP.muenze()); { const o=HP.regenP(420); pr('reg',o); }
""")
cut("  // Kritzelwesen, Drache, Pferd: Platz + Bewegung","  // Arm zeigt auf einen Punkt","""  // Drache, Huhn: Platz + Bewegung
  const kr=(n,o={},q={})=>{ const g=prop(n,o.x??0,o.y??0,o.z??0,0,o.s??1); g.rotation.order='YXZ'; g.rotation.set(o.rx??0,o.ry??0,o.rz??0); if(o.fl) g.scale.x*=-1; g.userData.live(o.t??t,q); return g; };
  const dra=(o={},q={})=>kr('dra',{x:0,z:-9,...o},q);
  const huhn=(o={},q={})=>kr('hu',o,q);
  // Huhn in den Armen einer Figur
  const huhnArm=(a,q={},o={})=>{ const g=onJ(a,'spine','hu',o.x??0,o.y??-.12,o.z??.96,o.k??.60,o.rx??0,o.ry??0,o.rz??0); g.userData.live(t,q); return g; };
  // Ausrufezeichen, Muenzen, Namen, Regen
  const ruf=(a,k=1,dy=0)=>{ const g=a.g.position; const h=(a.top+.30)*a.g.scale.y; prop('ex',g.x,g.y+h+.10*S_(t*4)+dy,g.z,.35*S_(t*2.2),k); };
  const nam=(a,s,c='#ffffff',dy=0)=>{ const g=a.g.position; O.nm.push([g.x,g.y+(a.top+.32)*a.g.scale.y+dy,g.z,s,c]); };
  const muenzen=(L)=>L.forEach(([x,y,z,k=1],i)=>{ if(k>0&&i<14) prop('mz'+i,x,y+.10*S_(t*3+i),z,t*3+i*.7,2.0*k); });
  const regen=(x,y,z,o={})=>{ const g=P.reg; g.visible=true; g.position.set(x,y,z); g.scale.setScalar(1); g.rotation.set(0,0,0); g.userData.live(t,o.w??14,o.h??12,o.d??12,o.v??15); };
  // der NPC steht stramm: nur ganz kleine Bewegungen
  const steif=(J)=>{ J.spine.rotation.set(0,0,.012*S_(t*2.4)); J.armL.rotation.set(.02,0,.13); J.armR.rotation.set(.02,0,-.13); J.elbL.rotation.set(-.10,0,0); J.elbR.rotation.set(-.10,0,0); J.head.rotation.set(0,0,.02*S_(t*2.4+1)); };
  const wink=(J)=>{ steif(J); const w=Math.round(S_(t*9)*2)/2; J.armR.rotation.set(-.15,0,-2.50); J.elbR.rotation.set(0,0,-.30-.45*w); };   // eckiges Winken
  const N=(o={})=>use(np,{mood:'npc',arm:steif,...o}), NB=(o={})=>use(nb,{mood:'npc',arm:steif,...o});
  const pf=(a,o={})=>use(a,{pose:'run',mood:'grin',...o});
""")
cut("  // Haltungen mischen, Drache am Kopf ausrichten","  const draK=","""  // Haltungen mischen, Drache am Kopf ausrichten
""")
rep("if(O.zl) O.zl.forEach(q=>{ const v=cV.set(q[0],q[1],q[2]).project(cam); q[5]=(v.x*.5+.5)*1080; q[6]=(-v.y*.5+.5)*1920; }); for(const L of [O.tags,O.inch,O.vl]) L.forEach","for(const L of [O.tags,O.inch,O.vl,O.nm]) L.forEach")
rep("O={fg:[],tags:[],inch:[],vl:[],env:['tag']};","O={fg:[],tags:[],inch:[],vl:[],nm:[],chat:[],env:['tag']};")
rep("q.px=(v.x*.5+.5)*1080; q.py=(-v.y*.5+.5)*1920; });","q.px=(v.x*.5+.5)*1080; q.py=(-v.y*.5+.5)*1920; q.pz=v.z; });")
open('story.tpl.js','w').write(s); print(len(s))
