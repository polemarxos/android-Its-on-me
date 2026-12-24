# Βγάζει κάθε άνθρωπο ως ελαφρύ 3D: κομμάτια με δύο αρθρώσεις, χρώμα και σκιά ανά κορυφή
import sys,struct,json,base64,os;sys.path.insert(0,'/home/claude/real')
import folk
from folk import *
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
U,L,TH_,SHN=.35,.31,.36,.34
DG=lambda:bpy.context.evaluated_depsgraph_get()
def srgb(c):return [int(255*max(0,min(1,(1.055*v**(1/2.4)-.055) if v>.0031 else v*12.92))+.5) for v in c]
def minfo(m):
    n=m.name.split('.')[0];b=m.node_tree.nodes['Principled BSDF'];c=list(b.inputs['Base Color'].default_value)[:3]
    if n in PATT:return srgb(lin(PATT[n])),4
    if n.startswith('veil'):return srgb(c),6
    if b.inputs['Metallic'].default_value>.4:return srgb(c),5
    if n.startswith('sk_') or n.startswith('lip'):return srgb(c),1
    if n.startswith('hr_') or n.startswith('fur'):return srgb(c),2
    if b.inputs['Coat Weight'].default_value>.2 or b.inputs['Roughness'].default_value<.3:return srgb(c),3
    return srgb(c),0
PATT={}
def low(o,e,mn=70):
    """απλοποίηση, κρατώντας τις κάθετες του λεπτομερούς"""
    ev=o.evaluated_get(DG());me=bpy.data.meshes.new_from_object(ev);me.transform(o.matrix_world);me.calc_loop_triangles();ar=sum(p.area for p in me.polygons);nt=len(me.loop_triangles)
    kd=KDTree(len(me.vertices));N=[v.normal.copy() for v in me.vertices]
    for i,v in enumerate(me.vertices):kd.insert(v.co,i)
    kd.balance();t=bpy.data.objects.new('low',me);col.objects.link(t);tgt=max(mn,ar/(.43*e*e))
    if nt>tgt:
        d=t.modifiers.new('d','DECIMATE');d.ratio=tgt/nt;m2=bpy.data.meshes.new_from_object(t.evaluated_get(DG()))
    else:m2=me
    m2.calc_loop_triangles();mt=m2.materials[0] if m2.materials else None;V=[]
    for v in m2.vertices:
        n=Vector()
        for co,i,ds in kd.find_n(v.co,4):n+=N[i]*(1/(ds+.002))
        if n.length<1e-6 or n.dot(v.normal)<-.2:n=v.normal.copy()
        V.append((v.co.copy(),n.normalized()))
    T_=[tuple(x.vertices) for x in m2.loop_triangles];bpy.data.objects.remove(t);return V,T_,minfo(mt)
OUTB=bytearray();IDX={}
def part(key,obs,w=lambda c:0,ed=.055,bvh=None,mn=60):
    vs=[];tr=[]
    for o in obs:
        for k in kids(o):
            if k.type!='MESH' or not k.data.materials:continue
            n=k.data.materials[0].name;e=ed*1.13*(.8 if n.startswith('hr_') else 1);V,T_,(c,mi)=low(k,e,mn);b=len(vs)
            vs+=[(p,q,c,mi) for p,q in V];tr+=[tuple(b+i for i in t) for t in T_]
    if not vs:return
    if bvh is None:bvh=BVHTree.FromPolygons([v[0] for v in vs],tr)
    elif bvh==0:bvh=None
    dirs=DIRS;data=bytearray()
    # μετακίνηση για να χωράει σε 16 bit
    for p,n,c,mi in vs:
        ao=1
        if bvh:
            h=0;s=0
            for d in dirs:
                k=d.dot(n)
                if k<.08:continue
                s+=k;r=bvh.ray_cast(p+n*.012,d,.55)
                if r[0] is not None:h+=k*(1-(r[3]/.55)**.8)
            ao=max(.12,1-h/max(s,.01))
        data+=struct.pack('<hhhBBbbbBBBBB',*[max(-32767,min(32767,round(v*10000))) for v in p],round(255*max(0,min(1,w(p)))),round(255*ao),*[round(127*v) for v in n],mi,*c,0)
    if len(vs)>65535:raise Exception('πολλά')
    while len(OUTB)%16:OUTB.append(0)
    vo=len(OUTB);OUTB.extend(data);io=len(OUTB);idx=[i for t in tr for i in t];OUTB.extend(struct.pack('<%dH'%len(idx),*idx));IDX[key]=[vo,len(vs),io,len(idx)]
DIRS=[]
for i in range(40):
    z=1-2*(i+.5)/40;a=i*2.39996;r=math.sqrt(1-z*z);DIRS.append(Vector((r*math.cos(a),r*math.sin(a),z)))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def wipe():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    MATS.clear();PATT.clear()
