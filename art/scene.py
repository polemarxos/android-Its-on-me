import sys;sys.path.insert(0,'/home/claude/real')
from lib import *
RX,RY,SM,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
G=lambda x,y,z=0:(x-4.5,-y/SI,z)
def link(nt,a,b):nt.links.new(a,b)
# πάτωμα: κεραμικά πλακάκια
def tiles():
    m=bpy.data.materials.new('floor');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');br=nt.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.9;br.inputs['Row Height'].default_value=.9;br.inputs['Mortar Size'].default_value=.022;br.inputs['Mortar Smooth'].default_value=.25;br.inputs['Color1'].default_value=(*lin('#a67c5a'),1);br.inputs['Color2'].default_value=(*lin('#855f45'),1);br.inputs['Mortar'].default_value=(*lin('#6f6254'),1);link(nt,tc.outputs['Object'],br.inputs['Vector'])
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=9;link(nt,tc.outputs['Object'],n.inputs['Vector']);rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.32;rp.color_ramp.elements[0].color=(.55,.5,.46,1);rp.color_ramp.elements[1].position=.66;rp.color_ramp.elements[1].color=(1.1,1.06,1,1);link(nt,n.outputs[0],rp.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.85;link(nt,br.outputs[0],mx.inputs[6]);link(nt,rp.outputs[0],mx.inputs[7]);link(nt,mx.outputs[2],b.inputs['Base Color'])
    rr=nt.nodes.new('ShaderNodeMapRange');rr.inputs[3].default_value=.28;rr.inputs[4].default_value=.62;link(nt,n.outputs[0],rr.inputs[0]);link(nt,rr.outputs[0],b.inputs['Roughness'])
    u=nt.nodes.new('ShaderNodeBump');u.invert=True;u.inputs['Strength'].default_value=.6;u.inputs['Distance'].default_value=.02;link(nt,br.outputs[1],u.inputs['Height']);u2=nt.nodes.new('ShaderNodeBump');u2.inputs['Strength'].default_value=.16;u2.inputs['Distance'].default_value=.02;link(nt,n.outputs[0],u2.inputs['Height']);link(nt,u.outputs[0],u2.inputs['Normal']);link(nt,u2.outputs[0],b.inputs['Normal']);return m
WY=-1.6/SI
o=box(0,-10,-.05,14,24,.1,tiles(),0)
PL=mat('plaster','#efe6d2',.9,(3,3,3,.55),1.2);BLU=mat('blue','#1f5a9c',.55,(2,2,18,.35),3);WD=mat('wood','#6d4326',.5,(22,3,1.6,.7),5,Coat_Weight=.2);WD2=mat('wood2','#8a5a34',.55,(16,16,2,.6),6)
box(0,WY+.25,3,14,.5,7,PL,0);box(0,WY-.012,.38,14,.03,.76,BLU,.005);box(0,WY-.03,.79,14,.07,.06,WD2,.012)
def window(x):
    sea=bpy.data.materials.new('sea');sea.use_nodes=True;nt=sea.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');rp=nt.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.0;e[0].color=(*lin('#0f5f96'),1);e[1].position=1;e[1].color=(*lin('#ffd9a0'),1);q=e.new(.42);q.color=(*lin('#3f9cc4'),1);q=e.new(.44);q.color=(*lin('#ffc27a'),1);link(nt,tc.outputs['Generated'],sp.inputs[0]);link(nt,sp.outputs[2],rp.inputs[0]);link(nt,rp.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.0;b.inputs['Base Color'].default_value=(0,0,0,1)
    z=2.35;box(x,WY-.01,z,1.25,.03,1.5,sea,0);FR=mat('frame','#f2eee2',.45)
    for d in(-.65,0,.65):box(x+d,WY-.05,z,.07 if d else .05,.1,1.55,FR,.012)
    for d in(-.77,0,.77):box(x,WY-.05,z+d,1.36,.1,.07 if d else .05,FR,.012)
    box(x,WY-.13,z-.84,1.6,.28,.08,WD2,.02)
    for s in(-1,1):
        box(x+s*1.0,WY-.06,z,.56,.07,1.56,BLU,.015)
        for i in range(11):box(x+s*1.0,WY-.105,z-.66+i*.132,.44,.05,.085,BLU,.01,(math.radians(28),0,0))
    # γλάστρα με βασιλικό
    TC=mat('terra','#b5582f',.8,(9,9,9,.4),5);p=lathe([(0,0),(.13,0),(.19,.24),(.21,.24),(.21,.3),(.17,.3),(.16,.24),(0,.22)],TC);p.location=(x-.3,WY-.16,z-.8);random.seed(int(x*10));LF=mat('leaf','#3f7a2c',.5,(14,14,14,.5),12,Subsurface_Weight=.1);q=fuse([ball(random.uniform(-.17,.17),random.uniform(-.13,.13),.36+random.uniform(0,.26),random.uniform(.045,.075),seg=10) for _ in range(75)],LF,.018,0,.05,.03);q.location=p.location
window(-2.9);window(2.9)
# πόρτα, μαυροπίνακας
box(0,WY-.04,1.75,1.6,.12,3.5,WD,.03)
for x in(-.36,.36):
    for z in(.75,2.0):box(x,WY-.115,z,.5,.05,1.0,WD,.03)
bpy.ops.mesh.primitive_torus_add(major_radius=.3,minor_radius=.05,location=(0,WY-.12,2.95),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat('brass','#b98a3a',.25,Metallic=1));bpy.ops.object.shade_smooth()
GL=mat('glow','#ffd28a',.3);GL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(*lin('#ffca7a'),1);GL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.2;ball(0,WY-.08,2.95,.27,.03,.27,GL);ball(.62,WY-.17,1.7,.06,.06,.06,MATS['brass'])
# γιρλάντα με λάμπες
WR=mat('wire','#1a1512',.6);BU=mat('bulb','#ffd79a',.2);q=BU.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(*lin('#ffc266'),1);q.inputs['Emission Strength'].default_value=9
f=lambda x:3.72-.32*abs(math.sin((x+4.5)*math.pi/2.25));tube([(x,WY-.35,f(x)) for x in [-5+i*.25 for i in range(41)]],.014,WR,8,3)
for i in range(14):
    x=-4.3+i*.66;tube([(x,WY-.35,f(x)),(x,WY-.35,f(x)-.09)],.026,WR,8,2);ball(x,WY-.35,f(x)-.17,.06,.06,.085,BU,seg=16)
# τραπέζι
def ck():
    m=bpy.data.materials.new('check');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.85;b.inputs['Sheen Weight'].default_value=.3;tc=nt.nodes.new('ShaderNodeTexCoord');uv=nt.nodes.new('ShaderNodeSeparateXYZ');link(nt,tc.outputs['UV'],uv.inputs[0]);o=[]
    for i in(0,1):
        a=nt.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=3.6;link(nt,uv.outputs[i],a.inputs[0]);c=nt.nodes.new('ShaderNodeMath');c.operation='FRACT';link(nt,a.outputs[0],c.inputs[0]);d=nt.nodes.new('ShaderNodeMath');d.operation='GREATER_THAN';d.inputs[1].default_value=.5;link(nt,c.outputs[0],d.inputs[0]);o.append(d)
    s=nt.nodes.new('ShaderNodeMath');s.operation='ADD';link(nt,o[0].outputs[0],s.inputs[0]);link(nt,o[1].outputs[0],s.inputs[1]);h=nt.nodes.new('ShaderNodeMath');h.operation='MULTIPLY';h.inputs[1].default_value=.5;link(nt,s.outputs[0],h.inputs[0]);rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.interpolation='CONSTANT';e=rp.color_ramp.elements;e[0].color=(*lin('#f1ede2'),1);e[1].position=.4;e[1].color=(*lin('#7fa3d0'),1);q=e.new(.8);q.color=(*lin('#2a5fa8'),1);link(nt,h.outputs[0],rp.inputs[0]);link(nt,rp.outputs[0],b.inputs['Base Color'])
    w=nt.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=5;w.inputs['Detail'].default_value=3;u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.45;u.inputs['Distance'].default_value=.05;link(nt,tc.outputs['UV'],w.inputs['Vector']);link(nt,w.outputs[0],u.inputs['Height']);link(nt,u.outputs[0],b.inputs['Normal']);return m
CK=ck();TZ=.92
def table(x,y,sd):
    random.seed(sd);ph=random.uniform(0,6);bm=bmesh.new();uvl=bm.loops.layers.uv.new();N=160;rings=[];U={}
    for r,z,k in [(0.001,0,0),(.3,0,0),(.6,0,0),(.8,0,0),(.87,-.003,0),(.905,-.02,.1),(.925,-.06,.25),(.94,-.14,.5),(.955,-.24,.8),(.97,-.35,1),(.985,-.46,1.15)]:
        ring=[]
        for i in range(N):
            a=2*math.pi*i/N;w=k*(.055*math.sin(a*9+ph)+.03*math.sin(a*17+ph*2));q=r+w;v=bm.verts.new((q*math.cos(a),q*math.sin(a),TZ+z+k*.03*math.sin(a*4)));ring.append(v);d=r+(-z if z<-.02 else 0);U[v]=(d*math.cos(a)+7,d*math.sin(a)+7)
        rings.append(ring)
    for a,b in zip(rings,rings[1:]):
        for i in range(N):
            fc=bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i]))
            for l in fc.loops:l[uvl].uv=U[l.vert]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('tb');bm.to_mesh(me);bm.free();o=add(me,'tb',CK);o.location=G(x,y);o.rotation_euler=(0,0,.2);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.012
    for a in range(4):
        c=G(x,y);tube([(c[0]+.5*math.cos(a*1.57+.78),c[1]+.5*math.sin(a*1.57+.78),0),(c[0]+.42*math.cos(a*1.57+.78),c[1]+.42*math.sin(a*1.57+.78),TZ-.05)],.05,WD2)
