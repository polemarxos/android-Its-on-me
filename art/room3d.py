import sys;sys.path.insert(0,'/home/claude/real')
K_=sys.argv[1];PXR=int(sys.argv[2]);SM=int(sys.argv[3]);OUT=sys.argv[4];sys.argv=sys.argv[:1]
from place3d import *
wipe()
def area(l,t,e,c,sz):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.color=c;d.size=sz;o=bpy.data.objects.new('a',d);col.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();o.visible_glossy=False;return o
def spot(l,t,e,c,ang,bl=.4):
    d=bpy.data.lights.new('a','SPOT');d.energy=e;d.color=c;d.spot_size=math.radians(ang);d.spot_blend=bl;d.shadow_soft_size=.3;o=bpy.data.objects.new('a',d);col.objects.link(o);o.visible_glossy=False;o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
def sun(e,c,rx=38,ry=-28,an=.03):
    s=bpy.data.lights.new('s','SUN');s.energy=e;s.angle=an;s.color=c;o=bpy.data.objects.new('s',s);col.objects.link(o);o.rotation_euler=(math.radians(rx),math.radians(ry),0)
def sky(c,e):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*c,1);w.node_tree.nodes['Background'].inputs[1].default_value=e
def at_(L,x,y,z=0,rz=0,s=1):
    g=group([o for o in L if o.parent is None],G(x,y,z),(0,0,rz));g.scale=(s,)*3;return g
def string(y0,z0,amp,n,col_='#ffd79a',e=9,yoff=-.35,per=2.25):
    WR=mat('wire','#1a1512',.6);BU=glow('bulb'+col_,col_,e);f=lambda x:z0-amp*abs(math.sin((x+4.5)*math.pi/per));Y=y0+yoff;tube([(x,Y,f(x)) for x in[-5.6+i*.25 for i in range(46)]],.014,WR,8,3)
    for i in range(n):x=-5.3+i*10.6/(n-1);tube([(x,Y,f(x)),(x,Y,f(x)-.09)],.026,WR,8,2);ball(x,Y,f(x)-.17,.06,.06,.085,BU,seg=14)
