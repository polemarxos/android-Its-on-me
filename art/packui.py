import glob,os
from PIL import Image,ImageEnhance,ImageDraw,ImageFilter
O='/home/claude/android-its-on-me/web/ui';os.makedirs(O,exist_ok=True)
def tone(im,c=1.22,k=1.1,b=1.0):
    a=im.getchannel('A');r=im.convert('RGB');r=ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(r).enhance(c)).enhance(k)).enhance(b);r.putalpha(a);return r
def fit(im,n=208,pad=4):
    b=im.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox();im=im.crop(b);s=min((n-2*pad)/im.width,(n-2*pad)/im.height,1.35);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);o=Image.new('RGBA',(n,n));o.paste(im,((n-im.width)//2,(n-im.height)//2));return o
for f in glob.glob('ui/i_*.png'):
    n=os.path.basename(f)[2:-4];im=Image.open(f).convert('RGBA')
    im=tone(im,1.15,1.06,1.22) if n in('coin','cup','gear','tip','star') else im
    fit(im,96 if n in('heart','heart0','star','star0') else 208).save(f'{O}/{n}.webp',quality=86,method=6)
IT={'oil':'oil_f','pan':'pan','stoiva':'stoiva','piperi':'piperi_f','frape':'frape_f','astakos':'astakos','souvla':'souvla','sampania':'sampania_f','tourta':'tourta','pita':'pita','loukoumades':'loukoumades','ouzo':'ouzo_f','bottle':'bottle_f','octo':'octo','melon':'melon','chair':'chair','souvlaki':'souvlaki','tzatziki':'tzatziki','salata':'salata','psomi':'psomi','keftedes':'keftedes','pastitsio':'pastitsio','baklavas':'baklavas','flip':'tabf','bill':'bill'}
for n,s in IT.items():fit(Image.open(f'it/{s}.png').convert('RGBA')).save(f'{O}/{n}.webp',quality=86,method=6)
for f in glob.glob('ui/u_*.png'):
    n=os.path.basename(f)[:-4];im=tone(Image.open(f).convert('RGBA'),*((1.2,1.06,1.13) if 'paper' in n or 'cream' in n else (1.0,1.02,1.1) if n=='u_cloth' else (1.25,1.1,1.0)))
    if 'paper' in n:   # διπλή γραμμή, όπως στους καταλόγους
        L=Image.new('RGBA',im.size);d=ImageDraw.Draw(L);c=(38,92,168,150) if n=='u_paper' else (176,40,28,160);w,h=im.size
        d.rectangle((17,17,w-18,h-18),outline=c,width=4);d.rectangle((25,25,w-26,h-26),outline=c,width=1);im=Image.alpha_composite(im,L)
    im.convert('RGB' if n in('u_cloth','u_plank') else 'RGBA').save(f'{O}/{n}.webp',quality=84,method=6)
for f in glob.glob('ui/t_*.png'):
    im=tone(Image.open(f).convert('RGBA'),1.25,1.12,1.06);im=im.crop(im.getchannel('A').getbbox());p=26;S=Image.new('RGBA',(im.width+2*p,im.height+2*p));sh=Image.new('RGBA',S.size);sh.paste((25,10,5,190),(p+3,p+12),im.getchannel('A'));sh=sh.filter(ImageFilter.GaussianBlur(9));S=Image.alpha_composite(sh,Image.new('RGBA',S.size));T=Image.new('RGBA',S.size);T.paste(im,(p,p));S=Image.alpha_composite(S,T);S.save(f'{O}/{os.path.basename(f)[:-4]}.webp',quality=88,method=6);print(f,S.size)
print(sum(os.path.getsize(f) for f in glob.glob(O+'/*'))//1024,'KB',len(glob.glob(O+'/*')))
