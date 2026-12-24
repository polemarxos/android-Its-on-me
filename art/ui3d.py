# υλικά των μενού: ξύλινα κουμπιά, χαρτί, τραπεζομάντιλο, ο τίτλος
import sys;sys.path.insert(0,'/home/claude/real')
import props
from props import *
from icons3d import txt,FB
R_=bpy.context.scene.render
def top(w,h,px,smp=48,transp=True,e=1):
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(w,h);o=bpy.data.objects.new('c',cam);col.objects.link(o);sc.camera=o;o.location=(0,0,20)
    def area(l,t,en,c,sz):
        d=bpy.data.lights.new('a','AREA');d.energy=en*e;d.color=c;d.size=sz;q=bpy.data.objects.new('a',d);col.objects.link(q);q.location=l;q.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
    k=max(w,h)/6;area((-5*k,6*k,8*k),(0,0,0),1500*k*k,(1,.9,.76),2.5*k);area((6*k,-4*k,9*k),(0,0,0),500*k*k,(.8,.88,1),6*k)
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.8,.82,.9,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
    R_.engine='CYCLES';sc.cycles.samples=smp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;R_.film_transparent=transp;R_.resolution_x=round(w*px);R_.resolution_y=round(h*px);R_.image_settings.color_mode='RGBA';v=sc.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast';v.exposure=.35
def clean():
    for o in list(bpy.data.objects):bpy.data.objects.remove(o)
    MATS.clear();exec(props.C0,props.__dict__);exec(props.C1,props.__dict__)
    globals().update({k:props.__dict__[k] for k in('CK','WD','WD2')})
def rbox(w,h,d,r,m,bev=.05,wob=0):
    bm=bmesh.new();v=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(9):a=math.radians(a0+i*11.25);v.append(bm.verts.new((cx+r*math.cos(a),cy+r*math.sin(a),0)))
    f=bm.faces.new(v);q=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[x for x in q['geom'] if isinstance(x,bmesh.types.BMVert)],vec=(0,0,d));bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bmesh.ops.bevel(bm,geom=[e for e in bm.edges if all(x.co.z>d-.001 for x in e.verts)],offset=bev,segments=6,affect='EDGES',profile=.6);me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();o=add(me,'b',m,False)
    for p in me.polygons:p.use_smooth=abs(p.normal.z)<.999
    return o
