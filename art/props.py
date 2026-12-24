import sys;sys.path.insert(0,'/home/claude/real')
import folk
from folk import *
SRC=open('/home/claude/real/scene.py').read()
def part(a,b):
    i=SRC.index(a);j=SRC.index(b,i);return SRC[i:j]
G=lambda x,y,z=0:(x-4.5,-y/SI,z)
def link(nt,a,b):nt.links.new(a,b)
C0="WD=mat('wood','#6d4326',.5,(22,3,1.6,.7),5,Coat_Weight=.2);WD2=mat('wood2','#8a5a34',.55,(16,16,2,.6),6)"
C1=part('def ck():',"T=[(2.1").replace('TZ=.92','TZ=.62');C2=part('# καρέκλες',"chair(3.35")
def wipe():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    MATS.clear();exec(C0,globals());exec(C1,globals());exec(C2,globals())
PXI=130;ONLY=[]
def go(name,mk,cw=1.5,ch=1.5,ax=.75,ay=.75,rot=None,z=0,s=1,out='it'):
    """το κέντρο του αντικειμένου πέφτει στο (ax,ay)· z: ύψος του κέντρου του"""
    if ONLY and name not in ONLY:return
    wipe();L=mk();r=bpy.data.objects.new('r',None);col.objects.link(r)
    c=bpy.data.objects.new('c',None);col.objects.link(c);c.parent=r;c.location=(0,0,-z)
    for o in (L if isinstance(L,(list,tuple)) else [L]):
        if o.parent is None:o.parent=c
    r.scale=(s,)*3;r.rotation_euler=rot or (0,0,0);lights();camera(cw,ch,ax,ay,PXI,48);shot(f'{out}/{name}.png');print('ΕΤΟΙΜΟ',name,flush=True)
FACE=(math.radians(34),0,math.radians(8))
def dish(food):
    def f():return plate(food)
    return f
def fish():
    F=mat('fish','#9fb0ba',.22,(30,30,8,.6),10,Coat_Weight=.6);return [fuse([ball(-.03,0,.08,.17,.07,.045),tube([(.1,0,.08),(.18,0,.08),(.25,.06,.08)],[.035,.02,.012]),tube([(.18,0,.08),(.25,-.06,.08)],[.02,.012])],F,.01,2),ball(-.14,-.045,.1,.014,.014,.014,mat('pup','#050505',.05)),ball(.1,-.15,.07,.06,.04,.035,LEM)]
def dolm():
    D=mat('dol','#5d7a34',.4,(14,14,14,.8),9,Coat_Weight=.4);random.seed(3);return [ball(math.cos(a)*r,math.sin(a)*r,.08+z,.095,.048,.045,D,(0,0,a*1.7)) for a,r,z in[(0,.0,0),(1,.12,0),(2.3,.12,0),(3.6,.13,0),(4.9,.12,0),(6,.12,.01),(1.5,.04,.07)]]+[ball(.05,-.18,.07,.06,.04,.035,LEM)]
def kala():
    K=mat('kal','#d99a45',.5,(26,26,26,1.0),11);random.seed(6);return [torus(random.uniform(.045,.065),.021,(random.uniform(-.13,.13),random.uniform(-.12,.12),.07+i*.007),(random.uniform(-.5,.5),random.uniform(-.5,.5),0),K) for i in range(13)]+[ball(-.12,-.14,.07,.06,.04,.035,LEM)]
def bowl(m,r=.3,h=.2):return lathe([(0,.0),(r*.5,0),(r*.56,.02),(r*.85,h*.55),(r,h),(r*.95,h),(r*.8,h*.55),(r*.5,.04),(0,.035)],m)
def tzatz():
    Y=mat('yog','#f6f4ea',.4,(7,7,7,.9),0,Coat_Weight=.3,Subsurface_Weight=.2);random.seed(2);return [bowl(mat('bw','#2f64a8',.15,Coat_Weight=1),.32,.24),fuse([ball(0,0,.19,.27,.27,.05),ball(.05,.03,.23,.13,.12,.05),ball(-.07,-.04,.22,.1,.1,.045)],Y,.016,3),ball(.02,.02,.29,.034,.034,.036,OLV)]+[tube([(x,y,.245),(x+.04,y+.01,.252),(x+.07,y-.01,.243)],.009,PEP,6,3) for x,y in[(random.uniform(-.2,.13),random.uniform(-.18,.18)) for _ in range(16)]]