if K_=='beach':
    S_=noisy('sand','#d8b983','#efd9ab',1.3,.95,.55,3.2,.12);nt,b=nodes(S_);tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0]);old=b.inputs['Base Color'].links[0].from_socket;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=13-3.35/SI;mr.inputs[2].default_value=13-2.0/SI;nn=nt.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=.9;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=1.1;ad.inputs[2].default_value=-.55;nt.links.new(nn.outputs[0],ad.inputs[0]);nt.links.new(tc.outputs['Object'],nn.inputs['Vector']);a2=nt.nodes.new('ShaderNodeMath');nt.links.new(sp.outputs[1],a2.inputs[0]);nt.links.new(ad.outputs[0],a2.inputs[1]);nt.links.new(a2.outputs[0],mr.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';nt.links.new(mr.outputs[0],mx.inputs[0]);nt.links.new(old,mx.inputs[6]);mx.inputs[7].default_value=(*lin('#a98556'),1);nt.links.new(mx.outputs[2],b.inputs['Base Color']);ground(S_)
    # θάλασσα: ρηχά στην ακτή, βαθαίνει προς τα πάνω
    nx,ny=150,130;x0,x1=-7,7;y0,y1=-1.95/SI,9;V=[];F=[]
    for j in range(ny+1):
        for i in range(nx+1):
            x=x0+(x1-x0)*i/nx;y=y0+(y1-y0)*j/ny;e=.13*math.sin(x*1.5)+.1*math.sin(x*3.7+1);t=min(1,(y-y0)/1.2);yy=y+e*(1-t);V.append((x,yy,.12*t+.045+.035*noise.noise(Vector((x*.9,yy*1.7,0)))+.02*noise.noise(Vector((x*3,yy*5,2)))))
    for j in range(ny):
        for i in range(nx):q=j*(nx+1)+i;F.append((q,q+1,q+nx+2,q+nx+1))
    W_=mat('sea','#1c86a8',.12,Coat_Weight=.6);nt,b=nodes(W_);tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=y0;mr.inputs[2].default_value=y0+6.5;N=nt.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=.8;N.inputs['Detail'].default_value=5;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=2.4;ad.inputs[2].default_value=-1.2;a2=nt.nodes.new('ShaderNodeMath');nt.links.new(tc.outputs['Object'],sp.inputs[0]);nt.links.new(tc.outputs['Object'],N.inputs['Vector']);nt.links.new(N.outputs[0],ad.inputs[0]);nt.links.new(sp.outputs[1],a2.inputs[0]);nt.links.new(ad.outputs[0],a2.inputs[1]);nt.links.new(a2.outputs[0],mr.inputs[0]);rp=nt.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=0;e[0].color=(*lin('#8ed3c6'),1);e[1].position=1;e[1].color=(*lin('#0c4f86'),1)
    for p,c in((.16,'#3fb4b8'),(.45,'#1b86ab')):q=e.new(p);q.color=(*lin(c),1)
    nt.links.new(mr.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color']);M=nt.nodes.new('ShaderNodeTexNoise');M.inputs['Scale'].default_value=3.5;M.inputs['Detail'].default_value=6;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.6,1.6,1);nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],M.inputs['Vector']);u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.08;nt.links.new(M.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal']);o=mesh(V,F,W_);o.data.polygons.foreach_set('use_smooth',[True]*len(F))
    # αφρός
    FO=mat('foam','#ffffff',.7);random.seed(5)
    for k,(yb,n,sz) in enumerate(((1.93,520,.05),(1.55,170,.035),(1.1,90,.03))):
        for i in range(n):x=random.uniform(-6,6);y=-yb/SI+.13*math.sin(x*1.5)+.1*math.sin(x*3.7+1)+random.gauss(0,.035 if k==0 else .05);ball(x,y,.045,sz*random.uniform(.6,2.2),sz*random.uniform(.5,1),.014,FO,None,8)
    # βάρκα
    H=[];nb=16;BW=mat('bw','#f1ece0',.4,Coat_Weight=.3);V=[];F=[]
    for i in range(nb+1):
        t=i/nb;x=-1.25+2.5*t;w=.48*(math.sin(math.pi*min(1,t*.93+.05)))**.6;h=.42+.16*(2*t-1)**2
        for a,(k,z) in enumerate(((1,h),(.86,.18),(.3,.02),(-.3,.02),(-.86,.18),(-1,h))):V.append((x,k*w,z))
    for i in range(nb):
        for a in range(5):q=i*6+a;F.append((q,q+1,q+7,q+6))
    h=mesh(V,F,BW);h.data.polygons.foreach_set('use_smooth',[True]*len(F));q=h.modifiers.new('s','SOLIDIFY');q.thickness=.045;L=[h]+[tube([(-1.25+2.5*t,s*.48*(math.sin(math.pi*min(1,t*.93+.05)))**.6,.42+.16*(2*t-1)**2) for t in[i/12 for i in range(13)]],.035,mat('blue','#1f5a9c',.5)) for s in(-1,1)]+[box(x,0,.33,.22,.86,.045,WD2,.01) for x in(-.5,.15,.75)]+[tube([(-.7,.62,.5),(.6,.75,.42)],.022,WD),tube([(1.2,0,.55),(1.8,-.2,.1),(2.4,-.9,.05)],.013,mat('rope','#cbb487',.9))]
    at_(L,2.35,.28,.0,.28,1.0)
    # προβλήτα, βράχια
    for i in range(16):box(3.35,-1.2/SI+.32*i-.4,.3,1.25,.28,.07,WD2 if i%3 else WD,.012,(0,0,random.uniform(-.03,.03)))
    for i in range(5):
        for s in(-1,1):tube([(3.35+s*.6,-1.2/SI+1.1*i-.3,-.2),(3.35+s*.6,-1.2/SI+1.1*i-.3,.62)],.07,WD)
    RK=noisy('rock','#8a7c6c','#b5a794',2.5,.9,.9,5,.09)
    for x,y,s in((-.2,1.35,.62),(.25,1.0,.4),(-.35,.55,.55),(9.2,2.1,.5),(9.35,1.5,.6)):fuse([ball(x-4.5+random.uniform(-.2,.2)*s*2,-y/SI+random.uniform(-.2,.2)*s*2,.1,s*random.uniform(.5,.8),s*random.uniform(.5,.7),s*.6) for _ in range(4)],RK,.035,2,.06,.2)
    # στην άμμο: κοχύλια, αστερίας, πετσέτες, βότσαλα
    for x,y,c in((.6,12.9,'#f0a58c'),(8.3,8.2,'#f3cdb8'),(3.6,13.6,'#f6ddcc'),(5.9,3.0,'#f0a58c')):
        L=[ball(math.cos(a)*.08,math.sin(a)*.08,.03,.05,.12,.035,mat('sh'+c,c,.4),(0,0,a-1.57),10) for a in[.4+i*.39 for i in range(7)]];at_(L,x,y,.02,random.uniform(0,6),1.15)
    SF=noisy('star','#d8682e','#ef9250',9,.8,.9,30);at_([fuse([tube([(0,0,.03),(math.cos(a)*.27,math.sin(a)*.27,.015)],[.075,.02]) for a in[i*1.257 for i in range(5)]],SF,.012,2)],8.25,12.7)
    for x,y,rz,a,b_ in((-.05,9.6,.12,'#f3efe4','#d8482e'),(9.1,5.2,-.1,'#f3efe4','#1f7f9c')):
        for i in range(9):box(x-4.5+math.cos(rz+1.57)*(-1.0+i*.25),-y/SI+math.sin(rz+1.57)*(-1.0+i*.25),.025,1.0,.25,.03,cloth('tw'+(a if i%2 else b_),a if i%2 else b_),.004,(0,0,rz))
    for i in range(150):ball(random.uniform(-5,5),-random.uniform(2.6,17)/SI,.015,random.uniform(.015,.045),random.uniform(.015,.04),.02,mat('pb%d'%(i%3),('#a08f78','#e8dcc4','#7d6d5a')[i%3],.7),None,8)
    area((-6,-4,9),(0,-10,0),700,(1,.93,.8),3);area((7,-18,9),(0,-9,0),300,(.8,.9,1),6);sun(4.2,(1,.93,.78));sky((.55,.75,1),.55)
