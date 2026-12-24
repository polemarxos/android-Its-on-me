# εικονίδια για μενού, κάρτες και οδηγίες
import sys;sys.path.insert(0,'/home/claude/real')
import props
from props import *
props.PXI=170;R0=(math.radians(-50),0,0);R1=(math.radians(-50),0,math.radians(-14))
GOLD=lambda:mat('gold','#f0b53a',.34,(30,30,30,.06),Metallic=.62,Coat_Weight=.35);RED=lambda:mat('gred','#c4281c',.18,Coat_Weight=1);IRON=lambda:mat('iron','#8f959c',.28,(30,30,30,.15),Metallic=1)
SKN=lambda:skin('s','#d69c72');CUF=lambda:cloth('cuf','#f0ece0');CB=lambda:cloth('cb','#1f4f94')
def txt(s,size,ex,m,loc=(0,0,0),bev=.008,font=None):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=3;c.align_x='CENTER';c.align_y='CENTER'
    if font:c.font=bpy.data.fonts.load(font)
    o=bpy.data.objects.new('t',c);col.objects.link(o);me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);o=add(me,'t',m,False);o.rotation_euler=(math.pi/2,0,0);o.location=loc;return o
FB='/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Black.ttf'
def disc(r,th,m,y=0,rim=.03):
    o=lathe([(0,-th),(r-.012,-th),(r,-th+.012),(r,th-.012),(r-.012,th),(r-rim,th),(r-rim-.012,th-.018),(0,th-.018)],m,96);o.rotation_euler=(math.pi/2,0,0);o.location=(0,y,0);return o
def coin(loc=(0,0,0),rot=(0,0,0),s=1):
    g=group([disc(.5,.055,GOLD(),0,.07),txt('€',.8,.03,mat('eu','#8a5410',.4,Metallic=.5),(0,-.05,0),.012,FB)],loc,rot);g.scale=(s,)*3;return g
def flatcoin(x,y,z,s=.36):
    o=lathe([(0,0),(s-.01,0),(s,.012),(s,.075),(s-.01,.087),(s-.05,.087),(s-.06,.078),(0,.078)],GOLD(),72);o.location=(x,y,z);return o
def cup():
    G_=GOLD();L=[lathe([(0,-.12),(.05,-.12),(.055,-.02),(.16,.06),(.3,.2),(.35,.42),(.37,.56),(.345,.56),(.32,.42),(.26,.22),(0,.12)],G_,96),lathe([(0,-.34),(.2,-.34),(.2,-.3),(.09,-.26),(.055,-.18),(.05,-.1),(0,-.1)],G_,72),lathe([(0,-.52),(.27,-.52),(.27,-.4),(.23,-.34),(0,-.34)],WD,72)]
    return L+[tube([(s*.34,0,.45),(s*.52,0,.47),(s*.54,0,.28),(s*.38,0,.13),(s*.2,0,.08)],[.032,.036,.036,.032,.025],G_) for s in(-1,1)]+[ball(0,-.33,.33,.001)]
def lock():
    B_=mat('br','#d3a04a',.36,(30,30,30,.15),Metallic=.6,Coat_Weight=.3);return [fuse([box(0,0,-.14,.68,.28,.54,None,.09)],B_,.02,3),tube([(-.2,0,.08),(-.2,0,.32),(-.12,0,.47),(0,0,.52),(.12,0,.47),(.2,0,.32),(.2,0,.08)],.055,IRON()),ball(0,-.14,-.09,.065,.02,.065,mat('hole','#120c08',.6)),box(0,-.14,-.2,.05,.035,.16,mat('hole','#120c08',.6),.01)]
def heart(m):
    return [fuse([ball(-.17,0,.12,.235,.16,.235),ball(.17,0,.12,.235,.16,.235),tube([(-.23,0,.06),(0,0,-.36)],[.19,.045]),tube([(.23,0,.06),(0,0,-.36)],[.19,.045]),ball(0,0,-.02,.2,.15,.2)],m,.018,8)]
