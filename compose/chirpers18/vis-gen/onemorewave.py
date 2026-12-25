"""Lift · The last house. Green Again 10v12d2 · 5a19c81f9462165fd601c561f2269492dfd6a71c.
A physical miniature, in metres scaled to a toy theatre. Head, spine, eyelids,
pupils, hinged whistle, semaphore, wrists and primary feathers have separate pivots.
"""
from math import sin,cos,pi,tau,sqrt,atan2
from mathutils import Vector, Matrix, Euler
import bpy,bmesh,sys,math,random,time,json
from pathlib import Path
argv=sys.argv[sys.argv.index('--')+1:]
base=Path(argv[0]);width=int(argv[1]);samples=int(argv[2]);frames=list(map(int,argv[3:]))
assert not base.exists()
base.mkdir(mode=0o700)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;R=sc.render
R.engine='CYCLES';sc.cycles.device='CPU'
R.threads_mode='FIXED';R.threads=4
R.resolution_percentage=100;R.resolution_x=width;R.resolution_y=width*9//16;R.fps=27
R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA'
R.film_transparent=True;R.use_persistent_data=True;R.use_overwrite=False
sc.cycles.samples=samples;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=2
sc.cycles.use_adaptive_sampling=False;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.denoising_use_gpu=False
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.world=bpy.data.worlds.new("Dusk");sc.world.color=(.165,.217,.361)
rnd=random.Random(18)
def mat(label,c,r=.4,m=0,g=0,grain=0):
    a=bpy.data.materials.new(label);a.use_nodes=True
    tree=a.node_tree;p=tree.nodes.get('Principled BSDF')
    for k,v in [('Base Color',(*c,1)),('Roughness',r),('Metallic',m),('Emission Color',(*c,1)),('Emission Strength',g)]:p.inputs[k].default_value=v
    if grain:
        n=tree.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=grain;n.inputs['Detail'].default_value=3.4
        b=tree.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.22;b.inputs['Distance'].default_value=.006
        tree.links.new(n.outputs['Fac'],b.inputs['Height']);tree.links.new(b.outputs[0],p.inputs['Normal'])
    return a
leaf=mat('Lacquer',(.27,.59,.036),.32,.04,0,61)
moss=mat('Earthen jade',(.033,.23,.053),.36,.07,0,65)
lime=mat('Spring buds',(.66,.78,.073),.4)
cream=mat('Parchment',(.94,.639,.247),.37,0,0,24)
lip=mat('Madder',(.099,.023,.009))
night=mat('Wool',(.008,.037,.073),.56,.04,0,93)
bottle=mat('Epaulettes',(.008,.137,.117),.326,.22,0,41)
pitch=mat('Visor',(.005,.007,.012),.189,.23)
stripe=mat('Bone china',(.89,.843,.64),.26,.15)
gold=mat('Gold leaf',(.908,.481,.089),.216,.8,0,44)
ochre=mat('Topaz',(.9,.39,.025),.183,.36,.13)
black=mat('Onyx',(.002,.004,.008),.135,.06)
glint=mat('Window',(.85,.95,1),.19,0,3.1)
red=mat('Saffron piping',(.57,.037,.009),.38,.26)
amber=mat('Lamp wick',(1,.512,.062),.21,.06,3.8)
blue=mat('Flight enamel',(.012,.159,.246),.235,.53)
teal=mat('Primary',(.053,.41,.48),.32,.58)
def obj(name,data):
    o=bpy.data.objects.new(name,data);sc.collection.objects.link(o);return o
bones={}
def bone(k,p,root=None):
    bones[k]=Vector(p),root
bone('root',(0,0,0));bone('spine',(0,0,.53),'root');bone('head',(0,0,1.62),'spine');bone('whistle',(0,-.648,1.831),'head');bone('gular',(0,-.23,1.67),'spine')
for d in [-1,1]:
    bone('eye'+str(d),(.482*d,-.42,2.31),'head')
    bone('lid'+str(d),(.482*d,-.424,2.31),'head')
    bone('arm'+str(d),(.63*d,0,1.27),'spine')
    bone('wrist'+str(d),(1.148*d+.57*(d>0)-.154*(d<0),-.42,1.13),'arm'+str(d))
for j in range(4):bone('finger'+str(j),(-1.316+(j-1.5)*.077,-.491,1.233),'wrist-1')
bone('signal',(1.76,-.51,1.13),'wrist1')
bone('swift',(0,0,0))
for j in [-1,1]:
    bone('wing'+str(j),(0,.054*j,.025),'swift')
    bone('tip'+str(j),(-.13,.46*j,.25),'wing'+str(j))
