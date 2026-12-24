import sys,json,os;sys.path.insert(0,'/home/claude/real')
from lib import *
PX=130;CW,CH=3.4,3.0;AX,AY=1.7,2.3   # καμβάς σε μονάδες παιχνιδιού, σημείο που πατάει
WD_=lambda:mat('pipe','#4a2716',.35,Coat_Weight=.4)
def dk(c,k=.62):
    h=c.lstrip('#');return '#%02x%02x%02x'%tuple(int(int(h[i:i+2],16)*k) for i in(0,2,4))
def pattern(m,kind,c1,c2):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];tc=nt.nodes.new('ShaderNodeTexCoord')
    for l in list(b.inputs['Base Color'].links):nt.links.remove(l)
    mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*lin(c1),1);mx.inputs[7].default_value=(*lin(c2),1);nt.links.new(mx.outputs[2],b.inputs['Base Color'])
    if kind=='stripe':
        sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0]);a=nt.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=8.2;nt.links.new(sp.outputs[2],a.inputs[0]);f=nt.nodes.new('ShaderNodeMath');f.operation='FRACT';nt.links.new(a.outputs[0],f.inputs[0]);q=nt.nodes.new('ShaderNodeMath');q.operation='GREATER_THAN';q.inputs[1].default_value=.56;nt.links.new(f.outputs[0],q.inputs[0]);nt.links.new(q.outputs[0],mx.inputs[0])
    else:
        v=nt.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=7 if kind=='floral' else 11;nt.links.new(tc.outputs['Object'],v.inputs['Vector']);q=nt.nodes.new('ShaderNodeMath');q.operation='LESS_THAN';q.inputs[1].default_value=.27 if kind=='floral' else .36;nt.links.new(v.outputs['Distance'],q.inputs[0])
        if kind=='leopard':
            q2=nt.nodes.new('ShaderNodeMath');q2.operation='GREATER_THAN';q2.inputs[1].default_value=.17;nt.links.new(v.outputs['Distance'],q2.inputs[0]);q3=nt.nodes.new('ShaderNodeMath');q3.operation='MULTIPLY';nt.links.new(q.outputs[0],q3.inputs[0]);nt.links.new(q2.outputs[0],q3.inputs[1]);q=q3
        nt.links.new(q.outputs[0],mx.inputs[0])
def dk(c,k=.62):
    h=c.lstrip('#');return '#%02x%02x%02x'%tuple(int(int(h[i:i+2],16)*k) for i in(0,2,4))
