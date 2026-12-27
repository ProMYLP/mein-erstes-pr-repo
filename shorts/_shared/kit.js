import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export function rng(seed){ let s=seed>>>0; return ()=>{ s=(s+0x6D2B79F5)|0; let t=Math.imul(s^(s>>>15),1|s); t=(t+Math.imul(t^(t>>>7),61|t))^t; return ((t^(t>>>14))>>>0)/4294967296; }; }
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,t)=>a+(b-a)*t;
export const smooth=(x)=>{x=clamp(x);return x*x*(3-2*x);};
export const easeOut=(x)=>1-Math.pow(1-clamp(x),3);
export const back=(x)=>{x=clamp(x);const c=2.2;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};

const matCache=new Map();
export function mat(color,o={}){ const k=color+JSON.stringify(o); if(!matCache.has(k)) matCache.set(k,new THREE.MeshStandardMaterial({color,roughness:.62,metalness:0,...o})); return matCache.get(k); }
export function glow(color,i=1){ return mat(color,{emissive:color,emissiveIntensity:i,roughness:.5}); }
const geoCache=new Map();
let SEG=3; export const setSeg=n=>{ SEG=n; };
export function rbox(w,h,d,m,r=.07){ const k=[w,h,d,r,SEG].join(); if(!geoCache.has(k)) geoCache.set(k,new RoundedBoxGeometry(w,h,d,SEG,Math.min(r,w/2.01,h/2.01,d/2.01))); const o=new THREE.Mesh(geoCache.get(k),typeof m==='number'?mat(m):m); o.castShadow=o.receiveShadow=true; return o; }
export function sph(r,m,seg=24){ const o=new THREE.Mesh(new THREE.SphereGeometry(r,seg,Math.round(seg*.7)),typeof m==='number'?mat(m):m); o.castShadow=o.receiveShadow=true; return o; }
export function at(o,x,y,z){ o.position.set(x,y,z); return o; }
export function grp(...c){ const g=new THREE.Group(); c.forEach(x=>g.add(x)); return g; }

// weicher Leuchtpunkt
let glowTex; export function glowTexture(){ if(glowTex) return glowTex; const c=document.createElement('canvas'); c.width=c.height=128; const g=c.getContext('2d'); const r=g.createRadialGradient(64,64,0,64,64,64); r.addColorStop(0,'rgba(255,255,255,1)'); r.addColorStop(.18,'rgba(255,255,255,.55)'); r.addColorStop(.45,'rgba(255,255,255,.14)'); r.addColorStop(1,'rgba(255,255,255,0)'); g.fillStyle=r; g.fillRect(0,0,128,128); glowTex=new THREE.CanvasTexture(c); return glowTex; }
export function halo(color,size,op=.8){ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTexture(),color,transparent:true,opacity:op,blending:THREE.AdditiveBlending,depthWrite:false,fog:false})); s.scale.setScalar(size); return s; }
export function glowPoints(pos,cols,size,op=.9){ const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('color',new THREE.Float32BufferAttribute(cols,3)); return new THREE.Points(g,new THREE.PointsMaterial({map:glowTexture(),size,vertexColors:true,transparent:true,opacity:op,blending:THREE.AdditiveBlending,depthWrite:false,fog:false})); }

