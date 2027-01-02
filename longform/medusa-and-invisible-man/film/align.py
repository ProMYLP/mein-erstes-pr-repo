# Sprachaufnahme pruefen und Wortzeiten bestimmen.  align.py [id ...]  -> al/<id>.json  (nur neue/geaenderte Aufnahmen)
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,json,re,time,numpy as np,scipy.io.wavfile as wf
P=ROOT+'/'; os.chdir(P+'tts'); sys.path[:0]=[P+'tts',P+'film']; from script import S; import asr
O=P+'film/al/'; os.makedirs(O,exist_ok=True); want=sys.argv[1:]
NUM={'90': 'ninety', '365': 'three hundred and sixtyfive', '212': 'two hundred and twelve', '468': 'four hundred and sixtyeight', '83': 'eightythree', '1979': 'nineteen seventynine', '1950': 'nineteen fifty', '79': 'seventynine', '1964': 'nineteen sixtyfour', '64': 'sixtyfour', '104': 'hundred and four', '20,000': 'twenty thousand', '20000': 'twenty thousand', '740': 'seven hundred and forty', '3,000': 'three thousand', '3000': 'three thousand', '14,000': 'fourteen thousand', '14000': 'fourteen thousand', '200,000': 'two hundred thousand', '200000': 'two hundred thousand', '80': 'eighty', '81': 'eighty one', '81%': 'eighty one percent', '9%': 'nine percent', '4%': 'four percent', '3%': 'three percent', '1%': 'one percent', '-20': 'minus twenty', '60': 'sixty', '50': 'fifty', '20': 'twenty', '18': 'eighteen', '11': 'eleven', '14': 'fourteen', '1314': 'thirteen fourteen', '1315': 'thirteen fifteen', '1300': 'thirteen hundred', '15': 'fifteen', '8': 'eight', '9': 'nine', '7': 'seven', '5': 'five', '3': 'three', '2': 'two', '1': 'one', '10': 'ten', '4': 'four', '6': 'six', '11th': 'eleventh', '40': 'forty', '450': 'four hundred and fifty', '2000': 'two thousand', '2,000': 'two thousand', '700': 'seven hundred', '100': 'hundred', '16': 'sixteen', '12': 'twelve', '2nd': 'second', '6th': 'sixth', '30': 'thirty', '1st': 'first', '&': 'and', '36': 'thirty six', '29': 'twenty nine', '394': 'three ninety four', '1000': 'thousand', '1,000': 'thousand', '300': 'three hundred', '1000000': 'million', '1,000,000': 'million', '19': 'nineteen', '800': 'eight hundred', '50,000': 'fifty thousand', '50000': 'fifty thousand', '94': 'ninety four', '1923': 'nineteen twentythree', '1933': 'nineteen thirtythree', '1934': 'nineteen thirtyfour', '1938': 'nineteen thirtyeight', '1969': 'nineteen sixtynine', '1987': 'nineteen eightyseven', '1994': 'nineteen ninetyfour', '42': 'fortytwo', '72': 'seventytwo', '53': 'fiftythree', '21': 'twentyfirst', '21st': 'twentyfirst', '12th': 'twelfth', 'mr': 'mister', 'mrs': 'missus', '£20,000': 'twenty thousand pounds', '£20000': 'twenty thousand pounds', '101': 'hundred and one', '101,': 'hundred and one', '400': 'four hundred', '600': 'six hundred', '9th': 'ninth'}
TW={'eighty-one':'eightyone'}
norm=lambda w: re.sub(r"[^a-z0-9']",'',w.lower().replace('’',"'"))
def expand(ws):
    o=[]
    for w,a,b in ws:
        for piece in re.split(r'[-–—]',w):
            q=norm(piece); 
            if not q: continue
            v=NUM.get(re.sub(r"[^a-z0-9,&]",'',piece.lower()).strip(','),NUM.get(q,q)).split(); n=len(v)
            for k,x in enumerate(v): o.append((x,a+(b-a)*k/n,a+(b-a)*(k+1)/n))
    return o
