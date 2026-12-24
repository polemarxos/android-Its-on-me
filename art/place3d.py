# οι άλλες ταβέρνες: χώροι, εμπόδια, τραπέζια, κότες, πράγματα των αφεντικών, στολισμοί γιορτών
import sys;sys.path.insert(0,'/home/claude/real')
import props,numpy as np
from props import *
from icons3d import txt,FB
WY=-1.6/SI;G=lambda x,y,z=0:(x-4.5,-y/SI,z)
def nodes(m):return m.node_tree,m.node_tree.nodes['Principled BSDF']
def mesh(v,f,m,name='n',mi=None):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
    for q in(m if isinstance(m,list) else [m]):me.materials.append(q)
    if mi is not None:me.polygons.foreach_set('material_index',mi)
    o=bpy.data.objects.new(name,me);col.objects.link(o);return o
def leaves(pts,nrm,m,s=.12,seed=1,wd=.45):
    """πολλά φυλλαράκια πάνω σε σημεία"""
    R=np.random.default_rng(seed);n=len(pts);p=np.asarray(pts);d=np.asarray(nrm)+R.normal(0,.55,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];a=np.cross(d,R.normal(0,1,(n,3)));a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(d,a);l=s*R.uniform(.7,1.3,(n,1));V=np.concatenate([p-a*l*.5,p+b*l*wd*.5+d*l*.12,p+a*l*.6,p-b*l*wd*.5+d*l*.12],1).reshape(-1,3);F=np.arange(n*4).reshape(-1,4)
    return mesh(V.tolist(),F.tolist(),m,'lv',R.integers(0,len(m) if isinstance(m,list) else 1,n).astype(np.int32))
def blob(c,r,n,seed=1):
    R=np.random.default_rng(seed);d=R.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];return np.asarray(c)+d*np.asarray(r)*R.uniform(.72,1,(n,1)),d
GRN=lambda k='':[mat('g1'+k,'#3f7a2c',.55,Subsurface_Weight=.1),mat('g2'+k,'#56913a',.55,Subsurface_Weight=.1),mat('g3'+k,'#2f6126',.6)]
def glow(n,c,s):
    m=mat(n,c,.3);b=nodes(m)[1];b.inputs['Emission Color'].default_value=(*lin(c),1);b.inputs['Emission Strength'].default_value=s;return m
def ground(m,z=0):return box(0,-13,z-.05,15,36,.1,m,0)
def noisy(n,c1,c2,sc_,r=.85,bump=.3,bsc=12,dist=.03):
    m=mat(n,c1,r);nt,b=nodes(m);tc=nt.nodes.new('ShaderNodeTexCoord');N=nt.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=sc_;N.inputs['Detail'].default_value=9;rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.32;rp.color_ramp.elements[0].color=(*lin(c1),1);rp.color_ramp.elements[1].position=.68;rp.color_ramp.elements[1].color=(*lin(c2),1);nt.links.new(tc.outputs['Object'],N.inputs['Vector']);nt.links.new(N.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color']);M=nt.nodes.new('ShaderNodeTexNoise');M.inputs['Scale'].default_value=bsc;M.inputs['Detail'].default_value=6;u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=dist;nt.links.new(tc.outputs['Object'],M.inputs['Vector']);nt.links.new(M.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal']);return m
def checks(a,b_,c,sat=0):
    exec(C1.split('MEAT=')[0],props.__dict__);m=props.CK;nt=m.node_tree
    for n in nt.nodes:
        if n.type=='VALTORGB':
            for e,h in zip(n.color_ramp.elements,(a,b_,c)):e.color=(*lin(h),1)
    if sat:nt.nodes['Principled BSDF'].inputs['Roughness'].default_value=.38
    return m