def bigsalad():
    g=group(salad());g.scale=(1.38,1.38,1.0);g.location=(0,0,.075);return [bowl(POR,.36,.14),g]
def souv1():
    random.seed(1);L=[tube([(-.5,0,.0),(.5,0,.0)],.013,WD2,8,2)]
    for i in range(7):L.append(box(-.3+i*.092,random.uniform(-.01,.01),0,.088,.14,.13,(MEAT,MEAT,TOM,MEAT,PEP,MEAT,MEAT)[i],.028,(random.uniform(-.4,.4),0,random.uniform(-.12,.12))))
    return L
def tom():
    return [ball(0,0,0,.155,.155,.135,TOM)]+[tube([(0,0,.125),(math.cos(a)*.05,math.sin(a)*.05,.143),(math.cos(a)*.1,math.sin(a)*.1,.118)],[.012,.013,.004],PEP,8,3) for a in[i*1.257 for i in range(5)]]+[tube([(0,0,.12),(.01,.01,.19)],.012,PEP,8,2)]
def kefte1():return fuse([ball(0,0,0,.14,.135,.12)],MEAT,.012,1,.045,.035)
def pasti():
    MT=mat('pan','#8c9096',.3,(12,12,12,.2),Metallic=1);B=mat('besh','#e6b75c',.5,(8,8,8,.7),4,Coat_Weight=.25);D=mat('besh2','#a8662a',.5);random.seed(4);W_=[box(0,0,.02,.74,.54,.03,MT,.01)]+[box(x,0,.1,.03,.54,.17,MT,.01) for x in(-.36,.36)]+[box(0,y,.1,.74,.03,.17,MT,.01) for y in(-.26,.26)]
    W_.append(fuse([box(0,0,.12,.67,.47,.15,None,.03)],B,.016,4,.03,.12));return W_+[ball(random.uniform(-.28,.28),random.uniform(-.18,.18),.196,random.uniform(.025,.055),random.uniform(.02,.04),.006,D,None,14) for _ in range(16)]+[box(x,0,.2,.008,.46,.012,D,0) for x in(-.11,.11)]+[box(0,0,.2,.66,.008,.012,D,0)]
def bakl():
    H1=mat('ph','#c57a24',.22,(4,4,60,1.0),6,Coat_Weight=.8);N_=mat('nut','#6f4a22',.6,(30,30,30,1));P_=mat('pist','#6f9a3a',.6,(30,30,30,1));L=[]
    def dia(z,h,m,k=1):
        bm=bmesh.new();v=[(-.38*k,0),(0,-.27*k),(.38*k,0),(0,.27*k)];a=[bm.verts.new((*p,z)) for p in v];b=[bm.verts.new((*p,z+h)) for p in v];bm.faces.new(a[::-1]);bm.faces.new(b)
        for i in range(4):bm.faces.new((a[i],a[(i+1)%4],b[(i+1)%4],b[i]))
        bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.008,segments=2,affect='EDGES');me=bpy.data.meshes.new('d');bm.to_mesh(me);bm.free();return add(me,'d',m,False)
    for i in range(9):L.append(dia(i*.027,.022,N_ if i in(3,4,5) else H1,1 if i%2 else .985))
    random.seed(2);return L+[box(random.gauss(0,.05),random.gauss(0,.04),.255+random.uniform(0,.012),.03,.025,.02,P_,.005,(0,0,random.uniform(0,3))) for _ in range(26)]