def paint(n,c,under='#6d4326',wear=.1):
    """βαμμένο ξύλο: νερά, λίγη φθορά στις άκρες"""
    m=mat(n,c,.42,(1.1,16,3,.55),0,Coat_Weight=.25);nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.9,9,3);N=nt.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=1;N.inputs['Detail'].default_value=8;nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],N.inputs['Vector']);r=nt.nodes.new('ShaderNodeValToRGB');k=lin(c);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(*[x*.72 for x in k],1);r.color_ramp.elements[1].position=.7;r.color_ramp.elements[1].color=(*[min(1,x*1.12) for x in k],1);nt.links.new(N.outputs[0],r.inputs[0])
    M_=nt.nodes.new('ShaderNodeMapping');M_.inputs['Scale'].default_value=(2.5,30,5);n2=nt.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1;n2.inputs['Detail'].default_value=9;nt.links.new(tc.outputs['Object'],M_.inputs[0]);nt.links.new(M_.outputs[0],n2.inputs['Vector']);s=nt.nodes.new('ShaderNodeMath');s.operation='GREATER_THAN';s.inputs[1].default_value=.735-wear*.2;nt.links.new(n2.outputs[0],s.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(*lin(under),1);nt.links.new(s.outputs[0],mx.inputs[0]);nt.links.new(r.outputs[0],mx.inputs[6]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);return m
def go2(name,mk,w,h,px,**k):
    if ON and name not in ON:return
    clean();mk();top(w,h,px,**k);shot(f'ui/{name}.png');print('ΕΤΟΙΜΟ',name,flush=True)
if __name__=='__main__':
    ON=sys.argv[1:]
    # κουμπιά 640×160 εικονοστοιχεία, γωνία 44
    for n,c in(('red','#a11a11'),('cream','#efdfba'),('green','#24632f'),('blue','#1a5090'),('grey','#a89c8e'),('yellow','#e0a32c')):go2('u_'+n,lambda:rbox(3.98,.98,.2,.2,paint(n,c),.075),4,1,160)
    def dark():rbox(3.98,.98,.2,.2,mat('dk','#4a2c1a',.5,(1.6,20,3,.8),4,Coat_Weight=.25),.075)
    go2('u_wood',dark,4,1,160)
    def slot():   # θήκη για εικονίδιο
        rbox(.99,.99,.16,.17,mat('fr','#7a4a28',.5,(2,18,3,.7),5,Coat_Weight=.25),.04);o=rbox(.82,.82,.02,.11,paint('sl','#8fb3d6'),.01);o.location=(0,0,.09)
        a=bpy.data.objects[0]
    def slot2():
        fr=mat('fr','#7a4a28',.5,(2,18,3,.7),5,Coat_Weight=.25);f=rbox(.99,.99,.2,.17,fr,.045);c=rbox(.83,.83,.4,.11,fr,.0);c.location=(0,0,.07);b=f.modifiers.new('b','BOOLEAN');b.object=c;b.operation='DIFFERENCE';c.hide_render=True;q=rbox(.84,.84,.03,.11,paint('sl','#5c8fc0'),.0);q.location=(0,0,.05)
    go2('u_slot',slot2,1,1,220)
    def paper(c='#f3ead2'):
        m=mat('pp',c,.85,(5,5,5,.35),0);nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.3;n.inputs['Detail'].default_value=9;tc=nt.nodes.new('ShaderNodeTexCoord');r=nt.nodes.new('ShaderNodeValToRGB');k=lin(c);r.color_ramp.elements[0].position=.25;r.color_ramp.elements[0].color=(*[x*.86 for x in k],1);r.color_ramp.elements[1].position=.6;r.color_ramp.elements[1].color=(*k,1);nt.links.new(tc.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
        w,h=3.94,1.94;bm=bmesh.new();nx,ny=120,60;V_=[]
        for i in range(nx+1):
            row=[]
            for j in range(ny+1):
                x=(i/nx-.5)*w;y=(j/ny-.5)*h;ed=min(w/2-abs(x),h/2-abs(y));z=.02+.10*math.exp(-ed*7)*(.6+.8*noise.noise(Vector((x*1.3,y*1.3,3))));e=.012*noise.noise(Vector((x*9,y*9,1)))*(ed<.02);row.append(bm.verts.new((x+(e if abs(x)>w/2-.01 else 0),y+(e if abs(y)>h/2-.01 else 0),z)))
            V_.append(row)
        for i in range(nx):
            for j in range(ny):bm.faces.new((V_[i][j],V_[i+1][j],V_[i+1][j+1],V_[i][j+1]))
        me=bpy.data.meshes.new('p');bm.to_mesh(me);bm.free();add(me,'p',m);IK=mat('ik','#2a5fa8' if c=='#f3ead2' else '#b3261c',.8)
    go2('u_paper',paper,4,2,160);go2('u_paperon',lambda:paper('#f6d98a'),4,2,160)
    def clothbg():
        bm=bmesh.new();uv=bm.loops.layers.uv.new();nx,ny=130,280;w,h=5.2,11.2;V_=[]
        H=lambda x,y:.95*abs(noise.noise(Vector((x*.42+y*.16,y*.2,7))))**1.1+.09*noise.noise(Vector((x*1.6,y*1.1,2)))+.02*noise.noise(Vector((x*4,y*4,5)))
        for i in range(nx+1):V_.append([bm.verts.new(((i/nx-.5)*w,(j/ny-.5)*h,H((i/nx-.5)*w,(j/ny-.5)*h))) for j in range(ny+1)])
        for i in range(nx):
            for j in range(ny):
                f=bm.faces.new((V_[i][j],V_[i+1][j],V_[i+1][j+1],V_[i][j+1]))
                for l in f.loops:l[uv].uv=((l.vert.co.x+20)*.42,(l.vert.co.y+20)*.42)
        me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();add(me,'c',CK)
    go2('u_cloth',clothbg,5,11,100,smp=40,transp=False,e=.8)
    def plank():
        for i in range(2):o=rbox(5.2,.62,.12,.03,mat('dk','#4f2f1b',.5,(1.2,20,3,.85),4,Coat_Weight=.25),.02);o.location=(0,-.31+i*.62,0)
    go2('u_plank',plank,5,1.2,150,transp=False)
    # τίτλος: ξύλινα γράμματα, κρεμ όψη, κόκκινα πλαϊνά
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
    def solid(sh,ex,bev,m):
        c=bpy.data.curves.new('t','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=4
        for p in(sh.geoms if hasattr(sh,'geoms') else [sh]):
            for r in[p.exterior,*p.interiors]:
                q=list(r.coords)[:-1];s=c.splines.new('POLY');s.points.add(len(q)-1);s.use_cyclic_u=True
                for i,v in enumerate(q):s.points[i].co=(v[0],v[1],0,1)
        o=bpy.data.objects.new('t',c);col.objects.link(o);me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);return add(me,'t',m,False)
    def logo(lines,px):
        def f():
            C=mat('lf','#fbf2dc',.25,(9,9,9,.12),0,Coat_Weight=.7);S=mat('ls','#8c120b',.7)
            for i,t in enumerate(lines):
                y=((len(lines)-1)/2-i)*1.0;h=shape(t,1.25,26);b=solid(h.buffer(.085,quad_segs=10),.15,.012,S);b.location=(0,y,0);b.rotation_euler=(math.radians(-15),0,0);c=solid(h.buffer(-.004),.03,.014,C);c.location=(0,y+.045,.18);c.rotation_euler=(math.radians(-15),0,0)
        return f
    for n,l,w in(('t_logo',['Κερνάω εγώ!'],7.4),('t_win',['Κέρασες!'],4.7),('t_lose',['Πλήρωσε','άλλος.'],4.6),('t_all',['Πλήρωσες όλη','τη βραδιά!'],8.4)):go2(n,logo(l,0),w,1.9 if len(l)<2 else 2.9,155)