def gear():
    G_=mat('br','#d3a04a',.36,(30,30,30,.15),Metallic=.6,Coat_Weight=.3);o=lathe([(.17,-.08),(.38,-.08),(.38,.08),(.17,.08),(.17,-.08)],G_,72);o.rotation_euler=(math.pi/2,0,0);return [o]+[box(math.cos(a)*.42,0,math.sin(a)*.42,.17,.15,.15,G_,.025,(0,-a,0)) for a in[i*math.pi/4 for i in range(8)]]
def star(r,m,n=11,y=0,k=.62):
    bm=bmesh.new();f=[];b=[]
    for i in range(2*n):
        a=i*math.pi/n+.1;q=r*(1 if i%2==0 else k)*(1+.06*math.sin(i*5));f.append(bm.verts.new((math.cos(a)*q,-.03,math.sin(a)*q)));b.append(bm.verts.new((math.cos(a)*q,.05,math.sin(a)*q)))
    c=bm.verts.new((0,-.09,0))
    for i in range(2*n):j=(i+1)%(2*n);bm.faces.new((c,f[j],f[i]));bm.faces.new((f[i],f[j],b[j],b[i]))
    bm.faces.new(b);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('st');bm.to_mesh(me);bm.free();o=add(me,'st',m,False);o.location=(0,y,0);return o
def arrow(pts,m,r=.045,h=.15):
    a,b=Vector(pts[-2]),Vector(pts[-1]);d=(b-a).normalized();bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=h*.8,radius2=.01,depth=h*1.4,location=b+d*h*.4);c=bpy.context.object;c.rotation_euler=d.to_track_quat('Z','Y').to_euler();c.data.materials.append(m);bpy.ops.object.shade_smooth();return [tube(pts,r,m),c]
def arc(q,a,b,m,**k):return arrow([(math.cos(a+(b-a)*i/14)*q,0,math.sin(a+(b-a)*i/14)*q) for i in range(15)],m,**k)
def sleeve(z,l=.36,r=.17):return [fuse([tube([(0,0,z),(0,0,z-l)],[r*.92,r*1.08])],CUF(),.014,2,.01,.08)]+[fuse([tube([(0,0,z-l*q),(0,0,z-l*q-.055)],r*1.1)],CB(),.012,1) for q in(.3,.68)]
def fist():
    S=SKN();L=[ball(0,0,.02,.2,.14,.17),tube([(0,0,-.1),(0,0,-.3)],[.12,.11])]
    for j in range(4):x=-.165+j*.11;L.append(tube([(x,.05,.14),(x,-.08,.17),(x,-.17,.08),(x,-.14,-.05),(x,-.05,-.07)],[.062,.066,.064,.056,.045],seg=14,sub=5))
    L.append(tube([(.2,-.02,-.05),(.17,-.15,-.09),(.03,-.21,-.06),(-.06,-.21,-.02)],[.06,.064,.056,.04],seg=14,sub=5));return [fuse(L,S,.013,2)]+sleeve(-.2)
def palm(curl=0,point=0):
    S=SKN();L=[fuse([ball(0,0,-.02,.2,.085,.2),box(0,0,.03,.34,.13,.24,None,.06)],S,.02,3)];L=[ball(0,0,-.03,.2,.085,.19),ball(-.09,0,.08,.1,.075,.1),ball(.09,0,.08,.1,.075,.1),tube([(0,0,-.16),(0,0,-.32)],[.12,.11])]
    for j in range(4):
        x=-.15+j*.1;l=(.25,.31,.29,.32 if point else .21)[j]
        if point and j!=3:L.append(tube([(x,0,.1),(x,-.07,.17),(x,-.17,.1),(x,-.15,-.0)],[.055,.058,.052,.04],seg=12,sub=5))
        else:
            c=0 if point else curl;L.append(tube([(x,0,.1),(x*1.12,-.03*c,.12+l*.5),(x*1.22,-.16*c,.12+l*(1-.22*c))],[.055,.053,.045],seg=12,sub=5))
    L.append(tube([(.13,-.02,-.1),(.23,-.07-.06*curl,0),(.29,-.1-.1*curl,.12)] if not point else [(.15,-.03,-.08),(.14,-.15,-.03),(.02,-.2,.02)],[.065,.06,.046],seg=12,sub=5));return [fuse(L,S,.0125,2)]+sleeve(-.22)