// ---------- Figur: eigene Kloetzchen-Figur (Torso 2x2x1, Gliedmassen 1x2x1), schaut nach +Z ----------
export function makeDude(o={}){
  const {skin=0xf2bd8f,shirt=0xc0392b,sleeve=null,stripe=0xffffff,pants=0x34495e,boots=0x2b2220,hat=null,trim=0xffffff,scarf=null,mood='happy',hair=0x4a2c18,style=0}=o;
  const root=new THREE.Group(), hip=new THREE.Group(); root.add(hip); hip.position.y=1.0; const J={root,hip}; const sl=sleeve??shirt;
  for(const s of [-1,1]){ const n=s<0?'R':'L';
    const leg=at(new THREE.Group(),.252*s,0,0), knee=at(new THREE.Group(),0,-.5,0), ank=at(new THREE.Group(),0,-.5,0);
    leg.add(at(rbox(.496,.56,.5,pants,.045),0,-.23,0)); knee.add(at(rbox(.49,.5,.494,pants,.045),0,-.2,0)); ank.add(at(rbox(.5,.2,.56,boots,.05),0,.1,.03));
    leg.add(knee); knee.add(ank); hip.add(leg); J['leg'+n]=leg; J['knee'+n]=knee; J['ank'+n]=ank; }
  const spine=new THREE.Group(); hip.add(spine); J.spine=spine;
  J.torso=at(rbox(1.0,1.02,.52,shirt,.055),0,.5,0); spine.add(J.torso);
  if(stripe!==null){ J.stripe=at(rbox(1.012,.13,.532,stripe,.03),0,.6,0); spine.add(J.stripe,at(rbox(1.012,.05,.532,stripe,.02),0,.44,0)); }
  for(const s of [-1,1]){ const n=s<0?'R':'L';
    const arm=at(new THREE.Group(),.756*s,.86,0), elb=at(new THREE.Group(),0,-.38,0), hand=at(new THREE.Group(),0,-.44,0);
    arm.add(at(rbox(.49,.6,.5,sl,.055),0,-.16,0)); elb.add(at(rbox(.484,.4,.494,sl,.05),0,-.14,0)); hand.add(at(rbox(.48,.26,.49,skin,.055),0,0,0));
    arm.add(elb); elb.add(hand); spine.add(arm); J['arm'+n]=arm; J['elb'+n]=elb; J['hand'+n]=hand; }
  const head=at(new THREE.Group(),0,1.0,0); spine.add(head); J.head=head;
  J.skull=at(rbox(.74,.7,.7,skin,.2),0,.36,0); head.add(J.skull);
  const face=at(new THREE.Group(),0,.36,.352); head.add(face); J.face=face; const ink=mat(0x17121a,{roughness:.3});
  J.eyes=[]; for(const s of [-1,1]){ const e=at(rbox(.085,.16,.03,ink,.03),.145*s,.07,0); e.castShadow=false; face.add(e); J.eyes.push(e); const g=at(rbox(.03,.045,.012,glow(0xffffff,.8),.005),.145*s+.018,.11,.017); g.castShadow=false; face.add(g); e.userData.gl=g; }
  if(mood==='happy'){ const m=new THREE.Mesh(new THREE.CircleGeometry(.14,24,Math.PI,Math.PI),mat(0x4a1018)); m.position.set(0,-.045,.006); face.add(m); const te=at(rbox(.2,.035,.01,0xffffff,.004),0,-.066,.008); te.castShadow=false; face.add(te); const t=new THREE.Mesh(new THREE.CircleGeometry(.07,16,Math.PI,Math.PI),mat(0xff7d7d)); t.position.set(0,-.115,.01); t.scale.y=.8; face.add(t); J.mouth=m; }
  if(mood==='oh'){ const m=new THREE.Mesh(new THREE.CircleGeometry(.075,20),mat(0x4a1018)); m.scale.y=1.4; m.position.set(0,-.13,.006); face.add(m); for(const s of [-1,1]){ const b=at(rbox(.15,.035,.03,ink,.01),.15*s,.24,0); b.rotation.z=s*-.25; face.add(b);} }
  if(mood==='flat'){ face.add(at(rbox(.2,.035,.02,ink,.01),0,-.12,0)); }
  if(hat!==null){ const h=grp(at(rbox(.84,.36,.8,hat,.15),0,.72,0),at(rbox(.88,.16,.84,trim,.07),0,.58,0),at(sph(.13,trim,14),0,.95,0)); head.add(h); J.hat=h; }
  else if(hair!==null){ const h=new THREE.Group(); const H=(w,hh,d,x,y,z,r=.07)=>h.add(at(rbox(w,hh,d,hair,r),x,y,z));
    if(style===0){ H(.84,.24,.82,0,.7,-.02,.1); H(.84,.5,.22,0,.5,-.32,.08); H(.2,.3,.2,-.3,.62,.3); H(.2,.22,.2,-.08,.68,.34); H(.2,.3,.2,.16,.65,.33); H(.16,.36,.4,.37,.5,.08); H(.16,.36,.4,-.37,.5,.08); H(.26,.2,.3,.1,.86,-.05); }
    if(style===1){ H(.86,.26,.84,0,.7,-.02,.1); H(.88,.95,.24,0,.3,-.33,.08); H(.17,.85,.5,.38,.32,-.06); H(.17,.85,.5,-.38,.32,-.06); H(.5,.16,.14,-.12,.66,.35); }
    if(style===2){ for(let i=0;i<5;i++) H(.17,.3+(.12*(2-Math.abs(i-2))),.6,(i-2)*.165,.78,-.05,.05); H(.84,.16,.8,0,.64,-.03,.07); }
    head.add(h); J.hair=h; }
  if(scarf!==null){ spine.add(at(rbox(.82,.2,.66,scarf,.08),0,1.0,0),at(rbox(.2,.5,.08,scarf,.03),.2,.76,.29)); }
  root.userData.J=J; return root;
}
// Kniebeuge per Mini-IK: h = Hüfthöhe 0..1
export function crouch(J,h,spread=0){ h=clamp(h,.25,1); const a=Math.acos(h); J.hip.position.y=h; for(const n of ['L','R']){ J['leg'+n].rotation.set(-a,0,(n==='L'?1:-1)*spread); J['knee'+n].rotation.x=2*a; J['ank'+n].rotation.x=-a; } }

