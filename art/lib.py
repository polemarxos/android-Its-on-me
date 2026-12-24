import bpy,bmesh,math,random
from mathutils import Vector,Matrix,noise,Euler
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
TH=math.radians(50);SI,CO=math.sin(TH),math.cos(TH)
def lin(h):
    h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(0,2,4))
MATS={}
def mat(name,c,r=.6,bump=None,var=0,coord='Object',**k):
    if name in MATS:return MATS[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];c=lin(c) if isinstance(c,str) else c
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    tc=nt.nodes.new('ShaderNodeTexCoord');src=tc.outputs[coord]
    if var:
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=var if var>1 else 6;n.inputs['Detail'].default_value=6;rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.3;rp.color_ramp.elements[1].position=.72;rp.color_ramp.elements[0].color=(*[x*.68 for x in c],1);rp.color_ramp.elements[1].color=(*[min(1,x*1.18) for x in c],1);nt.links.new(src,n.inputs['Vector']);nt.links.new(n.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    if bump:
        sx,sy,sz,st=bump;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,sz);n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=5;u=nt.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=.03;nt.links.new(src,mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector']);nt.links.new(n.outputs[0],u.inputs['Height']);nt.links.new(u.outputs[0],b.inputs['Normal'])
    MATS[name]=m;return m
def cloth(n,c,**k):return mat('cl_'+n,c,.88,(9,9,9,.5),4,Sheen_Weight=.35,Sheen_Roughness=.5,**k)
def skin(n,c):return mat('sk_'+n,c,.47,(38,38,38,.10),3,Subsurface_Weight=.25,Subsurface_Scale=.06)
def hairm(n,c):return mat('hr_'+n,c,.42,(70,70,7,1.0),14,Coat_Weight=.05)
def add(me,name,m=None,smooth=True):
    o=bpy.data.objects.new(name,me);col.objects.link(o)
    if m:me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def ball(x,y,z,a,b=None,c=None,m=None,rot=None,seg=32):
    b=b or a;c=c or a;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1);M=Matrix.Translation((x,y,z))@(Euler(rot).to_matrix().to_4x4() if rot else Matrix())@Matrix.Diagonal((a,b,c,1));bm.transform(M);me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();return add(me,'b',m)