def pitab():
    H1=mat('ph','#cf8f38',.4,(5,5,40,1.1),6,Coat_Weight=.35);SP=mat('sp','#31562a',.7,(24,24,24,1));L=[]
    def tri(z,h,m,k):
        bm=bmesh.new();v=[(-.42*k,-.24*k),(.42*k,-.24*k),(0,.38*k)];a=[bm.verts.new((*p,z)) for p in v];b=[bm.verts.new((*p,z+h)) for p in v];bm.faces.new(a[::-1]);bm.faces.new(b)
        for i in range(3):bm.faces.new((a[i],a[(i+1)%3],b[(i+1)%3],b[i]))
        bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.012,segments=2,affect='EDGES');me=bpy.data.meshes.new('d');bm.to_mesh(me);bm.free();return add(me,'d',m,False)
    for i in range(3):L.append(tri(i*.028,.024,H1,1-.02*(i%2)))
    L.append(tri(.082,.075,SP,.95))
    for i in range(4):L.append(tri(.155+i*.026,.022,H1,1-.02*(i%2)))
    random.seed(1);return L+[ball(random.uniform(-.1,.1),random.uniform(-.17,.1),.262,.008,.008,.006,CRM,None,8) for _ in range(30)]
def louka(n):
    Q=mat('lk','#c98232',.18,(6,6,6,.4),3,Coat_Weight=1);random.seed(5);
    if n==1:return [ball(0,0,0,.145,.145,.13,Q),fuse([ball(0,0,.07,.11,.11,.07),ball(.07,-.06,.02,.04)],mat('hon','#e8a02a',.05,Coat_Weight=1,Transmission_Weight=.3),.012,3)]
    P=[(0,.0,.0)]+[(math.cos(a)*.17,math.sin(a)*.17,0) for a in[i*1.047 for i in range(6)]]+[(math.cos(a)*.1,math.sin(a)*.1,.14) for a in(.5,2.6,4.7)]
    return [bowl(mat('bw2','#b32a22',.2,Coat_Weight=1),.32,.2)]+[ball(x,y,.18+z,.105,.105,.095,Q) for x,y,z in P]+[tube([(-.2,-.1,.29),(0,-.02,.42),(.18,-.12,.28),(.1,.12,.36)],.013,mat('hon','#e8a02a',.05,Coat_Weight=1),8)]
def ouzo():
    g=mat('oz','#d5ecf5',.04,Transmission_Weight=.7,Coat_Weight=1);return [lathe([(0,0),(.115,0),(.12,.02),(.12,.38),(.09,.46),(.042,.53),(.04,.66),(.048,.67),(.048,.7),(0,.7)],g),lathe([(.122,.1),(.1225,.1),(.1225,.32),(.122,.32)],mat('lb','#1c55a5',.6)),lathe([(.1235,.16),(.124,.16),(.124,.25),(.1235,.25)],mat('lb2','#f3f0e6',.6)),lathe([(0,.74),(.052,.74),(.055,.64),(0,.64)],mat('cp','#1c55a5',.3,Metallic=.5))]
def melon():
    M=mat('mel','#1f5a28',.25,Coat_Weight=.7);nt=M.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');wv=nt.nodes.new('ShaderNodeTexWave');wv.wave_type='BANDS';wv.bands_direction='X';wv.inputs['Scale'].default_value=2.4;wv.inputs['Distortion'].default_value=5;wv.inputs['Detail'].default_value=3;wv.inputs['Detail Scale'].default_value=2.5;rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.35;rp.color_ramp.elements[1].position=.62;rp.color_ramp.elements[0].color=(*lin('#12401b'),1);rp.color_ramp.elements[1].color=(*lin('#5c9a45'),1);nt.links.new(tc.outputs['Object'],wv.inputs['Vector']);nt.links.new(wv.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    return [ball(0,0,0,.38,.33,.33,M,None,48),tube([(.0,.0,.32),(.03,.02,.39),(.08,.01,.42)],[.02,.015,.01],PEP)]