def torus(R,r,loc,rot,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=48,minor_segments=14,location=loc,rotation=rot);o=bpy.context.object;o.scale=sc;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def build(p):
    """p: όπως στο people.js. Επιστρέφει ομάδες αντικειμένων που ανάβουν και σβήνουν ανά στάση"""
    F=p['s']=='f';S=skin('s',dk(p['sk'],.86) if not p.get('me') else p['sk']);H=hairm('h',p['h']);w=p.get('w',1);t=p['t'];angry=not p.get('me')
    lipc='#a8323a' if F else tuple(v*.62 for v in lin(p['sk']));LP=mat('lip',lipc,.38)
    hd=[fuse([ball(0,0,0,.32,.335,.36),ball(0,-.05,-.19,.21 if F else .235,.225 if F else .24,.19),ball(-.19,-.2,-.1,.1),ball(.19,-.2,-.1,.1),tube([(0,-.32,.05),(0,-.375 if F else -.39,-.05),(0,-.355,-.085)],[.03,.045,.04] if F else [.036,.064,.052]),ball(-.33,.0,-.03,.045,.075,.1),ball(.33,.0,-.03,.045,.075,.1),ball(0,-.27,.12,.2,.07,.06)]+([] if F else [ball(-.045,-.345,-.085,.036),ball(.045,-.345,-.085,.036)]),S,.017,5)]
    W=mat('eye','#f4f1ea',.12,Coat_Weight=1);IR=mat('iris',p.get('iris','#3a2415'),.1,Coat_Weight=1);BK=mat('pup','#050505',.05,Coat_Weight=1);eyes=[];lids=[]
    for s in(-1,1):
        eyes+=[ball(s*.125,-.283,.03,.066,.06,.062,W),ball(s*.122,-.332,.022,.032,.016,.032,IR),ball(s*.121,-.342,.022,.016,.01,.016,BK)]
        hd.append(tube([(s*.062,-.338,.062-(.018 if angry else 0)),(s*.125,-.355,.082),(s*.19,-.32,.066+(.02 if angry else 0))],[.016,.02,.014],S))
        z=.028 if angry else -.004;hd.append(tube([(s*.045,-.35,.108-z),(s*.125,-.352,.148),(s*.215,-.29,.152 if angry else .12)],[.012,.016,.008] if F else [.02,.026,.012],H))
        lids+=[ball(s*.125,-.283,.03,.071,.067,.066,S),tube([(s*.07,-.345,.012),(s*.125,-.353,.004),(s*.18,-.33,.012)],.008,H)]
        if F:eyes.append(tube([(s*.06,-.345,.068),(s*.125,-.36,.088),(s*.205,-.315,.08)],[.006,.01,.006],mat('lash','#1a0f0c',.5)))
    m0=[tube([(-.08,-.272,-.208),(0,-.308,-.19),(.08,-.272,-.208)],[.01,.018,.01],LP),tube([(-.065,-.272,-.222),(0,-.302,-.22),(.065,-.272,-.222)],[.01,.021,.01],LP)]
    m1=[ball(0,-.262,-.215,.075,.05,.062,mat('mouth','#3a0a0c',.5)),box(0,-.297,-.178,.1,.03,.024,mat('teeth','#efe9dc',.25),.008),ball(0,-.285,-.25,.045,.03,.02,mat('tongue','#b0504c',.4)),tube([(-.085,-.27,-.2),(0,-.318,-.155),(.085,-.27,-.2),(.05,-.29,-.265),(0,-.3,-.28),(-.05,-.29,-.265),(-.085,-.27,-.2)],.014,LP)]
    if p.get('mo') or p.get('be'):hd+=[fuse([tube([(0,-.362,-.135),(s*.08,-.35,-.15),(s*.165,-.29,-.18)],[.03,.045,.014] if p.get('mo') else [.02,.03,.014]) for s in(-1,1)],H,.011,2,.018,.03)]
    if p.get('be'):
        L=p.get('long',0);hd.append(fuse([ball(0,-.1,-.28,.2,.19,.14),ball(0,-.15,-.37-L*.1,.14,.13,.12+L*.16)]+[tube([(s*.3,-.03,.0),(s*.27,-.09,-.14),(s*.17,-.17,-.27)],[.04,.07,.08]) for s in(-1,1)],H,.016,3,.05,.045))
    if p.get('gl'):
        G=mat('gold','#6a5a3c' if F else '#2a2a2e',.25,Metallic=.8)
        for s in(-1,1):hd+=[torus(.088,.009,(s*.125,-.372,.025),(math.pi/2,0,0),G),tube([(s*.21,-.365,.03),(s*.33,-.12,.03)],.007,G)]
        hd.append(tube([(-.04,-.375,.04),(0,-.385,.05),(.04,-.375,.04)],.008,G))
    if p.get('ear'):hd+=[ball(s*.35,-.02,-.15,.028,.028,.028,mat('gold2','#d9a53a',.2,Metallic=1)) for s in(-1,1)]
    k=p['hs'];hat=p.get('hat')
    if k in('short','quiff','cap'):hd.append(shell(lambda c:c.z>-.06+max(0,-c.y+.02)*.78 and (not hat or c.z<.2),H,1.06,disp=.04,ds=.05))
    if k=='quiff' and not hat:hd.append(fuse([tube([(-.2,-.22,.27),(0,-.3,.36),(.2,-.24,.3)],[.07,.115,.07]),ball(0,-.05,.33,.24,.24,.1)],H,.015,2,.03,.04))
    if k in('sides','bald'):hd.append(shell(lambda c:c.z>-.14 and c.z<(.1 if k=='sides' else .02) and c.y>-.08,H,1.07,disp=.04,ds=.05))
    if k in('long','bob','pony'):
        hd.append(shell(lambda c:(c.z>-.0+max(0,-c.y-.06)*.72 or c.y>.05) and (not hat or c.z<.2),H,1.09,disp=.025))
        if k=='long':hd.append(fuse([tube([(s*.27,.08,.15),(s*.36,.05,-.15),(s*.36,-.02,-.45),(s*.31,-.08,-.68)],[.09,.12,.11,.045]) for s in(-1,1)]+[ball(0,.2,-.3,.3,.13,.36)],H,.02,4,.04,.08))
        if k=='bob':hd.append(fuse([tube([(s*.28,.05,.16),(s*.36,.0,-.05),(s*.33,-.07,-.24)],[.09,.115,.075]) for s in(-1,1)]+[ball(0,.18,-.12,.3,.14,.2)],H,.02,4,.03,.08))
        if k=='pony':hd.append(fuse([ball(0,.3,.2,.1),tube([(0,.32,.2),(.16,.42,.12),(.3,.4,-.12),(.36,.34,-.36)],[.08,.12,.1,.03])],H,.018,3,.03,.06))
    if k=='bun':hd+=[shell(lambda c:c.z>.0+max(0,-c.y-.05)*.7 or c.y>.1,H,1.05,disp=.02),fuse([ball(0,.16,.43,.17,.17,.14)],H,.015,2,.05,.04)]
    if k in('perm','curls'):
        random.seed(7);cur=[ball(0,.04,.06,.33,.33,.35)];lo=-.45 if F else -.1
        while len(cur)<90:
            a=random.uniform(0,6.283);z=random.uniform(lo,1);r=math.sqrt(max(0,1-z*z));q=Vector((r*math.cos(a)*.4,r*math.sin(a)*.4+.04,z*.42+.06))
            if q.y<-.17 and q.z<.24:continue
            cur.append(ball(*q,*[random.uniform(.065,.1) if F else random.uniform(.045,.07)]*1,seg=12))
        hd.append(fuse(cur,H,.017,1,.05,.03))
    def disc(r,z,h,m,y=0):o=lathe([(0,z),(r,z),(r+.008,z+.012),(r,z+h),(0,z+h)],m);o.location=(0,y,0);return o
    if hat in('cap','fisher'):
        C=cloth('hat','#1c2a3c' if hat=='fisher' else '#39434f');hd+=[fuse([ball(0,.02,.2,.37,.38,.19)],C,.018,3,.02,.1),fuse([ball(0,-.3,.17,.24,.17,.035)],C,.013,2)]
    if hat in('straw','summer'):
        C=mat('straw','#d9b566',.8,(6,60,60,1.0),7);hd+=[lathe([(0,.42),(.2,.42),(.27,.38),(.31,.2),(.55,.15),(.58,.16),(.57,.17),(.32,.22)],C,64,lambda a,z,r:0),lathe([(.275,.36),(.318,.2),(.325,.21),(.285,.36)],mat('band','#a8322a',.7))]
    if hat=='chef':
        C=cloth('hat','#f4f2ec');hd+=[disc(.33,.18,.2,C),fuse([ball(math.cos(a)*.2,math.sin(a)*.2,.47,.17) for a in[i*1.047 for i in range(6)]]+[ball(0,0,.52,.2)],C,.018,3)]
    if hat=='kalim':C=cloth('hat','#17161a');hd+=[disc(.33,.13,.42,C),disc(.4,.52,.06,C)]
    if hat=='veil':
        V=mat('veil','#ffffff',.6,Alpha=.55);o=shell(lambda c:c.y>-.02 and c.z>-.3,V,1.2,disp=.0);hd.append(o);hd.append(lathe([(.36,.2),(.42,-.2),(.5,-.8),(.56,-1.3)],V,48,lambda a,z,r:.03*math.sin(a*14)*(r>.4)));hd[-1].location=(0,.12,0)
        random.seed(3);hd+=[ball(math.cos(a)*.31,-.02+math.sin(a)*.31,.24,.05,.05,.045,mat('ros%d'%(i%2),('#f3b4c4','#ffffff')[i%2],.6)) for i,a in enumerate([3.3+i*.33 for i in range(9)])]
    if hat=='band':hd.append(torus(.335,.035,(0,0,.17),(math.radians(8),0,0),cloth('bnd','#c0322a'),(1,1.05,1)))
    if p.get('hx'):hd+=hatobjs(p['hx'])
    if p.get('hx')=='captain':hd+=[tube([(.05,-.3,-.2),(.12,-.46,-.24),(.16,-.54,-.2)],[.02,.024,.03],WD_()),lathe([(0,0),(.05,.0),(.062,.05),(.062,.13),(.045,.13),(.04,.06),(0,.05)],WD_(),24)];hd[-1].location=(.17,-.56,-.23)
    if p.get('fe'):
        random.seed(2);Fh=cloth('fh','#6a2a78');hd+=[lathe([(0,.66),(.27,.65),(.36,.57),(.43,.36),(.62,.29),(.63,.3),(.45,.41),(0,.6)],Fh,48)]+[tube([(.3,-.14,.46),(.4+k*.05,-.08+k*.06,.8+k*.03),(.54+k*.1,.04+k*.08,.92-k*.06)],[.02,.075,.012],mat('fth%d'%(k%2),('#e88ab0','#f6efe8')[k%2],.7,(60,60,6,.9))) for k in range(3)]
    TL=math.radians(-22);HB=(0,-.03,1.88);grp=lambda L:group(L,HB,(TL,0,0))
    up=[];g_head=grp(hd);g_eye=grp(eyes);g_lid=grp(lids);g_m0=grp(m0);g_m1=grp(m1)
    # σώμα
    up.append(tube([(0,.03,1.36),(0,.0,1.62),(0,-.02,1.78)],[.13,.105,.1] if F else [.155,.13,.125],S))
    c=p['c'];c2=p.get('c2','#ffffff');bodyc=c
    T=mat('top',c,.38,(9,9,9,.5),3,Coat_Weight=.25) if t=='leather' else cloth('top',c2 if t=='vest' else c)
    if t in('stripe','floral','leopard'):pattern(T,t,*((c,c2)))
    dress=t in('dress','floral','leopard','gown')
    if F:
        up.append(fuse([ball(0,-.02,1.22,.3*w,.21*w,.26),ball(-.115,-.13,1.2,.13,.12,.12),ball(.115,-.13,1.2,.13,.12,.12),ball(0,0,1.0,.255*w,.2*w,.2)]+([] if dress else [ball(0,0,.8,.3*w,.23*w,.17)]),T,.02,5,.02,.12))
    else:
        up.append(fuse([ball(0,0,1.24,.36*w,.23*w,.27),ball(0,-.045*w,1.0,.34*w,.27*w,.26),ball(0,0,.8,.31*w,.22*w,.16),ball(-.27*w,0,1.33,.13),ball(.27*w,0,1.33,.13)],T,.02,5,.03,.13))
    if dress:
        L=.02 if t=='gown' else .36;R=.66 if t=='gown' else .5;up.append(lathe([(.0,1.0),(.23*w,1.0),(.27*w,.92),(.36*w,.72),(R*.92*w,.36+(L-.36)*.55),(R*w+.02,L),(R*w,L-.01),(.3,.5)],T,96,lambda a,z,r:.045*math.sin(a*11+math.sin(a*3))*max(0,(1.0-z)/.65)*(r>.25)));up.append(tube([(math.cos(a)*.25*w,math.sin(a)*.205*w,.985) for a in[i*math.pi/8 for i in range(17)]],.026,cloth('belt','#f3b9cb' if t=='gown' else '#1d1512')))
    BT=mat('btn','#f4efe2',.3);fy=lambda z:-(.262 if not F else .215)*w
    if t in('shirt','polo','vest','cardigan','waiter','suit','leather','cook'):
        for i in range(2 if t=='polo' else 4):
            if t not in('suit','leather','waiter') or i<1:up.append(ball(0,fy(0)-.012+abs(i-1.6)*.012-(.05 if F and i<2 else 0),1.32-i*.14,.017,.01,.017,BT))
        for s in(-1,1):up.append(tube([(s*.03,-.2,1.44),(s*.12,-.16,1.5),(s*.14,.02,1.53)],[.022,.034,.03],T if t not in('suit','leather') else cloth('wh','#efe9dc')))
    if t in('sweater','stripe','sport'):up.append(tube([(math.cos(a)*.15,math.sin(a)*.14-.01,1.485) for a in[i*math.pi/8 for i in range(17)]],.03,cloth('nk',dk(c,.8))))
    if t in('vest','cardigan','suit','leather','waiter'):
        inner={'vest':None,'cardigan':c2,'suit':'#f4f1ea','leather':c2,'waiter':None}[t]
        if inner:up.append(fuse([ball(0,-.075*w-(.03 if F else 0),1.16,.13*w,.225*w,.33)],cloth('inn',inner),.018,3))
        if t in('vest','waiter'):
            V=cloth('v',c if t=='vest' else '#1b1a20')
            for s in(-1,1):up.append(fuse([ball(s*.2*w,-.06,1.13,.19*w,.24*w,.34),ball(s*.22*w,0,1.3,.14,.2,.16)],V,.02,4,.02,.1))
        if t in('suit','leather'):
            for s in(-1,1):up.append(fuse([tube([(s*.05,-.29*w-(.03 if F else 0),.98),(s*.12,-.27*w-(.03 if F else 0),1.22),(s*.11,-.17,1.45)],[.03,.05,.035])],cloth('lap',dk(c,.8)),.012,2))
        if t=='suit':up.append(tube([(0,-.27*w,1.42),(0,-.315*w,1.26),(0,-.33*w,1.05)],[.03,.035,.05],mat('tie',c2,.5)))
    if t in('waiter','tux'):up+=[ball(s*.055,-.205,1.44,.05,.025,.035,mat('bow','#a8221c' if t=='tux' else '#111114',.5)) for s in(-1,1)]
    if t=='tux':up.append(fuse([ball(0,-.075*w,1.18,.12*w,.225*w,.32)],cloth('inn','#f4f1ea'),.018,3))
    if t in('cook','apronf'):up.append(fuse([ball(0,-.085,.95 if t=='cook' else .9,.29*w,.245*w,.4 if t=='cook' else .34)],cloth('ap','#f1ede2'),.02,3,.03,.12))
    if t=='robe':
        up.append(lathe([(.0,1.3),(.3,1.25),(.33,1.0),(.38,.5),(.46,.03),(.44,.02),(.2,.5)],T,96,lambda a,z,r:.03*math.sin(a*8)*max(0,1.1-z)));GS=mat('silver','#c9ccd4',.2,Metallic=1);up+=[box(0,-.31,1.02,.035,.03,.2,GS,.008),box(0,-.312,1.05,.12,.03,.035,GS,.008),tube([(-.17,-.12,1.45),(-.1,-.28,1.25),(0,-.32,1.13),(.1,-.28,1.25),(.17,-.12,1.45)],.009,GS)]
    ex=p.get('ex')
    if ex=='navy':
        G2=mat('gold2','#d9a53a',.2,Metallic=1);up+=[ball(s*.17*w,-(.268-.02*abs(i-1))*w,1.22-i*.16,.03,.018,.03,G2) for s in(-1,1) for i in range(3)]+[box(s*.36*w,0,1.5,.2,.2,.035,G2,.012,(0,s*.35,0)) for s in(-1,1)]
    if ex=='sash':
        for j,cc in enumerate(('#f4f1ea','#1f5a9c','#f4f1ea')):up.append(tube([(math.cos(a)*(.372*w)+.0,math.sin(a)*(.285*w)-.02,1.12+.3*math.cos(a)+(j-1)*.075) for a in[i*math.pi/12 for i in range(25)]],[.045]*25,cloth('ss%d'%(j%2),cc),10,2))
        up.append(ball(-.38*w,-.05,.83,.09,.06,.09,mat('gold2','#d9a53a',.2,Metallic=1)))
    if ex=='strap':up.append(tube([(math.cos(a)*(.36*w),math.sin(a)*(.285*w)-.03,1.16+.28*math.cos(a)) for a in[i*math.pi/12 for i in range(25)]],[.026]*25,mat('stp','#2a1c14',.45),8,2))
    if ex=='pearls':
        up+=[ball(math.cos(a)*.2,-.09+math.sin(a)*.2,1.47-.12*max(0,-math.sin(a)),.034,.034,.034,mat('prl','#f4f1ea',.1,Coat_Weight=1)) for a in[i*6.283/20 for i in range(20)]]+[ball(.17,-.24,1.3,.05,.03,.05,mat('gold2','#d9a53a',.2,Metallic=1))]
    if ex=='open':
        up+=[fuse([ball(0,-.105*w,1.25,.1*w,.2*w,.2)],S,.016,3),tube([(-.13,-.2,1.44),(-.08,-.3,1.24),(0,-.33,1.16),(.08,-.3,1.24),(.13,-.2,1.44)],.014,mat('gold2','#d9a53a',.2,Metallic=1)),ball(0,-.345,1.14,.035,.015,.035,mat('gold2','#d9a53a',.2,Metallic=1)),torus(.285*w,.035,(0,0,.74),(0,0,0),mat('bl','#15100e',.4),(1,.76,1))]
    # πόδια σε τρία βήματα
    bare=dress or p.get('bare');LG=cloth('leg',p.get('leg') or (dk(c,.9) if t in('suit','tux') else '#2f3a4c' if not F else '#2a2a36'));SH=mat('shoe',p.get('shoe','#2a1a12' if not F else dk(c,.5)),.35,Coat_Weight=.3);legs=[]
    for q in(0,1,-1):
        L=[]
        for s in(-1,1):
            f=(-.05 if s<0 else .05)+(-.2*q*s);lift=.1 if q*s<0 else 0
            L.append(tube([(s*.15*w,0,.82),(s*.165*w,f*.45-(.05 if lift else 0),.46+lift*.5),(s*.165*w,f,.1+lift)],[.09,.082,.058] if bare else [.15*w**.5,.12,.1],S if bare else LG));L.append(fuse([ball(s*.175*w,f-.07,.06+lift,.088 if F else .095,.15 if F else .17,.068),ball(s*.175*w,f+.03,.085+lift,.075,.085,.08)],SH,.015,3))
        legs.append(L)
    # χέρια σε τέσσερις στάσεις
    sh=t in('dress','floral','leopard','polo','sport','tank','gown');SL=T;hx=(.27 if F else .33)*w;arms=[];anc=[]
    if t=='waiter':SL=cloth('sl','#f4f1ea')
    if t=='leather':SL=T
    ox_=.17+.35*w
    POS=[(ox_,-.06,.84),(.56,-.3,1.44),(.6,-.02,2.0),(.72,-.52,1.34)]
    def limb(s,h):
        a=Vector((s*hx,0,1.34));h=Vector(h);mid=(a+h)/2+Vector((s*(.13 if h.z<1.7 else .16),.08,-.1 if h.z<1.7 else -.06));q=(h-mid).normalized();L=[];rr=.86 if F else (1.25 if t=='tank' else 1)
        if sh:
            L+=[tube([a.lerp(mid,.2),mid,h],[.085*rr,.075*rr,.055*rr],S)]
            if t!='tank':L.append(tube([a,a.lerp(mid,.5)],[.13*rr,.115*rr],SL))
            else:L.append(ball(*a,.13,.13,.13,S))
        else:L+=[fuse([tube([a,mid,h],[.135*rr,.112*rr,.085*rr])],SL,.018,3,.028,.09),tube([h-q*.02,h+q*.015],.088*rr,SL)]
        pm=h+q*.1;fs=[ball(*pm,.072*rr,.072*rr,.082*rr),tube([h,pm],[.055*rr,.06*rr])];pv=q.cross(Vector((0,-1,0)));pv=pv.normalized() if pv.length>.1 else q.orthogonal().normalized();fw=pv.cross(q).normalized()
        for j in range(4):
            b=pm+pv*(-.05+j*.034)*rr+q*.05;fs.append(tube([b,b+q*.055+fw*.02,b+q*.05+fw*.075],[.021,.021,.018],seg=10,sub=4))
        fs.append(tube([pm-pv*.05,pm-pv*.085+q*.05+fw*.04],[.024,.02],seg=10,sub=4));L.append(fuse(fs,S,.0125,2));return L,pm
    left,_=limb(-1,(-ox_,-.06,.84))
    for P in POS:L,pm=limb(1,P);arms.append(L);anc.append(pm)
    return dict(up=up,heads=[g_head,g_eye,g_lid,g_m0,g_m1],legs=legs,arms=arms,left=left,anc=anc)
