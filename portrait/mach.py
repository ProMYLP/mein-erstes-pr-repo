# Hochkant-Short aus einem langen Film anlegen:  python3 mach.py <short> <film>
# Welt bleibt 1920x1080 wie im Film, die Leinwand ist 1080x1920; Kamera-Zoom 1 = ganze Bildhoehe.
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,re,shutil,glob
P=ROOT+'/'; k,film=sys.argv[1:3]; Q=P+'longform/'+film+'/film/web/'; Z=P+f'portrait/{k}/web/'; V=P+'portrait/vor/'; os.makedirs(Z+'bgx',exist_ok=True); os.makedirs(P+f'portrait/{k}/audio',exist_ok=True)
def ers(t,L):
    for a,b in L:
        assert a in t,('fehlt',a[:80]); t=t.replace(a,b)
    return t
e=open(Q+'engine.js').read()
e=ers(e,[
("export const shots=[]","export const SW=1080,SH=1920,BZ=SH/H;\nexport const shots=[]"),
("c.width=W;c.height=H;return","c.width=SW;c.height=SH;return"),
("grain.fillStyle=grain.createPattern(t,'repeat'); grain.fillRect(0,0,W,H); const v=grain.createRadialGradient(W/2,H/2,H*.55,W/2,H/2,W*.64);","grain.fillStyle=grain.createPattern(t,'repeat'); grain.fillRect(0,0,SW,SH); const v=grain.createRadialGradient(SW/2,SH*.46,SH*.40,SW/2,SH*.46,SH*.68);"),
("grain.fillStyle=v; grain.fillRect(0,0,W,H); }","grain.fillStyle=v; grain.fillRect(0,0,SW,SH); }"),
("if(Z<1) Z=1; const mx=W/2/Z,my=H/2/Z; return [clamp(x,mx,W-mx),clamp(y,my,H-my),Z]; };","if(s.frei) return [x,y,Z*BZ]; if(Z<1) Z=1; Z*=BZ; const mx=SW/2/Z,my=SH/2/Z; return [clamp(x,mx,W-mx),clamp(y,my,H-my),Z]; };"),
("set=q=>q.setTransform(z,0,0,z,W/2-x*z,H/2-y*z)","set=q=>q.setTransform(z,0,0,z,SW/2-x*z,SH/2-y*z)"),
("wx:X=>(X-x)*z+W/2, wy:Y=>(Y-y)*z+H/2}","wx:X=>(X-x)*z+SW/2, wy:Y=>(Y-y)*z+SH/2}"),
("c.fillStyle='#120a0c'; c.fillRect(0,0,W,H); set(c);","c.fillStyle='#120a0c'; c.fillRect(0,0,SW,SH); set(c);"),
("l.clearRect(0,0,W,H);","l.clearRect(0,0,SW,SH);"),
("l.fillRect(-500,-500,3000,2200); } if(M.mul)","l.fillRect(-1500,-1500,5000,5000); } if(M.mul)"),
("l.fillStyle=M.mul; l.fillRect(-500,-500,3000,2200);","l.fillStyle=M.mul; l.fillRect(-1500,-1500,5000,5000);"),
("c.fillStyle=`rgba(12,6,8,${1-t/s.fadeIn})`; c.fillRect(0,0,W,H);","c.fillStyle=`rgba(12,6,8,${1-t/s.fadeIn})`; c.fillRect(0,0,SW,SH);"),
("c.fillStyle=`rgba(12,6,8,${clamp(1-(d-t)/s.fadeOut)})`; c.fillRect(0,0,W,H);","c.fillStyle=`rgba(12,6,8,${clamp(1-(d-t)/s.fadeOut)})`; c.fillRect(0,0,SW,SH);"),
("dx=(tr[2]||1)*W;","dx=(tr[2]||1)*SW;"),
("if(img(n)) c.drawImage(IM[n],0,0,W,H);","if(img(n)){ const I=IM[n]; if(I.height>I.width){ const b=H*I.width/I.height; c.drawImage(I,W/2-b/2,0,b,H); } else c.drawImage(I,0,0,W,H); }"),
("ctx.fillRect((dx>0?dx-u*dx:-u*dx)-6,0,12,H);","ctx.fillRect((dx>0?dx-u*dx:-u*dx)-6,0,12,SH);"),
("ctx.translate(-u*W*1.15,u*u*120)","ctx.translate(-u*SW*1.3,u*u*120)"),
("ctx.fillRect(20,20,W,H);","ctx.fillRect(20,20,SW,SH);"),
("ctx.strokeRect(0,0,W,H);","ctx.strokeRect(0,0,SW,SH);"),
])
e=e.replace("ctx.arc(tr[2]??960,tr[3]??540,u*1250,0,TAU)","ctx.arc(tr[2]??540,tr[3]??900,u*1300,0,TAU)")
assert 'CAP.draw(ctx,T)' in e; e=e.replace('CAP.draw(ctx,T)','CAP.draw(ctx,T,s.capY)')
open(Z+'engine.js','w').write(e)
for f in sorted(glob.glob(Q+'*.js')):
    n=os.path.basename(f)
    if re.match(r'(shots|engine|capt|srv|sheet|look|snds|list|fehler|video|one|bgmiss|bogen|tempo|cast\d?|vorschau)\w*(\.bak)?\.js$',n) and not re.match(r'cast(_\w+)?\.js$',n) : continue
    if n.endswith('.bak.js'): continue
    shutil.copy(f,Z+n)
for f in glob.glob(V+'*'): shutil.copy(f,Z+os.path.basename(f))
if not os.path.lexists(Z+'node_modules'): os.symlink(os.path.realpath(Q+'node_modules'),Z+'node_modules')
if not os.path.lexists(P+f'portrait/{k}/mus'): os.symlink(P+'longform/'+film+'/film/mus',P+f'portrait/{k}/mus')
print(k,'aus',film,'angelegt:',' '.join(sorted(os.path.basename(x) for x in glob.glob(Z+'*.js'))))