CL={'beach':('#f3f6ee','#7cc4bd','#178f86'),'village':('#f4ede2','#d88a80','#b3281e'),'wedding':('#fbf6f2','#f7e6e6','#f0c9d0'),'bouzoukia':('#7a1a30','#66142a','#4d0d1f')}
# ---------- εμπόδια
def umbrella():
    W_=cloth('uw','#f4efe4');O_=cloth('uo','#e0602e');L=[tube([(0,0,0),(0,0,2.95)],.045,mat('pl','#f0ece2',.35)),ball(0,0,3.0,.06,.06,.09,WD2),lathe([(0,0),(.3,0),(.26,.09),(.09,.13),(0,.13)],mat('bs','#c9c2b4',.8))]
    for k in range(8):
        v=[];f=[];n=10;h=8
        for i in range(n+1):
            t=i/n
            for j in range(h+1):
                a=(k+j/h)*math.pi/4;s=1-.055*math.sin(math.pi*j/h)*t;r=1.22*t*s;v.append((r*math.cos(a),r*math.sin(a),2.92-.72*t**1.7-.03*math.sin(math.pi*j/h)*t))
        for j in range(h+1):a=(k+j/h)*math.pi/4;s=1-.055*math.sin(math.pi*j/h);v.append((1.225*s*math.cos(a),1.225*s*math.sin(a),2.06+.05*math.cos(j/h*2*math.pi)))
        for i in range(n+1):
            for j in range(h):q=i*(h+1)+j;f.append((q,q+1,q+h+2,q+h+1))
        o=mesh(v,f,O_ if k%2 else W_);o.data.polygons.foreach_set('use_smooth',[True]*len(f));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.012;L.append(o)
    return L
def tree_v():
    BK=noisy('bark','#6e5a44','#a08a6a',5,.9,.8,9,.06);ST=noisy('stone','#d8cfbd','#f0e9da',4,.9,.4,14);L=[lathe([(.62,0),(1.02,0),(1.05,.05),(1.05,.36),(1.0,.42),(.66,.42),(.62,.36)],ST,72),lathe([(0,.3),(.64,.3)],noisy('soil','#5a4028','#7a5a3a',6),32),fuse([tube([(0,0,.2),(.03,.02,1.0),(-.03,0,1.9),(.0,0,2.6)],[.36,.24,.21,.24]),tube([(0,0,2.1),(.4,-.1,2.8),(.75,-.1,3.3)],[.16,.12,.07]),tube([(0,0,2.1),(-.4,.05,2.8),(-.8,0,3.2)],[.16,.12,.07])]+[tube([(0,0,.6),(math.cos(a)*.3,math.sin(a)*.3,.33),(math.cos(a)*.5,math.sin(a)*.5,.26)],[.16,.12,.05]) for a in(.4,1.9,3.4,4.9)],BK,.03,3,.03,.12)]
    P=[];N=[]
    for i,(x,y,z,r) in enumerate([(0,0,3.75,1.0),(.95,-.1,3.3,.78),(-.95,0,3.3,.78),(.45,-.35,4.2,.75),(-.5,-.2,4.2,.75),(0,-.6,3.3,.7),(0,.4,4.5,.6)]):p,d=blob((x,y,z),(r,r*.85,r*.72),2600,i+1);P.append(p);N.append(d)
    L.append(leaves(np.concatenate(P),np.concatenate(N),GRN(),.17,3,.75));return L
def flowers(c,r,n,seed=2,s=.1,cs=('#e58aa6','#fbf3ee','#d14a72')):
    R=np.random.default_rng(seed);L=[];p,d=blob(c,r,n,seed)
    for i,q in enumerate(p):
        m=mat('fl%s'%cs[i%len(cs)],cs[i%len(cs)],.55,Subsurface_Weight=.2);k=s*R.uniform(.75,1.2);L.append(ball(*q,k*.55,k*.55,k*.5,m,None,10))
        for j in range(5):a=j*1.257+i;u=Vector(d[i]);t=u.orthogonal().normalized();w=u.cross(t);v=Vector(q)+(t*math.cos(a)+w*math.sin(a))*k*.55;L.append(ball(*v,k*.5,k*.5,k*.4,m,None,8))
    return L
def col_w():
    W_=noisy('mw','#efe9e2','#fbf8f3',3,.35,.1,8);L=[box(0,0,.09,.72,.72,.18,W_,.02),lathe([(0,.18),(.3,.18),(.31,.24),(.25,.3),(.225,.4),(.21,1.85),(.24,1.95),(.32,2.02),(.32,2.1),(0,2.1)],W_,64,lambda a,z,r:-.014*abs(math.sin(a*8))*(.35<z<1.9)),box(0,0,2.16,.72,.72,.12,W_,.02)]
    p,d=blob((0,0,2.55),(.42,.42,.36),500,4);L.append(leaves(p,d,GRN(),.16,5));return L+flowers((0,0,2.56),(.46,.46,.42),46,6,.13)
