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
sys.argv=['x'];from place3d import S as PS
A={'souvla':(.9,.9),'chair':(.85,.85),'bouzouki':(1.1,1.1),'tab':(1.25,1.15),'tabf':(1.3,1.6),'pil':(.65,2.7),'tree':(1.2,2.25)}
al={os.path.basename(f)[:-4]:f for f in sorted(glob.glob('it/*.png'))}
sheet('things',[(k,f,*A.get(k,(.75,.75))) for k,f in al.items() if k not in PS],q=88)
sheet('places',[(k,al[k],*PS[k][3:5]) for k in PS if k in al],maxw=2000,q=87)
for n in('room','room_xmas','room_beach','room_village','room_wedding','room_bouzoukia','room_tsikno','room_easter','room_aug15'):
    if os.path.exists(n+'.png'):Image.open(n+'.png').convert('RGB').save(f'{OUT}/{n}.webp',quality=82,method=6)
open('/home/claude/android-its-on-me/web/realmap.js','w').write('/* φτιάχνεται από το art/pack.py */\nconst RMAP='+json.dumps(dict(s=sheets,f=fr),separators=(',',':'))+';\n')
print(len(fr),'εικόνες',sum(os.path.getsize(f) for f in glob.glob(OUT+'/*'))//1024,'KB',[Image.open(f'{OUT}/{s}.webp').size for s in sheets])