export function makeTree(seed=1,H=9){
  const R=rng(seed), t=new THREE.Group(), k=H/9; t.add(at(new THREE.Mesh(new THREE.CylinderGeometry(.32*k,.42*k,1.4*k,8),mat(0x5b3a22)),0,.5*k,0)); t.children[0].castShadow=true;
  const pos=[],col=[],balls=[]; const pal=[0xe33b3b,0xffc93c,0x3fa7ff,0xff6fb5,0xffffff];
  for(let i=0;i<5;i++){ const r=(3.1-i*.55)*k,h=(2.7-i*.12)*k,y=(1.9+i*1.45)*k; const c=new THREE.Mesh(new THREE.ConeGeometry(r,h,11),mat(i%2?0x1f7a43:0x1a6a3a,{flatShading:true,roughness:.8})); c.position.y=y; c.rotation.y=i*.5; c.castShadow=c.receiveShadow=true; t.add(c);
    const sn=new THREE.Mesh(new THREE.ConeGeometry(r*.56,h*.5,11),mat(0xf3f8ff,{flatShading:true,roughness:.9})); sn.position.y=y+h*.262; sn.rotation.y=i*.5+.1; t.add(sn);
    const n=13-i*2; for(let j=0;j<n;j++){ const a=j/n*Math.PI*2+i*.7, rr=r*.93, yy=y-h*.44; const cc=pal[Math.floor(R()*pal.length)]; const b=sph(.17*k+.03,mat(cc,{roughness:.18,metalness:.35}),14); b.position.set(Math.cos(a)*rr,yy,Math.sin(a)*rr); t.add(b); balls.push(b);
      const a2=a+.24, q=.72; const C=new THREE.Color([0xffd27a,0xffe9b0,0xffb84d][j%3]); pos.push(Math.cos(a2)*r*q,y-h*.5+h*(1-q)+.05,Math.sin(a2)*r*q); col.push(C.r,C.g,C.b); } }
  const p=glowPoints(pos,col,.95*k); t.add(p); t.userData.lights=p; t.userData.balls=balls;
  const star=new THREE.Group(); const sm=glow(0xffd94a,1.6); for(let i=0;i<5;i++){ const s=new THREE.Mesh(new THREE.ConeGeometry(.2*k,.75*k,4),sm); const a=i/5*Math.PI*2; s.position.set(Math.sin(a)*.34*k,Math.cos(a)*.34*k,0); s.rotation.z=-a; star.add(s); } star.add(halo(0xffd060,3.4*k,.9)); star.position.y=9.35*k; t.add(star); t.userData.star=star; return t; }

export function makeGift(w,h,d,c,rc){ const g=new THREE.Group(); g.add(at(rbox(w,h,d,mat(c,{roughness:.45}),.05),0,h/2,0),at(rbox(w*.2,h+.03,d+.03,rc,.02),0,h/2,0),at(rbox(w+.03,h+.03,d*.2,rc,.02),0,h/2,0)); for(const s of [-1,1]){ const b=new THREE.Mesh(new THREE.TorusGeometry(Math.min(w,d)*.17,Math.min(w,d)*.055,8,18),mat(rc)); b.position.set(s*Math.min(w,d)*.16,h+Math.min(w,d)*.13,0); b.rotation.z=s*.5; b.castShadow=true; g.add(b); } return g; }

