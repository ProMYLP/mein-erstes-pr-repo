  // ===== Helfer =====
  const XG=GX, V0=15, HX=4.4, SS=(i,k=0)=>wt(i,k)-.05;
  const gl=(o={})=>{ O.set='gl'; O.env=Array.isArray(o.env)?o.env:[o.env??'abendg']; O.sun=o.sun??[-8,11]; O.rad=o.rad??9; O.face=o.face??.46; O.vig=o.vig??.22; O.focus=[XG+(o.fx??0),o.fz??2]; O.fogN=o.fogN??38; O.fogF=o.fogF??130; SETS.gl.userData.live({off:o.off??0,stadt:o.stadt}); };
  const amt=(o={})=>{ O.set='amt'; O.env=['amtl']; O.sun=[-5,12]; O.rad=o.rad??8; O.face=o.face??.46; O.vig=o.vig??.26; O.focus=[WX+(o.fx??0),o.fz??2.5]; O.fogN=40; O.fogF=120; };
  const kue=(o={})=>{ O.set='kue'; O.env=[o.env??'stube']; O.sun=[-5,12]; O.rad=o.rad??7; O.face=o.face??.46; O.vig=o.vig??.24; O.focus=[KX+(o.fx??0),o.fz??1]; O.fogN=40; O.fogF=120; SETS.kue.userData.live({nacht:o.nacht}); };
  const ZUG=(x,o={})=>{ const z=prop('zug',XG+x,0,0,0,1); z.position.y=.40+(o.rue??.012)*S_(t*31); z.userData.live({dreh:o.dreh??0,tuer:o.tuer,wagen:o.wagen}); return z; };
  // Mama im Fuehrerfenster (lehn 0 = sitzt drinnen, 1 = weit draussen)
  const MUE=()=>onJ(ma,'head','mue2',0,1.02,.02,2.4,-.06,0,.06);
  const MAM=(x,o={})=>{ const l=o.lehn??1; const J=use(ma,{x:XG+x+(o.dx??0),y:.80+(o.y??0),z:lerp(.42,1.02,l),ry:o.ry??.35,nb:1,mood:o.mood??'joy',look:o.look??[0,0],hx:o.hx??0,hy:o.hy??0,hz:o.hz??0,nolegs:1,talk:o.talk,arm:J=>{ J.spine.rotation.x=.30*l; if(o.arm) o.arm(J); else { J.armR.rotation.set(-1.5,0,-.2); J.elbR.rotation.set(-.3,0,0); J.armL.rotation.set(-1.9,0,.5); } }}); if(o.mue!==0) MUE(); return J; };
  const MAF=(x,z,o={})=>{ const J=use(ma,{x:XG+x,z,nb:1,...o}); if(o.mue!==0) MUE(); return J; };
  const DAD=(x,z,o={})=>{ const J=use(da,{x:XG+x,z,nb:1,...o}); if(o.kra!==0) onJ(da,'spine','kra',0,.98,.33,1.05,(o.kw??0)*-1.2,0,(o.kw??0)*.9); return J; };
  const MIL=(x,z,o={})=>use(m,{x:XG+x,z,nb:1,...o});
  const BOS=(x,y,z,o={})=>use(bo,{x,y,z,nb:1,...o});
  // Ente (x absolut), optional mit Schaffnermuetze oder Sonnenbrille
  const ENT=(x,y,z,ry=0,s=.85,o={})=>{ const e=prop('ente',x,y,z,ry,s); e.rotation.z=.05*S_(t*6)*(o.w??1); if(o.mue) prop('mue',x+S_(ry)*.09*s,y+.80*s,z+C_(ry)*.09*s,ry,s*1.12); if(o.son){ const b=prop('son',x+S_(ry)*.30*s,y+.655*s,z+C_(ry)*.30*s,ry,s*.40); } return e; };
  // Schild vor der Brust halten (Figur bei x,z mit Blickrichtung ry)
  const SCH=(n,x,y,z,ry=0,s=1,rz=0)=>{ const q=prop(n,XG+x,y,z,ry,s); q.rotation.z=rz; return q; };
  const HAL=(k=0)=>J=>{ J.armL.rotation.set(-.64+k,0,.34); J.elbL.rotation.set(-.55,0,-.10); J.armR.rotation.set(-.64+k,0,-.34); J.elbR.rotation.set(-.55,0,.10); };
  const STA=(o={})=>{ const z=prop('sta',XG,0,0); z.userData.live({zeit:5.2333,...o}); return z; };
  // Blumenstrauss aufrecht in der Hand
  const BLU=(J,h='R',dx=0,dy=.42,dz=.12,k=1.25)=>{ const v=wp(J['hand'+h],0,-.06,.04); const q=prop('strau',v.x+dx,v.y+dy,v.z+dz,.3,k); q.rotation.z=h==='R'?.12:-.12; return q; };
  const BLA={R:J=>{ J.armR.rotation.set(-.85,0,.10); J.elbR.rotation.set(-1.05,0,.25); J.armL.rotation.set(-.12,0,.12); }};
  const ZAHL=(i,x,y,z,s,k=1)=>{ if(s<0) return; const q=P['nz'+i], b=back(clamp(s/.18))*k; q.visible=true; q.position.set(x,y,z); q.scale.set(b,b,1); };