POR=mat('por','#f6f4ee',.12,Coat_Weight=1);RIM=mat('rim','#2a5fa8',.15,Coat_Weight=1)
def plate(food=None,r=.3):
    L=[lathe([(0,.012),(.17,.012),(.2,.02),(.29,.055),(.305,.062),(.3,.045),(.2,.0),(0,0)],POR),lathe([(.262,.0475),(.283,.0555),(.283,.058),(.262,.05)],RIM)]
    if food:L+=food()
    g=group(L);g.scale=(r/.3,)*3;return g
MEAT=mat('meat','#8a4a26',.42,(18,18,18,.9),14,Coat_Weight=.35);TOM=mat('tom','#c8281a',.22,Coat_Weight=.6,Subsurface_Weight=.15);CUC=mat('cuc','#a8c86a',.35,Coat_Weight=.3);FET=mat('feta','#f7f3e8',.7,(20,20,20,.8));PEP=mat('pep','#3f8a34',.25,Coat_Weight=.5);OLV=mat('olv','#2a1a22',.15,Coat_Weight=1);ON=mat('on','#b06aa0',.3);LEM=mat('lem','#f0c93a',.35,Coat_Weight=.3);FRI=mat('fri','#e0aa48',.5,(20,20,20,.5),9);BR=mat('bread','#b87432',.6,(7,7,7,1.0),5);CRM=mat('crumb','#f0dcb0',.8,(30,30,30,.8))
def souv():
    L=[]
    for j in(-1,1):
        y=j*.055;L.append(tube([(-.36,y,.075),(.36,y,.075)],.008,WD2,8,2))
        for i in range(6):L.append(box(-.2+i*.075,y,.078,.07,.085,.075,MEAT if i%3 else (PEP if i else TOM),.018,(random.uniform(-.3,.3),0,random.uniform(-.2,.2))))
    L+=[ball(.12,-.17,.05,.075,.05,.035,LEM,(0,.4,.5))]
    return L