def tube(pts,rad,m=None,seg=16,sub=8):
    # σωλήνας με ομαλή καμπύλη και στρογγυλές άκρες
    P=[Vector(p) for p in pts];R=rad if isinstance(rad,(list,tuple)) else [rad]*len(P);n=len(P);C=[];Q=[]
    def cr(a,b,c,d,t):return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
    for i in range(n-1):
        for j in range(sub):
            t=j/sub;g=lambda A,k:A[max(0,min(n-1,k))];C.append(cr(g(P,i-1),g(P,i),g(P,i+1),g(P,i+2),t));Q.append(R[i]+(R[i+1]-R[i])*t)
    C.append(P[-1]);Q.append(R[-1]);bm=bmesh.new();rings=[];up=None
    cap=4;d0=(C[1]-C[0]).normalized();d1=(C[-1]-C[-2]).normalized()
    pre=[(C[0]-d0*Q[0]*math.sin(a),Q[0]*math.cos(a)) for a in [math.pi/2*.96*(1-i/cap) for i in range(cap)]];post=[(C[-1]+d1*Q[-1]*math.sin(a),Q[-1]*math.cos(a)) for a in [math.pi/2*.96*(i+1)/cap for i in range(cap)]]
    L=pre+list(zip(C,Q))+post
    for i,(c,r) in enumerate(L):
        d=((L[min(i+1,len(L)-1)][0]-L[max(i-1,0)][0])).normalized()
        if up is None:up=d.orthogonal().normalized()
        up=(up-d*up.dot(d)).normalized();s=d.cross(up);rings.append([bm.verts.new(c+(up*math.cos(a)+s*math.sin(a))*r) for a in [2*math.pi*k/seg for k in range(seg)]])
    for a,b in zip(rings,rings[1:]):
        for k in range(seg):bm.faces.new((a[k],a[(k+1)%seg],b[(k+1)%seg],b[k]))
    bm.faces.new(rings[0][::-1]);bm.faces.new(rings[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('t');bm.to_mesh(me);bm.free();return add(me,'t',m)
def box(x,y,z,a,b,c,m=None,bev=.02,rot=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.transform(Matrix.Diagonal((a,b,c,1)))
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=3,affect='EDGES',profile=.7)
    bm.transform(Matrix.Translation((x,y,z))@(Euler(rot).to_matrix().to_4x4() if rot else Matrix()));me=bpy.data.meshes.new('x');bm.to_mesh(me);bm.free();return add(me,'x',m,False)
def lathe(prof,m=None,seg=64,wob=None):
    bm=bmesh.new();rings=[]
    for r,z in prof:rings.append([bm.verts.new(((r+(wob(a,z,r) if wob else 0))*math.cos(a),(r+(wob(a,z,r) if wob else 0))*math.sin(a),z)) for a in [2*math.pi*k/seg for k in range(seg)]])
    for a,b in zip(rings,rings[1:]):
        for k in range(seg):bm.faces.new((a[k],a[(k+1)%seg],b[(k+1)%seg],b[k]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);me=bpy.data.meshes.new('l');bm.to_mesh(me);bm.free();return add(me,'l',m)
def fuse(obs,m,vox=.02,sm=6,disp=0,ds=.2):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs:o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1:bpy.ops.object.join()
    o=bpy.context.object;o.data.materials.clear();q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=vox;q.use_smooth_shade=True;q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=sm
    if disp:
        tx=bpy.data.textures.new('d','CLOUDS');tx.noise_scale=ds;q=o.modifiers.new('d','DISPLACE');q.texture=tx;q.strength=disp;q.mid_level=.5
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me;me.materials.clear();me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    return o
def group(obs,loc=(0,0,0),rot=(0,0,0),s=1,parent=None):
    e=bpy.data.objects.new('g',None);col.objects.link(e)
    for o in obs:o.parent=e
    e.location=loc;e.rotation_euler=rot;e.scale=(s,s,s)
    if parent:e.parent=parent
    return e
# ---------- άνθρωποι (κοιτάνε προς -Y)
def shell(cut,m,k=1.07,th=.0,disp=.03,ds=.07,extra=None):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=40,radius=1);bm.transform(Matrix.Diagonal((.335*k,.35*k,.375*k,1)));bmesh.ops.delete(bm,geom=[v for v in bm.verts if not cut(v.co)],context='VERTS');me=bpy.data.meshes.new('h');bm.to_mesh(me);bm.free();o=add(me,'h',m);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.07;q.offset=-.3;q=o.modifiers.new('b','SUBSURF');q.levels=q.render_levels=1;tx=bpy.data.textures.new('d','CLOUDS');tx.noise_scale=ds;q=o.modifiers.new('d','DISPLACE');q.texture=tx;q.strength=disp;return o
def person(x,y,face=0,sk='#d9a077',hair=('short','#1c1310'),top=('shirt','#d8d4c8'),leg='#2c3340',face_=dict(),arms=((-.52,-.05,.82),(.55,-.28,1.62)),hold=None,scale=1.0,name='p',tilt=24,lean=0):
    S=skin(name,sk);H=hairm(name,hair[1]);F=dict(mo=0,be=0,glass=0,open=0,lip=0,brow=1,ear=0);F.update(face_);L=[]
    # κεφάλι
    hd=[fuse([ball(0,0,0,.32,.335,.36),ball(0,-.05,-.19,.225,.235,.19),ball(-.19,-.2,-.1,.1),ball(.19,-.2,-.1,.1),tube([(0,-.32,.05),(0,-.385,-.05),(0,-.36,-.09)],[.035,.062,.05]),ball(-.045,-.345,-.085,.036),ball(.045,-.345,-.085,.036),ball(-.33,.0,-.03,.045,.075,.1),ball(.33,.0,-.03,.045,.075,.1),ball(0,-.27,.12,.2,.07,.06)],S,.017,5)]
    W=mat('eye','#f4f1ea',.12,Coat_Weight=1);IR=mat('iris'+name,face_.get('iris','#3a2415'),.1,Coat_Weight=1);BK=mat('pup','#050505',.05,Coat_Weight=1)
    for s in(-1,1):
        hd+=[ball(s*.125,-.283,.03,.066,.06,.062,W),ball(s*.122,-.332,.022,.032,.016,.032,IR),ball(s*.121,-.342,.022,.016,.01,.016,BK),tube([(s*.062,-.338,.062-(.018 if F['brow'] else 0)),(s*.125,-.355,.082),(s*.19,-.32,.066+(.02 if F['brow'] else 0))],[.016,.02,.014],S)]
        z=.028 if F['brow'] else 0;hd.append(tube([(s*.045,-.35,.108-z),(s*.125,-.352,.148),(s*.215,-.29,.152)],[.02,.026,.012],H))
    if F['open']:hd+=[ball(0,-.262,-.215,.075,.05,.062,mat('mouth','#3a0a0c',.5)),box(0,-.297,-.178,.1,.03,.024,mat('teeth','#efe9dc',.25),.008),ball(0,-.285,-.25,.045,.03,.02,mat('tongue','#b0504c',.4))]
    LP=mat('lip'+name,'#a8323a' if F['lip'] else tuple(v*.62 for v in lin(sk)),.38)
    if F['open']:hd.append(tube([(-.085,-.27,-.2),(0,-.318,-.155),(.085,-.27,-.2),(.05,-.29,-.265),(0,-.3,-.28),(-.05,-.29,-.265),(-.085,-.27,-.2)],.014,LP))
    else:hd+=[tube([(-.08,-.272,-.208),(0,-.308,-.19),(.08,-.272,-.208)],[.01,.018,.01],LP),tube([(-.065,-.272,-.222),(0,-.302,-.22),(.065,-.272,-.222)],[.01,.021,.01],LP)]
    if F['mo']:hd+=[fuse([tube([(0,-.362,-.135),(s*.08,-.35,-.15),(s*.165,-.29,-.18 if F['mo']==1 else -.14)],[.03,.045,.014]) for s in(-1,1)],H,.011,2,.018,.03)]
    if F['be']:
        bd=[ball(0,-.09,-.27,.22,.2,.16),ball(0,-.14,-.37,.15,.14,.12)]+[tube([(s*.3,-.03,.0),(s*.27,-.09,-.14),(s*.17,-.17,-.26)],[.04,.075,.09]) for s in(-1,1)]
        hd.append(fuse(bd,H,.016,3,.05,.045))
    if F['glass']:
        G=mat('gold','#8a6a2c',.25,Metallic=1)
        for s in(-1,1):
            bpy.ops.mesh.primitive_torus_add(major_radius=.088,minor_radius=.009,location=(s*.125,-.372,.025),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(G);bpy.ops.object.shade_smooth();hd.append(o);hd.append(tube([(s*.21,-.365,.03),(s*.33,-.12,.03)],.007,G))
        hd.append(tube([(-.04,-.375,.04),(0,-.385,.05),(.04,-.375,.04)],.008,G))
    if F['ear']:hd+=[ball(s*.35,-.02,-.15,.028,.028,.028,mat('gold2','#d9a53a',.2,Metallic=1)) for s in(-1,1)]
    k=hair[0]
    fr=lambda c,z:c.z>z+max(0,-c.y-.08)*.62
    if k in('short','cap'):hd.append(shell(lambda c:c.z>-.06+max(0,-c.y+.02)*.78,H,1.06,disp=.04,ds=.05))
    if k=='sides':hd.append(shell(lambda c:c.z>-.12 and c.z<.12 and c.y>-.1 and abs(c.x)>-.1,H,1.07,disp=.05,ds=.05))
    if k=='long':hd+=[shell(lambda c:c.z>-.02+max(0,-c.y-.06)*.75 or c.y>.05,H,1.1,disp=.03),fuse([tube([(s*.27,.08,.15),(s*.36,.06,-.15),(s*.35,.0,-.5),(s*.3,-.06,-.72)],[.1,.13,.12,.05]) for s in(-1,1)]+[ball(0,.2,-.3,.3,.14,.36)],H,.02,4,.04,.08)]
    if k=='bun':hd+=[shell(lambda c:c.z>.0+max(0,-c.y-.05)*.7 or c.y>.1,H,1.05,disp=.02),fuse([ball(0,.16,.43,.17,.17,.14)],H,.015,2,.05,.04)]
    if k=='curly':
        random.seed(len(name)*7);Lh=[ball(0,.04,.06,.33,.33,.35)]
        while len(Lh)<95:
            a=random.uniform(0,6.283);z=random.uniform(-.45,1);r=math.sqrt(max(0,1-z*z));p=Vector((r*math.cos(a)*.4,r*math.sin(a)*.4+.04,z*.42+.06))
            if p.y<-.17 and p.z<.24:continue
            Lh.append(ball(*p,random.uniform(.065,.1),seg=12))
        hd.append(fuse(Lh,H,.017,1,.05,.03))
    HD=group(hd,(0,-.03-lean*.2,1.88),(math.radians(-tilt),0,0));L.append(HD)
    # σώμα
    L.append(tube([(0,.03,1.36),(0,.0,1.62),(0,-.02,1.78)],[.15,.125,.12],S))
    t,c=top[0],top[1];w=top[3] if len(top)>3 else 1
    if t=='stripe':
        T=cloth(name+'st','#e9e4d6');nt=T.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0]);m1=nt.nodes.new('ShaderNodeMath');m1.operation='MULTIPLY';m1.inputs[1].default_value=8.2;nt.links.new(sp.outputs[2],m1.inputs[0]);m2=nt.nodes.new('ShaderNodeMath');m2.operation='FRACT';nt.links.new(m1.outputs[0],m2.inputs[0]);m3=nt.nodes.new('ShaderNodeMath');m3.operation='GREATER_THAN';m3.inputs[1].default_value=.56;nt.links.new(m2.outputs[0],m3.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*lin('#e9e4d6'),1);mx.inputs[7].default_value=(*lin(c),1);nt.links.new(m3.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    else:T=cloth(name+'top',c)
    if t=='dress':
        L.append(fuse([ball(0,-.02,1.2,.3,.21,.26),ball(-.11,-.13,1.2,.13,.12,.12),ball(.11,-.13,1.2,.13,.12,.12),ball(0,0,1.0,.24,.19,.2)],T,.02,5,.015,.12))
        L.append(lathe([(.0,1.0),(.23,1.0),(.27,.92),(.36,.72),(.47,.5),(.52,.36),(.5,.35),(.3,.5)],T,96,lambda a,z,r:.045*math.sin(a*11+math.sin(a*3))*max(0,(1.0-z)/.65)*(r>.25)))
        L.append(tube([(math.cos(a)*.245,math.sin(a)*.2,.99) for a in [i*math.pi/8 for i in range(17)]],.028,cloth(name+'belt',top[2] if len(top)>2 else '#2a1a16')))
    else:
        L.append(fuse([ball(0,0,1.24,.36*w,.23*w,.27),ball(0,-.045*w,1.0,.34*w,.26*w,.26),ball(0,0,.8,.31*w,.22*w,.16),ball(-.29*w,0,1.34,.13),ball(.29*w,0,1.34,.13)],T,.02,5,.03,.13))
        if t in('shirt','vest'):
            for i in range(4):L.append(ball(0,-.262*w-.0+abs(i-1.6)*.012,1.3-i*.14,.017,.01,.017,mat('btn','#f4efe2',.3)))
            for s in(-1,1):L.append(tube([(s*.03,-.2,1.44),(s*.12,-.16,1.5),(s*.14,.02,1.53)],[.022,.034,.03],T))
        if t=='vest':
            V=cloth(name+'v',top[2])
            for s in(-1,1):L.append(fuse([ball(s*.2*w,-.06,1.14,.19*w,.235*w,.33),ball(s*.22*w,0,1.3,.14,.2,.16)],V,.02,4,.02,.1))
        if t=='apron':L+=[fuse([ball(0,-.085,.98,.29*w,.235*w,.36)],cloth(name+'ap','#ece7da'),.02,3,.03,.12)]
        if t=='stripe':L.append(tube([(math.cos(a)*.165,math.sin(a)*.15-.01,1.485) for a in [i*math.pi/8 for i in range(17)]],.03,cloth(name+'nk','#e9e4d6')))
    # πόδια
    PT=cloth(name+'leg',leg);SH=mat('shoe'+name,'#2a1a12',.35,Coat_Weight=.3);bare=t=='dress'
    for i,s in enumerate((-1,1)):
        fy=(-.09,.07)[i] ;
        L.append(tube([(s*.15,0,.8),(s*.17,fy*.6,.45),(s*.17,fy,.1)],[.15,.12,.1] if not bare else [.09,.085,.06],PT if not bare else S));L.append(fuse([ball(s*.18,fy-.07,.06,.095,.17,.075),ball(s*.18,fy+.03,.09,.08,.09,.09)],SH,.015,3))
    # χέρια
    SL=T if t!='vest' else cloth(name+'sl',top[1]);sh=t in('dress','tee')
    for s,h in zip((-1,1),arms):
        a=Vector((s*.33*w if t!='dress' else s*.27,0,1.34));h=Vector(h);mid=(a+h)/2+Vector((s*.13,.08,-.1));q=(h-mid).normalized()
        if sh:L+=[tube([a,a.lerp(mid,.55)],[.13,.115],SL),tube([a.lerp(mid,.3),mid,h],[.08,.072,.055],S)]
        else:L+=[fuse([tube([a,mid,h],[.135,.112,.085])],SL,.018,3,.028,.09),tube([h-q*.02,h+q*.015],.09,SL)]
        pm=h+q*.1;ax=q.orthogonal().normalized();fs=[ball(*pm,.075,.075,.085),tube([h,pm],[.055,.06])]
        pv=q.cross(Vector((0,-1,0)));pv=pv.normalized() if pv.length>.1 else ax;fw=pv.cross(q).normalized()
        for j in range(4):
            b=pm+pv*(-.05+j*.034)+q*.05;fs.append(tube([b,b+q*.055+fw*.02,b+q*.05+fw*.075],[.021,.021,.018],seg=10,sub=4))
        fs.append(tube([pm-pv*.05,pm-pv*.085+q*.05+fw*.04],[.024,.02],seg=10,sub=4));L.append(fuse(fs,S,.0125,2))
    if hold:
        o=hold();o.location=Vector(arms[1])+(Vector(arms[1])-Vector((.33,0,1.34))).normalized()*.17+Vector((.02,-.08,.1));L.append(o)
    return group(L,(x-4.5,-y/SI,0),(0,0,math.radians(face)),scale)
