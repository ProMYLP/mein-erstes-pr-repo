import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,sys
from PIL import Image, ImageDraw
P=ROOT+'/film/'
def sheet(fs,out,cols=2,w=760):
    h=int(w*576/1024); n=len(fs); R=(n+cols-1)//cols; S=Image.new('RGB',(cols*w,R*(h+24)),'white'); d=ImageDraw.Draw(S)
    for i,f in enumerate(fs):
        im=Image.open(f).convert('RGB').resize((w,h)); S.paste(im,((i%cols)*w,(i//cols)*(h+24)+24)); d.text(((i%cols)*w+6,(i//cols)*(h+24)+4),os.path.basename(f),fill='black')
    S.save(out,quality=88); print(out,S.size)
if __name__=='__main__':
    J=json.load(open(P+'auftrag2.json')); L=[j['aus'] for j in J]; print(' | '.join(a.replace(P,'') for a in L))
    W=[a for a in L if any(k in a for k in ('haus_dschungel','huegel_gold','haus_schnee','laden_dschungel','strasse_schnee','laden_gold'))]; V=[a for a in L if '/v_' in a or '/t_' in a]
    sheet(W,P+'g_ort.jpg'); sheet(V,P+'g_v.jpg',3,620)