def salad():
    random.seed(5);L=[]
    for i in range(30):
        a=random.uniform(0,6.28);r=random.uniform(0,.19);x,y,z=r*math.cos(a),r*math.sin(a),.06+random.uniform(0,.09)*(1-r*3);k=i%5;ro=(random.uniform(-1,1),random.uniform(-1,1),random.uniform(0,6))
        L.append(ball(x,y,z,.06,.045,.04,TOM,ro,16) if k in(0,1) else box(x,y,z,.1,.1,.028,CUC,.012,ro) if k==2 else ball(x,y,z+.02,.03,.03,.034,OLV,None,16) if k==3 else tube([(x-.05,y,z+.02),(x,y+.04,z+.035),(x+.05,y,z+.02)],.012,ON,8,4))
    return L+[box(0,0,.175,.2,.16,.05,FET,.012,(.08,.1,.5))]
def kef():
    random.seed(8);return [fuse([ball(math.cos(a)*r,math.sin(a)*r,.065+z,.066,.066,.056)],MEAT,.012,1,.03,.03) for a,r,z in[(0,0,.0),(1,.13,0),(2.1,.13,0),(3.2,.13,0),(4.2,.13,0),(5.3,.13,0),(.5,.06,.09),(2.6,.06,.09),(4.7,.06,.09)]]
