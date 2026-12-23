# Sucht Flackern: wie oft pro Sekunde springt die mittlere Helligkeit hin und her? (mehr als 3 Blitze/s waeren unangenehm)
import subprocess,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__)); raw=subprocess.run(['ffmpeg','-v','error','-framerate','30','-i',D+'/frames/%05d.jpg','-vf','scale=9:16:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
x=(np.frombuffer(raw,np.uint8).reshape(-1,16,9)/255.)**2.2; bad={}
for a in range(0,len(x)-30,5):
    for q in (x[a:a+30].mean((1,2)),*[x[a:a+30,4*i:4*i+4].mean((1,2)) for i in range(4)]):
        ext=[q[0]]; up=0                # Zaehlt Wechsel >= 0,08
        for v in q[1:]:
            if up>=0 and v>=ext[-1]: ext[-1]=v; up=1
            elif up<=0 and v<=ext[-1]: ext[-1]=v; up=-1
            elif abs(v-ext[-1])>=.08: ext.append(v); up=-up or (1 if v>ext[-2] else -1)
        if len(ext)-1>6: bad[round(a/30,1)]=max(bad.get(round(a/30,1),0),len(ext)-1)
print('Flackern (Sekunde: Wechsel):',bad or 'keins')
