# δεύτερη παρτίδα φωνών: αφεντικά, ήρωες, κοινές ατάκες. Προστίθενται στο voices.js
import glob,base64,json,re,sys,os,numpy as np
sys.argv=['x'];exec(open('fx.py').read().split("P={")[0]);sys.path.insert(0,'.');from seg import segs
H=['Το ’πιασα!','Όπα!','Κερνάω εγώ!','Για δοκίμασε!','Δικό μου!']
M={'Pappous 3':('Cap',['Στο καράβι μου κερνάω εγώ!','Άγκυρα!','Πρόσω ολοταχώς!','Φουρτούνα είναι, θα περάσει!','Εγώ έχω δει κύματα!','Κράτα γερά!','Προσάραξα!']),
'Manolis':('Pres',['Ως πρόεδρος, κερνάω εγώ!','Κάντε χώρο!','Η καρέκλα είναι δική μου!','Θα το βάλω στο συμβούλιο!','Αυτό θα το θυμάμαι στις εκλογές!','Εγώ σου έφτιαξα τον δρόμο!','Ένσταση!','Ποιος το ενέκρινε αυτό;','Ποιανού είναι η κότα;']),
'Efterpi':('Pet',['Στον γάμο του παιδιού μου κερνάω εγώ!','Φάε, αδύνατος είσαι!','Κάτσε κάτω!','Εμένα; Την πεθερά;','Το είπα εγώ ότι δεν κάνεις!','Κρατάω κατάλογο!','Ποιος στόλισε εδώ;','Α πα πα!']),
'Ilias 3':('Star',['Απόψε κερνάει ο καλλιτέχνης!','Όλοι μαζί!','Ανοίξτε, περνάω!','Αφιερωμένο!','Το μαλλί! Πρόσεχε το μαλλί!','Αυτό δεν ήταν στο πρόγραμμα!','Κι άλλα λουλούδια!','Σβήστε τον προβολέα!']),
'Georgios':('Geo2',['Αυτό ήταν;','Θα πληρώσω, ακούς;']),
'Ilias 1':('Ilias1x',['Ο δίσκος μου!','Η μέση μου!','Φύγε, κότα!','Στην υγειά… ποιανού;','Θέλει λίγο αλάτι.']),'Chara 1':('Chara1x',['Ο δίσκος μου!','Η μέση μου!','Φύγε, κότα!','Στην υγειά… ποιανού;']),
'Ilias 2':('hme',['Δικό μου!','Ευχαριστώ!','Στην υγειά μας!','Τη φάγαμε!','Παρά τρίχα!','Πάει η καρέκλα!','Πολύ μακριά!']),'Marina':('hbride',H+['Η επόμενη!']),'Chara 3':('hwaitress',H+['Πάει ο δίσκος!','Άλλο ένα αντέχει!']),'Pappous 1':('hpapas',['Ηρεμία, παιδιά μου.']+H),'Grandma':('hgran',H)}
def cut(f,n,sub):
    """κομμάτια = ατάκες· αν βγουν περισσότερα, ενώνει όσα απέχουν λιγότερο"""
    for g in(.45,.38,.32,.26,.2):
        d,s=segs(f,g)
        if len(s)>=n:break
    s=[list(x) for x in s]
    while len(s)>n:
        i=min(range(len(s)-1),key=lambda i:s[i+1][0]-s[i][1]);s[i][1]=s[i+1][1];del s[i+1]
    return s
if __name__=='__main__':
    p='/home/claude/android-its-on-me/web/voices.js';t=open(p).read();V=json.loads(t[t.index('const VOX=')+10:t.rindex(';')])
    V['a']={k:v for k,v in V['a'].items() if k.split('.')[0] not in [m[0] for m in M.values()]};V['by']={k:[x for x in v if x in V['a']] for k,v in V['by'].items()};V['by']={k:v for k,v in V['by'].items() if v};hero={'me':{}};bad=[];who={}
    for k,v in list(V['by'].items()):
        if v[0].startswith('Ilias2.'):hero['me'][k]=v[0]
    os.makedirs('cutv2',exist_ok=True)
    for v,(key,ks) in M.items():
        fs=sorted(glob.glob(f'vox2/**/*{v}*.mp3',recursive=True))
        if len(fs)!=2:bad.append((v,len(fs)));continue
        for n,f in enumerate(fs):
            s=cut(f,len(ks),v)
            if len(s)!=len(ks):bad.append((v,n,len(s)));continue
            a=load(f)
            for i,(tx,(x,y)) in enumerate(zip(ks,s)):
                c=a[int(max(0,x-.03)*SR):int((y+.12)*SR)].copy();m=int(.01*SR);c[:m]*=np.linspace(0,1,m)[:,None];m=int(.08*SR);c[-m:]*=np.linspace(1,0,m)[:,None];r=np.sqrt((c[abs(c[:,0])>.02]**2).mean());c*=.2/r;c=np.tanh(c*1.2)/1.2;b=enc(c,'56k');q=f'{key}.{i}';V['a'].setdefault(q,[]).append(base64.b64encode(b).decode());open(f'cutv2/{q}.{n}.mp3','wb').write(b);who[q]=tx
        for i,tx in enumerate(ks):
            if key[0]=='h':hero.setdefault(key[1:],{})[tx]=f'{key}.{i}'
            else:V['by'].setdefault(tx,[]).append(f'{key}.{i}')
    if 'Chara1x' not in V['f']:V['f']+=['Chara1x']
    V['h']=hero;print('προβλήματα',bad);json.dump(who,open('who2.json','w'),ensure_ascii=False)
    open(p,'w').write('/* Φωνές: ElevenLabs Eleven v4. who: η ατάκα κάθε πελάτη, by: κοινές ατάκες και αφεντικά, h: ατάκες ανά ήρωα, f: γυναικείες φωνές */\nconst VOX='+json.dumps(V,ensure_ascii=False,separators=(',',':'))+';\n');print(len(V['a']),'ατάκες',os.path.getsize(p)//1024,'KB')