def fries():
    random.seed(3);return [box(random.uniform(-.12,.12),random.uniform(-.12,.12),.05+i*.0035,.032,.2,.032,FRI,.006,(random.uniform(-.25,.25),0,random.uniform(0,3.1))) for i in range(34)]
def loaf(x,y,rz=.3):
    o=fuse([ball(0,0,.13,.4,.2,.16),ball(.2,0,.12,.22,.17,.13),ball(-.2,0,.12,.22,.17,.13)],BR,.02,3,.03,.12);L=[o]+[tube([(-.22+i*.15,-.1,.255),(-.17+i*.15,.0,.288),(-.12+i*.15,.1,.255)],[.012,.026,.012],CRM,8,4) for i in range(4)];return group(L,(*G(x,y)[:2],TZ),(0,0,rz))
def bottle(m='#1f5a34'):
    g=mat('gl'+m,m,.06,Transmission_Weight=.55,Coat_Weight=1);return group([lathe([(0,0),(.1,0),(.105,.02),(.105,.36),(.08,.46),(.04,.54),(.037,.68),(.045,.69),(.045,.72),(0,.72)],g),lathe([(.107,.1),(.1075,.1),(.1075,.3),(.107,.3)],mat('label','#efe3c4',.7,(12,12,12,.2))),lathe([(.0,.74),(.03,.74),(.03,.66),(0,.66)],mat('cork','#c9a06a',.8))])
def glass(x,y,wine=True):
    g=mat('glass','#ffffff',.02,Transmission_Weight=1,IOR=1.35);return group([lathe([(0,0),(.065,0),(.08,.17),(.075,.17),(.06,.012),(0,.012)],g),lathe([(0,.014),(.058,.014),(.069,.1),(0,.1)],mat('wine','#7a1020',.1,Coat_Weight=.6))],(*G(x,y)[:2],TZ))
def on(o,x,y,rz=0):o.location=(*G(x,y)[:2],TZ);o.rotation_euler=(0,0,rz);return o
def octo(x,y):
    O=mat('octo','#a8404a',.25,(16,16,16,.6),8,Coat_Weight=.6,Subsurface_Weight=.2);L=[ball(0,.05,.22,.15,.15,.17),ball(0,0,.1,.13)]
    random.seed(2)
    for i in range(8):
        a=i*.785+.2;c=random.choice((-1,1));L.append(tube([(math.cos(a)*.08,math.sin(a)*.08,.09),(math.cos(a)*.22,math.sin(a)*.22,.05),(math.cos(a+c*.35)*.36,math.sin(a+c*.35)*.36,.035),(math.cos(a+c*.8)*.4,math.sin(a+c*.8)*.4,.05)],[.06,.045,.028,.012]))
    e=[ball(s*.07,-.09,.24,.032,.03,.036,mat('eye','#f4f1ea',.12)) for s in(-1,1)]+[ball(s*.07,-.115,.24,.014,.012,.022,mat('pup','#050505',.05)) for s in(-1,1)]
    return group([fuse(L,O,.014,3)]+e,(*G(x,y)[:2],TZ))
T=[(2.1,4.6),(6.9,4.6),(4.7,7.6),(7.1,11.2)]
for i,(x,y) in enumerate(T):table(x,y,i+3)
on(plate(salad),1.75,4.5);on(plate(souv),2.5,4.72,.4);on(bottle(),2.12,4.12)
on(plate(kef),6.6,4.5);octo(7.25,4.62);glass(6.95,4.1)
on(plate(fries),4.35,7.45);loaf(5.1,7.66);glass(4.72,7.1)
on(plate(salad),6.75,11.05);on(bottle('#7a1a12'),7.3,10.75);on(plate(souv),7.45,11.3,-.4)
# καρέκλες με ψάθα
ST=mat('straw','#d6ab5a',.8,(3,40,40,1.0),7)
def chair(x,y,rz):
    L=[]
    for a in(-1,1):
        L+=[tube([(a*.24,-.22,0),(a*.24,-.22,.56)],.032,WD2,10,2),tube([(a*.24,.22,0),(a*.24,.24,.58),(a*.23,.3,1.18)],.032,WD2,10,4),tube([(a*.24,-.22,.25),(a*.24,.22,.25)],.02,WD2,8,2)]
    L+=[tube([(-.24,-.22,.32),(.24,-.22,.32)],.02,WD2,8,2),box(0,0,.57,.54,.5,.06,ST,.025)]+[box(0,.265+i*.018,.78+i*.16,.46,.03,.07,WD2,.012,(-.12,0,0)) for i in range(3)]
    return group(L,G(x,y),(0,0,rz))
