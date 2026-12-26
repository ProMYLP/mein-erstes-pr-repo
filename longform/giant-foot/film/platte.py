# Vollbilder ohne Riesenfuss malen (der Fuss wird danach gezeichnet, dann sieht er in jeder Szene gleich aus und bewegt sich).  platte.py [name:seed ...]
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,time,gc; S=', colorful 2D anime cartoon illustration, thick clean black outlines, smooth cel shading, bright saturated colors, big exaggerated facial expressions, funny and slightly spooky, family friendly, crisp details, no text, no letters, no watermark'
from voll import BUB,DAD
P=ROOT+'/film/voll/'
LOCH="Above the center of the room a huge broken hole in the wooden ceiling with broken planks around it, dark blue night sky with stars in the hole."
Q=dict(
 v_blumen=f"Romantic funny scene in a cosy Japanese kitchen at night, wide view. {LOCH} On the left side stands a {DAD}, he looks up to the right, holds both hands on his cheeks and is completely in love, big shiny eyes, little red hearts over his head. The center and the right side of the room are completely empty, only the empty wooden floor and the kitchen wall behind it. Some pink cherry blossom petals fly through the air",
 v_baby=f"Magical quiet scene in a cosy dark Japanese kitchen at night, wide view, soft blue moonlight falls down through the hole. {LOCH} On the left side stands a {DAD}, he looks up to the right with open mouth and wide shiny eyes and stretches out both arms to the right. In the center stands a simple empty wooden kitchen table, nothing on the table, nothing above the table. The right side of the room is empty",
 v_zwei=f"Very funny happy scene in a cosy Japanese kitchen at night, wide view. {LOCH} White soap foam covers the whole floor, soap bubbles everywhere in the air. At the far left edge a {DAD} laughs with a very tiny bucket in his hand. At the far right edge a {BUB} laughs with wide open mouth and holds a scrubbing brush high in the air. The center of the room is completely empty, only white foam on the floor",
)
ED=dict(
 v_kracht=('v_kracht_7.png',"Remove the giant foot from the middle of the room. Everything else stays exactly the same: the same kitchen at night, the same father at the small table under the red umbrella on the left, the same boy with the yellow sponge and the bucket on the right, the same big broken hole in the wooden ceiling with the night sky. In the middle of the room only the empty wooden floor and the kitchen wall with the cupboards behind it"),
 v_rennen=('v_rennen_7.png',"Remove the giant striped leg from the left side and remove the whole rope. Everything else stays exactly the same: the same laughing boy with the white headband and raised arms running on the right, the same children and mothers running away in the background, the same flags, school building, dust clouds and blue sky. On the left side in the middle only the empty sandy sports ground with the school in the background"),
 v_socke=('v_socke_7.png',"Remove the boy, the three men, the ladder and the cow from the snow. Everything else stays exactly the same: the same giant foot in the huge knitted sock with wide red and white stripes in the fog, the same snowy mountains and the same blue sky. In front only smooth empty white snow"),
 v_ziehen=('v_ziehen_7.png',"Remove the giant hand and the red temple tower on the right side and remove the small running man in the middle. Everything else stays exactly the same: the same long row of roofers with white towels on their heads who pull at the thick rope on the left, the same brown and white cow in front of them, the same snowy mountains, forest and blue sky. On the right side only the empty white snowy valley with the mountains behind it"),
 v_liegt=('v_liegt_7.png',"Remove the small orange truck and the two tiny people from the snow in front. Everything else stays exactly the same: the same giant sleeping woman with the green kimono and the long black hair in the snowy valley, the same small green trees, the same mountains and sky. In front only smooth empty white snow"),
 v_samurai=('alt/v_samurai_7.png',"Remove the giant hairy leg and the giant foot from the middle of the room. Everything else stays exactly the same: the same samurai with the wooden tub on the left, the same woman on the right, the same golden paper doors, the same night garden with the moon. In the middle only the empty mats on the floor. In the wooden ceiling above the middle is a big broken hole with broken planks and dark blue night sky with stars"),
)
if __name__=='__main__':
    import numpy as np; from PIL import Image; import openvino as ov, openvino_genai as g; M=ROOT+'/ml/klein8'; t0=time.time()
    W=[(a.split(':')+['7'])[:2] for a in sys.argv[1:] or [*Q,*ED]]; f=lambda n,s:P+f'p_{n}_{s}.png'; W=[(n,s) for n,s in W if not os.path.exists(f(n,s))]
    for K,art in ((Q,'neu'),(ED,'aus')):
        X=[(n,s) for n,s in W if n in K]
        if not X: continue
        p=(g.Text2ImagePipeline if art=='neu' else g.Image2ImagePipeline)(M,'CPU'); print('geladen',art,round(time.time()-t0),flush=True)
        for n,s in X:
            t=time.time(); kw=dict(width=1280,height=720,num_inference_steps=4,rng_seed=int(s))
            if art=='neu': im=p.generate(Q[n]+S,**kw).data[0]
            else: q,w=ED[n]; src=np.asarray(Image.open(P+q).convert('RGB').resize((1024,576),Image.LANCZOS),dtype=np.uint8)[None].copy(); im=p.generate(w+S,ov.Tensor(src),**{**kw,'width':1024,'height':576}).data[0]; im=np.asarray(Image.fromarray(im).resize((1280,720),Image.LANCZOS))
            Image.fromarray(im).save(f(n,s)); print(n,s,round(time.time()-t),'s, gesamt',round(time.time()-t0),flush=True)
        del p; gc.collect()
    print('FERTIG',round(time.time()-t0),flush=True)