bone('room',(0,0,0))
bone('passenger',(0,-.069,-.054),'room')
bone('waving',(.028,-.08,-.051),'passenger')
for i in [-1,1]:
    bone('door'+str(i),(1.76+.39*i,-.939,2.13),'signal')
    bone('foot'+str(i),(.052,.063*i,-.078),'swift')
bone('pin',(1.76,-.73,1.825),'signal')
arm=obj("Keeper and swift",bpy.data.armatures.new("Jointed marionettes"))
sc.view_layers[0].objects.active=arm;arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
for k,(p,parent) in bones.items():
    b=arm.data.edit_bones.new(k);b.head=p;b.tail=p+Vector((0,0,.16))
    if parent:b.parent=arm.data.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT')
def place(o,k,p,m,rot=(0,0,0)):
    b=arm.data.bones[k]
    o.parent=arm;o.parent_type='BONE';o.parent_bone=k
    o.matrix_parent_inverse=(b.matrix_local @ Matrix.Translation((0,b.length,0))).inverted()
    o.location=p;o.rotation_euler=rot;o.data.materials.append(m)
    return o
cache={}
def geom(key,fn):
    if key not in cache:
        me=bpy.data.meshes.new(str(key));bm=bmesh.new();fn(bm)
        for f in bm.faces:f.smooth=True
        bm.to_mesh(me);bm.free();cache[key]=me
    return cache[key].copy()