def oil():
    g=mat('ol','#c9a11c',.05,Transmission_Weight=.6,Coat_Weight=1);return [lathe([(0,0),(.15,0),(.16,.02),(.16,.34),(.12,.42),(.05,.48),(.045,.6),(0,.6)],g),lathe([(.162,.1),(.1625,.1),(.1625,.27),(.162,.27)],mat('lb','#efe6c8',.7)),ball(0,-.163,.185,.045,.006,.06,mat('ov','#5a7a2c',.5)),lathe([(0,.68),(.035,.68),(.035,.58),(0,.58)],mat('cork','#c9a06a',.8)),torus(.09,.017,(.16,0,.45),(math.pi/2,0,0),g)]
def panm():
    MT=mat('pan','#c3c7cc',.22,(40,40,40,.12),Metallic=1);return [lathe([(0,0),(.36,0),(.44,.03),(.45,.045),(.36,.02),(0,.018)],MT),torus(.3,.006,(0,0,.02),(0,0,0),MT)]
def slip():
    V=cloth('slp','#a8264f');return [fuse([ball(0,.12,.03,.14,.2,.03),ball(0,-.15,.03,.15,.17,.03)],mat('sole','#5b3a28',.8),.014,3),fuse([ball(0,-.16,.08,.155,.17,.09)],V,.014,4,.01,.05),ball(0,-.22,.17,.05,.05,.04,cloth('pom','#f3b9cb'))]
def billp():
    bm=bmesh.new();uv=bm.loops.layers.uv.new();N_=20;R_=[]
    for i in range(N_+1):
        t=i/N_;y=-.42+t*.84;z=.05*math.sin(t*4.2)+.03;zz=(.03 if i==0 else 0);R_.append([bm.verts.new((-.25+j*.05,y-(.03 if i==0 and j%2 else 0),z)) for j in range(11)])
    for a,b in zip(R_,R_[1:]):
        for j in range(10):bm.faces.new((a[j],a[j+1],b[j+1],b[j]))
    me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();p=add(me,'b',mat('pap','#f8f4e6',.75,(20,20,20,.15)));IK=mat('ink','#3a3642',.8);RD=mat('red','#c22a20',.7);f=lambda y:.05*math.sin((y+.42)/.84*4.2)+.034;L=[p]
    for i in range(6):
        y=.3-i*.085;L+=[box(-.07-(i%2)*.015,y,f(y),.2-(i%2)*.03,.016,.004,IK,0),box(.15,y,f(y),.07,.016,.004,IK,0)]
    return L+[box(0,-.22,f(-.22),.38,.03,.004,RD,0),box(.12,-.3,f(-.3),.14,.045,.004,RD,0)]
def asta():
    A=mat('ast','#c8321c',.22,(18,18,18,.7),10,Coat_Weight=.7);L=[fuse([ball(0,.12,.09,.13,.21,.09)]+[ball(0,-.08-i*.085,.085-i*.006,.115-i*.012,.062,.07-i*.006) for i in range(4)],A,.011,1),*[ball(s*.055*k,-.45,.05,.05,.085,.018,A,(0,0,s*k*.35)) for s,k in((-1,1),(1,1),(1,0),(-1,2),(1,2))]]
    for s in(-1,1):
        L+=[tube([(s*.09,.22,.08),(s*.24,.28,.09),(s*.27,.42,.09)],[.035,.034,.04],A),fuse([ball(s*.29,.53,.09,.085,.13,.05),tube([(s*.25,.6,.09),(s*.235,.72,.09)],[.045,.012]),tube([(s*.33,.6,.09),(s*.31,.73,.09)],[.05,.012])],A,.011,1),tube([(s*.03,.32,.12),(s*.14,.55,.2),(s*.42,.72,.12)],[.011,.008,.003],A),ball(s*.05,.31,.14,.022,.022,.022,mat('pup','#050505',.05))]+[tube([(s*.1,.14-i*.075,.07),(s*.25,.15-i*.09,.11),(s*.33,.09-i*.11,.015)],[.018,.014,.006],A,8,4) for i in range(3)]
    return L
def souvla():
    MT=mat('st','#b9bdc4',.25,Metallic=1);random.seed(3);return [tube([(-.72,0,0),(.72,0,0)],.022,MT,10,2),box(-.74,0,0,.22,.07,.07,WD2,.025)]+[fuse([ball(-.4+i*.17,0,0,.12,.15,.145),box(-.4+i*.17,0,0,.14,.22,.2,None,.05,(i*.7,0,0))],MEAT,.016,2,.04,.07) for i in range(5)]