def speaker():
    K=mat('spk','#1c1a20',.55,(30,30,30,.4),0);R_=mat('rub','#0d0c10',.4);C_=mat('cone','#3a3842',.5);MT=mat('rim','#8d8f98',.25,Metallic=1);L=[box(0,0,1.35,.92,.8,2.7,K,.05)]
    def drv(z,r):
        o=group([torus(r,.035,(0,0,0),(0,0,0),MT),lathe([(0,.03),(r*.28,.04),(r*.3,-.02),(r*.85,.04),(r,.02)],C_,48),torus(r*.86,.03,(0,0,.035),(0,0,0),R_),ball(0,0,.03,r*.27,r*.27,r*.15,R_)],(0,-.41,z),(math.pi/2,0,0));return o
    return L+[drv(.72,.35),drv(1.62,.27),drv(2.2,.13),box(0,-.41,2.52,.66,.02,.05,glow('nl','#ff4f9e',5),.005)]+[box(s*.42,-.36,z,.07,.07,.07,MT,.01) for s in(-1,1) for z in(.05,2.65)]
# ---------- κότες
def hen_(c,step):
    F_=mat('hn',c,.8,(14,14,14,.9),0,Sheen_Weight=.3);R_=mat('hr','#c22018',.4);Y_=mat('hy','#e0982a',.4);L=[fuse([ball(0,0,.36,.3,.2,.2),ball(.2,0,.48,.14,.13,.18),ball(.27,0,.68,.115,.1,.11),tube([(-.18,0,.42),(-.36,0,.6),(-.46,0,.78)],[.16,.12,.05]),tube([(-.18,.04,.42),(-.4,.06,.52),(-.52,.07,.62)],[.13,.1,.04])],F_,.016,2,.03,.05)]
    L+=[fuse([ball(-.03,s*.19,.38,.2,.05,.12),ball(-.15,s*.2,.36,.14,.04,.08)],F_,.014,2,.03,.04) for s in(-1,1)]+[tube([(.36,0,.68),(.46,0,.645)],[.035,.006],Y_),ball(.33,0,.585,.03,.02,.05,R_)]+[ball(.27+i*.05-.05,0,.79+(.02 if i==1 else 0),.04,.018,.05,R_) for i in range(3)]+[ball(.335,s*.075,.7,.017,.012,.017,mat('pup','#050505',.05)) for s in(-1,1)]
    for s in(-1,1):k=s*step*.1;L+=[tube([(0,s*.08,.2),(.02+k,s*.08,.02)],.017,Y_)]+[tube([(.02+k,s*.08,.02),(.1+k,s*.08+j*.05,.012)],.013,Y_) for j in(-1,0,1)]
    return L
# ---------- αφεντικά
IRN=lambda:mat('irn','#4c5560',.45,(12,12,12,.7),6,Metallic=.8)
def anchor():
    m=IRN();return [tube([(0,0,.42),(0,0,-.42)],.055,m),torus(.1,.03,(0,0,.52),(math.pi/2,0,0),m),tube([(-.24,0,.3),(.24,0,.3)],.04,m),tube([(-.4,0,-.08),(-.32,0,-.32),(0,0,-.46),(.32,0,-.32),(.4,0,-.08)],[.03,.055,.065,.055,.03],m)]+[ball(s*.41,0,-.1,.09,.03,.09,m,(0,s*.6,0)) for s in(-1,1)]
def stick():return [tube([(0,0,-.75),(.01,0,-.1),(0,0,.42),(-.03,0,.58),(-.14,0,.66),(-.26,0,.6),(-.28,0,.48)],[.032,.036,.04,.042,.042,.04,.034],WD)]
def fan_():
    P_=mat('fn','#d94f86',.5,Coat_Weight=.2);v=[(0,0,-.3)];f=[];n=26
    for i in range(n+1):a=math.radians(28+124*i/n);v.append((math.cos(a)*.62,.03*(-1)**i,-.3+math.sin(a)*.62))
    for i in range(n):f.append((0,i+1,i+2))
    o=mesh(v,f,P_);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.008;return [o]+[tube([(0,-.03,-.34),(math.cos(a)*.62,-.035,-.3+math.sin(a)*.62)],.009,mat('gld','#e0b04a',.3,Metallic=.7),6,2) for a in[math.radians(28+31*i) for i in range(5)]]