def at(L,loc=(0,0,0),rot=(0,0,0),s=1):
    g=group([o for o in L if o.parent is None],loc,rot);g.scale=(s,)*3;return g
def face(f=None,s=1,loc=(0,0,0),rot=(0,0,0)):
    p=plate(f);p.rotation_euler=(math.pi/2,0,0);return at([p],loc,rot,s)
def upb(loc,rot,s=1):b=bottle();b.location=(0,0,-.36);return at([b],loc,rot,s)
def shards():
    random.seed(6);L=[]
    for i,(a0,a1) in enumerate([(0,1.2),(1.2,2.0),(2.0,3.3),(3.3,4.4),(4.4,5.3),(5.3,6.28)]):
        n=10;bm=bmesh.new();c=bm.verts.new((.09,.06,0));R_=[bm.verts.new((math.cos(a0+(a1-a0)*k/n)*.44,math.sin(a0+(a1-a0)*k/n)*.44,.05)) for k in range(n+1)];Q=[bm.verts.new((v.co.x*.68,v.co.y*.68,0)) for v in R_]
        for k in range(n):bm.faces.new((c,Q[k],Q[k+1]));bm.faces.new((Q[k],R_[k],R_[k+1],Q[k+1]))
        me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();o=add(me,'s',POR,False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03
        bl=tube([(math.cos(a0+.04+(a1-a0-.08)*k/8)*.385,math.sin(a0+.04+(a1-a0-.08)*k/8)*.385,.046) for k in range(9)],.013,RIM,8,2);m_=(a0+a1)/2;d=random.uniform(.06,.16);L.append(group([o,bl],(math.cos(m_)*d,math.sin(m_)*d,random.uniform(0,.05)),(random.uniform(-.25,.25),random.uniform(-.25,.25),random.uniform(-.15,.15))))
    return L
def shoe():
    R_=cloth('shoe','#b8281e');W_=mat('rub','#f0ece2',.5);L=[fuse([ball(-.22,0,-.02,.2,.17,.2),ball(-.2,0,.12,.17,.14,.14),tube([(-.15,0,.02),(.12,0,-.04),(.34,0,-.12)],[.18,.15,.115])],R_,.016,4,.01,.08),fuse([box(.02,0,-.18,.92,.35,.12,None,.05)],W_,.016,4),fuse([ball(.4,0,-.12,.12,.155,.085)],W_,.014,3),lathe([(.09,0),(.13,0),(.13,.05),(.1,.05)],mat('in','#2a1512',.9))]
    L[-1].location=(-.21,0,.22);L+=[tube([(-.03+i*.085,-.12,.16-i*.045),(-.0+i*.085,0,.195-i*.04),(-.03+i*.085,.12,.16-i*.045)],.017,W_) for i in range(4)];L+=[tube([(-.44,-.17,-.08),(-.1,-.185,-.1),(.2,-.165,-.13)],.014,W_)];return L
def pocket():
    D=mat('den','#2c4f86',.9,(60,60,60,.9),30,Sheen_Weight=.3);S_=mat('sti','#d99a3a',.6);bm=bmesh.new();P=[(-.44,.12),(.44,.12),(.42,-.28),(0,-.5),(-.42,-.28)]
    a=[bm.verts.new((x,0,z)) for x,z in P];b=[bm.verts.new((x*.97,-.17-.05*(1-abs(x)/.44),z)) for x,z in P];bm.faces.new(b)
    for i in range(1,5):j=(i+1)%5;bm.faces.new((a[i],a[j],b[j],b[i]))
    bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=3);me=bpy.data.meshes.new('p');bm.to_mesh(me);bm.free();o=add(me,'p',D,False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.03
    L=[o,box(0,-.19,.09,.9,.07,.09,D,.02)];Q=[(-.38,.03),(-.37,-.25),(0,-.44),(.37,-.25),(.38,.03)]
    for (x0,z0),(x1,z1) in zip(Q,Q[1:]):
        n=int(math.hypot(x1-x0,z1-z0)/.05)
        for i in range(n):t=(i+.5)/n;x=x0+(x1-x0)*t;z=z0+(z1-z0)*t;L.append(box(x,-.2-.05*(1-abs(x)/.44),z,.03,.014,.012,S_,.003,(0,-math.atan2(z1-z0,x1-x0),0)))
    return L
def watch():
    W_=mat('dial','#f4f0e2',.4);K=mat('bk','#1a1512',.5);L=[disc(.3,.05,GOLD(),0,.04)];o=lathe([(0,.05),(.25,.05),(.25,.04),(0,.04)],W_);o.rotation_euler=(math.pi/2,0,0);L.append(o);L+=[box(math.cos(a)*.21,-.055,math.sin(a)*.21,.035,.012,.014,K,0,(0,-a,0)) for a in[i*math.pi/6 for i in range(12)]]+[box(0,-.065,.075,.022,.014,.15,K,.003),box(.045,-.068,.0,.1,.014,.02,K,.003),ball(0,-.07,0,.022)];L[-1].data.materials.append(GOLD());return L+[ball(0,0,.35,.055,.05,.05,GOLD())]
def cloche():
    S_=mat('sv','#cfd3da',.12,(20,20,20,.05),Metallic=1);return [lathe([(0,-.02),(.5,-.02),(.56,.03),(.57,.04),(.52,.01),(0,.0)],S_,96),lathe([(.44,.02),(.45,.05),(.44,.16),(.36,.32),(.2,.42),(0,.455)],S_,96),lathe([(0,.45),(.03,.45),(.03,.5),(.055,.53),(.05,.57),(0,.585)],GOLD())]+[tube([(x,-.05,.66),(x-.05,-.05,.74),(x+.04,-.05,.83),(x,-.05,.93)],[.008,.03,.028,.004],mat('stm','#ffffff',.9,Alpha=.6)) for x in(-.17,.02,.2)]
def nose():
    P=json.load(open('/home/claude/real/people.json'))['me'];B=folk.build(P)
    for o in B['up']+sum(B['legs'],[])+sum(B['arms'],[])+B['left']+[B['heads'][2],B['heads'][3]]:
        for k in kids(o):bpy.data.objects.remove(k)
    for h in(B['heads'][0],B['heads'][1],B['heads'][4]):h.location=(0,0,0);h.rotation_euler=(0,0,0)
    a=at([B['heads'][0],B['heads'][1],B['heads'][4]],(-.2,0,-.02),(0,0,math.radians(62)),1.05);return [a,at([face(None,.95)],(.42,-.05,-.03),(0,0,math.radians(-68)))]+[tube([(.6,0,z),(.74,0,z)],.016,mat('sp','#f4efe2',.5)) for z in(-.2,0,.17)]
STK=lambda:mat('sp','#f4efe2',.5)
def grab():
    table(4.5,0,3);L=[o for o in col.objects if o.parent is None and o.name not in('r','c')];p=plate(fries);p.location=(-.3,.1,.63);q=plate(kef);q.location=(.32,-.2,.63);b=bottle();b.location=(.2,.35,.62);return L+[p,q,b]
IC=dict(coin=(lambda:[coin()],R1,1.28),cup=(cup,R0,1.12),lock=(lock,R1,1.15),heart=(lambda:heart(RED()),R0,1.3),heart0=(lambda:heart(mat('hg','#4a3a34',.6)),R0,1.3),gear=(gear,R1,1.15),
 ric=(lambda:[face(kef,1.05,(-.27,.05,.2),(0,0,.2))]+arrow([(-.5,-.12,-.45),(-.2,-.15,-.12),(.05,-.15,-.42),(.32,-.15,.1),(.42,-.15,.3)],RED()),R0,1.05),
 bot=(lambda:[at(palm(1),(.1,0,-.12),(0,.12,0),1),upb((-.05,-.17,.13),(0,-.5,0),.95)],R0,1.1),knock=(lambda:[star(.62,RED(),y=.15),at(fist(),(0,-.1,.02))],R0,1.08),
 long=(lambda:[at(palm(1)+sleeve(-.5,.36)+sleeve(-.82,.3),(.14,0,.16),(0,.62,0),.86),face(fries,.62,(.42,-.16,.42))],R0,1.08),fast=(lambda:[at(shoe(),(.08,0,0),(0,-.12,0))]+[tube([(-.72,0,z),(-.72+l,0,z)],.017,STK()) for z,l in((.12,.2),(-.03,.16),(-.18,.2))],R0,1.0),
 shard=(shards,FACE,1.12),tip=(lambda:[flatcoin(-.2+.012*(i%3),.05,-.3+i*.09) for i in range(5)]+[flatcoin(.3,-.08+.01*(i%2),-.3+i*.09,.34) for i in range(2)]+[coin((.26,-.3,.12),(-.45,0,.25),.62)],(0,0,0),1.12),two=(lambda:[at(pocket(),(0,0,-.08),(0,0,0),1.05),face(kef,.98,(-.17,-.05,.2),(0,-.15,0)),upb((.22,-.06,.2),(0,.25,0),.85)],R0,1.04),
 zeib=(lambda:watch()+arc(.5,2.3,-2.7,RED(),r=.05),R0,1.05),diplh=(lambda:[face(kef,1.08,(-.2,.05,.13)),face(kef,1.08,(.2,-.12,-.16))],R0,1.15),kouzina=(cloche,(0,0,0),1.08),last=(nose,R0,1.0),
 thorn=(lambda:[at(fist(),(.17,-.05,.05),(0,-1.25,0),.95)]+arrow([(.28,.1,-.42),(-.1,.1,-.48),(-.45,.1,-.34),(-.52,.1,.02),(-.4,.1,.32)],RED()),R0,1.05),
 move=(lambda:[lathe([(0,-.03),(.5,-.03),(.54,0),(.52,.04),(.46,.03),(0,.0)],WD2,72),torus(.4,.012,(0,0,.035),(0,0,0),GOLD())]+[at([box(0,0,0,.1,.1,.02,GOLD(),.004,(0,0,.785))],(math.cos(a)*.4,math.sin(a)*.4,.045)) for a in(0,1.571,3.142,4.712)]+[at(palm(0,1),(.12,-.16,.36),(math.radians(145),.25,0),.85)],(0,0,0),1.0),
 throw=(lambda:[face(kef,1.25,(.16,-.05,.1),(-.3,.0,.5))]+[tube([(-.62,0,z-.12),(-.62+l,0,z)],.02,STK()) for z,l in((.22,.24),(.02,.26),(-.2,.3))],R0,1.1),catch=(lambda:[at(palm(1),(0,.05,-.2),(0,0,0),1.1),face(kef,.98,(0,-.14,.2))],R0,1.02),
 finger=(lambda:at(palm(0,1),(0,0,-.1),(0,0,0),1.15),R0,1.0),grab=(grab,(0,0,0),.72))
def star5(m):
    bm=bmesh.new();f=[];b=[];t=.13
    for i in range(10):
        a=math.pi/2+i*math.pi/5;q=.6 if i%2==0 else .29;f.append(bm.verts.new((math.cos(a)*q,0,math.sin(a)*q)))
    c=bm.verts.new((0,-.2,0));d=bm.verts.new((0,.2,0))
    for i in range(10):j=(i+1)%10;bm.faces.new((c,f[j],f[i]));bm.faces.new((d,f[i],f[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('s5');bm.to_mesh(me);bm.free();o=add(me,'s5',m,False);q=o.modifiers.new('b','BEVEL');q.width=.045;q.segments=4;q.limit_method='ANGLE';q.angle_limit=.3;return [o]
IC.update(star=(lambda:star5(GOLD()),R0,1.25),star0=(lambda:star5(mat('hg','#4a3a34',.6)),R0,1.25))
if __name__=='__main__':
    ON=sys.argv[1:]
    for k,(f,r,s) in IC.items():
        if ON and k not in ON:continue
        props.ONLY=[];props.go('i_'+k,f,rot=r,s=s,z=.3 if k in('grab','kouzina') else 0,out='ui')
