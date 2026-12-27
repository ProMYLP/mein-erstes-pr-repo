s=open('../hunde/story.tpl.js').read()
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[(j+len(b)) if incl_b else j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("import * as HP from './hprops.js';","import * as KP from './kprops.js';\nimport * as DP from './dprops.js';")
cut("  set('halle',HP.halle(),0,0,0);","  const cam=new THREE","  const KX=600; const RR=buildRooms(toLam); set('kit',RR.sets.kit,KX,0,0,0); set('bahn',DP.bahn(tree,bush),0,0,0); const ST=stars(420,5); ST.scale.setScalar(3.6); ST.material.size=4.2; ST.visible=false; out.add(ST);\n")
cut("  const {HX,HZ,stY,stZ,SH,SD,RAMP,rampY}=HP;","  // ---------- Requisiten ----------","""  const hut=(a,h,k=1)=>{ h.scale.setScalar(k); a.J.head.add(h); return a; };
  // ---- Milo, Schwester, Mama, Kuenstlerin, Buergermeister, Polizist, Leute
  const m=add(actor({seed:3,skin:0xf6c39a,shirt:0xff8427,sleeve:0xfff1da,dec:'vest',pants:0x3a66a8,shoes:0xf7f8fc,hairC:HC,freckles:1,hair:'messy',scale:.94}));
  const li=add(actor({seed:53,skin:0xffd9b8,shirt:0xff4f97,sleeve:0xffffff,dec:'heart',pants:0xffffff,skirt:0xff4f97,shoes:0xffd23e,hair:'pig',hairC:HC,lash:1,freckles:1,scale:.80,head:1.1}));
  const mu=add(actor({seed:54,skin:0xffd3ae,shirt:0x2fa87a,dec:'apron',skirt:0x34508c,hair:'side',hairC:HC,lash:1,shoes:0xe2303c,scale:1.1}));
  const ar=hut(add(actor({seed:45,skin:0xc98a5c,shirt:0xffffff,sleeve:0xffffff,dec:'stripes',decC:'#2a3b7a',pants:0x22283a,hair:'bob',hairC:0x1d1418,lash:1,shoes:0xe2303c,scale:1.06})),DP.bareett(0xd8324a));
  const bm=add(actor({seed:12,skin:0xf0bd96,shirt:0x22263a,dec:'mayor',pants:0x22263a,hat:'top',hair:'grey',hairC:0xe8e8ee,must:0xe8e8ee,old:1,shoes:0x15161f,scale:1.1}));
  const po=hut(add(actor({seed:44,skin:0xf0bd96,shirt:0x2f4a8f,sleeve:0x2f4a8f,dec:'mail',pants:0x24386e,hair:'grey',hairC:0x6a4a34,must:0x6a4a34,shoes:0x12141f,scale:1.12})),DP.polizei());
  const om=add(actor({seed:56,skin:0xf5c8a6,shirt:0x8a6fc0,sleeve:0x8a6fc0,dec:'pearls',skirt:0x6a4fa0,hair:'bun',hairC:0xeeeef4,browC:0xb8b8c4,glasses:0x22283a,old:1,lash:1,shoes:0xe2303c,scale:.98}));
  const ki=add(actor({seed:59,skin:0x8d5a3a,shirt:0x2f9e5b,dec:'hoodie',pants:0x2b3a55,hair:'afro',hairC:0x1d1418,scale:.90}));
  const kl=add(actor({seed:51,skin:0xffd9b8,shirt:0xe2453c,dec:'stripes',pants:0x3a66a8,shoes:0xffffff,hair:'spiky',hairC:0xd9a441,scale:.72,head:1.2}));
  const k1=add(actor({seed:71,skin:0xe5a577,shirt:0x18b7a6,dec:'stripes',pants:0x2b3a55,hair:'side',hairC:0x1d1418,lash:1,scale:.88})), k3=add(actor({seed:73,skin:0xf3bf94,shirt:0xf2b134,dec:'plaid',pants:0x34508c,hair:'bob',hairC:0xb04a1f,lash:1,freckles:1,scale:.92}));
  const RI={skin:0xf6c39a,shirt:0xc3ccdd,sleeve:0xaab5ca,dec:'plain',pants:0x8e9ab4,shoes:0x8e9ab4,hair:null,scale:1.12}; const ritter=(sd,c)=>{ const a=add(actor({...RI,seed:sd})); a.J.head.add(DP.helm(c)); const g=new THREE.Group(); g.add(at(rbox(.80,.92,.10,mat([0x2f6fd0,0xe2303c,0x3c9f4a][sd%3],{roughness:.8}),.05),0,.42,.31),at(rbox(.56,.56,.10,mat(0xc3ccdd,{roughness:.3}),.16),-.76,.86,.28),at(rbox(.56,.56,.10,mat(0xc3ccdd,{roughness:.3}),.16),.76,.86,.28)); for(const x of [-1,1]) g.add(at(rbox(.62,.34,.66,mat(0xc9d2e3,{roughness:.28}),.14),x*.78,1.00,0)); g.add(at(rbox(.14,.44,.06,mat(0xffc93a,{roughness:.3}),.03),0,.50,.37),at(rbox(.40,.14,.06,mat(0xffc93a,{roughness:.3}),.03),0,.56,.37)); bake(g); a.J.spine.add(g); return a; };
  const r0=ritter(90,0x2f6fd0), r1=ritter(91,0xe2303c), r2=ritter(92,0x3c9f4a);
""")
cut("  for(const [n,f] of Object.entries(HP.HUNDE))","  for(let i=0;i<26;i++){ const s=halo","""  pr('dra',DP.drache()); pr('ph',DP.pferd3()); pr('ph1',DP.pferd3({nr:'1'})); pr('ph2',DP.pferd3({c:0x2b2730,ma:[0xffc233,0xffe08a],nr:'3'})); pr('ph3',DP.pferd3({c:0xd99a4e,ma:[0xfff4dc,0xffe0a8],nr:'7'}));
  for(const [n,f] of Object.entries({kpf:KP.krPferd,kat:KP.krKatze,tor:KP.krTorte,gary:KP.krGary,gary2:KP.krGary,knopf:KP.krKnopf,plk:()=>KP.plakat(1.7),plk2:()=>KP.plakat(1.7),bi0:()=>KP.bild('buerger',1.3),bi1:()=>KP.bild('oma',1.2),bi2:()=>KP.bild('drache',2.3),bi3:()=>KP.bild('herz',1.1),bi4:()=>KP.bild('katze',1.2),sta0:DP.staffelei,sta1:DP.staffelei,sta2:DP.staffelei,sta3:DP.staffelei,lein:()=>DP.staffelei(3.5,4.4),w0:()=>DP.wachs(0xe0353b),w1:()=>DP.wachs(0x2f7de0),w2:()=>DP.wachs(0xe0353b,.62),box:DP.stiftbox,gum:DP.gummi,pin:DP.pinsel,pal:DP.palette,snc:DP.schildV,tue:DP.tuete,bn0:DP.beine,bn1:DP.beine,bn2:DP.beine,bn3:DP.beine,dek:DP.deckung,pok:DP.pokal,fa0:()=>DP.falter(),fa1:()=>DP.falter('#4fb0ff','#fff3b0'),fa2:()=>DP.falter('#ff8a2f','#ffe06a'),eis:DP.eisbunt,feu:DP.feuer,feu2:()=>DP.feuer(16),ente:()=>PP.ente(1),bal:()=>PP.ballons(3),hel:()=>DP.helm(0xe2303c),sw0:DP.schwert3,sw1:DP.schwert3,sw2:DP.schwert3,sh0:()=>DP.schild3('#2f6fd0'),sh1:()=>DP.schild3('#e2303c'),sh2:()=>DP.schild3('#3c9f4a'),tis:()=>PP.tisch(1.15,1.5)})) pr(n,f());
  { const w=()=>new THREE.MeshLambertMaterial({color:0xfffdf6,side:THREE.DoubleSide}); const q=new THREE.Mesh(new THREE.PlaneGeometry(1,1),w()); q.receiveShadow=true; pr('pap',grp(q)); const q2=new THREE.Mesh(new THREE.PlaneGeometry(1,1),w()); pr('pap2',grp(q2)); const h=grp(at(rbox(.38,.28,.42,0xf6c39a,.09),0,0,0),at(rbox(.14,.22,.16,0xf6c39a,.06),.17,0,.2),at(rbox(.42,.42,.48,0xfff1da,.08),0,.02,-.44)); bake(h); pr('hnd',h); const h2=grp(at(rbox(.38,.28,.42,0xc98a5c,.09),0,0,0),at(rbox(.14,.22,.16,0xc98a5c,.06),-.17,0,.2),at(rbox(.44,.44,1.5,0xffffff,.08),0,.02,-.95)); bake(h2); pr('hnd2',h2); }
  // perfekte Bilder: das echte Ding, einmal auf die Leinwand gerechnet
  const FOTO=(obj,p,l,f,bg='#fffaf0',W_=512,H_=640)=>{ const sc=new THREE.Scene(); sc.background=new THREE.Color(bg); sc.add(new THREE.HemisphereLight(0xffffff,0xd8c8c0,2.4)); const d=new THREE.DirectionalLight(0xfff4e0,2.0); d.position.set(-4,8,9); sc.add(d); sc.add(obj); const c=new THREE.PerspectiveCamera(f,W_/H_,.1,100); c.position.set(...p); c.lookAt(new THREE.Vector3(...l)); const rt=new THREE.WebGLRenderTarget(W_,H_,{type:THREE.HalfFloatType,samples:4}); rt.texture.anisotropy=8; const paint=()=>{ r.setRenderTarget(rt); r.render(sc,c); r.setRenderTarget(null); }; return {t:rt.texture,paint,obj,c}; };
  const F_eis=FOTO(DP.eisbunt(),[0,1.7,9.6],[0,1.60,0],26); F_eis.paint();
  const F_pf=(()=>{ const o=DP.pferd3(); o.rotation.y=1.15; o.userData.live(1.1,{}); return FOTO(o,[0,2.6,13],[.2,2.35,0],28); })(); F_pf.paint();
  const F_ri=[[93,0x2f6fd0],[94,0xe2303c],[95,0x3c9f4a]].map(([sd,c])=>{ const a=actor({...RI,seed:sd}); a.J.head.add(DP.helm(c)); a.face('smug'); a.g.remove(a.blob); const f=FOTO(a.g,[0,2.0,10.5],[0,1.95,0],26); f.paint(); return f; });
  const F_dr=FOTO(DP.drache(),[0,7.0,24],[0,5.6,0],27,'#cfe8f2',768,966); const F_dk=FOTO(DP.drache(),[.0,8.2,9.6],[0,8.05,0],34,'#cfe8f2',896,1126);
  const blatt=(n,t)=>{ const q=P[n].userData.blatt.material; if(q.map!==t){ const neu=!q.map!==!t; q.map=t; if(neu) q.needsUpdate=true; } }; const KT={katze:KP.bildT('katze')};
""")
cut("  // Hund: q = Bewegung, siehe tier().live","  const V=new THREE.Vector3(); let sT=0;","""  // Kritzelwesen, Drache, Pferd: Platz + Bewegung
  const kr=(n,o={},q={})=>{ const g=prop(n,o.x??0,o.y??0,o.z??0,0,o.s??1); g.rotation.order='YXZ'; g.rotation.set(o.rx??0,o.ry??0,o.rz??0); if(o.fl) g.scale.x*=-1; g.userData.live(o.t??t,q); return g; };
  const dra=(o={},q={})=>kr('dra',{x:0,z:-9,...o},q);
  const staf=(n,x,z,ry,tex,s=1)=>{ const g=prop(n,x,0,z,ry,s); blatt(n,tex??null); return g; };
  const RIT=(a,i,o={})=>{ const J=use(a,{mood:'smug',...o}); if(o.waffe!==0){ onJ(a,'handR','sw'+i,0,-.02,.10,.95,o.swx??-.15,0,0); onJ(a,'handL','sh'+i,.06,.10,.34,.82,o.shx??0,0,0); } return J; };
  // Arm zeigt auf einen Punkt
  const ziel=(J,sd,T,e=0)=>{ const A=J['arm'+sd]; A.parent.updateWorldMatrix(true,false); const v=A.parent.worldToLocal(T.clone()).sub(A.position).normalize(); A.quaternion.setFromUnitVectors(new THREE.Vector3(0,-1,0),v); J['elb'+sd].rotation.set(e,0,0); };
  // Haltungen mischen, Drache am Kopf ausrichten
  const QD={n:[.10,.05,.0,-.10],al:[-.35,0,.25,-1.05],ar:[-.35,0,.25,-1.05],li:[0,0],tx:[-.30,.10,.10,.08,.10,.10],bx:0,by:0,bz:0,byy:0,w:0,j:0,sp:0,ny:0,nz:0,hy:0,hz:0,fl:0}; const mix=(a,b,k)=>{ const o={...a,...b}; for(const q of new Set([...Object.keys(a),...Object.keys(b)])){ const A=a[q]??QD[q],B=b[q]??QD[q]; if(Array.isArray(A)&&Array.isArray(B)) o[q]=A.map((v,i)=>lerp(v,B[i],k)); else if(typeof A==='number'&&typeof B==='number') o[q]=lerp(A,B,k); else o[q]=k<.5?(A??B):(B??A); } return o; };
  const draK=(kx,kz,o,q,q0)=>{ const g=dra({...o,x:0,z:0},q0??q); g.updateMatrixWorld(true); const h=g.userData.kopf(0,.9,.6); g.position.x+=kx-h.x; g.position.z+=kz-h.z; if(q0) g.userData.live(t,q); g.updateMatrixWorld(true); return g; };
  const SITZ={byy:-1.05,li:[-1.42,-1.42],sp:.30,w:.25,tx:[-.05,.05,.05,.05,.05,.05],al:[-.75,0,.10,-1.3],ar:[-.75,0,.10,-1.3]};
  const BEUG={bx:.75,byy:-.35,li:[-.4,-.4],n:[.75,.35,.10,-1.75],w:.3,al:[-1.2,0,.25,-.6],ar:[-1.2,0,.25,-.6]};
  // liegender Drache: Kopf dicht ueber dem Boden
  const LIEGT={bx:1.5,byy:-.62,n:[.12,.05,-.35,-1.32],al:[-1.75,0,.35,-.55],ar:[-1.75,0,.35,-.55],li:[-.9,-.9],sp:.25,w:.12,tx:[-1.25,-.1,0,.05,.05,.05]};
""")
i=s.index("hs.tuer(O.tuer??0"); j=s.index("if(O.set){ w.W.visible",i); s=s[:i]+s[j:]
rep("if(a.tags) a.tags.forEach((q,i)=>q.visible=i===(o.tag??0)); ","")
rep("for(const L of [O.tags,O.inch,O.vl]) L.forEach","if(O.zl) O.zl.forEach(q=>{ const v=cV.set(q[0],q[1],q[2]).project(cam); q[5]=(v.x*.5+.5)*1080; q[6]=(-v.y*.5+.5)*1920; }); for(const L of [O.tags,O.inch,O.vl]) L.forEach")
rep("  const ring=pr('ring',","  for(let i=0;i<4;i++){ const q=new THREE.Sprite(new THREE.SpriteMaterial({map:PR.cv(128,128,(c)=>{ c.fillStyle='#ffffff'; c.beginPath(); for(let i=0;i<8;i++){ const a=i*PI/4,q=i%2?9:62; c.lineTo(64+C_(a)*q,64+S_(a)*q); } c.closePath(); c.fill(); }),transparent:true,depthWrite:false,depthTest:false,fog:false,toneMapped:false})); q.renderOrder=8; pr('fu'+i,q); }\n  const ring=pr('ring',")
open('story.tpl.js','w').write(s); print(len(s))