def limbs(p,n):
    F=p['s']=='f';w=p.get('w',1);t=p['t'];S=MATS['sk_s'];T=MATS.get('cl_top') or MATS.get('top') ;sh=t in('dress','floral','leopard','polo','sport','tank','gown');rr=.86 if F else (1.25 if t=='tank' else 1)
    SL=cloth('sl','#f4f1ea') if t=='waiter' else T;E_=(0,0,-U);W_=(0,0,-U-L);A=[]
    if sh:
        A+=[tube([(0,0,-.05),E_,W_],[.09*rr,.076*rr,.056*rr],S)]
        A.append(ball(0,0,0,.13,.13,.13,S) if t=='tank' else fuse([tube([(0,0,0),(0,0,-.2)],[.135*rr,.118*rr])],SL,.018,3))
    else:A+=[fuse([tube([(0,0,0),(0,0,-.17),E_,(0,0,-U-L+.01)],[.137*rr,.125*rr,.112*rr,.088*rr])],SL,.018,3,.02,.09),tube([(0,0,-U-L+.03),(0,0,-U-L-.005)],.09*rr,SL)]
    pz=-U-L-.09;fs=[ball(0,0,pz,.062*rr,.05*rr,.078*rr),tube([W_,(0,0,pz)],[.053*rr,.055*rr])]
    for j in range(4):
        x=(-.048+j*.032)*rr;l=(.9,1,.97,.8)[j];fs.append(tube([(x,0,pz-.045),(x*1.05,-.012,pz-.095*l),(x*1.02,-.055,pz-.115*l),(x,-.085,pz-.085*l)],[.021*rr,.02*rr,.018*rr,.015*rr],seg=10,sub=4))
    fs.append(tube([(-.045*rr,-.01,pz+.025),(-.085*rr,-.04,pz-.01),(-.075*rr,-.075,pz-.045)],[.024*rr,.021*rr,.016*rr],seg=10,sub=4));A.append(fuse(fs,S,.011,2))
    part(n+'.arm',A,lambda c:ss(-U+.07,-U-.07,c.z),.05,None,90)
    dress=t in('dress','floral','leopard','gown');bare=dress or p.get('bare');c=p['c'];LG=cloth('leg',p.get('leg') or (dk(c,.9) if t in('suit','tux') else '#2f3a4c' if not F else '#2a2a36'));SH=mat('shoe',p.get('shoe','#2a1a12' if not F else dk(c,.5)),.35,Coat_Weight=.3)
    G_=[tube([(0,0,.04),(0,0,-TH_),(0,0,-TH_-SHN)],[.09,.082,.056] if bare else [.155*w**.5,.125,.102],S if bare else LG)]
    if not bare:G_.append(tube([(0,0,-TH_-SHN+.04),(0,0,-TH_-SHN-.005)],[.106,.112],LG))
    part(n+'.leg',G_,lambda c:ss(-TH_+.09,-TH_-.09,c.z),.055,None,90)
    if F:sh_=[ball(0,-.07,-.035,.08,.15,.058),ball(0,.03,-.01,.068,.08,.075)]
    else:sh_=[ball(0,-.08,-.03,.098,.175,.066),ball(0,.03,-.0,.08,.09,.085)]
    part(n+'.foot',[fuse(sh_,SH,.014,3)] ,lambda c:0,.05,None,80)