def mic():return [tube([(0,0,-.42),(0,0,.1)],[.045,.06],mat('mb','#16161a',.35,Coat_Weight=.4)),ball(0,0,.2,.105,.105,.12,mat('mg','#a9adb6',.3,(70,70,70,1.0),0,Metallic=1)),torus(.085,.016,(0,0,.12),(0,0,0),mat('gld','#e0b04a',.3,Metallic=.7))]
def camera():
    K=mat('cmk','#1b1a1f',.45,(60,60,60,.4));Z=mat('cmz','#b9bcc4',.25,Metallic=1);G_=mat('cmg','#16324a',.04,Coat_Weight=1);c=lambda r1,r2,y0,y1,m:tube([(0,y0,0),(0,y1,0)],[r1,r2],m,48)
    return [box(0,0,0,.62,.2,.34,K,.035),box(0,0,.17,.6,.19,.07,Z,.02),box(0,0,.25,.22,.17,.12,Z,.02),c(.165,.165,-.08,-.24,K),c(.175,.175,-.2,-.25,Z),ball(0,-.25,0,.13,.05,.13,G_),box(-.27,-.02,.36,.05,.05,.22,K,.01),lathe([(0,0),(.1,0),(.19,-.1),(.2,-.11),(.1,.02),(0,.02)],Z,40),ball(0,0,0,.001,.001,.001,Z),tube([(.2,0,.2),(.2,0,.24)],.045,mat('cmr','#c0322a',.3))]
def camera_():
    L=camera();f=L[7];f.rotation_euler=(math.radians(-90),0,0);f.location=(-.27,-.09,.52);L.append(ball(-.27,-.12,.52,.05,.05,.05,glow('blb','#fff3cf',2.5)));return L
def case():
    B_=mat('csb','#6b3a1c',.42,(8,8,8,.4),Coat_Weight=.2);Z=mat('csz','#d9a53a',.25,Metallic=1);return [box(0,0,-.05,.78,.2,.52,B_,.045),box(0,-.0,.05,.8,.215,.03,mat('csd','#3f200e',.5),.01),torus(.11,.024,(0,0,.24),(math.pi/2,0,0),mat('csd','#3f200e',.5),(1,1,1))]+[box(s*.22,-.105,.05,.08,.03,.09,Z,.012) for s in(-1,1)]
def money():
    C_=cloth('mny','#b98f56');return [fuse([ball(0,0,-.1,.3,.26,.27),ball(0,0,.12,.17,.15,.18),ball(0,0,.3,.17,.14,.06)],C_,.018,4,.03,.09),torus(.115,.026,(0,0,.21),(0,0,0),mat('rope','#6b4a26',.8))]+[txt('€',.36,.02,mat('mne','#2f6f3a',.5),(0,-.27,-.1),font=FB)]
# ---------- γιορτές
def grill():
    K=mat('gk','#26242a',.5,(20,20,20,.3));C_=glow('coal','#ff5a1a',5);random.seed(3);L=[box(0,0,.75,1.75,.7,.36,K,.03)]+[tube([(sx*.72,sy*.26,0),(sx*.72,sy*.26,.6)],.04,K) for sx in(-1,1) for sy in(-1,1)]+[ball(random.uniform(-.75,.75),random.uniform(-.25,.25),.9,.075,.065,.05,C_ if random.random()<.55 else mat('ash','#3a3432',.9),None,8) for _ in range(70)]
    L+=[tube([(-.85,-.3+i*.1,.99),(.85,-.3+i*.1,.99)],.01,IRN(),6,2) for i in range(7)]
    for i in range(5):
        s=souv1();g=group(s,(-.62+i*.3,0,1.06),(0,0,math.pi/2));g.scale=(.85,)*3;L.append(g)
    return L