def frape():
    g=mat('glassf','#dfeef2',.03,Alpha=.28,Coat_Weight=1);return [lathe([(0,0),(.13,0),(.17,.52),(.16,.52),(.122,.015),(0,.015)],g),lathe([(0,.002),(.133,.002),(.156,.33),(0,.33)],mat('cof','#6a3a1c',.3)),fuse([lathe([(0,.32),(.158,.32),(.168,.47),(0,.5)])],mat('foam','#dcbd8e',.8,(30,30,30,1.1),20),.012,1),tube([(.03,0,.1),(.08,.02,.72)],.02,mat('str','#c8261c',.3)),box(-.05,-.04,.5,.07,.07,.07,mat('ice','#e8f4fa',.1,Transmission_Weight=.6),.012,(.4,.3,.2))]
def stoiva():
    L=[]
    for i in range(6):p=plate();p.location=(.012*(-1)**i,.008*(i%3),i*.055);L.append(p)
    return L
def piper():
    q=[lathe([(0,0),(.13,0),(.14,.03),(.1,.12),(.13,.26),(.1,.36),(.14,.46),(.13,.5),(0,.5)],WD),lathe([(0,.51),(.11,.51),(.12,.56),(.06,.64),(0,.65)],WD),ball(0,0,.69,.04,.04,.04,mat('st','#c9a24a',.2,Metallic=1))];return q
def samp():
    g=mat('sg','#17452a',.07,Transmission_Weight=.35,Coat_Weight=1);F=mat('foil','#d9a83a',.28,(40,40,40,.7),Metallic=1);return [lathe([(0,0),(.13,0),(.145,.02),(.145,.36),(.1,.5),(.05,.6),(.045,.72),(0,.72)],g),lathe([(.053,.58),(.055,.74),(.065,.75),(.07,.8),(0,.83),(0,.7)],F),lathe([(.147,.1),(.1475,.1),(.1475,.28),(.147,.28)],mat('lb','#f0e4c0',.6)),ball(0,-.148,.19,.04,.005,.04,F)]
def tourt():
    W_=mat('crm','#f8f3ea',.45,(9,9,9,.3),Subsurface_Weight=.2);K=mat('crp','#eda3b8',.45,Subsurface_Weight=.2);L=[lathe([(0,0),(.46,0),(.48,.015),(.46,.02),(0,.02)],mat('st','#c9ccd4',.2,Metallic=1)),lathe([(0,.02),(.36,.02),(.38,.05),(.38,.22),(.36,.25),(0,.25)],W_),lathe([(0,.25),(.23,.25),(.25,.28),(.25,.42),(.23,.45),(0,.45)],K)]
    L+=[ball(math.cos(a)*r,math.sin(a)*r,z,.042,.042,.045,m) for n,r,z,m in((20,.36,.255,K),(20,.385,.05,K),(12,.225,.455,W_)) for a in[i*6.283/n for i in range(n)]];FL=mat('fl','#ffb03a',.3);FL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.5,.1,1);FL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=6
    for x,y in((-.1,-.04),(.1,-.04),(0,.1)):L+=[tube([(x,y,.45),(x,y,.6)],.018,mat('cd%.1f'%x,('#3f7fc0','#e0c040','#c8392c')[int(x*10+1)%3],.4),10,2),ball(x,y,.645,.017,.017,.035,FL)]
    return L
