import { BPM,B } from './scene.js';
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
// Zeilen: [Ende, Y-Position, [Wort, Beat, Farbe]...]
export let LINES=[
 [1.72,985,[['IN',.05],['THIS',.45],['TOWN',.9]]],
 [4.15,985,[['EVERYBODY’S',1.75]],[['CELEBRATING',2.75]]],
 [6,985,[['CHRISTMAS',4.2,'#ff5a4d']]],
 [8,1400,[['EXCEPT',6.1],['ME.',6.95,'#ffe34d']]],
 [13.95,1400,[['EVERYBODY’S',12.05]],[['DRINKING',13.05]]],
 [16,1400,[['HOT',14],['COCOA',14.5,'#ffb057']]],
 [18,1400,[['I',16.1],['DRINK',16.45],['MILK.',17,'#ffe34d']]],
 [22.1,1400,[['EVERYBODY’S',20.05]],[['DECORATING',21.0]]],
 [24,1400,[['THE',22.2],['TREE',22.55,'#66e08a']]],
 [26,960,[['I',24.1],['LIFT',24.4]],[['THE',24.9],['TREE.',25.2,'#ffe34d']]],
 [31.95,1400,[['EVERYBODY’S',30.05]],[['WRAPPING',31.0]]],
 [34,1400,[['PRESENTS',32,'#66c8ff']]],
 [36,860,[['I',34.1],['SQUAT',34.45]],[['THEM.',35.1,'#ffe34d']]],
 [44,1400,[['BECAUSE',40.3],['ON',41.15]],[['CHRISTMAS',41.6]],[['EVE…',42.6]]],
 [48,1420,[['I',44.35],['WORK',44.7],['THE',45.2]],[['NIGHT',45.5,'#ffe34d'],['SHIFT.',46.1,'#ffe34d']]],
];
export const setLines=(l)=>{LINES=l;};
const Y0=['#fff27a','#ff9d1f'], MILK=['#ffffff','#bfe3ff'], SANTA=['#ffffff','#ffb3b3'];
const BIG=[[8,'HUSS',0],[9,'HUSS',1],[10,'HUSS',2],[18,'GLUG',0,MILK,.5],[18.5,'GLUG',1,MILK,.5],[19,'GLUG',2,MILK,.9],[26,'HUSS',0],[27,'HUSS',1],[28,'HUSS',2],[36,'HUSS',0],[37,'HUSS',1],[38,'HUSS',2],[48,'HO',0,SANTA],[49,'HO',1,SANTA],[50,'HO',2,SANTA],[52,'HUSS',0],[53,'HUSS',1],[54,'HUSS',2]];
function stroke(g,s,x,y,w,fill){ g.lineJoin='round'; g.strokeStyle='#0b0912'; g.lineWidth=w; g.strokeText(s,x,y+w*.12); g.strokeText(s,x,y); g.fillStyle=fill; g.fillText(s,x,y); }
export function overlay(g,t){ const b=t/B; const W=1080,H=1920;
  const v=g.createRadialGradient(W/2,H*.46,H*.32,W/2,H*.5,H*.72); v.addColorStop(0,'rgba(5,4,20,0)'); v.addColorStop(1,'rgba(5,4,20,.5)'); g.fillStyle=v; g.fillRect(0,0,W,H);
  g.textBaseline='middle';
  for(const L of LINES){ const [end,y,...rows]=L; const t0=rows[0][0][1]; if(b<t0-.02||b>=end) continue; const all=rows.flat(); let act=0; all.forEach((w,i)=>{ if(b>=w[1]) act=i; });
    rows.forEach((row,ri)=>{ if(b<row[0][1]-.02) return; const size=122; g.font=`900 ${size}px Inter`; const gap=size*.27; const vis=row; let ws=vis.map(w=>g.measureText(w[0]).width); let tot=ws.reduce((a,c)=>a+c,0)+gap*(row.length-1); const k=Math.min(1,940/tot); let x=W/2-tot*k/2; const yy=y+(ri-(rows.length-1)/2)*size*1.16;
      vis.forEach((w,i)=>{ const age=(b-w[1])*B; if(age>=0){ const pop=1+.22*Math.exp(-age*16)*(age<.02?0:1)-.35*Math.max(0,1-age/.05); const on=all[act]===w; g.save(); g.translate(x+ws[i]*k/2,yy); g.scale(k*pop,k*pop); g.textAlign='center'; stroke(g,w[0],0,0,size*.24,w[2]??(on?'#ffe34d':'#ffffff')); g.restore(); } x+=(ws[i]+gap)*k; }); }); }
  for(const [h,s,n,pal=Y0,len=1] of BIG){ const a=(b-h)*B, L=len*B; if(a<0||b>=h+len+(n===2&&len===1?.7:0)) continue; const sc=a<.07?1.3-.3*(a/.07):1+.05*Math.exp(-(a-.07)*14)+a*.05; const LL=n===2&&len===1?L*1.7:L; const fade=clamp((LL-a)/.07);
    g.save(); g.globalAlpha=fade; g.translate(W/2+[-42,36,0][n]+Math.sin(t*95)*9*Math.exp(-a*9),[400,455,430][n]+Math.cos(t*88)*9*Math.exp(-a*9)); g.rotate([-.12,.1,-.02][n]); const base=[245,252,305][n]*(s.length===2?1.25:1); g.scale(sc,sc); g.font=`italic 900 ${base}px Inter`; g.textAlign='center'; const gr=g.createLinearGradient(0,-base*.4,0,base*.4); gr.addColorStop(0,pal[0]); gr.addColorStop(1,pal[1]); g.strokeStyle='rgba(0,0,0,.35)'; stroke(g,s,0,0,base*.2,gr); g.restore(); }
  // Blitz beim Santa-Moment, kurzer Schwarzschnitt davor
  if(b>=44&&b<45){ g.fillStyle=`rgba(255,250,235,${.95*Math.exp(-(b-44)*7)})`; g.fillRect(0,0,W,H); }
  for(const h of [8,26,36,48,52]) if(b>=h&&b<h+.4){ g.fillStyle=`rgba(255,255,255,${.35*Math.exp(-(b-h)*14)})`; g.fillRect(0,0,W,H); }
}