def hatobjs(k):
    '''καπέλα και αξεσουάρ στον χώρο του κεφαλιού'''
    Y='#ffffff';GO=lambda:mat('gold2','#d9a53a',.2,Metallic=1)
    def disc(r,z,h,m,y=0,r2=None):o=lathe([(0,z),(r,z),((r2 or r)+.008,z+h*.6),((r2 or r),z+h),(0,z+h)],m);o.location=(0,y,0);return o
    if k=='captain':return [lathe([(.355,.13),(.365,.15),(.365,.25),(.36,.26),(.3,.26)],cloth('nv','#18233f')),fuse([ball(0,.03,.33,.47,.46,.11),ball(0,-.02,.3,.38,.38,.09)],cloth('wt','#f2f0ea'),.018,4),fuse([ball(0,-.33,.14,.25,.16,.022)],mat('pk','#0c0c10',.12,Coat_Weight=1),.011,2),ball(0,-.385,.27,.06,.02,.065,GO()),torus(.366,.012,(0,0,.155),(0,0,0),GO())]
    if k in('sombrero','summer'):
        C=mat('straw'+k,'#c98f42' if k=='sombrero' else '#dcbc74',.8,(6,60,60,1.0),7);R=.74 if k=='sombrero' else .56;H=.74 if k=='sombrero' else .42;L=[lathe([(0,H),(.1 if H>.5 else .2,H),(.17 if H>.5 else .27,H-.05),(.33,.17),(R*.8,.12),(R,.2 if H>.5 else .13),(R+.02,.22 if H>.5 else .14),(R*.8,.14),(.34,.2)],C,72)]
        L.append(lathe([(.335,.17),(.345,.17),(.318,.28),(.3,.28)],cloth('bd'+k,'#b8281e' if H>.5 else '#1f4f94')))
        if H>.5:L+=[ball(math.cos(a)*(R+.0),math.sin(a)*(R+.0),.2,.035,.035,.035,mat('pp%d'%(i%3),('#b8281e','#f0ece0','#2f7d4f')[i%3],.7),None,12) for i,a in enumerate([j*6.283/24 for j in range(24)])]
        return L
    if k=='crown':
        bm=bmesh.new();n=80;lo=[];hi=[]
        for i in range(n):
            a=i*6.283/n;h=.2+.19*abs(((i/n*8)%1)*2-1);lo.append(bm.verts.new((math.cos(a)*.35,math.sin(a)*.35,.13)));hi.append(bm.verts.new((math.cos(a)*.4,math.sin(a)*.4,.13+h)))
        for i in range(n):bm.faces.new((lo[i],lo[(i+1)%n],hi[(i+1)%n],hi[i]))
        me=bpy.data.meshes.new('cr');bm.to_mesh(me);bm.free();o=add(me,'cr',GO());q=o.modifiers.new('s','SOLIDIFY');q.thickness=.02
        return [o,torus(.355,.022,(0,0,.15),(0,0,0),GO())]+[ball(math.cos(a)*.4,math.sin(a)*.4,.53,.032,.032,.032,mat('prl','#f4f1ea',.1,Coat_Weight=1)) for a in[i*.7854 for i in range(8)]]+[ball(math.cos(a)*.375,math.sin(a)*.375,.24,.036,.036,.042,mat('gem%d'%(i%2),('#b8141e','#1f55b0')[i%2],.05,Coat_Weight=1)) for i,a in enumerate([.39+i*.7854 for i in range(8)])]
    if k=='santa':
        F=mat('fur','#f4f2ee',.9,(16,16,16,1.1));return [fuse([ball(0,.02,.24,.36,.37,.16),tube([(0,.03,.3),(.08,.05,.5),(.3,.05,.52),(.47,.0,.32)],[.32,.24,.15,.07])],cloth('sr','#b8201a'),.018,5,.03,.12),fuse([tube([(math.cos(a)*.36,math.sin(a)*.37,.15) for a in[i*.3927 for i in range(17)]],.075)],F,.018,1,.04,.05),fuse([ball(.5,-.02,.24,.1)],F,.014,1,.04,.05)]
    if k=='wreath':
        random.seed(3);G_=mat('lf','#4c8a3c',.5);L=[]
        for i in range(60):a=i*6.283/30+random.uniform(-.06,.06);L.append(ball(math.cos(a)*.37,math.sin(a)*.37,.19+random.uniform(-.05,.06),.085,.03,.016,G_,(random.uniform(-.7,.7),random.uniform(-.7,.7),a+1.57+random.uniform(-.5,.5)),10))
        for i in range(12):
            a=i*.5236;c=(math.cos(a)*.41,math.sin(a)*.41,.21)
            for j in range(5):b=j*1.257;L.append(ball(c[0]+math.cos(b)*.036*abs(math.sin(a))+0,c[1]+math.cos(b)*.036*-math.cos(a),c[2]+math.sin(b)*.036,.028,.028,.028,mat('fw%d'%(i%3),('#f6f2ea','#e8a0b4','#e0b83a')[i%3],.6),None,10))
            L.append(ball(c[0]*1.05,c[1]*1.05,c[2],.02,.02,.02,mat('yc','#d9a020',.6),None,8))
        return L
    if k=='beret':return [fuse([ball(.05,.03,.3,.43,.42,.12),ball(-.02,.0,.22,.36,.36,.1)],cloth('brt','#7c1f24'),.018,5,.02,.1),tube([(.05,.03,.4),(.07,.03,.47)],[.022,.016],cloth('brt','#7c1f24'))]
    if k=='visor':return [torus(.365,.03,(0,.0,.16),(math.radians(5),0,0),cloth('vsb','#1c4a30'),(1,1.02,1.3)),fuse([ball(0,-.36,.15,.27,.2,.024)],mat('vis','#2f9a5a',.12,Coat_Weight=1),.011,2)]
    if k=='flat':
        C=cloth('flt','#5b5348');return [fuse([ball(0,.05,.29,.43,.44,.17),ball(0,-.16,.26,.36,.28,.12)],C,.018,4,.02,.1),fuse([ball(0,-.33,.16,.25,.17,.035)],cloth('flp','#463f36'),.013,2),ball(0,.04,.465,.03,.03,.02,C)]
    if k=='top':
        C=mat('tpk','#141318',.3,(60,60,8,.35),Coat_Weight=.3);return [lathe([(.33,.12),(.35,.14),(.335,.5),(.36,.78),(.35,.8),(0,.8)],C,64),lathe([(.33,.15),(.5,.13),(.56,.16),(.565,.175),(.5,.155),(.33,.18)],C,64,lambda a,z,r:0),lathe([(.352,.17),(.362,.18),(.352,.3),(.33,.3)],cloth('tpb','#a8221c'),64)]
    if k=='laurel':
        random.seed(5);L=[]
        for s in(-1,1):
            for i in range(13):
                a=math.radians(90)+s*(.35+i*.205);R=.385
                for q in(-1,1):L.append(ball(math.cos(a)*(R+.02*q),math.sin(a)*(R+.02*q),.2+.035*q+i*.006,.085,.032,.014,GO(),(q*.5,-.35*q,a+1.57*s+q*.45),12))
        return L+[torus(.375,.014,(0,0,.2),(0,0,0),GO())]
    if k=='shades':
        G_=mat('sh','#08080b',.05,Coat_Weight=1);return [fuse([ball(s*.128,-.365,.022,.108,.022,.078)],G_,.009,3) for s in(-1,1)]+[tube([(-.05,-.38,.045),(0,-.39,.055),(.05,-.38,.045)],.014,G_)]+[tube([(s*.22,-.35,.045),(s*.35,-.1,.04)],.014,G_) for s in(-1,1)]
    if k=='mask':
        P=mat('msk','#5c2a94',.35,(9,9,9,.3),Coat_Weight=.5);L=[]
        for s in(-1,1):
            L+=[tube([(s*.125+math.cos(a)*.088,-.352+abs(math.cos(a))*.02,.03+math.sin(a)*.066) for a in[i*.3927 for i in range(17)]],.034,P,12,3),fuse([tube([(s*.21,-.32,.06),(s*.3,-.22,.12),(s*.36,-.15,.2)],[.05,.04,.012])],P,.012,2),tube([(s*.125+math.cos(a)*.13,-.375+abs(math.cos(a))*.05,.03+math.sin(a)*.105) for a in[i*.3927 for i in range(17)]],.009,GO(),8,3)]
        for i,(x,c) in enumerate(((-.12,'#e0b83a'),(0,'#d9486c'),(.12,'#2f8f8a'))):L.append(tube([(x*.4,-.38,.13),(x,-.36,.32),(x*2.1,-.27,.52)],[.022,.06,.015],mat('fe%d'%i,c,.7,(60,60,6,.9))))
        return L
    if k=='chef':
        C=cloth('hat','#f4f2ec');return [disc(.36,.13,.27,C)]+[fuse([ball(math.cos(a)*.22,math.sin(a)*.22,.48,.18) for a in[i*1.047 for i in range(6)]]+[ball(0,0,.54,.22)],C,.018,3)]
    if k=='kalim':C=cloth('hat','#17161a');return [disc(.365,.1,.44,C,r2=.4),disc(.46,.52,.06,C)]
    if k=='veil':
        V=mat('veil','#ffffff',.6,Alpha=.6);random.seed(3);o=lathe([(.3,.3),(.38,.14),(.46,-.2),(.54,-.8),(.6,-1.25)],V,96,lambda a,z,r:.03*math.sin(a*16)*(r>.4)*(z<.1));bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<.06],context='VERTS');bm.to_mesh(o.data);bm.free();o.location=(0,.04,0)
        return [o]+[ball(math.cos(a)*.36,-.0+math.sin(a)*.36,.22+random.uniform(-.02,.03),.058,.058,.05,mat('ros%d'%(i%2),('#f0a8bc','#ffffff')[i%2],.6)) for i,a in enumerate([3.0+i*.31 for i in range(12)])]