def bouz():
    B=mat('bzb','#5a2c10',.35,(3,40,3,.2),4,Coat_Weight=.2);F=mat('bzf','#b06a28',.4,(40,3,3,.25),4,Coat_Weight=.15);D=mat('bzd','#1d120c',.2,Coat_Weight=1);L=[fuse([ball(0,-.12,0,.24,.31,.13),ball(0,.12,0,.14,.2,.09)],B,.015,4),fuse([ball(0,-.12,.1,.235,.3,.025),ball(0,.12,.09,.13,.19,.02)],F,.011,3),lathe([(0,.125),(.075,.125),(.08,.12),(0,.11)],D),box(0,-.26,.13,.2,.13,.008,D,.004),box(0,.56,.09,.07,.72,.05,D,.012),box(0,.98,.08,.13,.2,.045,B,.012)]
    return L+[tube([(x,-.3,.14),(x,.9,.13)],.003,mat('st','#e6e2d6',.2,Metallic=1),5,2) for x in(-.024,-.008,.008,.024)]+[ball(s*.085,.92+i*.05,.09,.022,.016,.022,mat('pg','#efe9d8',.3)) for s in(-1,1) for i in range(3)]
def bouq():
    random.seed(4);L=[lathe([(0,-.35),(.035,-.35),(.05,-.1),(.17,.12),(.15,.12),(.03,-.1),(0,-.1)],mat('wrp','#e9e2cf',.7)),torus(.05,.016,(0,0,-.12),(0,0,0),mat('rb','#d98aa4',.4))]
    for i,(x,y) in enumerate([(0,0),(.13,0),(-.13,.0),(.06,.12),(-.07,.12),(.07,-.12),(-.07,-.12)]):
        m=mat('ro%d'%(i%3),('#e06a8c','#f6f0ea','#f0b0c2')[i%3],.55,Subsurface_Weight=.2);z=.18-(abs(x)+abs(y))*.3
        for r,n,h in((.02,1,.05),(.042,4,.035),(.066,6,.012)):
            for k in range(n):a=k*6.283/n+r*40;L.append(ball(x+math.cos(a)*r,y+math.sin(a)*r,z+h,.042,.042,.045,m,None,14))
    return L+[ball(math.cos(a)*.2,math.sin(a)*.2,.09,.09,.035,.015,mat('lf','#3f7a2c',.5),(0,.4,a),14) for a in[i*.785 for i in range(8)]]
def basil():
    random.seed(4);LF=mat('leaf','#3f7a2c',.5,(14,14,14,.5),12,Subsurface_Weight=.1);return [tube([(0,0,-.4),(0,0,0)],[.02,.016],PEP)]+[ball(x,y,z,.075,.045,.018,LF,(random.uniform(-.6,.6),random.uniform(-.6,.6),random.uniform(0,6)),12) for x,y,z in[(random.uniform(-.16,.16),random.uniform(-.16,.16),random.uniform(-.08,.26)) for _ in range(60)]]
def tray(full=0):
    MT=mat('tr','#c6cad0',.2,(40,40,40,.1),Metallic=1);L=[lathe([(0,0),(.42,0),(.47,.035),(.48,.04),(.44,.0),(.42,-.012),(0,-.012)],MT),torus(.33,.005,(0,0,.003),(0,0,0),MT)]
    if full:
        b=bottle();b.location=(-.17,.1,.0);p=plate(kef);p.scale=(.75,)*3;p.location=(.14,-.05,0);L+=[b,p]
    return L