if K_ in('village',):
    m=mat('cob','#b5a68e',.85);nt,b=nodes(m);tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.1,2.4,0);v1=nt.nodes.new('ShaderNodeTexVoronoi');v1.feature='DISTANCE_TO_EDGE';v2=nt.nodes.new('ShaderNodeTexVoronoi')
    for v in(v1,v2):v.inputs['Scale'].default_value=1;v.inputs['Randomness'].default_value=.62;nt.links.new(mp.outputs[0],v.inputs['Vector'])
    nt.links.new(tc.outputs['Object'],mp.inputs[0]);sp=nt.nodes.new('ShaderNodeSeparateColor');nt.links.new(v2.outputs['Color'],sp.inputs[0]);rp=nt.nodes.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].color=(*lin('#a99a82'),1);e[1].color=(*lin('#cfc2aa'),1);q=e.new(.5);q.color=(*lin('#b9a88c'),1);nt.links.new(sp.outputs[0],rp.inputs[0]);N=nt.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=5;N.inputs['Detail'].default_value=8;nt.links.new(tc.outputs['Object'],N.inputs['Vector']);mm=nt.nodes.new('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='OVERLAY';mm.inputs[0].default_value=.55;nt.links.new(rp.outputs[0],mm.inputs[6]);nt.links.new(N.outputs[0],mm.inputs[7]);r2=nt.nodes.new('ShaderNodeMapRange');r2.inputs[1].default_value=.02;r2.inputs[2].default_value=.085;nt.links.new(v1.outputs[0],r2.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*lin('#6f6250'),1);nt.links.new(r2.outputs[0],mx.inputs[0]);nt.links.new(mm.outputs[2],mx.inputs[7]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);r3=nt.nodes.new('ShaderNodeMapRange');r3.interpolation_type='SMOOTHSTEP';r3.inputs[1].default_value=0;r3.inputs[2].default_value=.2;nt.links.new(v1.outputs[0],r3.inputs[0]);u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.8;u.inputs['Distance'].default_value=.09;nt.links.new(r3.outputs[0],u.inputs['Height']);u2=nt.nodes.new('ShaderNodeBump');u2.inputs['Strength'].default_value=.3;u2.inputs['Distance'].default_value=.02;nt.links.new(N.outputs[0],u2.inputs['Height']);nt.links.new(u.outputs[0],u2.inputs['Normal']);nt.links.new(u2.outputs[0],b.inputs['Normal']);ground(m)
    PL=mat('plaster','#f3ecdc',.9,(3,3,3,.5),1.4);YE=mat('ye','#e3b878',.9,(3,3,3,.5),1.4);BL=mat('blue','#1f5a9c',.5,(2,2,18,.35),3);GN=mat('grn','#3c6b48',.5,(2,2,18,.35),3);ST=noisy('stn','#a8987e','#cdbf a4'.replace(' ',''),2.2,.9,.8,5,.05);TI=mat('tile','#b8562f',.75,(6,6,6,.6),3)
    def win(x,z,c,w=.62,h=.85):
        box(x,WY-.01,z,w,.05,h,mat('gls','#26384a',.1,Coat_Weight=1),0)
        for d in(-1,0,1):box(x+d*w/2,WY-.04,z,.05,.07,h+.05,mat('fr','#f2eee2',.45),.008)
        for d in(-1,0,1):box(x,WY-.04,z+d*h/2,w+.05,.07,.05,mat('fr','#f2eee2',.45),.008)
        for s in(-1,1):
            box(x+s*(w*.78),WY-.05,z,w*.5,.06,h+.04,c,.01)
            for i in range(7):box(x+s*(w*.78),WY-.085,z-h*.42+i*h*.14,w*.4,.04,.07,c,.006,(math.radians(28),0,0))
        box(x,WY-.1,z-h/2-.05,w+.24,.2,.06,ST,.01)
    def door(x,w,h,c):
        box(x,WY-.05,h/2,w,.1,h,c,.02)
        for s in(-1,1):
            for z in(.28,.7):box(x+s*w*.24,WY-.11,h*z,w*.34,.04,h*.34,c,.015)
        ball(x+w*.36,WY-.15,h*.48,.045,.045,.045,mat('brass','#b98a3a',.25,Metallic=1));box(x,WY-.2,.05,w+.35,.5,.1,ST,.02)
    def roof(x,w,h,d=2.6):
        n=int(w/.2);g=[box(0,d/2,0,w+.3,d,.08,TI,0)]+[tube([(-w/2-.1+(i+.5)*(w+.2)/n,-.12,.07),(-w/2-.1+(i+.5)*(w+.2)/n,d,.07)],.085,TI,10,2) for i in range(n)];group(g,(x,WY-.12,h),(math.radians(30),0,0))
    def house(x,w,h,c,dc,dx,wins):
        box(x,WY+1.5,h/2,w,3,h,c,.02);box(x,WY-.02,.22,w+.02,.06,.44,ST,.01);roof(x,w,h);door(x+dx,.78,1.75,dc)
        for wx,wz in wins:win(x+wx,wz,dc)
    house(-3.95,3.3,3.0,PL,BL,.62,[(-.75,1.35),(-.75,2.35),(.62,2.45)]);house(3.95,3.3,3.25,YE,GN,-.62,[(.75,1.35),(.75,2.5),(-.62,2.55)])
    # εκκλησία
    box(0,WY+1.6,1.85,3.0,3.2,3.7,PL,.03);box(0,WY-.03,.2,3.06,.08,.4,ST,.01)
    for s in(-1,1):box(s*1.42,WY-.06,1.9,.22,.14,3.8,PL,.02);win(s*.98,1.75,BL,.42,.8)
    door(0,1.0,1.9,WD);tube([(-.62,WY-.08,0),(-.62,WY-.08,1.75),(-.44,WY-.08,2.12),(0,WY-.08,2.26),(.44,WY-.08,2.12),(.62,WY-.08,1.75),(.62,WY-.08,0)],.07,ST);tor=ball(0,WY-.03,2.85,.3,.05,.3,mat('gls','#26384a',.1,Coat_Weight=1));torus(.32,.05,(0,WY-.08,2.85),(math.pi/2,0,0),ST);[box(0,WY-.09,2.85,.6 if k else .04,.04,.04 if k else .6,ST,0) for k in(0,1)]
    lathe([(1.0,0),(1.0,.7),(1.12,.72),(1.12,.84),(1.0,.86),(.97,1.1),(.86,1.4),(.66,1.66),(.38,1.84),(0,1.92)],BL,64).location=(0,WY+1.3,3.7);box(0,WY+1.3,5.95,.07,.07,.7,mat('gld','#e0b04a',.3,Metallic=.7),.01);box(0,WY+1.3,6.05,.42,.07,.07,mat('gld','#e0b04a',.3,Metallic=.7),.01)
    # μπουκαμβίλια, γλάστρες, κήπος πίσω
    PK=[mat('bo1','#c42a72',.6,Subsurface_Weight=.2),mat('bo2','#e05a98',.6,Subsurface_Weight=.2)]
    for (x,z,r,s) in((-2.35,2.75,(.62,.3,.75),1),(-2.2,1.7,(.28,.2,.7),2),(5.3,2.6,(.5,.3,.7),3)):
        p,d=blob((x,WY-.18,z),r,900,s);leaves(p,d,PK,.12,s,.8);p,d=blob((x,WY-.12,z),r,500,s+9);leaves(p,d,GRN(),.13,s+3)
    TC=mat('terra','#b5582f',.8,(9,9,9,.4),5)
    for x in(-1.75,1.75,-4.95,4.6):
        o=lathe([(0,0),(.17,0),(.25,.34),(.28,.34),(.28,.42),(.22,.42),(.2,.36),(0,.34)],TC);o.location=(x,WY-.42,0);p,d=blob((x,WY-.42,.62),(.3,.3,.3),420,int(x*9)+90);leaves(p,d,GRN(),.11,4)
        for i,q in enumerate(blob((x,WY-.44,.68),(.33,.33,.3),16,7)[0]):ball(*q,.05,.05,.045,mat('ger','#d8281e',.5),None,8)
    p,d=blob((0,WY+6.5,1.0),(8,2.2,3.2),9000,5);leaves(p,d,GRN('h'),.42,8,.7)
    string(WY,4.3,.4,17,'#ffe0a8',5,-.9)
    area((-6,-4,9),(0,-10,0),700,(1,.93,.8),3);area((7,-18,9),(0,-9,0),300,(.8,.9,1),6);sun(3.6,(1,.9,.72));sky((.55,.72,1),.5)
if K_=='wedding':
    ground(noisy('soil','#2c4a24','#3f6a30',2,.95,.5,8));R=np.random.default_rng(3);n=150000;x=R.uniform(-5.2,5.2,n);y=R.uniform(-24,-1.5/SI,n);k=~((np.abs(x)<3.15)&(y<-5/SI)&(y>-11.2/SI));x=x[k];y=y[k];n=len(x);a=R.uniform(0,6.28,n);h=R.uniform(.07,.15,n);lx=R.normal(0,.05,n);ly=R.normal(0,.05,n);w=.011
    V=np.stack([np.stack([x-np.cos(a)*w,y-np.sin(a)*w,0*x],1),np.stack([x+np.cos(a)*w,y+np.sin(a)*w,0*x],1),np.stack([x+lx,y+ly,h],1)],1).reshape(-1,3);mesh(V.tolist(),np.arange(n*3).reshape(-1,3).tolist(),[mat('b1','#4f8040',.6),mat('b2','#6b9a50',.6),mat('b3','#41703a',.6)],'gr',R.integers(0,3,n).astype(np.int32))
    c0,c1=G(1.35,11.2),G(7.65,5);W=c1[0]-c0[0];H=c1[1]-c0[1];cx=(c0[0]+c1[0])/2;cy=(c0[1]+c1[1])/2;box(cx,cy,.03,W+.3,H+.3,.1,mat('wh','#f6f1ea',.35,Coat_Weight=.3),.03);T1=mat('t1','#f7f3ec',.12,Coat_Weight=.6);T2=mat('t2','#201c28',.12,Coat_Weight=.6)
    for i in range(9):
        for j in range(12):box(c0[0]+(i+.5)*W/9,c0[1]+(j+.5)*H/12,.075,W/9-.012,H/12-.012,.03,T1 if (i+j)%2 else T2,.006)
    # φράχτης από πρασινάδα
    xs=R.uniform(-6,6,42000);side=R.integers(0,2,42000);p=np.stack([xs,np.where(side==0,WY+.1+R.normal(0,.07,42000),R.uniform(WY,WY+1.6,42000)),np.where(side==0,R.uniform(0,2.1,42000),2.1+R.normal(0,.07,42000)+.12*np.sin(xs*3))],1);d=np.where(side[:,None]==0,[[0,-1,.2]],[[0,-.2,1]]);leaves(p,d,[mat('h1','#24512a',.6),mat('h2','#326b34',.6),mat('h3','#1b4022',.6)],.13,6);box(0,WY+.9,1.0,13,1.5,2.0,mat('hd','#132c18',.9),0);p,d=blob((0,WY+5.5,1.5),(8,2.2,3),9000,5);leaves(p,d,[mat('n1','#1b3f28',.6),mat('n2','#265236',.6)],.42,8,.7)
    # αψίδα με λουλούδια
    r=1.75;A=[(-r,0),(-r,1.0)]+[(-math.cos(a_)*r,2.0+math.sin(a_)*r) for a_ in[i*math.pi/14 for i in range(15)]]+[(r,1.0),(r,0)];tube([(x_,WY-.3,z_) for x_,z_ in A],.07,mat('wh','#f6f1ea',.35,Coat_Weight=.3));R2=random.Random(5)
    P_=[];
    for i in range(170):
        t=R2.random()*(len(A)-1);i0=int(t);u_=t-i0;P_.append((A[i0][0]*(1-u_)+A[i0+1][0]*u_,WY-.34,A[i0][1]*(1-u_)+A[i0+1][1]*u_))
    lp=[];ld=[]
    for q in P_:a_,b_=blob(q,(.26,.2,.26),26,R2.randrange(9999));lp.append(a_);ld.append(b_)
    leaves(np.concatenate(lp),np.concatenate(ld),GRN(),.14,4)
    for q in P_[:120]:flowers((q[0]+R2.gauss(0,.08),q[1]-.12,q[2]+R2.gauss(0,.08)),(.12,.1,.12),1,R2.randrange(9999),.17,(R2.choice(('#e58aa6','#fbf3ee','#d14a72')),))
    # τούρτα σε τραπεζάκι
    lathe([(0,.0),(.75,0),(.72,.75),(.7,.78),(0,.78)],cloth('tc','#f7f0ee'),64,lambda a,z,r:.03*math.sin(a*12)*(z<.6)).location=(0,WY-.95,0);W3=mat('ic','#faf5ee',.45,Subsurface_Weight=.2);PKf=mat('icp','#eda3b8',.45,Subsurface_Weight=.2)
    for i,(rr,z,h_) in enumerate(((.5,.78,.3),(.37,1.08,.28),(.24,1.36,.26))):
        lathe([(0,0),(rr-.02,0),(rr,.02),(rr,h_-.02),(rr-.02,h_),(0,h_)],W3).location=(0,WY-.95,z)
        for j in range(int(rr*44)):a_=j*6.283/int(rr*44);ball(math.cos(a_)*rr,WY-.95+math.sin(a_)*rr,z+.03,.036,.036,.036,PKf if i%2 else W3,None,8)
    flowers((0,WY-.95,1.72),(.14,.14,.1),7,3,.14)
    for x_ in(-3.9,-2.75,2.75,3.9):
        lathe([(0,0),(.2,0),(.2,.04),(.17,.06),(.17,.5),(.2,.52),(.12,.62),(0,.66)],mat('lan','#e9e2d4',.4,Alpha=.35)).location=(x_,WY-.75,0);ball(x_,WY-.75,.26,.07,.07,.13,glow('fl','#ffb45a',26));area((x_,WY-1.2,.6),(x_,WY-1.6,0),14,(1,.7,.35),.3)
    string(WY,4.7,.55,19,'#ffdca0',14,-.5);string(WY,3.75,.45,17,'#ffdca0',14,-.2,3)
    area((-6,-4,9),(0,-10,0),900,(1,.84,.62),3);area((7,-18,9),(0,-9,0),420,(.6,.72,1),6);area((0,-9.5,7),(0,-9.6,0),320,(1,.82,.58),4);area((0,-3,6.5),(0,-3.5,0),260,(1,.8,.55),3);sun(.7,(.62,.75,1));sky((.2,.3,.6),.6)
if K_=='bouzoukia':
    m=mat('fl','#3a2450',.16,Coat_Weight=.5);nt,b=nodes(m);tc=nt.nodes.new('ShaderNodeTexCoord');br=nt.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.9;br.inputs['Row Height'].default_value=.9;br.inputs['Mortar Size'].default_value=.012;br.inputs['Color1'].default_value=(*lin('#5b3a78'),1);br.inputs['Color2'].default_value=(*lin('#432a5e'),1);br.inputs['Mortar'].default_value=(*lin('#1c1028'),1);nt.links.new(tc.outputs['Object'],br.inputs['Vector']);N=nt.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=2.2;N.inputs['Detail'].default_value=9;N.inputs['Distortion'].default_value=1.4;nt.links.new(tc.outputs['Object'],N.inputs['Vector']);mm=nt.nodes.new('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='OVERLAY';mm.inputs[0].default_value=.6;nt.links.new(br.outputs[0],mm.inputs[6]);nt.links.new(N.outputs[0],mm.inputs[7]);nt.links.new(mm.outputs[2],b.inputs['Base Color']);ground(m)
    # κουρτίνα και πάλκο
    VL=mat('vel','#8c1230',.75,Sheen_Weight=.9,Sheen_Roughness=.35);nx=520;V=[];F=[]
    for j in range(13):
        z=.9+j*.75
        for i in range(nx+1):x=-6.5+13*i/nx;V.append((x,WY+.5+.17*math.sin(x*8.3+.5*math.sin(x*1.7))+.05*math.sin(x*21+j*.1),z))
    for j in range(12):
        for i in range(nx):q=j*(nx+1)+i;F.append((q,q+1,q+nx+2,q+nx+1))
    o=mesh(V,F,VL);o.data.polygons.foreach_set('use_smooth',[True]*len(F))
    GD=mat('gld','#e0b04a',.28,Metallic=.8);BK=mat('bk','#171120',.35,Coat_Weight=.5);box(0,WY+.6,.45,13,1.6,.9,BK,.02);box(0,WY-.22,.88,13,.08,.09,GD,.02);box(0,WY-.22,.06,13,.08,.1,GD,.02)
    for i in range(22):c=('#ffd98a','#ff5aa8')[i%2];ball(-5.25+i*.5,WY-.24,.47,.085,.05,.085,glow('b'+c,c,10),None,14)
    # φωτεινή επιγραφή
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    FT=TTFont('/home/claude/real/fira-x.ttf');GS=FT.getGlyphSet();CM=FT.getBestCmap();EM=FT['head'].unitsPerEm
    def shape(t,size,gap):
        P=[];x=0
        for ch in t:
            g=CM[ord(ch)];pen=DecomposingRecordingPen(GS);GS[g].draw(pen);cur=[];C=[]
            for op,ar in pen.value:
                if op=='moveTo':cur=[ar[0]]
                elif op=='lineTo':cur.append(ar[0])
                elif op=='qCurveTo':
                    pts=list(ar);p0=cur[-1]
                    for i in range(len(pts)-1):
                        c=pts[i];e=pts[i+1] if i==len(pts)-2 else ((c[0]+pts[i+1][0])/2,(c[1]+pts[i+1][1])/2)
                        for k in range(1,9):q=k/8;cur.append(((1-q)**2*p0[0]+2*q*(1-q)*c[0]+q*q*e[0],(1-q)**2*p0[1]+2*q*(1-q)*c[1]+q*q*e[1]))
                        p0=e
                elif op=='curveTo':
                    p0=cur[-1];a_,b_,e=ar
                    for k in range(1,11):q=k/10;cur.append(tuple((1-q)**3*p0[j]+3*q*(1-q)**2*a_[j]+3*q*q*(1-q)*b_[j]+q**3*e[j] for j in(0,1)))
                elif op=='closePath':C.append(cur)
            G_=None
            for c in sorted(C,key=lambda c:-abs(Polygon(c).area)):
                p=Polygon([((px+x)/EM*size,py/EM*size) for px,py in c]).buffer(0);G_=p if G_ is None else (G_.difference(p) if G_.contains(p.representative_point()) else G_.union(p))
            if G_ is not None:P.append(G_)
            x+=GS[g].width+gap
        w=x/EM*size;from shapely.affinity import translate;return translate(unary_union(P),-w/2,-.33*size)
    PKG=glow('neon','#ff4f9e',9);sh_=shape('ΜΠΟΥΖΟΥΚΙΑ',1.12,75)
    for p in sh_.geoms:
        for r in[p.exterior,*p.interiors]:
            q=r.simplify(.004);L_=[(x,WY-.05,2.75+z) for x,z in q.coords];tube(L_+[L_[1]],.03,PKG,8,2)
    # μικρόφωνο στο πάλκο, λουλούδια στο πάτωμα
    random.seed(8)
    for i in range(260):
        x=random.uniform(-4.4,4.4);y=-random.uniform(2.1,15)/SI;cc=('#c8202e','#e0405a','#f4ece6')[(i%7==0)*2 or i%2];cu=mat('pt'+cc,cc,.6,Subsurface_Weight=.2);o=ball(0,0,0,.075,.055,.012,cu,None,10);o.location=(x,y,.03);o.rotation_euler=(random.uniform(-.5,.5),random.uniform(-.5,.5),random.uniform(0,6))
    for i in range(16):at_(flowers((0,0,.06),(.05,.05,.04),1,i,.17,(('#c8202e','#f4ece6','#e0405a')[i%3],))+[tube([(0,0,.03),(.3,.05,.02)],.012,mat('stm','#3c6b2c',.6))],random.uniform(.5,8.5),random.uniform(2.6,14),0,random.uniform(0,6))
    area((-6,-4,9),(0,-10,0),520,(1,.78,.72),3);area((7,-18,9),(0,-9,0),420,(.55,.6,1),6);area((0,-4,6),(0,-3.2,0),420,(1,.62,.72),3)
    spot((-4,WY+.3,6),(1.2,-8.5,0),2400,(1,.3,.6),26);spot((4,WY+.3,6),(-1.4,-10.5,0),2400,(.3,.6,1),26);spot((0,WY+.3,6.5),(0,-6.5,0),1700,(1,.8,.45),24);sky((.3,.2,.5),.3)
camera(10,22.8,5,4.6,PXR,SM);sc.render.film_transparent=False;sc.cycles.adaptive_threshold=.03;sc.cycles.sample_clamp_indirect=4;shot(OUT);print('ΕΤΟΙΜΟ',OUT)
