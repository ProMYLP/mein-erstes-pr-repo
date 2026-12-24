# Tonmischung fuer einen Hochkant-Short: python3 ton.py <a|b|c>  -> mix_<k>.wav   (Werkzeug und Aufnahmen vom langen Film)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,subprocess
k=sys.argv[1]; LP=ROOT+'/long/'; KK=ROOT+'/kurz/'
src=open(LP+'mixlib.py').read().replace("open(P+'web/timing.json')","open(KK+f'web/timing_{k}.json')").replace("open(P+'web/shots.json')","open(KK+f'web/shots_{k}.json')"); exec(src)
m_=open(LP+'mix.py').read(); a_=m_.index("V=lambda"); b_=m_.index("# ================= Umgebung"); exec(m_[a_:b_]); c_=m_.index("wind=lambda a,b"); d_=m_.index("wind(0,s('h4')"); exec(m_[c_:d_]); AMB=5.
crowd=lambda a,b,lv=-36,**q: bed(421168,a,b,lv,**{'off':.1,'end':8.2,'fi':.35,'fo':.5,'lp':5200,**q}); night=lambda a,b,lv=-42: bed(407010,a,b,lv,lp=700); hum_=None
ph=lambda bpm,beats: beats*60/bpm; O=-21.6
def bigdrop(t,lv=-20): play(t,impact(1.6,42,.12),lv); play(t,ting(84),lv-9)
exec(open(KK+f'ton_{k}.py').read())
# ================= Stimme, Ducken, Summe =================
_,v=wf.read(KK+f'voice_{k}.wav'); v=v.astype(np.float64)/32768; v=np.pad(v[:N],(0,max(0,N-len(v))))
def deess(v,lim=-10):
    v=v.copy(); hp=butter(4,5000,btype='high',fs=SR,output='sos'); bp=butter(3,[900,4000],btype='band',fs=SR,output='sos'); rms=lambda x,n: np.sqrt(np.convolve(x**2,np.ones(n)/n,'same'))+1e-7
    for l in T_['lines']:
        q=slice(max(0,int((l['t0']-.05)*SR)),min(len(v),int((l['t1']+.1)*SR))); x=v[q]; h=sosfiltfilt(hp,x); g=np.minimum(1,rms(sosfiltfilt(bp,x),480).max()*db(lim)/rms(h,240)); g=np.convolve(np.pad(g,240,mode='edge'),np.ones(481)/481,'valid')[:len(x)]; v[q]=x-h*(1-g)
    return v
def lufs(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1]; g=lambda k: float([x for x in o.splitlines() if k in x][0].split(k)[1].split()[0]); return g('I:'),g('LRA:'),g('Peak:')
v=filt(deess(v),'high',75); wf.write(KK+f'v0_{k}.wav',SR,v.astype(F)); subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',KK+f'v0_{k}.wav','-af','acompressor=threshold=0.09:ratio=2.4:attack=10:release=160:makeup=1','-c:a','pcm_f32le',KK+f'v1_{k}.wav'],check=True); _,v=wf.read(KK+f'v1_{k}.wav'); v=v.astype(np.float64)
VL=lufs(KK+f'v1_{k}.wav')[0]; v*=db(-16.4-VL)
h=480; m=len(v)//h; en=np.sqrt((v[:m*h].reshape(m,h)**2).mean(1)); act=(en>db(-42)).astype(float); q=0
while q<m:
    if not act[q]:
        j=q
        while j<m and not act[j]: j+=1
        if j-q<45 and q>0 and j<m: act[q:j]=1
        q=j
    else: q+=1
def env(up,dn):
    y=np.zeros(m); c=0; a=1-np.exp(-.01/up); b=1-np.exp(-.01/dn)
    for i in range(m): z=act[min(m-1,i+8)]; c+=(z-c)*(a if z>c else b); y[i]=c
    return y
E_,E2=env(.10,.42),env(.03,.16); t=np.arange(N)/h; f=lambda y,d: (10**(-d*np.interp(t,np.arange(m)+.5,y)/20)).astype(F)[:,None]
xs,am,mu=X.b[:N]*f(E2,3.),A.b[:N]*f(E_,3.),M.b[:N]*f(E_,5.5); out=v.astype(F)[:,None]+xs+am+mu
r=int(.35*SR); out[-r:]*=np.linspace(1,0,r,dtype=F)[:,None]; wf.write(KK+f'pre_{k}.wav',SR,out); G_=-14-lufs(KK+f'pre_{k}.wav')[0]
for nm,z in (('Musik',mu),('Umgebung',am),('Geraeusche',xs)): wf.write(KK+f'tmp_{k}.wav',SR,z.astype(F)); print(nm,'%.1f'%(lufs(KK+f'tmp_{k}.wav')[0]+G_),end='  ')
for _ in range(2):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',KK+f'pre_{k}.wav','-af',f'volume={G_}dB,aresample=192000,alimiter=limit=0.84:attack=4:release=70:level=false,aresample=48000','-c:a','pcm_s16le','-ar','48000',KK+f'mix_{k}.wav'],check=True); q=lufs(KK+f'mix_{k}.wav'); G_+=-14-q[0]
print('Mix: %.1f LUFS, LRA %.1f, Spitze %.1f dBFS'%q,'Geraeusche',len(LOG))
