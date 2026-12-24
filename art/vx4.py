# τέταρτη παρτίδα φωνών (0.13.0): λέξεις στο l4.json. Προστίθενται στο voices.js
import glob,json,os,base64,numpy as np
from vx2 import cut,load,enc,SR
D=json.load(open('l4.json'));K={'Ilias 1':'Ilias1z','Chara 1':'Chara1z','Efterpi':'Efterpiz','Pappous 2':'Pappous2z','Grandma':'hgran4','Marina':'hbride4','Pappous 1':'hpapas4','Chara 3':'hwaitress4','Ilias 2':'hme4'}
p='/home/claude/android-its-on-me/web/voices.js';t=open(p).read();V=json.loads(t[t.index('const VOX=')+10:t.rindex(';')]);bad=[];who={}
V['a']={k:v for k,v in V['a'].items() if k.split('.')[0] not in K.values()};os.makedirs('cutv4',exist_ok=True)
for v,ks in D.items():
    key=K[v];fs=sorted(glob.glob(f'vox4/**/*{v}*.mp3',recursive=True))
    if len(fs)!=2:bad.append((v,len(fs)));continue
    for n,f in enumerate(fs):
        s=cut(f,len(ks),v)
        if len(s)!=len(ks):bad.append((v,n,len(s)));continue
        a=load(f)
        for i,(tx,(x,y)) in enumerate(zip(ks,s)):
            c=a[int(max(0,x-.03)*SR):int((y+.12)*SR)].copy();m=int(.01*SR);c[:m]*=np.linspace(0,1,m)[:,None];m=int(.08*SR);c[-m:]*=np.linspace(1,0,m)[:,None];r=np.sqrt((c[abs(c[:,0])>.02]**2).mean());c*=.2/r;c=np.tanh(c*1.2)/1.2;b=enc(c,'56k');q=f'{key}.{i}';V['a'].setdefault(q,[]).append(base64.b64encode(b).decode());open(f'cutv4/{q}.{n}.mp3','wb').write(b);who[q]=tx
    for i,tx in enumerate(ks):
        if key[0]=='h':V['h'].setdefault(key[1:-1],{})[tx]=f'{key}.{i}'
        else:V['by'][tx]=[x for x in V['by'].get(tx,[]) if not x.startswith(key)]+[f'{key}.{i}']
for k in('Chara1z','Efterpiy'):
    if k not in V['f']:V['f'].append(k)
print('προβλήματα',bad);json.dump(who,open('who4.json','w'),ensure_ascii=False)
if not bad:open(p,'w').write(t[:t.index('const VOX=')]+'const VOX='+json.dumps(V,ensure_ascii=False,separators=(',',':'))+';\n');print(len(V['a']),'ατάκες',os.path.getsize(p)//1024,'KB')