if __name__=='__main__':
    P=json.load(open('people.json'));names=sys.argv[1:] or [k for k in P if not k.startswith('me_')];META={}
    for nm in names:
        wipe();p=dict(P[nm]);B=build(p);z=p.get('z',1)*1.05
        for o in sum(B['legs'],[])+sum(B['arms'],[])+B['left']:
            for k in kids(o):bpy.data.objects.remove(k)
        random.seed(1)
        if p['t'] in('stripe','floral','leopard'):PATT['cl_top']=p['c']
        bpy.context.view_layer.update();hd=B['heads']
        for h in hd:h.rotation_euler=(0,0,0);h.location=(0,0,0)   # το κεφάλι στον δικό του χώρο
        # σκίαση κορμού με το κεφάλι στη θέση του
        def poly(obs):
            V=[];T_=[]
            for o in obs:
                for k in kids(o):
                    if k.type!='MESH' or not k.data.materials or k.data.materials[0].name.startswith('veil'):continue
                    v,t,_=low(k,.09,40);b=len(V);V+=[x[0] for x in v];T_+=[tuple(b+i for i in q) for q in t]
            return V,T_
        bpy.context.view_layer.update();hv,ht=poly([hd[0]]);tv,tt=poly(B['up']);HB=Vector((0,-.03,1.88));R=Matrix.Rotation(math.radians(-14),4,'X')
        hb=BVHTree.FromPolygons(hv+[R.inverted()@(v-HB) for v in tv],ht+[tuple(i+len(hv) for i in q) for q in tt]);tb=BVHTree.FromPolygons(tv+[R@v+HB for v in hv],tt+[tuple(i+len(tv) for i in q) for q in ht])
        part(nm+'.torso',B['up'],lambda c:ss(.82,1.22,c.z),.062,tb)
        for k,h in zip(('head','eyes','lids','m0','m1'),hd):part(nm+'.'+k,[h],lambda c:0,.042,hb,50)
        limbs(p,nm);F=p['s']=='f';w=p.get('w',1)
        META[nm]=dict(z=round(z,3),hx=round((.27 if F else .33)*w,3),lx=round(.155*w,3),c2=p.get('c2','#ffffff') if p['t'] in('stripe','floral','leopard') else 0,pt={'stripe':1,'floral':2,'leopard':3}.get(p['t'],0),dr=1 if p['t'] in('dress','floral','leopard') else 2 if p['t'] in('gown','robe') else 0,f=int(F),w=w)
        print(nm,sum(v[3]//3 for k,v in IDX.items() if k.startswith(nm+'.')),len(OUTB)//1024,flush=True)
    wipe();
    for h in('captain','sombrero','crown','santa','wreath','summer','shades','mask','flat','top','laurel','chef','kalim','veil'):part('hat.'+h,hatobjs(h),lambda c:0,.05,None,40);wipe()
    BW=mat('bwt','#a8221c',.35,(30,30,30,.3));part('hat.bow',[fuse([ball(s*.095,-.235,1.45,.085,.035,.06),ball(s*.14,-.23,1.45,.05,.04,.075)],BW,.011,3) for s in(-1,1)]+[ball(0,-.255,1.45,.034,.034,.038,BW)],lambda c:ss(.82,1.22,c.z),.05);wipe()
    C=cloth('ks','#1f4f94');W_=cloth('ksw','#f0ece0');part('hat.kaskol',[fuse([tube([(math.cos(a)*.19,math.sin(a)*.18-.02,1.5+.02*math.sin(a*2)) for a in[i*.3927 for i in range(17)]],.085)],C,.018,3,.02,.08),fuse([tube([(.09,-.2,1.47),(.13,-.36,1.25),(.14,-.36,.95)],[.075,.08,.075])],C,.016,3,.02,.08)]+[fuse([tube([(.14,-.365,z0),(.14,-.365,z0-.05)],.081)],W_,.014,1) for z0 in(1.12,1.0)],lambda c:ss(.82,1.22,c.z),.055);wipe()
    MT=mat('tr','#c6cad0',.2,Metallic=1);o=lathe([(0,-.012),(0,0),(.42,0),(.47,.035),(.48,.04),(.44,-.012),(0,-.012)],MT,48);o2=torus(.33,.006,(0,0,.003),(0,0,0),MT);part('x.tray',[o,o2],lambda c:0,.07,0);wipe()
    random.seed(2);O=mat('oct','#a8404a',.25,Coat_Weight=.6);Q=[ball(0,-.02,.42,.24,.24,.24),ball(0,-.12,.22,.2)]
    for i in range(8):a=i*.785+.2;Q.append(tube([(math.cos(a)*.1,math.sin(a)*.1,.3),(math.cos(a)*.33,math.sin(a)*.36,.2),(math.cos(a+.2)*.4,math.sin(a+.2)*.42,-.02),(math.cos(a+.45)*.43,math.sin(a+.45)*.44,-.2-.08*(i%3))],[.09,.07,.045,.015]))
    part('x.octo',[fuse(Q,O,.017,3)]+[ball(s*.1,-.23,.45,.05,.045,.055,mat('eye','#f4f1ea',.12)) for s in(-1,1)]+[ball(s*.1,-.268,.45,.022,.02,.034,mat('pup','#050505',.05)) for s in(-1,1)],lambda c:0,.055,None);wipe()
    Y=mat('yog','#f3f1e6',.3,Coat_Weight=.4);part('x.yog',[fuse([ball(0,-.3,0,.2,.1,.13),ball(-.12,-.26,.16,.09,.08,.07),ball(.15,-.27,-.12,.08,.07,.09),ball(.02,-.27,-.2,.05,.06,.14),ball(-.15,-.24,-.08,.06,.07,.06)],Y,.014,4,.02,.06)]+[box(x,-.4,z,.05,.02,.016,mat('dill','#5f8a3a',.6),.004,(0,a,0)) for x,z,a in((-.05,.03,.4),(.06,-.03,-.5),(.02,.07,1.2),(-.03,-.06,.1),(.12,.03,.9))],lambda c:0,.05,None,12);wipe()
    if len(sys.argv)>1:open('/home/claude/real/folk3d.bin','wb').write(OUTB);sys.exit()
    W='/home/claude/android-its-on-me/web/folk3d.js';open(W,'w').write('/* φτιάχνεται από το art/export3d.py */\nconst F3='+json.dumps(dict(m=META,i=IDX,b=base64.b64encode(bytes(OUTB)).decode()),separators=(',',':'))+';\n');print('ΤΕΛΟΣ',os.path.getsize(W)//1024,'KB')