def lights():
    def area(l,t,e,c,sz):
        d=bpy.data.lights.new('a','AREA');d.energy=e;d.color=c;d.size=sz;o=bpy.data.objects.new('a',d);col.objects.link(o);o.location=l;o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
    area((-5,-4,8),(0,0,.8),760,(1,.88,.7),1.6);area((6,-7,8),(0,0,.8),330,(.74,.85,1),5)
    sun=bpy.data.lights.new('s','SUN');sun.energy=1.6;sun.angle=.05;sun.color=(1,.84,.64);o=bpy.data.objects.new('s',sun);col.objects.link(o);o.rotation_euler=(math.radians(38),math.radians(-28),0)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.7,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
def camera(cw,ch,ax,ay,px,smp=40):
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(cw,ch);o=bpy.data.objects.new('c',cam);col.objects.link(o);sc.camera=o;up=Vector((0,SI,CO));d=Vector((0,-CO,SI));o.location=Vector((cw/2-ax,0,0))+up*(ay-ch/2)+d*20;o.rotation_euler=(math.radians(90)-TH,0,0)
    r=sc.render;r.engine='CYCLES';sc.cycles.samples=smp;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.caustics_reflective=sc.cycles.caustics_refractive=False;r.film_transparent=True;r.resolution_x=round(cw*px);r.resolution_y=round(ch*px);r.image_settings.color_mode='RGBA';r.use_persistent_data=True;v=sc.view_settings;v.view_transform='AgX';v.look='AgX - Medium High Contrast';v.exposure=.35
