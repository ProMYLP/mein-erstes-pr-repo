import * as THREE from 'three';
import { setSeg,rng,clamp,lerp,smooth,easeOut,back,mat,glow,rbox,sph,at,grp,halo,glowTexture,glowPoints,skyTexture,stars } from './kit.js';
import { actor,POSE,ARM,numMat,bake,hatOf,PI } from './engine.js';
import { buildWorld,bench,lampP,house,tree,bush } from './world.js';
import * as PR from './props.js';
import * as GP from './gprops.js';
import * as SP from './sprops.js';
import * as PP from './pprops.js';
import * as LP from './lprops.js';
import * as XP from './xprops.js';
import * as FP from './fprops.js';
import * as MP from './mprops.js';
import * as RP from './rprops.js';
import * as HP from './hprops.js';
import * as NP from './nprops.js';
import * as DP from './dprops.js';
import { buildRooms } from './rooms.js';
// einfache Materialien fuer alles Unbewegte
const LAM=new Map(); const lam=m=>{ if(!m.isMeshStandardMaterial) return m; if(!LAM.has(m)) LAM.set(m,new THREE.MeshLambertMaterial({color:m.color,map:m.map,emissive:m.emissive,emissiveIntensity:m.emissiveIntensity,emissiveMap:m.emissiveMap,flatShading:m.flatShading,side:m.side,transparent:m.transparent,opacity:m.opacity,depthWrite:m.depthWrite,vertexColors:m.vertexColors,fog:m.fog,polygonOffset:m.polygonOffset,polygonOffsetFactor:m.polygonOffsetFactor})); return LAM.get(m); };
const toLam=(root)=>root.traverse(o=>{ if(o.isMesh||o.isInstancedMesh) o.material=Array.isArray(o.material)?o.material.map(lam):lam(o.material); });
const S_=Math.sin,C_=Math.cos,abs=Math.abs;
export const LNS=(T)=>Object.fromEntries(T.lines.map(l=>[l.id,l]));
// Stimmungen: Himmel, Licht, Nebel
const HI={ tag:[[0,'#2d86e8'],[.42,'#6cbcf5'],[.66,'#c4e8fb'],[1,'#e8f6fb']], sturm:[[0,'#1a1450'],[.42,'#3b2f8f'],[.68,'#7a55c4'],[1,'#c08be0']], rot:[[0,'#7a0f1e'],[.4,'#d8342a'],[.68,'#ff7a35'],[1,'#ffc069']], abend:[[0,'#5a6fd8'],[.45,'#f0a08c'],[.7,'#ffd08a'],[1,'#fff0c8']], nacht:[[0,'#0a1038'],[.5,'#1f2f78'],[.8,'#4a5cb0'],[1,'#7f8fd0']], all:[[0,'#050618'],[.5,'#0b0f33'],[1,'#141a4a']], innen:[[0,'#9fc4e8'],[1,'#dfeefa']], kammer:[[0,'#1a1026'],[1,'#2a1a30']], krank:[[0,'#8fa6bf'],[1,'#b9cad8']], warm:[[0,'#ffdca8'],[1,'#fff2d6']], leer:[[0,'#5a5490'],[1,'#c08a88']], gold:[[0,'#4a78dc'],[.36,'#ffb890'],[.60,'#ffd894'],[1,'#fff0c4']], regen:[[0,'#3a4766'],[.5,'#667a98'],[1,'#93a6ba']], schnee:[[0,'#86a9d6'],[.5,'#c4d9ef'],[1,'#f0f6fc']], glut:[[0,'#3a2f86'],[.30,'#c4566e'],[.50,'#ff9a4e'],[.62,'#ffd070'],[1,'#ffe9a8']] };
const EN={ tag:{hc:0xd6ecff,hg:0x9a8f6a,hi:1.25,sc:0xfff0d2,si:2.9,f:1.6,fog:0xc3e4f5,cl:.55}, sturm:{hc:0xb4a8ff,hg:0x6a5a9a,hi:1.25,sc:0xd0c4ff,si:1.5,f:1.25,fog:0x6a55b4,cl:.12}, rot:{hc:0xffc0a4,hg:0xa0584a,hi:1.25,sc:0xffa870,si:2.5,f:1.35,fog:0xf08050,cl:.3}, abend:{hc:0xffdcc0,hg:0xa88a78,hi:1.2,sc:0xffc890,si:2.6,f:1.35,fog:0xf4c8a4,cl:.5}, nacht:{hc:0xa8b8ff,hg:0x6a70b0,hi:1.25,sc:0xcfdcff,si:1.35,f:1.15,fog:0x3a4a98,cl:.1}, all:{hc:0x9fb4ff,hg:0x2a2f66,hi:.8,sc:0xfff2dc,si:3.3,f:.55,fog:0x0b0f33,cl:0}, innen:{hc:0xffffff,hg:0xc8c0d0,hi:1.2,sc:0xfff4e4,si:2.2,f:1.55,fog:0xdfeefa,cl:.5}, kammer:{hc:0xa9b4ff,hg:0x5a4058,hi:.62,sc:0xffdfa6,si:4.2,f:.62,fog:0x2a1a30,cl:0}, krank:{hc:0xc4d6ec,hg:0x8494aa,hi:.95,sc:0xd6e4ff,si:1.5,f:1.0,fog:0xaebfce,cl:.2}, warm:{hc:0xfff0d8,hg:0xe0bc92,hi:1.2,sc:0xffd79a,si:2.9,f:1.45,fog:0xffe6c0,cl:.4}, leer:{hc:0xb0acdc,hg:0x6a5468,hi:.72,sc:0xffb582,si:1.7,f:.72,fog:0xb48a90,cl:.2}, gold:{hc:0xffe6cc,hg:0xa88a78,hi:1.15,sc:0xffc07a,si:3.0,f:1.25,fog:0xffcf9c,cl:.5}, regen:{hc:0xb4c4dc,hg:0x6a7484,hi:1.0,sc:0xc4d4ec,si:.9,f:1.0,fog:0x7f92aa,cl:.1}, schnee:{hc:0xe4eeff,hg:0xb8c0d0,hi:1.1,sc:0xf0f4ff,si:1.4,f:1.2,fog:0xdfe9f5,cl:.3}, glut:{hc:0xffc8b0,hg:0x8a5a70,hi:.85,sc:0xffa45a,si:3.2,f:.8,fog:0xf2965c,cl:.5} };
const KY=['hi','si','f','cl'], KC=['hc','hg','sc','fog'];
export function story(r,T,E,{S,W,H}){
  const LN=LNS(T), wt=(id,k=0)=>LN[id].words[k][1], te=(id)=>LN[id].t1;
  // ---------- Stadt und Kulissen ----------
  const out=new THREE.Scene(); const FILL=new THREE.HemisphereLight(0xf6f8ff,0xe0d6d0,1.6); out.add(FILL); setSeg(1); const w=buildWorld(out); toLam(w.W); setSeg(3);
  const SKY=Object.fromEntries(Object.entries(HI).map(([k,v])=>[k,skyTexture(v)])); const SKM={k:'',t:skyTexture(HI.tag)}; const skyMix=(a,b,k)=>{ const key=a+b+k.toFixed(3); if(SKM.k!==key){ SKM.k=key; const g=SKM.t.image.getContext('2d'),A=HI[a],B=HI[b],l=g.createLinearGradient(0,0,0,512); const ca=new THREE.Color(),cb=new THREE.Color(); for(let i=0;i<=8;i++){ const p=i/8, v=(L)=>{ let j=0; while(j<L.length-2&&L[j+1][0]<p) j++; return [L[j],L[j+1],clamp((p-L[j][0])/(L[j+1][0]-L[j][0]))]; }; const x=v(A),y=v(B); ca.set(x[0][1]).lerp(new THREE.Color(x[1][1]),x[2]); cb.set(y[0][1]).lerp(new THREE.Color(y[1][1]),y[2]); ca.lerp(cb,k); l.addColorStop(p,'#'+ca.getHexString()); } g.fillStyle=l; g.fillRect(0,0,8,512); SKM.t.needsUpdate=true; } return SKM.t; };
  const SETS={}; const set=(n,o,x,y,z,la=1)=>{ if(la) toLam(o); o.position.set(x,y,z); out.add(o); SETS[n]=o; o.visible=false; return o; };
  set('mond',NP.mondland(),0,0,0); set('zi',FP.raum(1),0,0,5); const ST=stars(420,5); ST.scale.setScalar(3.6); ST.material.size=4.2; ST.visible=false; out.add(ST);
  const cam=new THREE.PerspectiveCamera(40,9/16,.1,900); const pl=new THREE.PointLight(0xffb93a,0,24,1.5); out.add(pl); const cf=new THREE.DirectionalLight(0xffffff,0); out.add(cf,cf.target); const cA=new THREE.Color(), cB=new THREE.Color();
  const clM=[]; w.W.traverse(o=>{ for(const m of [].concat(o.material??[])) if(m.emissive?.getHex()===0xdfeeff&&!clM.includes(m)) clM.push(m); });
  const setEnv=(a='tag',b=a,k=0)=>{ const A=EN[a],B=EN[b],v=n=>lerp(A[n],B[n],k),c=(o,n)=>o.setHex(A[n]).lerp(cB.setHex(B[n]),k); c(w.hemi.color,'hc'); c(w.hemi.groundColor,'hg'); w.hemi.intensity=v('hi'); c(w.sun.color,'sc'); w.sun.intensity=v('si'); FILL.intensity=v('f'); c(out.fog.color,'fog'); out.background=a===b||k<=0?SKY[a]:k>=1?SKY[b]:skyMix(a,b,k); clM.forEach(m=>m.emissiveIntensity=v('cl')); };
  const cast=new THREE.Group(), prp=new THREE.Group(); out.add(cast,prp);
  // ---------- Figuren ----------
  const X=[]; const add=(a)=>{ cast.add(a.g); X.push(a); return a; }; const HC=0x70431f;
  const hut=(a,h,k=1)=>{ h.scale.setScalar(k); a.J.head.add(h); return a; };
  // ---- der NPC (auch ohne Hose, als Astronaut, als Zombie), Mia (klein, erwachsen) und die Spieler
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
  // ---------- Requisiten ----------
  const P={}; const pr=(n,o,g=prp)=>{ P[n]=o; g.add(o); return o; };
  pr('dra',DP.drache()); pr('hu',NP.huhn(1));
  for(const [n,f] of Object.entries({ex:()=>NP.ausruf(),wu:()=>NP.wuerfel(),ka:NP.kammP,sch:NP.schnabelP,taf:()=>NP.tafelQ([['NEW QUEST',.15,96,'#8a4a1a'],['SUBSCRIBE!',.46,170,'#e2303c'],['REWARD:  1 CHICKEN',.79,78,'#2a1a12']]),tor:NP.tor,hs:()=>NP.himmelschrift([['THIS  GAME',.24,150,'#ffffff'],['SHUTS DOWN TODAY',.68,150,'#ffe25a']]),tru:NP.truhe,g0:()=>NP.grab(),g1:()=>NP.grab('OUCH'),g2:()=>NP.grab('BRB'),g3:()=>NP.grab(),arm:()=>NP.armlos(0x8fc46a,0xd8c8a0),fl:()=>NP.flagge('OUR MOON'),pc:NP.pc,kart:NP.kart,bri:NP.brilleF,spiess:NP.spiess,schi:()=>NP.pappschild(),je:()=>NP.jeans(),stu:()=>FP.stuhl(0x7a5cff),px:()=>NP.pixel(90),ente:()=>PP.ente(1),hose:()=>SP.hose(0x3a66a8),feu:DP.feuer,feu2:()=>DP.feuer(26),sw0:DP.schwert3,erde:PP.erde,tis:()=>PP.tisch(1.15,1.5),bo:()=>XP.book(),fbow:()=>GP.brolly(),hel:()=>PP.helmglas()})) pr(n,f());
  for(let i=0;i<14;i++) pr('mz'+i,LP.muenze()); { const o=HP.regenP(420); pr('reg',o); }
  for(let i=0;i<26;i++){ const s=halo(0xfff2cf,.1,.7); pr('sb'+i,s); }
  for(const n of ['tr0','tr1','tr2','tr3']) pr(n,(()=>{ const m=new THREE.MeshStandardMaterial({color:0x9fe0ff,emissive:0x4fb4ff,emissiveIntensity:.55,roughness:.15}); const a=new THREE.Mesh(new THREE.SphereGeometry(.085,16,12),m), b=new THREE.Mesh(new THREE.ConeGeometry(.07,.17,14),m); b.position.y=.1; return grp(a,b); })());
  const burst=pr('burst',new THREE.InstancedMesh(new THREE.BoxGeometry(.105,.105,.105),new THREE.MeshStandardMaterial({color:0xffffff,emissive:0xbfe8ff,emissiveIntensity:.8}),60)); burst.frustumCulled=false; const burst2=pr('burst2',new THREE.InstancedMesh(burst.geometry,burst.material.clone(),60)); burst2.frustumCulled=false; const burst3=pr('burst3',new THREE.InstancedMesh(burst.geometry,burst.material.clone(),60)); burst3.frustumCulled=false; const glo=pr('glo',halo(0xffd24a,5,.8)); for(const n of ['qm','qm2','ex1']){ const q=new THREE.Sprite(numMat(n[0]==='q'?'?':'!',n[0]==='q'?['#fff6c9','#ffc21f']:['#ffd0d0','#ff3030'])); q.renderOrder=6; pr(n,q); }
  const spri=(f)=>new THREE.SpriteMaterial({map:PR.cv(128,128,f),transparent:true,depthWrite:false,fog:false,toneMapped:false}); const hz=spri((c)=>{ c.fillStyle='#ff4d6d'; c.beginPath(); c.moveTo(64,112); c.bezierCurveTo(-18,54,22,4,64,38); c.bezierCurveTo(106,4,146,54,64,112); c.fill(); c.fillStyle='rgba(255,255,255,.55)'; c.beginPath(); c.ellipse(40,40,9,14,.7,0,7); c.fill(); }); for(let i=0;i<4;i++){ const q=new THREE.Sprite(hz); q.renderOrder=6; pr('hz'+i,q); }
  const ste=spri((c)=>{ c.translate(64,64); c.fillStyle='#ffe25a'; c.strokeStyle='#b87400'; c.lineWidth=5; c.beginPath(); for(let i=0;i<10;i++){ const a=i*PI/5-PI/2,q=i%2?24:56; c.lineTo(C_(a)*q,S_(a)*q); } c.closePath(); c.fill(); c.stroke(); }); for(let i=0;i<5;i++){ const q=new THREE.Sprite(ste); q.renderOrder=6; pr('st'+i,q); }
  const rau=spri((c)=>{ const l=c.createRadialGradient(64,64,4,64,64,62); l.addColorStop(0,'rgba(255,255,255,.95)'); l.addColorStop(.55,'rgba(255,255,255,.7)'); l.addColorStop(1,'rgba(255,255,255,0)'); c.fillStyle=l; c.fillRect(0,0,128,128); }); for(let i=0;i<14;i++){ const q=new THREE.Sprite(rau.clone()); q.renderOrder=4; pr('ra'+i,q); }
  const knall=pr('knall',new THREE.Sprite(new THREE.SpriteMaterial({map:PR.cv(512,512,(c)=>{ c.translate(256,256); for(const [r,col] of [[250,'#ff5a1f'],[205,'#ffc22e'],[150,'#fff6c9']]){ c.fillStyle=col; c.beginPath(); for(let i=0;i<28;i++){ const a=i/28*6.283,q=i%2?r*.62:r*(.86+.14*S_(i*5)); c.lineTo(C_(a)*q,S_(a)*q); } c.closePath(); c.fill(); } }),transparent:true,depthWrite:false,depthTest:false,fog:false,toneMapped:false}))); knall.renderOrder=7;
  for(let i=0;i<4;i++){ const q=new THREE.Sprite(new THREE.SpriteMaterial({map:PR.cv(128,128,(c)=>{ c.fillStyle='#ffffff'; c.beginPath(); for(let i=0;i<8;i++){ const a=i*PI/4,q=i%2?9:62; c.lineTo(64+C_(a)*q,64+S_(a)*q); } c.closePath(); c.fill(); }),transparent:true,depthWrite:false,depthTest:false,fog:false,toneMapped:false})); q.renderOrder=8; pr('fu'+i,q); }
  const ring=pr('ring',(()=>{ const g=new THREE.Group(); for(let i=0;i<5;i++){ const q=new THREE.Mesh(new THREE.TorusGeometry(1,.045,8,56),new THREE.MeshBasicMaterial({color:0xffe25a,transparent:true,opacity:.6,depthWrite:false,toneMapped:false,fog:false})); g.add(q); } return g; })());
  out.traverse(o=>{ const q=o.material; if(q?.isMeshStandardMaterial&&q.metalness>0) q.metalness=0; });
  // ---------- Regie ----------
  let t=0,O={}; const V3=(x,y,z)=>new THREE.Vector3(x,y,z), lin=x=>x; const lvl=()=>{ const e=E[Math.min(E.length-1,Math.round(t*30))]??0; return e>.45?3:e>.22?2:e>.07?1:0; };
  const use=(a,o={})=>{ a.g.visible=true; a.id0??=a.st.id; if(!a.st.rac){ a.st.mark=o.mark?1:0; a.st.id=a.id0+(o.mark?'m':''); } if(a.ohr) a.ohr.visible=!!o.ohr; if(a.sw&&!a.st.rac){ a.sw.visible=!!o.sw; if(o.sw) a.sw.userData.live(t,{p:a.seed,v:o.sv??3.4,a:o.sa??.13}); a.lk.userData.live({auf:o.lk??0,look:o.lkk,talk:o.ltk,blink:o.lby}); a.p3.visible=!!o.p3; if(o.p3){ a.p3.rotation.set(o.p3[0],o.p3[1],0); a.p3.userData.ell.rotation.x=o.p3[2]; a.p3.userData.hand.rotation.x=o.p3[4]??0; a.p3.scale.setScalar(Math.max(.01,o.p3[3]??1)); } } a.g.position.set(o.x??0,o.y??0,o.z??0); a.g.rotation.set(0,o.ry??0,0); if(o.s) a.g.scale.setScalar((a.o.scale??1)*o.s); a.rest(); POSE[o.pose??'stand'](a.J,t,a,o.k); const bl=((t*.41+a.seed)%1)<.045; a.face(o.mood??'happy',{look:o.look,blink:bl&&!o.nb&&!['shock','fear','money'].includes(o.mood),talk:o.talk?(o.talk===true||o.talk===1?lvl():o.talk):0}); a.number(null); a.blob.visible=o.pose!=='sit'&&!o.nob; a.J.legL.visible=a.J.legR.visible=!o.nolegs; a.J.head.visible=true; a.J.head.scale.setScalar(a.o.head??1); if(0){ a.cape.visible=o.cape??![m,l].includes(a); if(a.cape.visible) a.cape.userData.live(t,{lift:o.lift??(o.pose==='run'?1.0:o.pose==='walk'?.34:.15),wind:o.wind??(o.pose==='run'?1:.35),seed:a.seed}); } if(o.arm) o.arm(a.J); if(o.hx) a.J.head.rotation.x+=o.hx; if(o.hy) a.J.head.rotation.y+=o.hy; if(o.hz) a.J.head.rotation.z+=o.hz; if(o.fg) O.fg.push(a.g); return a.J; };
  const prop=(n,x,y,z,ry=0,s=1,fg)=>{ const o=P[n]; o.visible=true; o.position.set(x,y,z); o.rotation.set(0,ry,0); o.scale.setScalar(s); if(fg) O.fg.push(o); return o; }; const wp=(o,x=0,y=0,z=0)=>{ o.updateWorldMatrix(true,false); return new THREE.Vector3(x,y,z).applyMatrix4(o.matrixWorld); };
  const onJ=(a,j,n,ox=0,oy=0,oz=0,k=1,rx=0,ry=0,rz=0)=>{ const o=P[n], b=(a.J??a)[j]; o.visible=true; const q=new THREE.Quaternion(); b.getWorldQuaternion(q); o.position.copy(wp(b,ox,oy,oz)); o.quaternion.copy(q).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz))); o.scale.setScalar(a.g.scale.x*k); return o; };
  const inHand=(a,n,h='R',ox=0,oy=0,oz=.18,k=1,rx=0,ry=0,rz=0)=>onJ(a,'hand'+h,n,ox,oy,oz,k,rx,ry,rz); const wearHat=(a,n,dy=.98,dx=0,k=1,rz=0)=>onJ(a,'head',n,dx,dy,0,(a.o.head??1)*k,0,0,rz);
  const tears=(J,s,o={})=>{ for(let i=0;i<4;i++){ const u=(s*(o.v??.75)+[0,.5,.25,.75][i])%1, sd=i%2?1:-1; if(s*(o.v??.75)+[0,.5,.25,.75][i]<([0,.5,.25,.75][i]?1:0)) continue; const c=wp(J.head,sd*lerp(.27,o.x??.36,Math.min(1,u*1.6)),lerp(.37,o.y??-.12,u*u*.6+u*.4),lerp(.45,o.z??.6,Math.min(1,u*1.5))); const q=J.root.scale.x*(o.s??1)*(u<.12?u/.12:u>.88?(1-u)/.12:1); prop('tr'+i,c.x,c.y,c.z,J.root.rotation.y,q); } };
  // Figur frei drehen: Huefte bei (x,y,z)
  const frei=(a,x,y,z,rx,ry,rz)=>{ const g=a.g,k=1.05*g.scale.x; g.rotation.order='YXZ'; g.rotation.set(rx,ry,rz); g.position.set(0,0,0); g.updateMatrixWorld(true); const v=new THREE.Vector3(0,k/g.scale.x,0).applyMatrix4(g.matrixWorld); g.position.set(x-v.x,y-v.y,z-v.z); a.blob.visible=false; };
  const flieg=(J)=>{ J.armR.rotation.set(-2.95,0,.1); J.elbR.rotation.set(-.05,0,0); J.armL.rotation.set(.35,0,.2); J.elbL.rotation.set(-.4,0,0); J.legL.rotation.set(.1+.06*S_(t*7),0,.04); J.legR.rotation.set(.1-.06*S_(t*7),0,-.04); J.kneeL.rotation.x=.25; J.kneeR.rotation.x=.12; };
  const zeig=(J,h='L',x=-1.5,z=0)=>{ const q=h==='R'?1:-1; J['arm'+h].rotation.set(x,0,z*q); J['elb'+h].rotation.set(-.06,0,0); };
  const angst=(J)=>{ J.armL.rotation.set(-.9,0,-.1); J.armR.rotation.set(-.9,0,.1); J.elbL.rotation.set(-1.7,0,-.35); J.elbR.rotation.set(-1.7,0,.35); };
  const lach=(J,kk=1)=>{ J.spine.rotation.x=.22+.09*S_(t*19)*kk; J.head.rotation.x=-.3+.12*S_(t*19+1)*kk; J.armL.rotation.set(-.6,0,-.15); J.armR.rotation.set(-.6,0,.15); J.elbL.rotation.set(-1.15,0,-.95); J.elbR.rotation.set(-1.15,0,.95); };
  const cM=new THREE.Matrix4(),cQ=new THREE.Quaternion(),cE=new THREE.Euler(),cV=new THREE.Vector3(),cS=new THREE.Vector3();
  const spray=(b,sd)=>(p,s,col=0xffffff,n=60,v=3.4,o={})=>{ if(s<0||s>1.1) return; b.visible=true; b.material.color.setHex(col); b.material.emissive.setHex(col); b.material.emissiveIntensity=o.e??.8; b.position.copy(p); const q=rng(sd); for(let i=0;i<60;i++){ const a=q()*6.28,e=(q()-(o.up??.35))*2.4,k=v*(.4+q()); const d=k*(1-Math.exp(-s*3.2))/2.2; cM.compose(cV.set(C_(a)*C_(e)*d,S_(e)*d-s*s*(o.g??1.3),S_(a)*C_(e)*d),cQ.setFromEuler(cE.set(s*6*q(),s*5,q()*6)),cS.set(1,1,1).multiplyScalar(i<n?(o.k??1)*Math.max(0,1-s/1.1)*(.5+q()):0)); b.setMatrixAt(i,cM); } b.instanceMatrix.needsUpdate=true; }; const burstAt=spray(burst,8), burst2At=spray(burst2,18), burst3At=spray(burst3,28);
  const lightAt=(p,i,col=0xffb93a)=>{ pl.position.set(p.x,p.y,p.z); pl.intensity=i; pl.color.setHex(col); };
  const quest=(n,x,y,z,s,sc=1)=>{ if(s<0) return; const q=P[n]; q.visible=true; q.position.set(x,y+S_(t*5)*.04,z); q.material.rotation=S_(t*6)*.16; const k=back(s/.25)*sc; q.scale.set(1.75*k,.79*k,1); };
  const shine=(p,size=4,op=.7,col=0xffd24a)=>{ glo.visible=true; glo.position.copy(p); glo.scale.setScalar(size*(1+.05*S_(t*5))); glo.material.opacity=op; glo.material.color.setHex(col); };
  const hearts=(x,y,z,s,n=4,k=1)=>{ for(let i=0;i<n;i++){ const u=((s*.55+i*.24)%1); const q=P['hz'+i]; q.visible=true; q.position.set(x+S_(i*2.4+u*5)*.5*k,y+u*1.7*k,z); q.scale.setScalar(k*(.28+.2*(i%3)*.5)*(u<.15?u/.15:u>.75?(1-u)*4:1)); } };
  const stars_=(p,s,k=1,n=5)=>{ for(let i=0;i<n;i++){ const a=s*5+i*6.283/n, q=P['st'+i]; q.visible=true; q.position.set(p.x+C_(a)*.62*k,p.y+S_(a*2)*.07*k,p.z+S_(a)*.4*k); q.scale.setScalar(.34*k*clamp(s*6)); } };
  // Rauch / Staubwolken: Liste von Punkten
  const rauch=(L,col=0xffffff,op=.8)=>{ L.slice(0,14).forEach(([x,y,z,k,a=1],i)=>{ if(k<=0||a<=0) return; const q=P['ra'+i]; q.visible=true; q.position.set(x,y,z); q.scale.setScalar(k); q.material.color.setHex(col); q.material.opacity=op*a; q.material.rotation=i*1.3; }); };
  const puffs=(x,y,z,s,wd=1,n=8,k=1,col=0xf2e4c8)=>{ if(s<0||s>.7) return; const u=s/.7; rauch(Array.from({length:n},(_,i)=>{ const a=i/n*6.283,d=wd*(.75+.55*easeOut(u)); return [x+C_(a)*d,y+.12+.35*u*k,z+S_(a)*d*.55,(.35+.75*u)*k,1-u]; }),col,.85); };
  const dunkel=(()=>{ const o=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:glowTexture(),color:0x000000,transparent:true,opacity:.5,depthWrite:false,fog:false})); o.rotation.x=-PI/2; const g=grp(o); g.userData.m=o; return pr('dunkel',g); })(); const shade2=(x,z,s,al)=>{ prop('dunkel',x,.03,z,0,s).userData.m.material.opacity=al; };
  const schirmAt=()=>{};
  // Ein Zoll: weicher Ruck mit kleinem Nachwackeln
  const ZL=.3; const zoll=(s,d=ZL)=>s<=0?0:d*(1-Math.exp(-s*26)*C_(s*38)); const inch=(x,y,z,s,dir=-1,k=1)=>{ if(s>=0) O.inch.push([x,y,z,s,dir,k]); };
  // Drache, Huhn: Platz + Bewegung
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
  // Arm zeigt auf einen Punkt
  const ziel=(J,sd,T,e=0)=>{ const A=J['arm'+sd]; A.parent.updateWorldMatrix(true,false); const v=A.parent.worldToLocal(T.clone()).sub(A.position).normalize(); A.quaternion.setFromUnitVectors(new THREE.Vector3(0,-1,0),v); J['elb'+sd].rotation.set(e,0,0); };
  // Haltungen mischen, Drache am Kopf ausrichten
  const draK=(kx,kz,o,q,q0)=>{ const g=dra({...o,x:0,z:0},q0??q); g.updateMatrixWorld(true); const h=g.userData.kopf(0,.9,.6); g.position.x+=kx-h.x; g.position.z+=kz-h.z; if(q0) g.userData.live(t,q); g.updateMatrixWorld(true); return g; };
  const SITZ={byy:-1.05,li:[-1.42,-1.42],sp:.30,w:.25,tx:[-.05,.05,.05,.05,.05,.05],al:[-.75,0,.10,-1.3],ar:[-.75,0,.10,-1.3]};
  const BEUG={bx:.75,byy:-.35,li:[-.4,-.4],n:[.75,.35,.10,-1.75],w:.3,al:[-1.2,0,.25,-.6],ar:[-1.2,0,.25,-.6]};
  // liegender Drache: Kopf dicht ueber dem Boden
  const LIEGT={bx:1.5,byy:-.62,n:[.12,.05,-.35,-1.32],al:[-1.75,0,.35,-.55],ar:[-1.75,0,.35,-.55],li:[-.9,-.9],sp:.25,w:.12,tx:[-1.25,-.1,0,.05,.05,.05]};
  const V=new THREE.Vector3(); let sT=0; const view=(p0,p1,l0,l1,f0=40,f1=f0,u=0,e=easeOut)=>{ const k=e(clamp(u)); const p=p0.map((v,i)=>lerp(v,p1[i],k)), l=l0.map((v,i)=>lerp(v,l1[i],k)), sk=O.shk??0; cam.position.set(p[0]+S_(t*1.7)*.018+S_(t*71)*sk,p[1]+S_(t*2.3+1)*.014+S_(t*83)*sk,p[2]); cam.fov=lerp(f0,f1,k)*(1+(O.kick??.075)*Math.exp(-sT*10)); cam.near=O.near??.1; cam.updateProjectionMatrix(); cam.up.set(...(O.up??[0,1,0])); const G=globalThis.CAMO; if(G){ cam.position.set(...G[0]); l.splice(0,3,...G[1]); cam.fov=G[2]; cam.updateProjectionMatrix(); } cam.lookAt(V.set(...l)); if(O.roll) cam.rotateZ(O.roll); };
  const rings=(p,s,dir=[0,0,1],r=2.4,v=1.5,col=0xffe25a,n=5)=>{ if(s<0) return; ring.visible=true; ring.position.copy(p); ring.quaternion.setFromUnitVectors(new THREE.Vector3(0,0,1),new THREE.Vector3(...dir).normalize()); ring.scale.setScalar(1); ring.children.forEach((q,i)=>{ const u=s*v-i*.2; const k=((u%1)+1)%1; q.visible=u>0&&i<n; q.scale.setScalar(.12+k*r); q.position.z=k*r*.05; q.material.color.setHex(col); q.material.opacity=.9*(1-k)*(1-k*.2); }); };
  // Sprung vor Schreck
  const hupf=(s,h=.5,v=9)=>s<0||s*v>PI?0:h*S_(s*v);
  const shots=[]; const sh=(id,k,fn,lead=.05,suf='')=>shots.push({id:id+(k?'.'+k:'')+suf,t:Math.max(0,wt(id,k)-lead),fn}); const ab=(id,tt,fn)=>shots.push({id,t:tt,fn});
  /*SHOTS*/
  shots.sort((a,b)=>a.t-b.t);
  const draw=(g,tt)=>{ t=tt; let i=shots.length-1; while(i>0&&shots[i].t>t+1e-6) i--; const a=shots[i], end=shots[i+1]?.t??T.end; sT=t-a.t; O={fg:[],tags:[],inch:[],vl:[],nm:[],chat:[],env:['tag']}; X.forEach(q=>{ q.g.visible=false; q.g.scale.setScalar(q.o.scale??1); q.g.rotation.order='XYZ'; }); Object.values(P).forEach(o=>{ o.visible=false; o.rotation.order='XYZ'; }); Object.values(SETS).forEach(o=>o.visible=false); pl.intensity=0; w.door.rotation.y=0; w.clouds.rotation.y=t*.004; cam.rotation.set(0,0,0); ST.visible=false; w.W.visible=true;
    a.fn(clamp(sT/(end-a.t)),sT);
    if(O.set){ w.W.visible=O.set==='W'; if(SETS[O.set]) SETS[O.set].visible=true; } if(O.stars){ ST.visible=true; ST.material.opacity=O.stars; ST.position.copy(cam.position); }
    setEnv(...O.env); out.fog.near=O.fogN??38; out.fog.far=O.fogF??190; cf.position.copy(cam.position).y+=1.2; cf.target.position.copy(V); cf.color.setHex(O.faceC??0xffeeda); cf.intensity=O.face??.4; const fx=O.focus??[cam.position.x*.3+V.x*.7,cam.position.z*.3+V.z*.7]; w.plazaSun(fx[0],fx[1],O.rad??13,O.sun??[-9,12],O.sy??0,O.sh??17); w.sun.castShadow=!O.nosh; X.forEach(q=>{ if(q.g.visible) q.blob.material.opacity=.42; });
    const stc=[w.W,ST,...Object.values(SETS)]; const gf=[O.sat!=null?`saturate(${O.sat})`:'',O.br!=null?`brightness(${O.br})`:''].filter(Boolean).join(' '); const D=(f,al=1)=>{ g.filter=f||'none'; g.globalAlpha=al; g.drawImage(r.domElement,0,0,W,H); g.filter='none'; g.globalAlpha=1; };
    const vis=[...X.map(q=>q.g),...Object.values(P)].filter(o=>o.visible), fg=O.fg; const ren=()=>r.render(out,cam); cam.updateMatrixWorld(); for(const L of [O.tags,O.inch,O.vl,O.nm]) L.forEach(q=>{ const v=cV.set(q[0],q[1],q[2]).project(cam); q.px=(v.x*.5+.5)*1080; q.py=(-v.y*.5+.5)*1920; q.pz=v.z; });
    if(O.ghost){ const q=O.ghost; q.L.forEach(o=>o.visible=false); ren(); D(gf); q.L.forEach(o=>o.visible=true); if(q.a>0){ ren(); D(gf+(q.f?' '+q.f:''),q.a); } } else if(fg.length&&O.blur){ fg.forEach(o=>o.visible=false); ren(); D(gf); D(`${gf} blur(${(O.blur*S*1.25).toFixed(1)}px)`); fg.forEach(o=>o.visible=true); vis.forEach(o=>{ if(!fg.includes(o)) o.visible=false; }); const sv=stc.map(o=>o.visible); stc.forEach(o=>o.visible=false); const f=out.fog, sky=out.background; out.background=null; out.fog=null; r.setClearColor(0,0); ren(); out.fog=f; out.background=sky; D(gf); stc.forEach((o,k)=>o.visible=sv[k]); } else { ren(); D(gf); }
  };
  return {draw,info:()=>O,list:shots.map((q,i)=>({id:q.id,t:+q.t.toFixed(3),d:+((shots[i+1]?.t??T.end)-q.t).toFixed(3)}))};
}
/*OVERLAY*/