def ball(k,p,r,m,rot=(0,0,0)):
    u=40 if max(r)>.23 else 22 if max(r)>.05 else 12
    a=geom(u,lambda b:bmesh.ops.create_uvsphere(b,u_segments=u,v_segments=u//2,radius=1))
    o=place(obj(k,a),k,p,m,rot);o.scale=r;return o
def stick(k,a,b,r,m):
    v=Vector(b)-Vector(a)
    return ball(k,(Vector(b)+Vector(a))/2,(r,r,v.length/2+r*.31),m,v.to_track_quat('Z','Y').to_euler())
def tube(k,points,r,m,loop=False):
    c=bpy.data.curves.new(k,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.use_fill_caps=True
    s=c.splines.new('POLY');s.points.add(len(points)-1)
    for p,x in zip(s.points,points):p.co=(*x,1)
    s.use_cyclic_u=loop
    return place(obj(k,c),k,(0,0,0),m)
def ring(k,p,rx,rz,r,m,flat=False):
    return tube(k,[(p[0]+rx*cos(i*tau/56),p[1]+(rz*sin(i*tau/56) if flat else 0),p[2]+(0 if flat else rz*sin(i*tau/56))) for i in range(56)],r,m,True)
def block(k,p,s,m,rot=(0,0,0),r=.02):
    a=geom('brick',lambda b:bmesh.ops.create_cube(b,size=2))
    for v in a.vertices:v.co=[v.co[j]*s[j] for j in range(3)]
    for f in a.polygons:f.use_smooth=False
    o=place(obj(k,a),k,p,m,rot);b=o.modifiers.new("rolled edge","BEVEL");b.width=r;b.segments=3
    return o
# Speckled face, a glossy, horizontal pupil inside a mobile golden eye.
ball('head',(0,0,2.028),(.99,.673,.546),leaf)
ball('head',(0,-.174,1.922),(.916,.62,.346),cream)
ball('head',(0,-.229,2.036),(.932,.64,.292),leaf)
for i in [-1,1]:
    x=.482*i;eye='eye'+str(i);lid='lid'+str(i)
    ball('head',(x,-.248,2.325),(.414,.421,.431),leaf)
    ball('head',(x,-.419,2.315),(.37,.315,.376),moss)
    ball(eye,(x,-.472,2.31),(.337,.329,.338),ochre)
    ball(eye,(x,-.699,2.309),(.305,.117,.238),gold)
    for j in range(36):
        a=j*tau/36
        u=cos(a);v=sin(a)
        stick(eye,(x+.195*u,-.79,2.31+.133*v),(x+.288*u,-.738,2.31+.219*v),.0093,[cream,ochre,lip][j%3])
    ball(eye,(x,-.758,2.31),(.278,.066,.163),pitch)
    ball(eye,(x,-.79,2.324),(.251,.052,.131),black)
    ball(eye,(x+.112,-.926,2.391),(.061,.013,.035),glint,(0,-.21,0))
    ball(eye,(x+.058,-.846,2.34),(.013,.011,.012),glint)
    # Modelled hemispherical lid with a rolled wet margin, pivoting over the eyeball.
    verts=[];faces=[]
    for j in range(13):
        h=pi*.482*j/12
        for k in range(48):
            a=tau*k/48
            verts.append((x+.379*cos(h)*sin(a),-.448-.453*cos(h)*cos(a),2.31+.422*sin(h)))
            if j:
                q=(j-1)*48+k;w=(j-1)*48+(k+1)%48
                faces.append((q,w,w+48,q+48))
    mesh=bpy.data.meshes.new("hood");mesh.from_pydata(verts,[],faces);mesh.update()
    for f in mesh.polygons:f.use_smooth=True
    place(obj("lid",mesh),lid,(0,0,0),moss)
    tube(lid,verts[:48],.016,lime,True)
    ball('head',(.119*i,-.866,2.052),(.046,.013,.022),lip,(0,.34*i,0))
    for j in range(28):
        a=rnd.uniform(.28,.81)*i
        z=rnd.uniform(1.973,2.126)
        y=-.229-.64*sqrt(max(.01,1-(a/.932)**2-((z-2.036)/.292)**2))
        r=rnd.uniform(.007,.022)
        ball('head',(a,y,z),(r,r*.6,r*.73),[lime,moss,cream][j%3])
    ball('head',(.906*i,-.115,2.107),(.063,.153,.169),moss)
    ball('head',(.951*i,-.115,2.107),(.031,.091,.104),gold)
tube('head',[(.886*sin(a),-.143-.636*cos(a),1.837+.103*sin(a)**2) for a in [-1.39+j*.04344 for j in range(65)]],.019,lip)
# Shako, brass heraldic feathers.
ball('head',(0,.084,2.718),(.68,.52,.164),night)
ball('head',(0,.04,2.837),(.828,.633,.183),night,(0,-.061,0))
ring('head',(0,.04,2.812),.814,.617,.018,gold,True)
ball('head',(0,-.397,2.698),(.523,.452,.053),pitch,(-.095,0,0))
ring('head',(0,-.394,2.689),.519,.45,.013,gold,True)
ball('head',(0,-.607,2.846),(.095,.035,.095),gold)
ball('head',(0,-.645,2.846),(.056,.021,.056),red)
for d in [-1,1]:
    for j in range(4):stick('head',(.062*d,-.589,2.805+j*.019),((.28+j*.028)*d,-.537,2.818+j*.035),.018,gold)
# Whistle on a moving jaw, with a pea visible in the slot
stick('whistle',(0,-.761,1.863),(0,-.979,1.864),.068,gold)
ball('whistle',(0,-1.033,1.861),(.109,.128,.127),gold)
for d in [-1,1]:
    ball('whistle',(.092*d,-1.033,1.861),(.028,.083,.083),red)
block('whistle',(0,-1.148,1.89),(.05,.014,.023),lip,r=.009)
ring('whistle',(0,-1.07,1.724),.034,.039,.009,gold)
# Ribbed throat, double-breasted road coat and enamel stripes.
ball('spine',(0,.039,.911),(.747,.535,.871),night)
ball('spine',(0,-.326,.874),(.442,.259,.685),red)
for j in range(6):
    ball('gular',(0,-.276,1.356+j*.071),(.383+j*.008,.326+j*.008,.131),cream)
for d in [-1,1]:
    i=str(d);k='arm'+i;w='wrist'+i
    tube('spine',[(d*(.338+.057*sin(j*pi/22)),-.443,.302+j*.048) for j in range(24)],.023,gold)
    for j in range(9):
        block('spine',(.491*d,-.373,.41+.099*j),(.093,.037,.048),stripe if j%2 else pitch,(0,0,.337*d),.012)
    for j in range(4):
        ball('spine',(.222*d,-.555,.52+j*.19),(.054,.035,.054),gold)
    ball('spine',(.593*d,-.044,1.299),(.251,.309,.173),bottle)
    elbow=(.956*d+.291*(d>0),-.102,.899)
    stick(k,(.601*d,0,1.317),elbow,.201,bottle)
    stick(k,elbow,(1.146*d+.57*(d>0)-.154*(d<0),-.435,1.141),.172,night)
    ball(k,elbow,(.168,.171,.16),bottle)
    for j in range(5):
        ball(k,(d*(1.014+.022*j)+(.39+j*.029)*(d>0)-(.038+j*.021)*(d<0),-.215-.039*j,.966+.028*j),(.177,.045,.167),stripe if not j%2 else pitch,(-.561,.14*d,.49*d))
    ball(w,(1.162*d+.57*(d>0)-.154*(d<0),-.446,1.15),(.197,.141,.174),moss)
    if d<0:
        for j in range(4):
            x=-1.316+(j-1.5)*.077
            kn='finger'+str(j)
            stick(kn,(x,-.491,1.233),(x,-.502,1.394+.024*sin(j)),.041,leaf)
            ball(kn,(x,-.502,1.394+.024*sin(j)),(.047,.048,.048),lime)
        stick(w,(-1.227,-.485,1.128),(-1.083,-.523,1.216),.049,leaf)
        ball(w,(-1.083,-.523,1.216),(.052,)*3,lime)
    for j in (range(4) if d>0 else []):
        x=d*(1.129+j*.021)+.57*(d>0)
        stick(w,(x,-.536,1.033+j*.061),(1.279*d+.57*(d>0),-.584,1.077+j*.064),.04,leaf)
        ball(w,(1.27*d+.57*(d>0),-.584,1.078+j*.064),(.054,.046,.049),lime)
    ball('root',(.31*d,0,.025),(.19,.165,.37),moss)
stick('signal',(1.76,-.51,.65),(1.76,-.51,2.091),.049,gold)
for j in range(9):
    block('signal',(1.76,-.51,1.27+j*.068),(.049,.049,.033),pitch if j%2 else stripe,r=.011)
# Round railway cabinet. Two enamel doors open away from the centre,
# showing the inside instead of just dissolving the bird emblem.
walnut=mat('Sapele',(.144,.031,.012),.39,.16,0,51)
turq=mat('Celadon',(.061,.391,.311),.27,.37,0,86)
moon=mat('Mica',(.796,.502,.16),.341,.37,1.3)
blackblue=mat('Ash',(.004,.022,.061),.28,.16)
marmalade=mat('Mac',(.967,.476,.012),.421,.007,.24)
paper=mat('Linen',(.884,.693,.362),.439,.061,.084,121)
thin=mat('Filigree',(.989,.738,.223),.329,.477,.41)
opal=mat('Moonstone',(.079,.733,.894),.267,.09,1.1)
def facet(k,verts,m,thickness=.005):
    mesh=bpy.data.meshes.new(k);mesh.from_pydata(verts,[],[tuple(range(len(verts)))]);mesh.update()
    a=place(obj(k,mesh),k,(0,0,0),m)
    if thickness:
        b=a.modifiers.new("Rim","SOLIDIFY");b.thickness=thickness;b.offset=0
        e=a.modifiers.new("Burnish","BEVEL");e.width=thickness*.34;e.segments=2
    return a
for y,m,rad in [(-.484,night,.542),(-.558,red,.503),(-.589,blackblue,.411)]:
    ball('signal',(1.76,y,2.13),(rad,.05,rad),m)
    ring('signal',(1.76,y-.035,2.13),rad,rad,.018,gold)
for radius in (.344,.372):ring('signal',(1.76,-.643,2.13),radius,radius,.007,thin)
for j in range(48):
    a=tau*j/48
    def dial(r,y):return (1.76+r*cos(a),y,2.13+r*sin(a))
    stick('signal',dial(.268,-.64),dial(.341,-.64),.006,ochre if j%3 else gold)
    ball('signal',dial(.455,-.617),(.014 if j%2 else .023,)*3,moon if j%2 else amber)
    if not j%4:stick('signal',dial(.502,-.582),dial(.533,-.586),.012,gold)
for i in [-1,1]:
    k='door'+str(i)
    for z in (1.968,2.297):
        block('signal',(1.76+i*.387,-.759,z),(.024,.178,.025),walnut)
        stick(k,(1.76+i*.39,-.941,z-.045),(1.76+i*.39,-.941,z+.046),.025,gold)
    for r,y,m in [(.396,-.943,bottle),(.358,-.963,ochre)]:
        rim=[(1.76+.005*i+r*cos(v)*i,y,2.13+r*sin(v)) for v in [-pi/2+j*pi/48 for j in range(49)]]
        facet(k,rim,m,.02);tube(k,rim,.011,gold,True)
    for j in range(8):
        inside=(1.76+.027*i,-.983,2.06+j*.012)
        end=(1.76+i*(.16+j*.026),-.983,2.076+j*.031)
        stick(k,inside,end,.018,blackblue)
        stick(k,(inside[0],-.926,inside[2]),(end[0],-.926,end[2]),.012,turq)
    for j in range(9):
        a=j*pi/11-pi*.363
        ball(k,(1.76+i*.314*cos(a),-.92,2.13+.314*sin(a)),(.012,)*3,opal)
    ball(k,(1.76+i*.027,-.997,2.105),(.023,.027,.118),blackblue)
    ball(k,(1.76+i*.027,-1.015,2.215),(.026,.023,.046),night)
    ring(k,(1.76+i*.064,-.994,1.964),.018,.024,.006,gold)
    stick('pin',(1.76+i*.172,-.737,1.825),(1.76+i*.172,-.737,1.996),.016,gold)
block('pin',(1.76,-.735,1.956),(.179,.086,.021),gold)
ball('pin',(1.76,-.842,1.932),(.05,.021,.049),opal)
# The inside of the room really is a room. Window sash, scalloped shade,
# copper kettle on the hob, green panelling, last passenger with a waved goodbye.
block('room',(0,.046,-.019),(.128,.012,.126),turq)
block('room',(0,.029,-.008),(.106,.007,.096),amber)
for i in [-1,1]:
    block('room',(.123*i,-.016,-.024),(.012,.071,.124),walnut)
    block('room',(.116*i,-.091,-.018),(.009,.009,.123),thin)
    block('room',(i*.106,.011,-.008),(.006,.007,.095),walnut)
    block('room',(.076*i,-.016,.138),(.103,.102,.013),red,(0,i*.533,0))
    for j in range(6):
        x=.019+i*.0+j*.027
        stick('room',(x*i,-.112,.193-.585*x),(x*i,.078,.193-.585*x),.0053,gold)
    for j in range(4):
        ball('room',(i*(.016+j*.029),-.099,.088),(.016,.009,.019),paper)
    stick('room',(.157*i,-.122,.094),(0,-.122,.19),.008,thin)
for x in [-.056,0,.056]:block('room',(x,.013,-.008),(.0035,.005,.091),blackblue)
for z in [-.058,.019,.071]:block('room',(0,.011,z),(.103,.006,.003),walnut)
for z in [-.15,-.123,.104]:block('room',(0,-.023,z),(.146,.093,.0085),gold if z!=-.123 else walnut)
block('room',(-.075,.012,.177),(.021,.021,.048),walnut)
block('room',(-.075,.012,.228),(.026,.024,.007),thin)
ring('room',(0,0,.225),.032,.035,.008,gold)
block('room',(.078,-.027,-.101),(.032,.041,.031),blackblue)
ball('room',(.083,-.046,-.055),(.021,.022,.017),gold)
ring('room',(.087,-.06,-.035),.013,.014,.003,lip)
stick('room',(.067,-.046,-.052),(.049,-.046,-.033),.004,thin)
ball('passenger',(-.008,-.066,-.075),(.033,.028,.049),marmalade)
ball('passenger',(-.01,-.068,-.005),(.027,.021,.029),lip)
ball('passenger',(-.01,-.082,-.008),(.021,.018,.021),cream)
ball('passenger',(-.01,-.073,.015),(.042,.037,.009),marmalade)
ball('passenger',(-.01,-.073,.022),(.027,.023,.019),marmalade)
for d in [-1,1]:
    ball('passenger',(-.009+d*.009,-.099,-.004),(.004,.004,.004),black)
    stick('passenger',(-.01+d*.013,-.073,-.099),(-.01+d*.018,-.075,-.122),.006,night)
for d in [-1,1]:
    ring('passenger',(-.01+d*.0099,-.103,-.004),.0091,.0083,.0013,lip)
    ball('passenger',(-.011+d*.009,-.104,-.001),(.0016,.0009,.0015),glint)
    ball('passenger',(-.011+d*.025,-.082,-.016),(.0058,.008,.021),walnut)
    ball('passenger',(-.011+d*.025,-.082,-.028),(.007,.009,.005),red)
    ball('passenger',(-.01+d*.014,-.086,-.119),(.011,.015,.007),lip)
    stick('passenger',(-.014+d*.017,-.091,-.037),(-.008,-.094,-.049),.006,bottle)
    ball('passenger',(-.01+d*.014,-.096,-.011),(.004,.002,.003),red)
ball('passenger',(-.01,-.104,-.008),(.004,.003,.004),ochre)
tube('passenger',[(-.01+j*.001,-.102,-.016+j*j*.000069) for j in range(-7,8)],.0015,lip)
ring('passenger',(-.01,-.073,.02),.027,.027,.005,bottle,True)
# A teaspoon and saucer on the other side of a lit sash.
ball('room',(-.078,-.05,-.112),(.028,.024,.004),paper)
ball('room',(-.082,-.051,-.097),(.014,.013,.014),stripe)
ring('room',(-.081,-.052,-.089),.014,.013,.002,gold,True)
ring('room',(-.067,-.051,-.095),.007,.007,.002,cream)
stick('room',(-.081,-.049,-.097),(-.096,-.048,-.069),.0019,gold)
for j in range(3):ball('passenger',(-.009,-.094,-.052-j*.019),(.0038,)*3,red)
stick('waving',(.012,-.078,-.054),(.042,-.094,-.016),.009,marmalade)
ball('waving',(.043,-.094,-.012),(.008,.008,.012),paper)
stick('passenger',(-.023,-.076,-.041),(-.049,-.094,-.069),.01,marmalade)
ring('room',(0,-.121,.134),.016,.016,.004,gold)
ball('room',(0,-.119,.134),(.012,.007,.012),opal)
ball('swift',(0,0,0),(.326,.111,.114),blue)
ball('swift',(.223,0,.035),(.127,.126,.12),night)
stick('swift',(.305,0,.018),(.445,0,-.01),.031,gold)
for d in [-1,1]:
    ball('swift',(.249,.107*d,.047),(.039,.025,.039),gold)
    ball('swift',(.259,.127*d,.05),(.026,.017,.026),black)
    stick('swift',(-.183,0,0),(-.576,.162*d,.069),.046,teal)
    k='wing'+str(d);tip='tip'+str(d)
    for j in range(7):
        p=(.162-j*.046,0,.014)
        q=(.046-.049*j,.51*d,.264)
        stick(k,p,q,.058,teal if j%2 else blue)
        stick(tip,q,(.004-.124*j,d*(.996-.049*j),.414+.022*j),.042,[gold,blue,teal][j%3])
    k='foot'+str(d)
    stick(k,(.048,.055*d,-.072),(.025,.031*d,-.157),.009,gold)
    tube(k,[(.025,.031*d,-.157),(.025,.024*d,-.17),(.011,.021*d,-.185),(-.009,.019*d,-.174)],.0056,gold)
    for j in range(8):
        x=-.04-j*.054
        stick('swift',(x,.026*d,.037),(x-.123,(.057+j*.012)*d,.059),.013,gold if j%3==0 else blue)
    ball('swift',(.275,.126*d,.058),(.011,)*3,glint)
def light(k,p,c,power,size):
    a=obj(k,bpy.data.lights.new(k,'AREA'));a.location=p;a.data.color=c;a.data.energy=power;a.data.size=size
    a.rotation_euler=(Vector((0,0,1.85))-Vector(p)).to_track_quat('-Z','Y').to_euler()
light("Late sun",(-3.1,-4.13,5.41),(1,.754,.532),580,3.1)
light("River",(3.59,-2.71,3.43),(.341,.612,1),373,2.7)
light("Rose sky",(-.2,3.1,4.78),(1,.319,.154),970,2)
light('Wet road',(0,-2,-1),(.363,.568,.821),79,3.3)
practical=obj("Last light",bpy.data.lights.new("Lantern",'POINT'))
practical.data.color=(1,.337,.074);practical.data.shadow_soft_size=.17
cam=obj('Dolly',bpy.data.cameras.new('Lens'));sc.camera=cam;cam.data.lens=49.5
cam.data.dof.use_dof=True;cam.data.dof.aperture_fstop=2.45
def ease(a,b,t):
    u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def pose(name,angles,offset=(0,0,0)):
    b=arm.pose.bones[name];M=b.bone.matrix_local.to_3x3()
    b.rotation_mode='QUATERNION';b.rotation_quaternion=(M.inverted() @ Euler(angles).to_matrix() @ M).to_quaternion()
    b.location=M.inverted()@Vector(offset)
    b.keyframe_insert('rotation_quaternion');b.keyframe_insert('location')
q=json.loads(Path('greenlift.json').read_text())
def cue(k,t,p,h):
    assert any(row[:3]==[t,p,h] for row in q[k])
    return t
a=cue('thumb',15153,'A1',46)
handover=cue('wire',15199,'A3',144)
assert a+46==handover
T=cue('tip',14835,'C5',101)
spark=cue('spark',15000,'B4',96)
enter=cue('wind',15027,'B3',168)
glow=cue('glow',15074,'E5',144)
catch=handover+144
G=cue('heel',15360,'G2',96)
assert cue('wire',15361,'D4',170)==G+1 and cue('body',15362,'F#3,A3,B3',408)==G+2
assert cue('vessel',15363,'D4',223)==G+3 and cue('air',15364,'B3',480)==G+4
cut=cue('fret',15409,'D4',46)
def point(k,p):
    return arm.pose.bones[k].matrix @ arm.data.bones[k].matrix_local.inverted() @ Vector(p)
def orient(k):
    return (arm.pose.bones[k].matrix @ arm.data.bones[k].matrix_local.inverted()).to_quaternion()
def placeWorld(name,rot,pos):
    p=arm.pose.bones[name]
    p.matrix=(Matrix.Translation(pos) @ rot.to_matrix().to_4x4()) @ p.bone.matrix_local
    p.keyframe_insert('rotation_quaternion');p.keyframe_insert('location')
def v(x,y,z):return Vector((x,y,z))
start=2316;end=2454
sc.frame_start=start;sc.frame_end=end;sc.render.fps=27
trace=[]
for f in range(start,end+1):
    sc.frame_set(f);t=f*96/15
    def s(l,h):return ease(l,h,t)
    def beat(l,r,c,d):return s(l,r)-s(c,d)
    def bob(key,n):
        return sum(max(0,1-abs(t-x[0])/n)**2*x[3] for x in q[key])
    b=(t-handover)/96
    glance=beat(T+23,T+47,glow-4,glow+48)
    ready=beat(T+61,spark+13,catch-20,G+63)
    turn=beat(T+39,spark+38,G+163,G+329)
    relax=s(G+102,G+276)
    lift=s(handover-1,catch);launch=s(catch,G+190)
    throw=s(handover-26,handover-2);recoil=.62*beat(handover+55,handover+88,handover+88,handover+157)
    puff=beat(enter,glow+33,a,handover+14)
    bow=beat(15002,15082,a,catch)
    vibrato=.024*sin(2.53*b)
    blink=beat(T+54,T+69,T+69,T+89)+beat(G+3,G+15,G+15,G+34)+beat(15623,15648,15653,15678)
    bend=s(15632,15703)
    pose('root',(0,.034*turn,.009*sin(b)),(.115*ready,0,.046*ready-.053*relax-.014*bob('heel',46)))
    pose('spine',(.013,.09*ready-.064*relax,.153*turn-.017*recoil))
    pose('head',(.142*bow-.169*launch-.071*lift+.033*recoil+.089*relax+.186*bend,-.117*turn+.137*relax+vibrato,-.12+.629*turn+.109*throw+.314*launch-.166*relax-.469*bend))
    pose('gular',(0,0,0),(0,-.094*puff-.044*bob('air',90),-.061*puff))
    pose('whistle',(-.22+.202*puff-.128*lift,0,.042*turn))
    for i in [-1,1]:
        d=str(i)
        pose('eye'+d,(.069*bow-.134*lift-.09*launch+.117*relax+.127*bend,.01*i,.379*glance+.143*turn-.044*i+.132*launch-.077*relax-.309*s(15556,15623)))
        arm.pose.bones['eye'+d].scale=(1-.25*blink,)*3
        arm.pose.bones['eye'+d].keyframe_insert('scale')
        pose('lid'+d,(-1.175+1.801*blink+.176*bow-.117*throw,0,.048*i))
        pose('arm'+d,(-.137*ready+.101*recoil,(-.208*ready+.197*launch+.144*recoil) if i>0 else -.254*turn-.231*throw+.319*relax,.099*i*ready))
        pose('wrist'+d,(.092*recoil,-i*.126*ready+.158*recoil,.033*i*puff))
    # She waves first; a bar later he answers, then looks at his empty palm.
    raisehand=s(G-2,15507)
    reply=beat(15507,15555,15555,15632)
    bend=s(15632,15703)
    for j in range(4):
        curl=1-s(G+j*11,15483+j*9)
        pose("finger"+str(j),(1.61*curl+.66*bend,.184*(j-1.5)*(1-curl),0))
    pose('arm-1',(.041-.232*raisehand,-.139+1.103*raisehand-.084*bend,.129-.291*raisehand-.117*reply))
    pose('wrist-1',(1.13*(1-raisehand)+.407*bend,-.498-.614*raisehand+.337*reply-.129*bend,-.153*raisehand))
    # The socket rises into the light. Doors anticipate the two attacks.
    pose('signal',(.042-.061*ready,.227+.182*ready+.117*recoil+.071*launch,-.32*turn+.157*relax))
    door=beat(spark-13,glow+10,catch+37,cut+26)
    for i in [-1,1]:
        lag=(i+1)*7
        z=2.014*(s(spark+lag,glow+lag+6)-s(catch+33-lag,cut+38-lag))+.062*beat(glow,glow+11,glow+13,glow+38)
        pose('door'+str(i),(0,0,z*i))
    pose('pin',(-.017*beat(a,handover-7,handover,handover+18),0,0),(0,0,-.011+.001*ready-.107*s(handover,handover+19)))
    bpy.context.view_layer.update()
    slot=point('signal',(1.76,-.729,2.137))
    goal=v(2.659,-1.253,2.694)
    if t<=handover:
        anchor=slot.copy()
    path=anchor.lerp(goal,lift)+v(-.102*sin(lift*pi),-.253*sin(lift*pi),-.044*sin(lift*pi))
    path+=v(3.183*launch,-.789*launch,.721*launch-.142*sin(pi*launch))
    house=path+v(-.127*sin(pi*launch),0,.055*sin(10*b)*launch)
    if t<=handover:
        level=orient('signal').copy()
    fall=level.slerp(Euler((0,-.111*sin(pi*lift),.091)).to_quaternion(),s(handover,handover+67))
    fall=fall.slerp(Euler((-.082,.292*sin(8*b-.921),.101+.16*launch)).to_quaternion(),launch)
    placeWorld('room',fall,house)
    pose("passenger",(.092*puff,-.208*lift+.107*launch,.369*lift),(0,-.019*door,.01*lift))
    pose("waving",(0,-.29-.701*door*sin(.051*(t-glow)),0))
    bpy.context.view_layer.update()
    hook=point('room',(0,0,.245))
    # Heel, wire, body, vessel, air make one gathered lift; the claws stay registered.
    meet=s(glow-16,catch)
    k=Euler((.231*(1-meet)-.234*launch,-.089-.222*launch,-.213+.392*launch)).to_quaternion()
    bird=hook-k@v(.011,0,-.177)
    bird+=v(1.925*(1-meet),.642*(1-meet),1.03*(1-meet)+.122*sin(pi*meet))
    placeWorld('swift',k,bird)
    for i in [-1,1]:
        phase=6.72*(b-1.5)+1.34
        flap=sin(phase)
        pose('wing'+str(i),(i*(flap*.597+.034-.218*launch),-.079*flap,-i*.151*flap))
        pose('tip'+str(i),(i*(.519*sin(phase-.851)),.124*flap,.19*i*flap))
        pose('foot'+str(i),(.22*i*(1-meet),.267*(1-meet),0))
    bpy.context.view_layer.update()
    foot=point('swift',(.011,0,-.177))
    if t>=catch:assert (hook-foot).length<.0001
    practical.location=house+v(0,-.136,.072);practical.data.energy=.174+.284*door+.353*(s(glow,glow+32)-s(glow+88,handover+65))
    practical.keyframe_insert('location');practical.data.keyframe_insert('energy')
    # Smooth macro push through the sign, then reverse to catch his reaction.
    push=s(T+37,glow+9)
    pull=s(handover-12,catch-15)
    close=push-pull
    follow=s(handover-32,catch-22)
    wide=v(.65+.457*ready+.418*follow+.559*launch-2.392*relax,-.499,1.748+.23*ready+.689*follow+.071*launch-.538*relax)
    focus=wide.lerp(house+v(-.014,-.078,0),close)
    far=v(-1.271+2.693*s(T,G+113)-.672*launch-.731*relax,-7.617+.117*ready-.99*follow-.84*launch+1.04*relax,2.569+.541*launch-.569*relax)
    near=house+v(-.141+.298*s(enter,handover+20),-1.546,.066)
    cam.location=far.lerp(near,close)
    cam.rotation_euler=(focus-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=49+14*close-4*follow+10*relax;cam.data.dof.aperture_fstop=2.52+4.341*close
    cam.data.dof.focus_distance=(focus-cam.location).length-.107*(1-close)
    for m in ('location','rotation_euler'):cam.keyframe_insert(m)
    cam.data.keyframe_insert('lens')
    for m in ['focus_distance','aperture_fstop']:cam.data.dof.keyframe_insert(m)
    trace.append([f,t,list(slot),list(house),list(hook),list(foot),float(door),float(lift),float(close)])
with (base/'register.json').open('x') as f:json.dump(trace,f)
print('Lift',len(arm.pose.bones),len(sc.objects),handover*15/96,catch*15/96,flush=True)
sc.frame_set(start)
bpy.ops.wm.save_as_mainfile(filepath=str((base/"handoff.blend").resolve()))
for f in frames:
    now=time.monotonic()
    sc.frame_set(f);R.filepath=str((base/f"{f}.png").resolve())
    bpy.ops.render.render(write_still=True)
    print('exposure',f,round(time.monotonic()-now,4),flush=True)
