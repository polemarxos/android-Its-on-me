import sys;sys.path.insert(0,'/home/claude/real')
from folk import *
FE=sys.argv[1];X=FE=='xmas';PXR=int(sys.argv[2]);SM=int(sys.argv[3]);OUT=sys.argv[4]
SRC=open('/home/claude/real/scene.py').read()
def part(a,b):
    i=SRC.index(a);return SRC[i:SRC.index(b,i)]
G=lambda x,y,z=0:(x-4.5,-y/SI,z)
def link(nt,a,b):nt.links.new(a,b)
exec(part('def tiles():','WY=-1.6').replace('=.28;rr','=.5;rr').replace('=.62;link(nt,n','=.8;link(nt,n'));s=part('WY=-1.6','# τραπέζι').replace("o=box(0,-10,-.05,14,24,.1,tiles(),0)","o=box(0,-13,-.05,14,34,.1,tiles(),0)").replace('box(0,WY+.25,3,14,.5,7,PL,0)','box(0,WY+.25,6,14,.5,14,PL,0)')
if X or FE=='aug15':s=s.replace('#0f5f96','#101c3c').replace('#ffd9a0','#2b3f70').replace('#3f9cc4','#1a2c58').replace('#ffc27a','#31497e')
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
CO6=['#c22a1d','#e0a92c','#1f5a9c','#2f8a4a','#d9487a','#7038a0']
if FE=='tsikno':
    random.seed(4)
    for i in range(13):
        x=-4.9+i*.82;L_=random.uniform(1.3,2.6);tube([(x+.13*math.sin(k*1.25+i)*(1 if k else 0),WY-.42-.07*math.cos(k*1.25),6.1-L_*k/13*1.6) for k in range(14)],.035,mat('st%d'%(i%6),CO6[i%6],.6),6,5)
    for i in range(420):o=box(0,0,0,.13,.075,.006,mat('st%d'%(i%6),CO6[i%6],.6),0);o.location=(random.uniform(-4.5,4.5),-random.uniform(1.9,16)/SI,.012);o.rotation_euler=(random.uniform(-.12,.12),random.uniform(-.12,.12),random.uniform(0,6))
    for k,(yy,zz) in enumerate(((WY-.5,4.35),(WY-.3,1.75))):
        for i in range(30):
            x=-5.1+i*.35;z=zz-.3*abs(math.sin((x+4.5)*math.pi/2.25));
            if k and abs(x)<.95:continue
            bm=bmesh.new();v=[bm.verts.new(q) for q in((-.15,0,0),(.15,0,0),(0,-.02,-.34))];bm.faces.new(v);me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free();o=add(me,'f',mat('st%d'%(i%6),CO6[i%6],.6),False);o.location=(x,yy,z)
if FE=='aug15':
    for k,(yy,zz) in enumerate(((WY-.55,4.4),(WY-.3,1.75))):
        for i in range(30):
            x=-5.1+i*.35;z=zz-.3*abs(math.sin((x+4.5)*math.pi/2.25))
            if k and abs(x)<.95:continue
            bm=bmesh.new();v=[bm.verts.new(q) for q in((-.16,0,0),(.16,0,0),(0,-.02,-.36))];bm.faces.new(v);me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free();o=add(me,'f',cloth('bf%d'%(i%2),('#1f5a9c','#f4f1ea')[i%2]),False);o.location=(x,yy,z)
    random.seed(6)
    for i in range(6):x=-4.2+i*1.68;m_=mat('ln%d'%(i%2),('#ffd08a','#ffb36a')[i%2],.5);q=m_.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(*lin(('#ffc877','#ff9d4a')[i%2]),1);q.inputs['Emission Strength'].default_value=2.2;lathe([(.05,-.26),(.2,-.2),(.27,0),(.2,.2),(.05,.26)],m_,40,lambda a,z,r:0).location=(x,WY-1.0,3.35);tube([(x,WY-1.0,3.6),(x,WY-1.0,5.8)],.01,WR)
    for i in range(26):
        x=random.uniform(-4.4,4.4);y=-random.uniform(2.2,15)/SI;m_=mat('dz%d'%(i%2),('#f6f2e8','#e8b23a')[i%2],.6)
        for j in range(6):a=j*1.047;ball(x+math.cos(a)*.07,y+math.sin(a)*.07,.025,.05,.03,.014,m_,(0,0,a),8)
        ball(x,y,.03,.03,.03,.02,mat('dc','#c98a1c',.6),None,8)
if FE=='easter':
    WX=mat('wax','#fbf3dc',.4,Subsurface_Weight=.4);FL=mat('fl','#ffb040',.3);q=FL.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(1,.55,.15,1);q.inputs['Emission Strength'].default_value=30;RE_=mat('egg','#b8141a',.12,Coat_Weight=1);LV_=mat('dafni','#3f7a2c',.5);random.seed(2)
    for i in range(18):
        x=-4.75+i*.56
        if abs(x)<.95:continue
        h=random.uniform(.4,.62);tube([(x,WY-.16,.84),(x,WY-.16,.84+h)],.05,WX,14,2);ball(x,WY-.16,.93+h,.032,.032,.075,FL,None,12);ball(x+.27,WY-.15,.95,.085,.085,.11,RE_)
        for j in range(5):ball(x+.27+random.uniform(-.16,.16),WY-.17,.87+random.uniform(0,.05),.1,.03,.02,LV_,(0,random.uniform(-.5,.5),random.uniform(-.6,.6)),8)
def area(l,t,e,c,sz):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.color=c;d.size=sz;o=bpy.data.objects.new('a',d);col.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-6,-4,9),(0,-10,0),1050,(1,.86,.66),3);area((7,-18,9),(0,-9,0),380,(.72,.84,1),6);area((0,-3,6.5),(0,-3.5,0),170,(1,.72,.42),3);area((-3,-19,9),(0,-19,0),420,(1,.86,.68),5)
sun=bpy.data.lights.new('s','SUN');sun.energy=1.0 if X or FE=='aug15' else 2.2;sun.angle=.03;sun.color=(1,.8,.56);o=bpy.data.objects.new('s',sun);col.objects.link(o);o.rotation_euler=(math.radians(38),math.radians(-28),0)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.7,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.26
camera(10,22.8,5,4.6,PXR,SM);sc.camera.location+=Vector((0,0,0));sc.render.film_transparent=False;sc.cycles.adaptive_threshold=.03;shot(OUT);print('ΕΤΟΙΜΟ',OUT)
