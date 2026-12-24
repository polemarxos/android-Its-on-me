# κόβει τα άδεια, πακετάρει κάθε χαρακτήρα σε μία εικόνα webp και γράφει τις θέσεις
import json,glob,os,sys
from PIL import Image
P=130;OUT='/home/claude/android-its-on-me/web/real';os.makedirs(OUT,exist_ok=True)
fr={};sheets=[]
def sheet(name,files,maxw=1500,q=84):
    ims=[]
    for key,f,ax,ay in files:
        im=Image.open(f).convert('RGBA');a=im.getchannel('A').point(lambda v:255 if v>6 else 0);b=a.getbbox()
        if not b:print('άδειο',f);continue
        ims.append((key,im.crop(b),ax*P-b[0],ay*P-b[1]))
    ims.sort(key=lambda t:-t[1].height);x=y=h=W=0;pos=[]
    for k,im,ax,ay in ims:
        if x+im.width>maxw:x=0;y+=h+2;h=0
        pos.append((x,y));x+=im.width+2;h=max(h,im.height);W=max(W,x)
    S=Image.new('RGBA',(W,y+h));i=len(sheets);sheets.append(name)
    for (k,im,ax,ay),(x,y) in zip(ims,pos):S.paste(im,(x,y));fr[k]=[i,x,y,im.width,im.height,round(ax),round(ay)]
    S.save(f'{OUT}/{name}.webp',quality=q,method=6,alpha_quality=90)
anc={}
ppl=json.load(open('people.json'))
for n in ppl:
    if not os.path.exists(f'sp/{n}_ko.png'):print('λείπει',n);continue
    ks=['u0','u1','u2','u3','ko']+([] if n.startswith('me_') else ['l0','l1','l2'])
    sheet(n,[(f'{n}_{k}',f'sp/{n}_{k}.png',1.7,2.3) for k in ks])
    if not n.startswith('me_'):anc[n]=json.load(open(f'sp/{n}.json'))
w=sorted(glob.glob('sp/w_*.png'))
if w:sheet('hats',[(os.path.basename(f)[:-4],f,1.7,2.3) for f in w])
A={'souvla':(.9,.9),'chair':(.85,.85),'bouzouki':(1.1,1.1),'tab':(1.25,1.15),'tabf':(1.3,1.6),'pil':(.65,2.7),'tree':(1.2,2.25)}
sheet('things',[(os.path.basename(f)[:-4],f,*A.get(os.path.basename(f)[:-4],(.75,.75))) for f in sorted(glob.glob('it/*.png'))],q=88)
for n in('room','room_xmas'):
    if os.path.exists(n+'.png'):Image.open(n+'.png').convert('RGB').save(f'{OUT}/{n}.webp',quality=82,method=6)
open('/home/claude/android-its-on-me/web/realmap.js','w').write('/* φτιάχνεται από το art/pack.py */\nconst RMAP='+json.dumps(dict(s=sheets,f=fr,a=anc),separators=(',',':'))+';\n')
print(len(fr),'εικόνες',sum(os.path.getsize(f) for f in glob.glob(OUT+'/*'))//1024,'KB')