def flip_table():
    PL2=mat('plank','#7d5230',.6,(2,26,26,.35),2);top=lathe([(0,0),(.9,0),(.92,.02),(.92,.05),(.9,.07),(0,.07)],PL2,96);PLK=mat('plk','#5a3820',.8)
    L=[top]+[box(-.75+i*.3,0,-.002,.022,2*math.sqrt(.8-(-.75+i*.3)**2),.004,PLK,0) for i in range(6)]+[box(0,0,-.03,1.2,.1,.07,WD2,.015),box(0,0,-.03,.1,1.2,.07,WD2,.015)]+[tube([(.42*math.cos(a),.42*math.sin(a),-.0),(.5*math.cos(a),.5*math.sin(a),-.62)],.05,WD2) for a in[i*1.571+.785 for i in range(4)]]
    g=group(L);g.rotation_euler=(math.radians(72),0,.0);g.location=(0,.05,.86)
    # το τραπεζομάντιλο πεσμένο στο πάτωμα
    bm=bmesh.new();uv=bm.loops.layers.uv.new();n=70;V_=[[None]*(n+1) for _ in range(n+1)];random.seed(1)
    for i in range(n+1):
        for j in range(n+1):
            x=(i/n-.5)*1.75;y=(j/n-.5)*.75;h=max(0,noise.noise(Vector((x*2.6,y*2.6,1)))*.28+noise.noise(Vector((x*7,y*7,4)))*.08+.06);e=min(i,n-i,j,n-j)/n;V_[i][j]=bm.verts.new((x*(1+.12*noise.noise(Vector((y*3,2,0)))),y*(1+.4*noise.noise(Vector((x*3,5,0)))),.015+h*min(1,e*9)))
    for i in range(n):
        for j in range(n):
            f=bm.faces.new((V_[i][j],V_[i+1][j],V_[i+1][j+1],V_[i][j+1]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):l[uv].uv=(a/n*1.9,b/n*1.2)
    me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();c=add(me,'c',CK);c.location=(.12,-.3,0);c.rotation_euler=(0,0,.12);return [g,c]
def tab_up():table(4.5,0,3);return [o for o in col.objects if o.parent is None and o.name not in('r','c')]
def pill():
    PL=mat('plaster','#efe6d2',.9,(3,3,3,.55),1.2);BLU=mat('blue','#1f5a9c',.55,(2,2,18,.35),3);return [box(0,0,1.6,.54,.54,3.2,PL,.03),box(0,0,.45,.66,.66,.9,BLU,.03),box(0,0,.03,.72,.72,.1,WD2,.02),box(0,0,3.2,.8,.8,.18,BLU,.03),box(0,0,3.05,.7,.7,.12,WD2,.02)]
def tree():
    random.seed(2);GR=mat('fir','#245a30',.6,(30,30,30,.6),20);GR2=mat('fir2','#2f7040',.6,(30,30,30,.6),20);L=[lathe([(0,0),(.22,0),(.27,.3),(.24,.3),(0,.27)],mat('pot','#8c2a20',.4)),tube([(0,0,.2),(0,0,.7)],.07,WD)]
    bm=bmesh.new()
    for i in range(5200):
        t=random.random()**1.25;z=.42+t*2.25;R_=(.86*(1-t)**.85+.03)*(.8+.2*math.sin(z*17));a=random.uniform(0,6.283);r=R_*random.uniform(.45,1);c=Vector((math.cos(a),math.sin(a),0));p=c*r+Vector((0,0,z));d=(c*random.uniform(.6,1)+Vector((random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(-.35,.45)))).normalized();u=d.orthogonal().normalized()*.017;v=d.cross(u);q=p+d*random.uniform(.1,.19)
        A=[bm.verts.new(p+u),bm.verts.new(p-u*.5+v*.87),bm.verts.new(p-u*.5-v*.87)];T_=bm.verts.new(q)
        for k in range(3):f=bm.faces.new((A[k],A[(k+1)%3],T_));f.material_index=i%2
    me=bpy.data.meshes.new('fir');bm.to_mesh(me);bm.free();me.materials.append(GR);me.materials.append(GR2);L.append(add(me,'fir',None,False))
    cs=['#c8261c','#e0a92c','#2d6fc0','#c8261c','#e6e6ea'];
    for i in range(34):
        t=random.random();z=.5+t*1.95;R_=.86*(1-t)**.85+.04;a=random.uniform(3.3,6.1);L.append(ball(math.cos(a)*R_,math.sin(a)*R_,z,.062,.062,.062,mat('b%d'%(i%5),cs[i%5],.08,Metallic=.7,Coat_Weight=1)))
    BU=mat('bulb','#ffd79a',.2);q=BU.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(1,.62,.22,1);q.inputs['Emission Strength'].default_value=14
    for i in range(70):
        t=i/70;z=.5+t*2;R_=.88*(1-t)**.85+.05;a=t*34;L.append(ball(math.cos(a)*R_,math.sin(a)*R_,z,.02,.02,.02,BU,None,10))
    S_=mat('star','#f0b83a',.15,Metallic=.8);S_.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.6,.15,1);S_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2
    bm=bmesh.new();c=[bm.verts.new((0,-.05,0)),bm.verts.new((0,.05,0))];R_=[bm.verts.new((math.sin(k*.6283)*(.2 if k%2==0 else .085),0,math.cos(k*.6283)*(.2 if k%2==0 else .085))) for k in range(10)]
    for k in range(10):bm.faces.new((c[0],R_[k],R_[(k+1)%10]));bm.faces.new((c[1],R_[(k+1)%10],R_[k]))
    me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();o=add(me,'s',S_,False);o.location=(0,0,2.8);L.append(o);cs2=['#b8261c','#2a6a3c','#2d5fa0']
    for i,(x,y,s) in enumerate(((-.55,-.55,.34),(.5,-.6,.3),(-.05,-.8,.24))):L+=[box(x,y,s*.4,s,s,s*.8,mat('g%d'%i,cs2[i],.35),.015),box(x,y,s*.4,.05,s+.01,s*.8+.012,mat('gr','#e9c65a',.25,Metallic=.6),.004),box(x,y,s*.4,s+.01,.05,s*.8+.012,MATS['gr'],.004)]
    return L