export function makeHouse(w,h,d,c,seed,opts={}){ const R=rng(seed),g=new THREE.Group(); g.add(at(rbox(w,h,d,mat(c,{roughness:.9}),.05),0,h/2,0));
  const rh=w*.42, L=Math.hypot(w/2+.45,rh); const ang=Math.atan2(rh,w/2+.0);
  const tri=new THREE.Shape(); tri.moveTo(-w/2,0); tri.lineTo(w/2,0); tri.lineTo(0,rh); const ga=new THREE.Mesh(new THREE.ExtrudeGeometry(tri,{depth:d-.1,bevelEnabled:false}),mat(c,{roughness:.9})); ga.position.set(0,h,-d/2+.05); ga.castShadow=true; g.add(ga);
  for(const s of [-1,1]){ const r=rbox(L+.1,.42,d+.7,mat(0xeef4ff,{roughness:.95}),.18); r.position.set(s*(w/4+.1),h+rh/2+.12,0); r.rotation.z=-s*ang; g.add(r); const r2=rbox(L+.16,.16,d+.6,0x4a2f2a,.05); r2.position.set(s*(w/4+.1),h+rh/2-.12,0); r2.rotation.z=-s*ang; g.add(r2); }
  const pane=glow(opts.dim?0xb8742a:0xffc35a,opts.dim?.7:1.35), dark=mat(0x26304a,{roughness:.3}), fr=mat(0xf6efe0);
  const win=(x,y,z,ry)=>{ const lit=R()<.84; const q=new THREE.Group(); const p=rbox(.72,.95,.06,lit?pane:dark,.03); p.castShadow=false; q.add(at(rbox(.9,1.13,.05,fr,.03),0,0,-.02),p,at(rbox(.07,.95,.04,fr,.01),0,0,.035),at(rbox(.72,.07,.04,fr,.01),0,0,.035),at(rbox(1.05,.16,.26,0xf3f8ff,.07),0,-.62,.08)); q.position.set(x,y,z); q.rotation.y=ry; g.add(q); };
  const rows=Math.max(1,Math.floor((h-1)/1.7)), cols=Math.max(2,Math.floor(w/1.5)), cs=Math.max(2,Math.floor(d/1.6));
  for(let i=0;i<rows;i++){ const y=1.75+i*1.75; for(let j=0;j<cols;j++) win((j-(cols-1)/2)*1.45,y,d/2+.03,0); for(const s of opts.sides??[]) for(let j=0;j<cs;j++) win(s*(w/2+.03),y,(j-(cs-1)/2)*1.5,s*Math.PI/2); }
  win(0,h+rh*.34,d/2+.0,0);
  g.add(at(rbox(.6,1.3,.6,0x7a3b2e,.05),w*.28,h+rh*.75,-d*.15),at(rbox(.72,.22,.72,0xf3f8ff,.1),w*.28,h+rh*.75+.68,-d*.15)); return g; }

// Schnee: deterministisch aus der Zeit berechnet
export function makeSnow(n,box,seed,size){ const R=rng(seed),b=[]; for(let i=0;i<n;i++) b.push([R(),R(),R(),.6+R()*.9,R()*6.28]); const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(new Float32Array(n*3),3)); const p=new THREE.Points(g,new THREE.PointsMaterial({map:glowTexture(),size,color:0xffffff,transparent:true,opacity:.95,depthWrite:false,fog:false})); p.frustumCulled=false;
  p.userData.update=(t)=>{ const a=g.attributes.position; for(let i=0;i<n;i++){ const q=b[i]; const y=((q[1]-t*.115*q[3])%1+1)%1; a.setXYZ(i,(q[0]-.5)*box[0]+Math.sin(t*1.1+q[4])*.45,y*box[1],(q[2]-.5)*box[2]+Math.cos(t*.8+q[4])*.3); } a.needsUpdate=true; }; return p; }

export function skyTexture(stops){ const c=document.createElement('canvas'); c.width=8; c.height=512; const g=c.getContext('2d'),l=g.createLinearGradient(0,0,0,512); stops.forEach(([p,k])=>l.addColorStop(p,k)); g.fillStyle=l; g.fillRect(0,0,8,512); const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; return t; }
export function stars(n,seed){ const R=rng(seed),p=[],c=[]; for(let i=0;i<n;i++){ const a=R()*Math.PI*2,e=.12+R()*1.2,r=90; p.push(Math.cos(a)*Math.cos(e)*r,Math.sin(e)*r,Math.sin(a)*Math.cos(e)*r); const v=.4+R()*.6; c.push(v,v,v); } return glowPoints(p,c,1.1,.9); }
