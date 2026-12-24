import sys;sys.path.insert(0,'/home/claude/real')
from folk import *
X=sys.argv[1]=='xmas';PXR=int(sys.argv[2]);SM=int(sys.argv[3]);OUT=sys.argv[4]
SRC=open('/home/claude/real/scene.py').read()
def part(a,b):
    i=SRC.index(a);return SRC[i:SRC.index(b,i)]
G=lambda x,y,z=0:(x-4.5,-y/SI,z)
def link(nt,a,b):nt.links.new(a,b)
exec(part('def tiles():','WY=-1.6').replace('=.28;rr','=.5;rr').replace('=.62;link(nt,n','=.8;link(nt,n'));s=part('WY=-1.6','# τραπέζι').replace("o=box(0,-10,-.05,14,24,.1,tiles(),0)","o=box(0,-13,-.05,14,34,.1,tiles(),0)").replace('box(0,WY+.25,3,14,.5,7,PL,0)','box(0,WY+.25,6,14,.5,14,PL,0)')
if X:s=s.replace('#0f5f96','#101c3c').replace('#ffd9a0','#2b3f70').replace('#3f9cc4','#1a2c58').replace('#ffc27a','#31497e')
s=s.replace('range(14)','range(16)').replace("Emission Strength'].default_value=9","Emission Strength'].default_value=12");exec(s)
# ψηλά: ράφι με μπουκάλια, δοκάρια
box(0,WY-.18,4.55,8.4,.34,.07,WD2,.012)
random.seed(12);x=-4.0
while x<4.1:
    k=random.choice((0,0,1,2));c=random.choice(('#1f4a2c','#6a2414','#b08a30','#8fb4bf','#2a4a6a'))
    if k<2:
        g=mat('g'+c,c,.08,Transmission_Weight=.35,Coat_Weight=1);o=lathe([(0,0),(.1,0),(.105,.02),(.105,.34),(.08,.44),(.04,.52),(.037,.66),(.045,.68),(0,.7)],g);q=lathe([(.107,.09),(.1075,.09),(.1075,.26),(.107,.26)],mat('label','#efe3c4',.7,(12,12,12,.2)));q.location=o.location=(x,WY-.18,4.585);x+=.27
    else:
        o=lathe([(0,0),(.13,0),(.19,.14),(.17,.3),(.11,.38),(.13,.44),(.11,.44),(.09,.38),(0,.36)],mat('jug%s'%c[1:3],random.choice(('#b5582f','#d9c9a4','#1f5a9c')),.4,(9,9,9,.4),5));o.location=(x,WY-.18,4.585);x+=.44