wipe()
IT=dict(p0=(dish(None),),p1=(dish(fries),),p2=(dish(fish),),p3=(dish(kef),),p4=(dish(dolm),),p5=(dish(kala),),tzatziki=(tzatz,),salata=(bigsalad,),psomi=(lambda:loaf(4.5,0),),keftedes=(dish(kef),),pastitsio=(pasti,),baklavas=(bakl,),pita=(pitab,),loukoumades=(lambda:louka(9),),pan=(panm,),octo=(lambda:octo(4.5,0),),stoiva=(stoiva,),tourta=(tourt,))
UP=dict(bottle=(bottle,.36),ouzo=(ouzo,.36),oil=(oil,.34),frape=(frape,.36),piperi=(piper,.36),sampania=(samp,.4))
FL_=dict(tomato=tom,kefte=kefte1,louk=lambda:louka(1),melon=melon)
if __name__=='__main__':
    ONLY=sys.argv[1:];os.makedirs('it',exist_ok=True)
    TZfix={'psomi':.62,'octo':.62}
    for k,(f,) in IT.items():
        z=TZfix.get(k,0);h=.1 if z else .08
        if k!='octo':go(k,f,z=z+h,s=1.0);go(k+'_f',f,z=z+h,rot=FACE)
        else:go(k,f,z=z+.15)
    for k,(f,h) in UP.items():go(k,f,z=h,s=1.0);go(k+'_f',f,z=h,rot=(math.radians(-32),0,0))
    for k,f in FL_.items():go(k,f)
    go('souvlaki',souv1,rot=(0,0,.45),s=.95);go('souvla',souvla,cw=1.8,ch=1.8,ax=.9,ay=.9,rot=(0,0,.6),s=.9);go('slip',slip,rot=(math.radians(25),0,.3),s=1.05);go('bill',billp,rot=(math.radians(32),0,.1),z=.04,s=1.0);go('astakos',asta,rot=(math.radians(20),0,.25),s=.88)
    go('chair',lambda:chair(4.5,0,0),rot=(0,0,.5),z=.55,s=.85,cw=1.7,ch=1.7,ax=.85,ay=.85)
    go('bouzouki',bouz,cw=2.2,ch=2.2,ax=1.1,ay=1.1,rot=(math.radians(35),0,-.55),s=.85);go('bouquet',bouq,rot=(.3,0,0));go('basil',basil,rot=(.1,0,0));go('disk',lambda:tray(1),z=.05);go('trayv',lambda:tray(0),rot=(math.radians(62),0,math.radians(38)),s=.95)
    go('tab',tab_up,cw=2.5,ch=2.1,ax=1.25,ay=1.15);go('tabf',flip_table,cw=2.6,ch=2.2,ax=1.3,ay=1.6);go('pil',pill,cw=1.3,ch=3.2,ax=.65,ay=2.7);go('tree',tree,cw=2.4,ch=3.0,ax=1.2,ay=2.25)