def spit():
    K=mat('gk','#26242a',.5);random.seed(4);L=[box(0,0,.12,2.3,.7,.24,K,.03)]+[ball(random.uniform(-1.05,1.05),random.uniform(-.27,.27),.25,.09,.08,.06,glow('coal','#ff5a1a',5) if random.random()<.55 else mat('ash','#3a3432',.9),None,8) for _ in range(90)]+[tube([(-1.25,0,1.0),(1.35,0,1.0)],.03,IRN())]
    for s in(-1,1):L+=[tube([(s*1.15,-.2,0),(s*1.15,0,1.05)],.035,WD),tube([(s*1.15,.2,0),(s*1.15,0,1.05)],.035,WD)]
    M_=mat('lamb','#a8602c',.35,(7,7,7,1.0),4,Coat_Weight=.5);L.append(fuse([ball(0,0,1.0,.68,.2,.2),ball(-.45,0,1.0,.28,.22,.22),ball(.45,0,1.0,.3,.24,.23),tube([(-.62,0,1.0),(-.85,0,1.06)],[.13,.09]),ball(-.95,0,1.05,.14,.09,.1),tube([(.55,.1,.95),(.85,.12,.92),(1.02,.1,.95)],[.12,.07,.04]),tube([(.55,-.1,1.0),(.85,-.12,1.05),(1.02,-.1,1.02)],[.12,.07,.04]),tube([(-.4,-.12,.9),(-.2,-.2,.82),(-.38,-.22,.78)],[.09,.06,.035])],M_,.02,2,.05,.12));return L
def eggs():
    R_=mat('egg','#b8141a',.12,Coat_Weight=1);BS=mat('bask','#b98544',.75,(8,8,60,1.2),6);random.seed(2);L=[lathe([(0,0),(.4,0),(.54,.4),(.5,.4),(.37,.05),(0,.05)],BS,64,lambda a,z,r:.014*math.sin(a*22)),torus(.52,.035,(0,0,.4),(0,0,0),BS)];return L+[ball(math.cos(a)*r,math.sin(a)*r,z,.12,.12,.155,R_,(random.uniform(-.8,.8),random.uniform(-.8,.8),0)) for a,r,z in[(i*1.047,.3,.42) for i in range(6)]+[(i*2.1+.4,.13,.55) for i in range(3)]]
def egg1():return [ball(0,0,.13,.12,.16,.12,mat('egg','#b8141a',.12,Coat_Weight=1))]
S={} # όνομα: (φτιάξε, cw,ch,ax,ay, επιλογές)
for p_ in CL:
    def up(p=p_):checks(*CL[p],sat=p in('wedding','bouzoukia'));return tab_up()
    def dn(p=p_):checks(*CL[p],sat=p in('wedding','bouzoukia'));return flip_table()
    S['tab_'+p_]=(up,2.5,2.1,1.25,1.15,{});S['tabf_'+p_]=(dn,2.6,2.2,1.3,1.6,{})
S.update(pil_beach=(umbrella,3.0,3.6,1.5,2.9,{}),pil_village=(tree_v,4.4,5.4,2.2,4.3,{}),pil_wedding=(col_w,1.5,3.1,.75,2.55,{}),pil_bouzoukia=(speaker,1.5,2.9,.75,2.35,{}),
 hen_w0=(lambda:hen_('#f2ede2',0),1.4,1.2,.7,.85,{}),hen_w1=(lambda:hen_('#f2ede2',1),1.4,1.2,.7,.85,{}),hen_b0=(lambda:hen_('#9a5226',0),1.4,1.2,.7,.85,{}),hen_b1=(lambda:hen_('#9a5226',1),1.4,1.2,.7,.85,{}),
 anchor=(anchor,1.5,1.5,.75,.75,dict(rot=(math.radians(-50),0,.2),s=.95)),stick=(stick,1.6,1.8,.8,.95,dict(rot=(math.radians(-30),.12,0),s=1)),fan=(fan_,1.6,1.5,.8,.8,dict(rot=(math.radians(-45),0,.15),s=1)),mic=(mic,1.2,1.3,.6,.65,dict(rot=(math.radians(-30),.3,0),s=1)),
 camera=(camera_,1.4,1.4,.7,.75,dict(rot=(math.radians(-18),0,0),s=1)),case=(case,1.4,1.4,.7,.7,dict(rot=(math.radians(-25),0,.12),s=1)),money=(money,1.2,1.3,.6,.65,dict(rot=(math.radians(-20),0,0),s=1)),
 grill=(grill,2.4,1.9,1.2,1.4,{}),spit=(spit,3.0,1.9,1.5,1.4,{}),eggs=(eggs,1.5,1.4,.75,1.0,{}),egg=(egg1,.5,.5,.25,.3,{}))
if __name__=='__main__':
    ON=sys.argv[1:]
    for k,(f,cw,ch,ax,ay,o) in S.items():
        if ON and k not in ON:continue
        props.ONLY=[];props.go(k,f,cw,ch,ax,ay,**o)