def shot(f):sc.render.filepath=f;bpy.ops.render.render(write_still=True)
def kids(o):return [o]+[k for c in o.children for k in kids(c)]
OV={'me':['captain','sombrero','crown','santa','wreath','summer','shades','mask','kaskol'],'cook':['chef'],'bride':['veil'],'papas':['kalim']}
KOM=lambda z:Matrix.Translation((1.2*z,.0,.3*z))@Matrix.Rotation(math.radians(82),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Diagonal((z,z,z,1))
def hats(out,nm,B,root,z,allo,vis):
    '''μόνο το καπέλο, κομμένο εκεί που το κρύβει το κεφάλι'''
    head=B['heads'][0];ks=kids(head)
    hold=[k for k in ks if k.type=='MESH' and k.data.materials and not k.data.materials[0].name.startswith('hr_')]+[k for o in B['up'] for k in kids(o)]
    for k in hold:k.is_holdout=True
    M=root.matrix_world.copy();R=root.rotation_euler.copy()
    for h in OV[nm]:
        if h=='kaskol':
            C=cloth('ks','#1f4f94');W_=cloth('ksw','#f0ece0');o=[fuse([tube([(math.cos(a)*.19,math.sin(a)*.18-.02,1.5+.02*math.sin(a*2)) for a in[i*.3927 for i in range(17)]],.085)],C,.018,3,.02,.08),fuse([tube([(.09,-.2,1.47),(.13,-.36,1.25),(.14,-.36,.95)],[.075,.08,.075])],C,.016,3,.02,.08)]+[fuse([tube([(.14,-.365,z0),(.14,-.365,z0-.05)],.081)],W_,.014,1) for z0 in(1.12,1.0)];g=bpy.data.objects.new('hh',None);col.objects.link(g)
            for q in o:q.parent=g
            g.parent=root
        else:
            g=group(hatobjs(h),tuple(head.location),tuple(head.rotation_euler));g.parent=root
        gk=kids(g);vis([]) ;hv=hold if h!='veil' else hold+[]
        for k in hv+gk:k.hide_render=False
        shot(f'{out}/w_{h}.png');e=head.rotation_euler.copy();g0=g.rotation_euler.copy()
        head.rotation_euler=(math.radians(-4),0,0)
        if h!='kaskol':g.rotation_euler=(math.radians(-4),0,0)
        root.matrix_world=KOM(z);shot(f'{out}/w_{h}_ko.png');root.matrix_world=M;head.rotation_euler=e;bpy.context.view_layer.update()
        for k in gk:k.hide_render=True
        for k in gk:bpy.data.objects.remove(k)
    for k in hold:k.is_holdout=False
if __name__=='__main__':
    P=json.load(open('people.json'));out=sys.argv[1];names=sys.argv[2:]
    for nm in names:
        for o in list(bpy.data.objects):bpy.data.objects.remove(o)
        MATS.clear();p=P[nm];B=build(p);z=p.get('z',1)*1.05;root=bpy.data.objects.new('root',None);col.objects.link(root)
        allo=B['up']+B['heads']+sum(B['legs'],[])+sum(B['arms'],[])+B['left']
        for o in allo:o.parent=root
        root.scale=(z,)*3;root.rotation_euler=(0,0,math.radians(12));lights();camera(CW,CH,AX,AY,PX)
        G,E,LI,M0,M1=[kids(h) for h in B['heads']]
        def vis(on):
            on=set(on)
            for o in allo:
                for k in kids(o):k.hide_render=k not in on
        base=B['up']+B['left']+G
        for i in range(3):vis(B['legs'][i]);shot(f'{out}/{nm}_l{i}.png')
        for i in range(4):vis(base+B['arms'][i]+E+(M1 if i>1 else M0));shot(f'{out}/{nm}_u{i}.png')
        bpy.context.view_layer.update();an=[]
        for q in B['anc']:
            v=root.matrix_world@q;an.append([round(v.x,3),round(-(v.y*SI+v.z*CO),3)])
        # ξαπλωμένος: κεφάλι αριστερά, πρόσωπο πάνω
        if nm in OV:hats(out,nm,B,root,z,allo,vis)
        for h in B['heads']:h.rotation_euler=(math.radians(-4),0,0)
        root.matrix_world=Matrix.Translation((1.2*z,.0,.3*z))@Matrix.Rotation(math.radians(82),4,'Z')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Diagonal((z,z,z,1));vis(base+B['arms'][0]+LI+M1+B['legs'][1]);shot(f'{out}/{nm}_ko.png')
        json.dump(an,open(f'{out}/{nm}.json','w'));print('ΕΤΟΙΜΟ',nm,flush=True)