for i in range(5):box(-4.4+i*2.2,WY-.6,6.6,.34,1.5,.4,WD,.03)
box(0,WY-.15,6.3,12,.3,.3,WD,.03)
# μαυροπίνακας και κάδρο δίπλα στην πόρτα
box(-1.35,WY-.05,2.05,.72,.06,.95,WD2,.012);box(-1.35,WY-.085,2.05,.6,.02,.82,mat('bb','#1d2723',.7),.004);CH=mat('chalk','#d9d9d0',.9)
random.seed(9)
for i in range(6):box(-1.38+random.uniform(-.02,.02),WY-.1,2.36-i*.12,.32+random.uniform(-.08,.08),.006,.022,CH,0);box(-1.13,WY-.1,2.36-i*.12,.06,.006,.022,CH,0)
box(1.35,WY-.05,2.15,.7,.06,.6,mat('gd','#a87a30',.35,Metallic=.6),.02);box(1.35,WY-.085,2.15,.56,.02,.46,mat('seap','#4f93b8',.6,(5,5,14,.9),5),.004);box(1.35,WY-.1,2.07,.2,.01,.05,CH,0);
if X:
    SN=mat('snow','#f2f5fa',.7,(8,8,8,.7),0,Subsurface_Weight=.3);FG=mat('fir','#27602f',.6)
    for w_ in(-2.9,2.9):
        L=[ball(w_+x,WY-.17,1.58+abs(noise.noise(Vector((x*3,w_,0))))*.05,.17,.13,.07) for x in[-.72+i*.12 for i in range(13)]];fuse(L,SN,.02,4)
        for i in range(22):random.seed(i+int(w_*10));ball(w_+random.uniform(-.55,.55),WY-.03,2.35+random.uniform(-.66,.7),.018,.006,.018,mat('fl','#ffffff',.9),None,8)
    # γιρλάντα από έλατο
    bm=bmesh.new();random.seed(3)
    f2=lambda x:1.62-.4*abs(math.sin((x+4.5)*math.pi/3))
    for i in range(6500):
        x=random.uniform(-5.4,5.4)
        if abs(x)<.84:continue
        c=Vector((x,WY-.18,f2(x)-.42));d=Vector((random.gauss(0,1),random.gauss(-.3,1),random.gauss(0,1))).normalized();q=c+d*random.uniform(.12,.2);p=c+d*.02;u=d.orthogonal().normalized()*.012;v=d.cross(u);A=[bm.verts.new(p+u),bm.verts.new(p-u*.5+v*.87),bm.verts.new(p-u*.5-v*.87)];T_=bm.verts.new(q)
        for k in range(3):bm.faces.new((A[k],A[(k+1)%3],T_))
    me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();add(me,'g',FG,False)
    for i in range(23):
        x=-5+i*.45
        if abs(x)>.95:ball(x,WY-.34,f2(x)-.45,.075,.075,.075,mat('o%d'%(i%3),('#c8261c','#e0a92c','#e6e6ea')[i%3],.1,Metallic=.6,Coat_Weight=1))
    # στεφάνι στην πόρτα
    bm=bmesh.new()
    for i in range(1800):
        a=random.uniform(0,6.283);c=Vector((math.cos(a)*.36,WY-.2,2.0+math.sin(a)*.36));d=Vector((random.gauss(0,1),random.gauss(-.3,1),random.gauss(0,1))).normalized();q=c+d*random.uniform(.1,.15);u=d.orthogonal().normalized()*.011;v=d.cross(u);A=[bm.verts.new(c+u),bm.verts.new(c-u*.5+v*.87),bm.verts.new(c-u*.5-v*.87)];T_=bm.verts.new(q)
        for k in range(3):bm.faces.new((A[k],A[(k+1)%3],T_))
    me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();add(me,'g',FG,False);RB=mat('rib','#b8201a',.4)
    for s_ in(-1,1):ball(s_*.12,WY-.34,1.66,.12,.04,.075,RB,(0,s_*.35,0))
    for i in range(7):a=.3+i*.9;ball(math.cos(a)*.36,WY-.31,2+math.sin(a)*.36,.045,.045,.045,mat('o0','#c8261c',.1))
def area(l,t,e,c,sz):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.color=c;d.size=sz;o=bpy.data.objects.new('a',d);col.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-6,-4,9),(0,-10,0),1050,(1,.86,.66),3);area((7,-18,9),(0,-9,0),380,(.72,.84,1),6);area((0,-3,6.5),(0,-3.5,0),170,(1,.72,.42),3);area((-3,-19,9),(0,-19,0),420,(1,.86,.68),5)
sun=bpy.data.lights.new('s','SUN');sun.energy=1.0 if X else 2.2;sun.angle=.03;sun.color=(1,.8,.56);o=bpy.data.objects.new('s',sun);col.objects.link(o);o.rotation_euler=(math.radians(38),math.radians(-28),0)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.7,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.26
camera(10,22.8,5,4.6,PXR,SM);sc.camera.location+=Vector((0,0,0));sc.render.film_transparent=False;sc.cycles.adaptive_threshold=.03;shot(OUT);print('ΕΤΟΙΜΟ',OUT)
