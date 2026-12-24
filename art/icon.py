# In art/: python3 bill.py, then python3 icon.py 1300 110 out.png   (pip: bpy, cairocffi)
import bpy,math,sys,random
from mathutils import Matrix,Vector,noise,Quaternion
plate='plate' in sys.argv; RES=int(sys.argv[1]); SMP=int(sys.argv[2]); OUT=sys.argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
def mat(n,c,r=.5,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m,b
def bump(m,b,scale,st,dist,det=4):
    nt=m.node_tree;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=det;u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=dist
    t=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(t.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal']);return n
# --- χέρι (μοντέλο MIT, WebXR input profiles)
bpy.ops.import_scene.gltf(filepath='hand.glb')
arm=bpy.data.objects['Armature'];hand=bpy.data.objects['r_handMeshNode'];ico=bpy.data.objects.get('Icosphere')
if ico:bpy.data.objects.remove(ico)
def bend(name,axis,deg):
    pb=arm.pose.bones[name];h=pb.head.copy();pb.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-h)@pb.matrix;bpy.context.view_layer.update()
# λύγισμα γύρω από τον άξονα Y, προς την παλάμη (-X)
CUR={'index':(16,34,26),'middle':(20,38,28),'ring':(24,40,28),'pinky':(26,40,26)}
SPR={'index':8,'middle':1,'ring':-6,'pinky':-14}
Yax=Vector((0,1,0))
for f,(a,b_,c) in CUR.items():
    bend(f+'-finger-phalanx-proximal',Vector((1,0,0)),SPR[f])
    bend(f+'-finger-phalanx-proximal',Yax,a);bend(f+'-finger-phalanx-intermediate',Yax,b_);bend(f+'-finger-phalanx-distal',Yax,c)
bend('thumb-metacarpal',Vector((1,0,0)),14);bend('thumb-phalanx-proximal',Yax,8)
# στρέφω: παλάμη κάτω, δάχτυλα πάνω αριστερά
B=Matrix(((0,-1,0,0),(0,0,-1,0),(1,0,0,0),(0,0,0,1)))
ROT=math.radians(52);S=11
M=Matrix.Translation((1.22,-.86,.36))@Matrix.Rotation(ROT,4,'Z')@Matrix.Rotation(math.radians(-9),4,'X')@Matrix.Scale(S,4)@B
arm.matrix_world=M@arm.matrix_world;bpy.context.view_layer.update()
sub=hand.modifiers.new('s','SUBSURF');sub.levels=2;sub.render_levels=2
for q in hand.data.polygons:q.use_smooth=True
skin,b=mat('skin',(.66,.36,.235),.46,Subsurface_Weight=.22,Subsurface_Scale=.09,Specular_IOR_Level=.42);b.inputs['Subsurface Radius'].default_value=(1,.35,.2)
nt=skin.node_tree;n1=nt.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=26;n1.inputs['Detail'].default_value=5;rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.35;rp.color_ramp.elements[0].color=(.40,.17,.095,1);rp.color_ramp.elements[1].position=.68;rp.color_ramp.elements[1].color=(.60,.30,.18,1)
tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n1.inputs['Vector']);nt.links.new(n1.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
vo=nt.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=520;vo.feature='DISTANCE_TO_EDGE';bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.22;bu.inputs['Distance'].default_value=.012;nt.links.new(tc.outputs['Object'],vo.inputs['Vector']);nt.links.new(vo.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
hand.data.materials.clear();hand.data.materials.append(skin)
dg=bpy.context.evaluated_depsgraph_get()
def jp(n):return arm.matrix_world@arm.pose.bones[n].head
nail,_=mat('nail',(.60,.29,.215),.3,Subsurface_Weight=.2,Subsurface_Scale=.05,Coat_Weight=.15)
from mathutils.bvhtree import BVHTree
ev=hand.evaluated_get(dg);me=ev.to_mesh();vw=[hand.matrix_world@v.co for v in me.vertices];bvh=BVHTree.FromPolygons(vw,[p.vertices[:] for p in me.polygons])
low=min(v.z for v in vw);print('χέρι z',low,max(v.z for v in vw))
for f in ['index-finger','middle-finger','ring-finger','pinky-finger','thumb']:
    a=jp(f+'-phalanx-distal');t=jp(f+'-tip');d=(t-a).normalized();pr=jp(f+('-phalanx-intermediate' if f!='thumb' else '-phalanx-proximal'))
    side=(a-pr).cross(d);up=Vector((0,0,1));nrm=(up-d*up.dot(d)).normalized()
    if f=='thumb':nrm=(nrm*.75+Vector((-.5,.35,0))).normalized();nrm=(nrm-d*nrm.dot(d)).normalized()
    p=a.lerp(t,1.0);h=bvh.ray_cast(p+nrm*.6,-nrm)
    if h[0] is None:continue
    N=(h[1]*.6+nrm*.4).normalized();X=(d-N*d.dot(N)).normalized();Yv=N.cross(X)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16);o=bpy.context.object;w=.066 if 'pinky' not in f else .052
    if f=='thumb':w=.08
    o.matrix_world=Matrix.Translation(h[0]-N*.012)@Matrix((X,Yv,N)).transposed().to_4x4()@Matrix.Diagonal((w*1.35,w*.95,.026,1));bpy.ops.object.shade_smooth();o.data.materials.append(nail)
# --- χαρτί
random.seed(11);PW,PH=2.35,3.3;NX,NY=230,320;grip=Vector((.34,.10));lines=[]
for i in range(17):
    a=random.uniform(0,math.pi);p=Vector((random.uniform(-1.1,1.1),random.uniform(-1.6,1.6)));lines.append((p,Vector((math.cos(a),math.sin(a))),random.uniform(-.05,.05),random.uniform(.35,1)))
def hgt(x,y):
    v=Vector((x,y));z=0
    for p,n,a,w in lines:
        q=(v-p).dot(n);z+=a*max(0,1-abs(q)/w)
    r=v-grip;R=r.length;th=math.atan2(r.y,r.x);k=math.exp(-((R-.75)/.62)**2);tri=lambda u:abs((u%1)*2-1)
    z+=.26*k*(tri(th/math.tau*9+.35*noise.noise((x*1.3,y*1.3,0)))-.5)
    z+=.05*noise.noise((x*2.2,y*2.2,3));z+=.10*max(0,abs(x)/1.17-.55)**1.5*(1 if y>0 else .5)+.55*max(0,(y-.9)/1.0)**2.2+.16*max(0,(-y-1.0))**1.6
    return z*(1-.75*math.exp(-(R/.42)**2))
vs=[];uv=[];fs=[]
for j in range(NY+1):
    for i in range(NX+1):
        u,w=i/NX,j/NY;x=(u-.5)*PW;y=(w-.5)*PH
        if j==0:pass
        z=hgt(x,y);R=(Vector((x,y))-grip);pull=.10*math.exp(-(R.length/.9)**2)
        cut=.075*abs(((u*13)%1)*2-1) if j<6 else 0
        vs.append((x-R.x*pull,y-R.y*pull+cut*(1-j/6),z));uv.append((u,w))
for j in range(NY):
    for i in range(NX):
        a=j*(NX+1)+i;fs.append((a,a+1,a+NX+2,a+NX+1))
me=bpy.data.meshes.new('p');me.from_pydata(vs,[],fs);ul=me.uv_layers.new()
for l in me.loops:ul.data[l.index].uv=uv[l.vertex_index]
pa=bpy.data.objects.new('paper',me);col.objects.link(pa);pm,b=mat('paper',(1,1,1),.72,Subsurface_Weight=.0);im=pm.node_tree.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(bpy.path.abspath('//')+'bill.png' if False else __import__('os').path.abspath('bill.png'));pm.node_tree.links.new(im.outputs[0],b.inputs['Base Color']);bump(pm,b,55,.12,.02);me.materials.append(pm)
for q in me.polygons:q.use_smooth=True
so=pa.modifiers.new('t','SOLIDIFY');so.thickness=.012
pa.matrix_world=Matrix.Translation((-.16,.14,.02))@Matrix.Rotation(math.radians(9),4,'Z')
# --- μανίκι
W0=jp('wrist');fwd=(jp('middle-finger-phalanx-proximal')-W0);back=-Vector((fwd.x,fwd.y,0)).normalized()
cloth,b=mat('cloth',(.93,.93,.95),.85,Sheen_Weight=.3);nt=cloth.node_tree
def sleeve(l0,l1,r0,r1,m,seed,thick=.05,rings=60,flat=.8):
    vs=[];fs=[];SG=120;ax=back;sd=Vector((-ax.y,ax.x,0));up=Vector((0,0,1))
    for j in range(rings+1):
        t=j/rings;L=l0+(l1-l0)*t;r=r0+(r1-r0)*t
        for i in range(SG):
            a=i/SG*math.tau;q=r*(1+.10*noise.noise((math.cos(a)*1.6+seed,math.sin(a)*1.6,L*2.6))+.045*math.sin(L*17+2*noise.noise((math.cos(a)*2,math.sin(a)*2,seed))*3))
            vs.append(W0+ax*L+sd*math.cos(a)*q+up*(math.sin(a)*q*flat-.02))
    for j in range(rings):
        for i in range(SG):
            k=(i+1)%SG;fs.append((j*SG+i,j*SG+k,(j+1)*SG+k,(j+1)*SG+i))
    me=bpy.data.meshes.new('s');me.from_pydata(vs,[],fs);o=bpy.data.objects.new('s',me);col.objects.link(o);me.materials.append(m)
    for q in me.polygons:q.use_smooth=True
    x=o.modifiers.new('t','SOLIDIFY');x.thickness=thick;x.offset=1;x=o.modifiers.new('b','BEVEL');x.width=.018;x.segments=3;x.limit_method='ANGLE';return o
bump(cloth,b,260,.25,.01)
blue,b2=mat('blue',(.012,.10,.42),.8,Sheen_Weight=.3);bump(blue,b2,260,.25,.01)
sleeve(.10,.34,.39,.41,blue,1.0,.06,24);sleeve(.30,.86,.42,.47,cloth,4.0,.05)
# --- σπασμένο πιάτο
if plate:
    por,b=mat('por',(.93,.94,.96),.12,Coat_Weight=.6);nt=por.node_tree;t=nt.nodes.new('ShaderNodeTexCoord');ln=nt.nodes.new('ShaderNodeVectorMath');ln.operation='LENGTH';rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.interpolation='CONSTANT';e=rp.color_ramp.elements;e[0].color=(.93,.94,.96,1);e[1].position=.80;e[1].color=(.012,.10,.45,1)
    for p_,c_ in[(.87,(.93,.94,.96,1)),(.905,(.012,.10,.45,1)),(.925,(.93,.94,.96,1))]:
        q=e.new(p_);q.color=c_
    at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='rad';nt.links.new(at.outputs['Fac'],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    RP=2.02;random.seed(5);cuts=[.25,1.15,2.05,2.95,3.75,4.75,5.6]
    pr=lambda q:.30*max(0,(q-.62)/.38)**1.4
    jag=[[random.uniform(-.09,.09) for _ in range(9)] for _ in cuts]
    def ca(k,q):
        k2=k%len(cuts);u=q*8;i=min(7,int(u));f=u-i;return cuts[k2]+(math.tau if k>=len(cuts) else 0)+(jag[k2][i]*(1-f)+jag[k2][i+1]*f)*(1 if q>.05 else 0)
    for k in range(len(cuts)):
        vs=[];fs=[];rad=[];NR,NA=40,40
        for i in range(NR+1):
            q=.02+.98*i/NR
            for j in range(NA+1):
                a=ca(k,q)*(1-j/NA)+ca(k+1,q)*j/NA;vs.append((q*RP*math.cos(a),q*RP*math.sin(a),pr(q)));rad.append(q)
        for i in range(NR):
            for j in range(NA):
                a=i*(NA+1)+j;fs.append((a,a+NA+1,a+NA+2,a+1))
        me=bpy.data.meshes.new('pl');me.from_pydata(vs,[],fs);A=me.attributes.new('rad','FLOAT','POINT')
        for i,v in enumerate(rad):A.data[i].value=v
        o=bpy.data.objects.new('pl',me);col.objects.link(o);me.materials.append(por)
        for q in me.polygons:q.use_smooth=True
        x=o.modifiers.new('t','SOLIDIFY');x.thickness=.075;x=o.modifiers.new('b','BEVEL');x.width=.012;x.segments=2;x.limit_method='ANGLE'
        m=(ca(k,.6)+ca(k+1,.6))/2;o.location=(.06*math.cos(m)+.05,.06*math.sin(m)-.02,-.42+random.uniform(-.03,.03));o.rotation_euler=(random.uniform(-.05,.05),random.uniform(-.05,.05),random.uniform(-.03,.03))
# --- φώτα, κάμερα
def area(l,e,sz,c):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=sz;d.color=c;o=bpy.data.objects.new('a',d);col.objects.link(o);o.location=l;o.rotation_euler=(-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-3.5,3.5,4.6),640,1.1,(1,.95,.87));area((4.5,1.5,3.5),130,3,(.8,.88,1));area((0,-5,3.5),110,3,(1,.9,.85))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);col.objects.link(cam);cam.location=(.44,-2.6,9.2);cam.rotation_euler=(Vector((.44,-.16,.1))-cam.location).to_track_quat('-Z','Y').to_euler();cd.lens=62;cd.sensor_width=36;sc.camera=cam
sc.render.engine='CYCLES';sc.cycles.samples=SMP;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=sc.render.resolution_y=RES;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.12
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.filepath=__import__('os').path.abspath(OUT);bpy.ops.render.render(write_still=True)