def lev(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
sim=lambda a,b: 1-lev(a,b)/max(len(a),len(b))
def align(tok,hw):
    n,m=len(tok),len(hw); D=np.full((n+1,m+1),-1e9); D[0,:]=-.35*np.arange(m+1); D[:,0]=-.6*np.arange(n+1); B=np.zeros((n+1,m+1),int)
    for i in range(1,n+1):
        for j in range(1,m+1):
            s=sim(tok[i-1],hw[j-1][0]); c=(D[i-1,j-1]+(s*2-1),D[i-1,j]-.6,D[i,j-1]-.35); B[i,j]=int(np.argmax(c)); D[i,j]=max(c)
    i,j=n,m; r=[None]*n
    while i>0:
        if j>0 and B[i,j]==0: r[i-1]=(j-1,sim(tok[i-1],hw[j-1][0])); i-=1; j-=1
        elif j==0 or B[i,j]==1: i-=1
        else: j-=1
    return r
t0=time.time(); bad=[]
for i,p,t in S:
    f=P+f'film/vo/{i}.wav'; g=O+i+'.json'
    if not os.path.exists(f) or (want and i not in want) or (not want and os.path.exists(g) and os.path.getmtime(g)>os.path.getmtime(f)): continue
    sr,x=wf.read(f); x=x.astype(np.float32)/(32768 if x.dtype==np.int16 else 1); x=x if x.ndim==1 else x.mean(1); e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')); th=max(.004,e.max()*.018); q=np.where(e>th)[0]; a,b=max(0,q[0]-int(.03*sr)),min(len(x),q[-1]+int(.10*sr))
    tok=[norm(w) for w in t.split()]; D=(b-a)/sr; best=None
    for pad in (0,.9,1.6):      # hoert die Erkennung am Ende etwas dazu, hilft Stille dahinter
        sg=asr.hear(np.concatenate([x[a:b],np.zeros(int(pad*sr),np.float32)]).astype(np.float32),sr); hw_=expand([(w.word.strip(),max(0,w.start-.2),max(0,w.end-.2)) for s in sg for w in s.words]); r_=align(tok,hw_); u_={z[0] for z in r_ if z}; q_=sum(1 for z in r_ if not z or z[1]<.6)+sum(1 for y in range(len(hw_)) if y not in u_)
        if best is None or q_<best[0]: best=(q_,sg,hw_,r_)
        if q_==0: break
    seg,hw,r=best[1:]
    W=[]; 
    for k,z in enumerate(r): W.append([hw[z[0]][1],hw[z[0]][2]] if z and z[1]>.34 else None)
    k=0
    while k<len(W):   # Luecken gleichmaessig fuellen
        if W[k] is None:
            j=k
            while j<len(W) and W[j] is None: j+=1
            u=W[k-1][1] if k else 0; v=W[j][0] if j<len(W) else D-.1; v=max(v,u+.02)
            for y in range(k,j): W[y]=[u+(v-u)*(y-k)/(j-k),u+(v-u)*(y-k+1)/(j-k)]
            k=j
        else: k+=1
    for y in range(1,len(W)): W[y][0]=max(W[y][0],W[y-1][0]+.01); W[y][1]=max(W[y][1],W[y][0]+.02)
    miss=[tok[y] for y,z in enumerate(r) if not z or z[1]<.6]; used={z[0] for z in r if z}; extra=[h[0] for y,h in enumerate(hw) if y not in used]; hsil=0; run=0
    for v in e[a:b:240]: run=run+1 if v<th else 0; hsil=max(hsil,run)
    json.dump({'id':i,'a':int(a),'b':int(b),'sr':int(sr),'dur':float(D),'w':[[round(float(u),3),round(float(v),3)] for u,v in W],'miss':miss,'extra':extra,'heard':' '.join(s.text.strip() for s in seg),'sil':float(hsil*.01),'wps':float(len(tok)/D)},open(g,'w'))
    fl=' <<<' if miss or extra or hsil>110 else ''; print(f'{i} {D:.1f}s {len(tok)/D:.2f} W/s Pause {hsil*.01:.2f}',('fehlt '+str(miss)+' zuviel '+str(extra)+' | '+' '.join(s.text.strip() for s in seg)) if fl else '',flush=True)
print('fertig',round(time.time()-t0),'s')