chair(3.35,10.1,.5);chair(.75,12.6,-.9);chair(8.2,7.3,2.5)
# άνθρωποι
person(3.9,11.9,14,'#cf9468',('cap','#17100d'),('stripe','#1f4f94'),'#27374f',dict(mo=1,open=0),((-.5,-.16,.86),(.52,-.3,1.5)),lambda:group([plate(kef,.27)],rot=(-.25,.1,0)),1.2,'hero')
person(1.5,7.7,28,'#e0b08c',('bun','#b9b4ae'),('shirt','#7d5a78'),'#3a3440',dict(glass=1,lip=1,open=1),((-.5,-.12,.9),(.5,-.24,1.72)),lambda:group([plate(None,.27)],rot=(-.5,.2,0)),1.08,'gran')
person(7.55,8.0,-24,'#c78a5c',('short','#3a2416'),('vest','#e9e3d4','#3b4a3a',1.12),'#4a3a2c',dict(be=1,mo=1,open=1),((-.52,-.2,1.0),(.46,-.1,1.86)),lambda:group([bottle()],rot=(.5,.35,0)),1.22,'beard')
person(4.45,4.9,4,'#d9a67c',('curly','#5a2412'),('dress','#b3261e','#1d1512'),'#d9a67c',dict(lip=1,open=1,ear=1),((-.55,-.25,1.05),(.56,-.3,1.4)),lambda:group([plate(fries,.27)],rot=(-.2,.1,0)),1.13,'red')
# πιάτο στον αέρα και σπασμένα
p=plate();p.location=G(5.75,9.55,1.5);p.rotation_euler=(.55,.35,0)
random.seed(4)
for i in range(26):
    a=random.uniform(0,6.28);r=random.uniform(.05,.75)**1;s=random.uniform(.05,.13);bm=bmesh.new();k=random.choice((3,4,5));vs=[bm.verts.new((math.cos(q*6.283/k+random.uniform(-.3,.3))*s,math.sin(q*6.283/k+random.uniform(-.3,.3))*s,0)) for q in range(k)];bm.faces.new(vs);me=bpy.data.meshes.new('sh');bm.to_mesh(me);bm.free();o=add(me,'sh',POR,False);o.location=G(2.4+r*math.cos(a),10.3+r*math.sin(a)*.8,.03+random.uniform(0,.05));o.rotation_euler=(random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,6));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.025
# φως
def area(l,t,e,c,sz):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.color=c;d.size=sz;o=bpy.data.objects.new('a',d);col.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-6,-4,9),(0,-10,0),1500,(1,.86,.66),1.3);area((7,-18,9),(0,-9,0),260,(.72,.84,1),6);area((0,-3,6.5),(0,-3.5,0),170,(1,.72,.42),3)
sun=bpy.data.lights.new('s','SUN');sun.energy=2.6;sun.angle=.03;sun.color=(1,.8,.56);o=bpy.data.objects.new('s',sun);col.objects.link(o);o.rotation_euler=(math.radians(38),math.radians(-28),0)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.7,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.26
cam=bpy.data.cameras.new('c');cam.type='ORTHO';W=9.0;asp=RY/RX;cam.ortho_scale=W*max(1,asp);o=bpy.data.objects.new('c',cam);col.objects.link(o);sc.camera=o
cy=(-1.0*0+ (W*asp)/2-1.15);tgt=Vector((0,-cy/SI,0));d=Vector((0,-CO,SI));o.location=tgt+d*30;o.rotation_euler=(math.radians(90)-TH,0,0)
sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.03;sc.cycles.max_bounces=6;sc.cycles.caustics_reflective=sc.cycles.caustics_refractive=False;sc.render.resolution_x=RX;sc.render.resolution_y=RY;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;sc.render.filepath=OUT;bpy.ops.render.render(write_still=True)
