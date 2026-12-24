"""The Catch: a moon and a sun, a pier wheel and two travelling trapezes."""
import json
from math import sqrt, exp, cos, pi, sin, tau
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

args = sys.argv[sys.argv.index("--")+1:]
dest=Path(args[0]).resolve()
if dest.exists() or dest.with_suffix(".json").exists():
    raise FileExistsError(dest)
samples=int(args[1]) if len(args)>1 else 6
width=int(args[2]) if len(args)>2 else 960
beat=float(args[3]) if len(args)>3 else 0.0
rnd=random.Random(1837)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine="CYCLES"
scene.cycles.device="CPU"
scene.cycles.samples=samples
scene.cycles.seed=18
scene.cycles.max_bounces=3
scene.cycles.diffuse_bounces=1
scene.cycles.glossy_bounces=2
scene.cycles.use_denoising=True
scene.cycles.denoiser="OPENIMAGEDENOISE"
scene.cycles.denoising_use_gpu=False
scene.cycles.use_adaptive_sampling=False
scene.render.resolution_x=width
scene.render.resolution_y=width*9//16
scene.render.resolution_percentage=100
scene.render.threads_mode="FIXED"
scene.render.threads=1
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGB"
scene.render.filepath=str(dest)
scene.render.use_overwrite=False
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
scene.world=bpy.data.worlds.new("blue hour")
scene.world.color=(.034,.061,.134)

def pigment(name,c,rough=.45,metal=0,grain=0,glow=0):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    tree=m.node_tree
    p=tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*c,1)
    p.inputs["Roughness"].default_value=rough
    p.inputs["Metallic"].default_value=metal
    if glow:
        p.inputs["Emission Color"].default_value=(*c,1)
        p.inputs["Emission Strength"].default_value=glow
    if grain:
        noise=tree.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value=abs(grain)
        noise.inputs["Detail"].default_value=3
        noise.inputs["Roughness"].default_value=.63
        if grain<0:
            coords=tree.nodes.new("ShaderNodeTexCoord")
            stretch=tree.nodes.new("ShaderNodeVectorMath")
            stretch.operation="MULTIPLY"
            stretch.inputs[1].default_value=(.24,3,1)
            tree.links.new(coords.outputs["Object"],stretch.inputs[0])
            tree.links.new(stretch.outputs[0],noise.inputs["Vector"])
        bump=tree.nodes.new("ShaderNodeBump")
        bump.inputs["Distance"].default_value=.019 if grain>0 else .036
        bump.inputs["Strength"].default_value=.23
        tree.links.new(noise.outputs["Fac"],bump.inputs["Height"])
        tree.links.new(bump.outputs[0],p.inputs["Normal"])
        wash=tree.nodes.new("ShaderNodeValToRGB")
        wash.color_ramp.elements[0].position=.24
        wash.color_ramp.elements[1].position=.73
        for e,mul in zip(wash.color_ramp.elements,(.46,1.2),strict=True):
            e.color=(*(v*mul for v in c),1)
        tree.links.new(noise.outputs["Fac"],wash.inputs[0])
        tree.links.new(wash.outputs[0],p.inputs["Base Color"])
    return m

copper=pigment("planished copper",(.84,.233,.063),.226,.85,55)
brass=pigment("edge worn bright",(.93,.554,.163),.198,.84)
iron=pigment("blackened underside",(.044,.023,.019),.32,.62)
ebony=pigment("turned ebonite",(.018,.013,.026),.31,.03,32)
oak=pigment("cut oak",(.315,.104,.043),.39,0,-5)
paint=pigment("teal enamel",(.012,.118,.126),.33,.12,18)
cream=pigment("bone china",(.93,.74,.47),.21,.04,48)
lapis=pigment("oxford glaze",(.014,.087,.21),.2,.12,26)
tea=pigment("tea",(.079,.016,.005),.089,.16)
leaf=pigment("fern",(.047,.207,.098),.43,0,8)
leaf2=pigment("fern under",(.012,.108,.118),.5)
seam=pigment("gold silk",(.97,.513,.119),.33,.45,0,.42)
night=pigment("midnight",(.008,.028,.055),.63,0,12)
plaster=pigment("hearth",(.58,.232,.108),.81,0,18)
ember=pigment("firefly",(.99,.427,.119),.34,0,0,3.7)
cloth=pigment("cloth",(.078,.137,.194),.85,0,93)
sugar=pigment("demerara",(.825,.523,.183),.75,0,15)
def put(name,data,mat=None):
    o=bpy.data.objects.new(name,data)
    scene.collection.objects.link(o)
    if mat:data.materials.append(mat)
    return o

def mesh(name,verts,faces,mat,smooth=True):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    if smooth:
        for p in data.polygons:p.use_smooth=True
    data.update()
    return put(name,data,mat)

def block(name,at,size,mat,r=.012):
    x,y,z=(n/2 for n in size)
    verts=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o=mesh(name,verts,faces,mat,False)
    o.location=at
    if r:
        b=o.modifiers.new("worn edges","BEVEL")
        b.width=r;b.segments=3
    return o

def lathe(name,at,profile,mat,count=72):
    verts=[];faces=[]
    for j,(r,z) in enumerate(profile):
        for i in range(count):
            a=i*tau/count
            verts.append((r*cos(a),r*sin(a),z))
            if j:
                k=(j-1)*count+i
                l=(j-1)*count+(i+1)%count
                faces.append((k,l,l+count,k+count))
    o=mesh(name,verts,faces,mat)
    o.location=at
    return o

def line(name,points,r,mat,smooth=True):
    data=bpy.data.curves.new(name,"CURVE")
    data.dimensions="3D";data.resolution_u=5
    data.bevel_depth=r;data.bevel_resolution=2
    path=data.splines.new("BEZIER" if smooth else "POLY")
    if smooth:
        path.bezier_points.add(len(points)-1)
        for p,co in zip(path.bezier_points,points,strict=True):
            p.co=co;p.handle_left_type=p.handle_right_type="AUTO"
    else:
        path.points.add(len(points)-1)
        for p,co in zip(path.points,points,strict=True):p.co=(*co,1)
    return put(name,data,mat)

def rim(at,r,w,mat):
    return lathe("rolled edge",at,[(r+w*cos(i*tau/10),w*sin(i*tau/10)) for i in range(11)],mat)

def pearl(at,r,mat):
    return lathe("stud",at,[(r*cos(i*pi/8),r*sin(i*pi/8)) for i in range(-4,5)],mat,14)

def light(pos,aim,c,power,w,h):
    d=bpy.data.lights.new("bounce","AREA")
    d.energy=power;d.shape="RECTANGLE";d.size=w;d.size_y=h;d.color=c
    o=put("bounce",d)
    o.location=pos
    o.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat("-Z","Y").to_euler()


scene.render.film_transparent=True
scene.render.image_settings.color_mode="RGBA"
slate=pigment("trough",(.117,.143,.182),.484,.57,19)
brick=pigment("clinker",(.333,.073,.031),.641,.031,19)
buff=pigment("nap",(.641,.371,.09),.84,0,113)
moss=pigment("moss wool",(.131,.231,.084),.84,0,89)
rose=pigment("carnation",(.631,.042,.035),.473,.07,16)
blue=pigment("nightlight",(.133,.382,.771),.32,.06,0,2.3)
shade=pigment("paper",(.938,.581,.171),.286,.176,0,2.381)
linen=pigment("bed linen",(.734,.693,.628),.781,0,43)
sea=pigment("water colour",(.066,.253,.287),.706,0,73)
black=pigment("square",(.024,.029,.038),.372,.18,0)
vermilion=pigment("lacquer",(.562,.022,.018),.245,.18,34)
marine=pigment("railway blue",(.041,.168,.334),.241,.29,39)
ink=pigment("midnight enamel",(.014,.015,.033),.174,.43)
pewter=pigment("nickel",(.484,.581,.643),.193,.74)
garnet=pigment("red wool",(.373,.016,.009),.61,.09,71)
glacier=pigment("ice blue",(.206,.681,.97),.224,.21,0,4.13)
def oval(x,y,z,w,d,h,m):
    o=pearl((x,y,z),1,m);o.scale=(w,d,h);return o
def wheel(x,y,z,r,d,m,t=40):
    o=lathe("turn",(x,y,z),[(0,0),(r*.92,0),(r,.009),(r,d-.008),(r*.93,d),(0,d)],m,t)
    o.rotation_euler.x=pi/2
    return o
def ring(x,y,z,r,d,m):
    o=rim((x,y,z),r,d,m);o.rotation_euler.x=pi/2;return o
def pivot(x,y,z,r):
    wheel(x,y,z,r,.087,iron)
    wheel(x,y-.071,z,r*.881,.048,brass)
    wheel(x,y-.118,z,r*.561,.016,copper)
    o=block("slot",(x,y-.136,z),(r*.757,.014,.012),ebony,.003)
    o.rotation_euler.y=.59

verdigris=pigment("enamel",(.023,.178,.172),.24,.361,31)
claret=pigment("lining",(.238,.014,.019),.25,.21,19)
alabaster=pigment("blown glass",(.947,.523,.181),.201,.171,0,2.23)
walnut=pigment("cabin wood",(.208,.047,.013),.263,.041,-7)
def spire(x,z,w,d,m):
    lathe("finial",(x,d,z),[(0,0),(.216*w,0),(.246*w,.121*w),(.118*w,.268*w),(.106*w,.481*w),(.151*w,.526*w),(.081*w,.568*w),(.049*w,.821*w),(0,1.349*w)],m,28)
def hatch(x,y,z,r):
    wheel(x,y,z,r,.129,iron)
    ring(x,y-.121,z,r*.893,.046,brass)
    wheel(x,y-.139,z,r*.728,.061,alabaster)
    for k in range(10):
        a=tau*k/10
        pearl((x+r*.892*cos(a),y-.158,z+r*.892*sin(a)),.023,cream)
    for k in [-1,1]:block("grille",(x+r*.264*k,y-.236,z),(.017,.022,r*1.36),walnut)
    block("bar",(x,y-.217,z),(r*1.377,.028,.019),brass)

pearlwhite=pigment("opal",(.953,.941,.828),.179,.156,33)
scarlet=pigment("dragon",(.812,.033,.012),.237,.294,28)
amber=pigment("saffron",(.987,.217,.019),.223,.283,21)
aqua=pigment("turquoise",(.026,.424,.527),.192,.338,39)
mauve=pigment("wisteria",(.364,.332,.649),.257,.243,23)
jewel=pigment("citrine",(.997,.441,.044),.146,.443,0,.236)
target=(0,0,0)


rubber=pigment("rubber",(.021,.017,.025),.62,0,134)
saddle=pigment("buffed leather",(.186,.047,.021),.403,0,72)
basket=pigment("willow",(.664,.267,.061),.492,0,-14)
wine=pigment("pillarbox",(.614,.014,.023),.198,.251,24)
paper=pigment("laid",(.936,.783,.524),.719,0,45)
wax=pigment("wax",(.619,.013,.026),.276,.063,51)
def pos(x,y,d=0):return ((x-512)/64,d,(288-y)/64)
def tube(points,r,m,d=0,s=True):
    line("bent",[(pos(*p) if len(p)==3 else pos(*p,d)) for p in points],r/64,m,s)
def rod(a,b,r,m,d=0):tube([a,b],r,m,d,False)
def slab(x,y,w,h,d,m,depth=.128,r=.014):
    return block("profile",pos(x,y,d),(w/64,depth,h/64),m,r)
def roundel(x,y,r,d,m):wheel(*pos(x,y,d),r/64,.036,m)
def button(x,y,r,d):pivot(*pos(x,y,d),r/64)
def envelope(x,y,w,h,d):
    slab(x,y,w,h,d,paper,.041)
    tube([(x-w*.49,y+h*.49),(x,y-h*.069),(x+w*.49,y+h*.49)],.71,saddle,d-.023,False)
    mesh("flap",[pos(x-w*.5,y-h*.5,d-.031),pos(x+w*.5,y-h*.5,d-.031),pos(x,y+h*.213,d-.063)],[(0,1,2)],cream,False)
    tube([(x-w*.49,y-h*.49),(x,y+.226*h),(x+w*.49,y-h*.49)],.89,basket,d-.079,False)
    roundel(x,y+.146*h,.097*w,d-.083,wax)
    oval(*pos(x,y+.146*h,d-.122),.071,.044,.071,copper)
def glint():
    light((-4.67,-5.844,4.217),(-1,0,0),(1,.696,.38),693,3.616,1.016)
    light((6.337,-3.716,.922),(2,.01,.021),(.438,.726,1),474,2.327,5.227)
    light((-.061,-3.963,-4.461),(0,0,0),(1,.467,.171),217,5.181,.893)
    light((1.119,2.103,4.403),(0,0,0),(.368,.771,1),891,6.21,2.117)

gilt=pigment('brushed gilt',(.919,.482,.132),.347,.661,19)
enamel=pigment('porcelain',(.64,.792,.888),.29,.103,24)
shadow=pigment('underfeather',(.07,.144,.214),.4,.271,26)
wing=pigment('soft grey',(.271,.429,.492),.37,.263,39)
lagoon=pigment('peacock',(.017,.193,.202),.249,.237,37)
def quill(a,q,w,d,m,l=brass,curl=0):
    x,y=a;dx,dy=q[0]-x,q[1]-y
    length=sqrt(dx*dx+dy*dy)
    nx=-dy/length;ny=dx/length
    def v(t,h):
        r=w*(h*sin(pi*t)**.7*(1.341-.851*t)+curl*t*(1-t))
        return pos(x+t*dx+nx*r,y+t*dy+ny*r,d-.041*sin(pi*t)*(1-h*h))
    vertices=[v(i/18,k) for i in range(19) for k in [-1,0,1]]
    mesh("blade",vertices,[(i,i+1,i+4,i+3) for i in range(54) if i%3!=2],m)
    line("spine",[v(i/12,0) for i in range(13)],min(.012,w/716),l)
    line("fringe",[v(i/12,1) for i in range(13)],min(.013,w/731),l)
def flower(x,y,r,d):
    for k in range(5):
        a=tau*k/5
        o=oval(*pos(x+cos(a)*r*.486,y+sin(a)*r*.486,d),r/108,r/196,r/242,cream)
        o.rotation_euler.y=a
    pearl(pos(x,y,d-.063),r/193,brass)
def arc(x,y,r,d,w,m,a,b):
    tube([(x+r*cos(a+(b-a)*i/64),y+r*sin(a+(b-a)*i/64)) for i in range(65)],w,m,d)

silk=pigment("mulberry silk",(.489,.017,.053),.387,.224,97)
indigo=pigment("peacock silk",(.021,.213,.286),.341,.241,122)
pale=pigment("tulle",(.492,.741,.726),.443,.041,-18)
def chain(p,q,n,r,m,d):
    a,b=p;u,v=q
    for i in range(n+1):
        t=i/n
        pearl(pos(a+(u-a)*t,b+(v-b)*t,d),r/64,m)
def diamond(x,y,w,h,d,m):
    poly=[pos(x-w,y,d),pos(x,y-h,d),pos(x+w,y,d),pos(x,y+h,d),pos(x+1,y+2,d-.089)]
    mesh("lozenge",poly,[(j,(j+1)%4,4) for j in range(4)],m,False)
    line("wire",poly[:4]+poly[:1],.013,gilt,False)

size=16
argent=pigment("lunar silver",(.661,.771,.833),.181,.911,78)
bone=pigment("milk",(.972,.858,.753),.231,.26,113,.11)
heart=pigment("cobalt",(.016,.099,.148),.39,.121,-6)

azure=pigment("kingfisher blue",(.019,.147,.392),.177,.18,46)
milk=pigment("eggshell",(.719,.874,.901),.211,.119,121)
petrol=pigment("petrol",(.018,.073,.093),.19,.49,28)
ruby=pigment("glass heart",(.914,.013,.029),.117,.297,0,.181)
def boss(x,y,r,d,m):
    roundel(x,y,r,d,iron)
    ring(*pos(x,y,d-.051),r/64,.031,brass)
    oval(*pos(x,y,d-.04),r*.0117,.12,r*.0117,m)
def rosace(x,y,r,d):
    for i in range(8):
        a=tau*i/8
        o=oval(*pos(x+r*.72*cos(a),y+r*.72*sin(a),d),r*.0071,.041,r*.0034,milk)
        o.rotation_euler.y=a
    pearl(pos(x,y,d-.043),r/211,brass)
def faceplate(x,y,w,h,d,m):
    slab(x,y,w,h,d,iron,.23,.044)
    slab(x,y,w-9,h-9,d-.101,brass,.128,.033)
    slab(x,y,w-17,h-17,d-.162,m,.091)
    for i in [-1,1]:
        for j in [-1,1]:pearl(pos(x+i*(w-12)/2,y+j*(h-12)/2,d-.243),.039,cream)
def cog(x,y,r,d,n):
    ring(*pos(x,y,d),r/64,r/446,gilt)
    for j in range(n):
        a=tau*j/n
        o=slab(x+r*cos(a),y+r*sin(a),r*.465,r*.169,d,brass,.086,.016)
        o.rotation_euler.y=a
        if j%3==0:
            rod((x,y),(x+r*cos(a),y+r*sin(a)),r*.061,brass,d)
    button(x,y,r*.3,d-.107)

signal=pigment("signal red",(.566,.014,.012),.226,.221,31)
seafoam=pigment("pale green copper",(.084,.283,.233),.389,.462,91)
soot=pigment("wrought iron",(.017,.032,.044),.31,.461,18)
reed=pigment("rattan",(.453,.207,.041),.513,.161,41)
plum=pigment("mulberry",(.169,.009,.023),.421,.118,109)
corn=pigment("yellow lead",(.911,.337,.011),.259,.221,87)
blueglass=pigment("glass",(.041,.149,.214),.327,.348,18,.172)
def rail(x,y,w,h,d,c):
    slab(x,y,w,h,d,soot,.234)
    slab(x,y,w-3,h-3,d-.132,c,.12)
def scroll(x,y,w,u,d):
    q=[(x,y)]
    for i in range(101):
        a=-pi*.5+i*tau/79
        r=w*(.493-.00424*i)
        q.append((x+u*(.483*w+r*cos(a)),y+w*.5+r*sin(a)))
    tube(q,.035*w,soot,d)
    tube([(x,y-.99) for x,y in q],.009*w,brass,d-.048)
    pearl(pos(*q[-1],d-.032),w/950,gilt)
def lamp(x,y,d):
    spire((x-512)/64,(288-y+22)/64,.253,d,brass)
    lathe("gaslight",pos(x,y+18,d),[(0,0),(.123,0),(.241,.45),(.231,.536),(.13,.589),(.076,.592)],milk,6)
    lathe("shade",pos(x,y-16,d),[(.331,0),(.317,.054),(.128,.161),(.051,.232)],soot,6)
    for sign in [-1,1]:
        rod((x+6*sign,y+17),(x+sign*15,y-16),2.016,gilt,d-.131)
    for j in [0,1]:rim(pos(x,y+18-j*34,d),[.16,.239][j],.021,brass)
    pearl(pos(x,y+23,d),.069,brass)

coral=pigment("lining",(.956,.077,.044),.391,.146,147,.083)
satin=pigment("sun silk",(.982,.492,.054),.332,.228,128,.156)
robin=pigment("robin",(.046,.581,.608),.216,.078,126,.242)

def polar(x,y,r,a):
    return x+r*cos(a),y+r*sin(a)
def rosette(x,y,r,m,d):
    roundel(x,y,r,d,petrol)
    ring(*pos(x,y,d-.048),r/64,r/871,brass)
    for k in range(12):
        a=k*tau/12
        quill(polar(x,y,r*.013,a),polar(x,y,r*.91,a),r*.125,d-.141,m if k%2 else bone,gilt,1.05)
    boss(x,y,r*.322,d-.257,ruby)
if beat==0:
    # Double lattice wheel centred on (288,288); 16 cars at R=239.
    for r,c,w,d in [(256,petrol,6,0),(257,gilt,1.56,-.126),(238,plum,4,.088),(211,lagoon,6,-.016),
                    (211,brass,2,-.128),(187,signal,2,.018),(132,brass,2,.032),(114,petrol,4,-.139),(78,vermilion,7,0)]:
        ring(*pos(288,288,d),r/64,w/64,c)
    def p(r,a):return polar(288,288,r,a*tau/16)
    for k in range(16):
        for sg in [-1,1]:
            rod(p(13,k+.4*sg),p(253,k+sg),1.799,signal,.396)
            rod(p(77,k),p(213,k+sg*.444),1.428,brass,.117)
            rod(p(213,k),p(253,k+sg*.459),2.211,seafoam,.016)
            rod(p(116,k),p(187,k+sg*.429),1.957,petrol,-.031)
            rod(p(79,k),p(131,k+.53*sg),1.334,bone,-.221)
        for j in range(7):
            x,y=p(256,k+j/7)
            pearl(pos(x,y,-.171),.044,alabaster if j%2 else milk)
        for j in range(3):
            x,y=p(211,k+j/3)
            pearl(pos(x,y,-.181),.055,glacier if j==0 else ember)
        a=p(131,k+.5)
        b=p(202,k+.5)
        quill(a,b,9.1,-.224,silk if k%2 else indigo,seam)
        button(*p(112,k),7.14,-.247)
        button(*p(239,k),11.477,-.169)
        x,y=p(232,k+.5)
        rosace(x,y,14,-.071)
        x,y=p(76,k)
        pearl(pos(x,y,-.148),.078,alabaster)
    rosette(288,288,67,coral,-.266)
    # Three gondolas, no baked suspension cables
    for j in range(3):
        x=797;y=33+j*178
        boss(x,y,15,-.057,ruby)
        for k in [-1,1]:
            rod((x,y),(x+82*k,y+114),3.71,brass,.04)
            rod((x+77*k,y+51),(x+81*k,y+101),2.128,ink,-.232)
        col=[coral,indigo,seafoam][j]
        for k in range(13):
            a=pi*k/12
            slab(x,y+41+k,169+17*sin(a),4,.036,col if k<10 else gilt)
        for k in range(9):
            arc(x-81+k*20.33,y+53,9.96,-.188,1.616,bone,.023,3.144)
        for k in [-1,1]:
            ax=x+32*k
            oval(*pos(ax,y+88,-.023),.191,.148,.259,petrol)
            oval(*pos(ax,y+75,-.065),.117,.125,.143,iron)
            if k>0:
                roundel(ax+5,y+69,7,-.117,claret)
                slab(ax,y+68,21,3,-.147,claret)
        faceplate(x,y+114,174,44,-.238,col)
        for k in range(5):diamond(x+(k-2)*31,y+114,13,11,-.462,[bone,seam][k%2])
    glint()

if beat in (1,2):
    solar=beat==1
    primary=signal if solar else indigo
    dark=plum if solar else petrol
    gem=ruby if solar else aqua
    trim=brass if solar else argent
    flesh=satin if solar else milk
    # Gilded festival masks. The crescent is layered over a lapis disc.
    x,y=195,183
    for k in range(21):
        a=tau*k/21
        u=polar(x,y,93,a);v=polar(x,y,166 if k%2==0 else 133,a+.112)
        if solar:
            quill(u,v,17.6,.04,satin if k%2 else coral,gilt,.97)
            pearl(pos(*v,-.063),.056,alabaster)
        else:
            if k%3==0:
                diamond(*v,6,15,-.129,bone)
            rod(u,v,.973,gilt,.011)
            pearl(pos(*v,-.064),.061,glacier)
    roundel(x,y,114,.02,dark)
    ring(*pos(x,y,-.076),1.705,.073,trim)
    oval(*pos(x,y,-.141),1.597,.811,1.593,flesh if solar else lapis)
    if not solar:
        # Crescent with a gently smiling pale profile on a blue ground.
        phase=[]
        for i in range(65):
            a=(i/64-.5)*pi
            for j in range(13):
                f=j/12
                r=1-1.36*f
                phase.append(pos(x-101*cos(a)*r,y+102*sin(a),-.342-.691*cos(a)-.047*sin(pi*f)))
        mesh("crescent",phase,[(i,i+1,i+14,i+13) for i in range(13*64) if i%13!=12],bone)
        for k in range(8):
            diamond(x+52+23*sin(k*1.97),y+14*(k-4),3,7,-.961,glacier if k==4 else gilt)
    for j in [-1,1] if solar else [-1]:
        ax=x+38*j
        oval(*pos(ax,y-12,-.977),.336,.091,.227,cream)
        oval(*pos(ax+3,y-13,-1.057),.148,.086,.188,indigo)
        oval(*pos(ax+5,y-13,-1.109),.089,.074,.132,ebony)
        pearl(pos(ax+8,y-17,-1.183),.047,pearlwhite)
        tube([(ax+i,y-11-14*cos(i*pi/48)) for i in range(-24,25)],2.552,ebony,-1.152)
        tube([(ax+i,y-35-6*cos(i*pi/44)) for i in range(-22,23)],2.074,walnut,-1.111)
        oval(*pos(ax+j*19,y+22,-.927),.188,.034,.183,rose if solar else mauve)
        for k in range(3):
            pearl(pos(ax+j*(7+6*k),y+11+k,-1.127),.024,garnet)
    tube([(x-6,y-21),(x-6,y+4),(x+8,y+17),(x-8,y+22)],2.18,oak if solar else pewter,-1.108,False)
    tube([(x+i,y+39+9*cos(i*pi/52)) for i in range(-28,30)],3.619,claret,-1.117)
    tube([(x+i,y+43+8*cos(i*pi/42)) for i in range(-17,18)],1.763,coral,-1.153)
    diamond(x,y-65,12,23,-.984,gem)
    for i in range(15):
        a=pi*i/14
        pearl(pos(x+92*cos(a),y-92*sin(a),-.672),.039,trim)
    # Decorated jacket: sternum at 510,196. Shoulder 452/568,116. Hip 482/538,290
    x=510
    lathe("brocade",pos(x,308),[(.446,0),(.719,.233),(.501,.942),(.858,2.441),(.948,2.979),(.771,3.167),(.286,3.341)],primary)
    lathe("bib",pos(x,119),[(.923,0),(.811,.131),(.537,.237),(.266,.371),(.244,.881)],flesh)
    for sg in [-1,1]:
        for i in range(5):
            quill((x+sg*24,144+i*19),(x+sg*(48-i*3),107+i*23),9.1,-.789+i*.036,dark,trim,.89)
        tube([(x+sg*51,121),(x+sg*31,174),(x+sg*21,224),(x+sg*25,262)],2.45,trim,-.923)
        button(x+sg*58,116,17,-.157)
        button(x+sg*28,290,16,-.544)
    for k in range(5):
        boss(x,144+22*k,7.4,-.924,gem)
    for y in (246,255):rod((x-36,y),(x+36,y),3.585,trim,-.604)
    for i in range(13):
        a=i*pi/12
        x1=x+56*cos(a)
        quill((x+36*cos(a),261),(x1,311+9*sin(a)),11,-.697-.082*sin(a),dark if i%2 else flesh,trim)
    rosette(x,253,19,gem,-.861)
    for k in range(13):
        a=k*pi/12
        oval(*pos(x+59*cos(a),96+19*sin(a),-.989*sin(a)),.159,.112,.201,bone)
    # Segmented limbs and articulated fingertips. Each segment drawn upright.
    for j in range(4):
        x=669+j*91
        L=[130,122,191,193][j]
        R=[21,17,28,21][j]
        y=63
        lathe("barrel",pos(x,y+L),[(r*R/64,h*L/64) for r,h in [(.39,0),(.72,.093),(.68,.37),(1,.693),(.933,.889),(.501,1)]],primary if j in (0,2) else dark,32)
        for i in range(4):
            diamond(x,y+L*(.21+i*.173),R*.591,L*.083,-R/64-.061,flesh if i%2 else gem)
        for k in [-1,1]:
            rod((x+k*R*.779,y+22),(x+k*R*.531,y+L-17),1.866,trim,-.361)
        for cy in (y,y+L):
            button(x,cy,R*.859,-.381)
            ring(*pos(x,cy,-.614),R*.764/64,.023,trim)
    x,y=690,372
    oval(*pos(x,y),.358,.198,.392,bone)
    for i in range(4):
        u=x+(i-1.5)*10
        tube([(u,y+4),(u+(i-1.5)*3,y+35),(u+6,y+44+8*sin(i))],5.153,bone)
    tube([(x+9,y-11),(x+33,y+8),(x+31,y+21)],6,bone)
    button(x,y-21,13,-.187)
    x,y=871,386
    oval(*pos(x,y),.318,.289,.429,dark)
    oval(*pos(x+34,y+13),.695,.23,.219,primary)
    tube([(x-17,y+19),(x+19,y+26),(x+59,y+24),(x+81,y+6)],3,gilt,-.255)
    pearl(pos(x+78,y+6,-.173),.099,gem)
    button(x,y-14,13,-.251)
    # Woven scarf, long trapeze bar and a separate pearl sun.
    for i in range(7):
        quill((61,447+i*2),(396-11*i,415+i*13),11,.021*i,primary if i%2 else dark,trim,-3.377)
    rod((41,538),(476,538),9,walnut,-.367)
    for x in [47,471]:
        ring(*pos(x,538,-.399),.283,.041,brass)
        pearl(pos(x,538,-.461),.109,gem)
    for i in range(29):
        x=159+i*7
        rod((x,531),(x+6,546),2.16,cream,-.511)
    rosette(546,455,56,primary,-.1)
    glint()

if beat==3:
    # Split pairs of tapered A-frame legs. The top joint fits wheel centre.
    for j in [-1,1]:
        for k in range(2):
            x=512+j*(187+k*44)
            rod((512+27*j,259),(x,524),9,petrol,.042*k)
            rod((512+27*j,259),(x,524),3.4,gilt,-.151-.021*k)
        for i in range(11):
            u=i/11
            rod((512+j*(27+160*u),259+265*u),(512+j*(27+204*(u+.093)),259+265*(u+.093)),3.1,coral,-.212)
            button(512+j*(27+160*u),259+265*u,5.344,-.274)
        x=512+210*j
        lathe("anchor",pos(x,540),[(.793,0),(.739,.109),(.546,.214),(.516,.371),(.489,.414)],seafoam)
        rim(pos(x,531),.694,.023,brass)
    for i in range(3):rail(512,540+9*i,486+i*19,12,-.612,plum if i%2 else seafoam)
    for i in range(31):pearl(pos(272+i*16,548,-.801),.053,alabaster)
    for j in [-1,1]:
        x=512+j*124
        lamp(x,427,-.183)
        rod((x,447),(x,537),5,soot,-.162)
        for k in [-1,1]:
            scroll(x,482,32,k,-.466)
    rosette(512,244,50,indigo,-.521)
    # A heraldic swift in two separate wings, to break out of the pearl.
    for i in range(16):
        quill((88+i*4,412-i*4),(184+17*i,153-8*i),22,.392-.036*i,[indigo,petrol,robin,milk][i%4],gilt,-4.529)
    for i in range(9):
        quill((111,393),(88+29*i,275-8*i),19,-.181-i*.041,[lagoon,indigo,gilt][i%3],seam,-3.492)
    rosette(111,387,29,coral,-.688)
    # Engraved pearl, four phases and a stylised winged miniature house.
    oval(*pos(789,137),1.371,1.371,1.371,milk)
    for r in [1.248,1.284,1.313]:ring(*pos(789,137,-.619),r,.019,gilt)
    for k in range(16):
        a=tau*k/16
        pearl(pos(789+71*cos(a),137+71*sin(a),-.912),.047,alabaster)
    faceplate(789,154,86,71,-1.482,signal)
    for dx in [-1,1]:
        rod((789,75),(789+47*dx,122),6.157,petrol,-1.791)
        rod((789,75),(789+47*dx,122),2.121,brass,-1.879)
        faceplate(789+dx*17,144,29,39,-1.707,alabaster)
    mesh("gable",[pos(749,119,-1.673),pos(829,119,-1.673),pos(789,78,-1.673)],[(0,1,2)],coral)
    for j in range(4):
        x=713+j*77
        boss(x,313,34,-.041,[milk,satin,petrol,blueglass][j])
        if j%2:
            oval(*pos(x+8,311,-.236),.323,.051,.343,ink)
    glint()
if beat==4:
    # A travelling theatre. Its opening x127..533 y201..432 accepts a
    # second, live performance. Pleated drapes sit beside it in the atlas.
    for sign in (-1,1):
        x=330+sign*240
        rail(x,316,83,288,.033,plum)
        for j in (-1,1):
            u=x+j*31
            lathe("column",pos(u,445,-.445),[(.237,0),(.252,.082),(.213,.177),(.193,.208),(.163,.297),(.149,.386),(.147,3.291),(.181,3.384),(.219,3.441),(.229,3.588)],gilt,16)
            for k in range(18):
                a=tau*k/18
                pearl(pos(u+7*cos(a),261+k*8,-.674),.036,coral)
            for y in (229,239,418,425,436):rim(pos(u,y,-.451),.186,.025,brass)
        for k in range(6):
            diamond(x,257+k*29,14,14,-.352,bone if k%2 else ruby)
        for j in range(6):
            ax=x+(j-2.5)*14
            h=49+j*11
            lathe("pipe",pos(ax,193,.067),[(.101,0),(.094,h/64),(.071,h/64),(.073,(h-19)/64)],gilt)
            rim(pos(ax,193-h,.067),.11,.016,argent)
        lamp(x,161,-.758)
    for j in range(5):
        w=504+26*j
        rail(330,443+j*13,w,14,-.139,[gilt,plum,seafoam,signal,petrol][j])
    faceplate(330,523,583,47,-.071,lagoon)
    for j in range(17):
        x=74+32*j
        diamond(x,524,13,14,-.321,coral if j%2 else milk)
        pearl(pos(x,524,-.446),.055,alabaster)
    for j in range(29):
        x=64+19*j
        oval(*pos(x,469,-.519),.095,.101,.086,alabaster)
        arc(x,469,7,-.557,1.618,brass,pi,2*pi)
    # Pierced swags and tassels beneath the hood.
    faceplate(330,184,572,44,-.221,signal)
    for j in range(7):
        x=156+j*58
        for k in range(4):
            arc(x,189-k*6,29,-.604-.043*k,5.39,[brass,silk,coral,silk][k],0,pi)
        for i in range(9):
            a=pi*i/8
            pearl(pos(x+34*cos(a),189+34*sin(a),-.691),.043,seam)
        if j!=6:
            rod((x+29,186),(x+29,215),1.57,brass,-.822)
            diamond(x+29,219,6,13,-.87,gilt)
    for x in (68,592):rosette(x,188,38,satin,-1.052)
    mesh("pediment",[pos(111,167),pos(330,55),pos(549,167)],[(0,1,2)],petrol)
    for sign in (-1,1):
        for j in range(4):
            rod((330,48+8*j),(330+sign*222,151+8*j),4.97,[gilt,signal,plum,brass][j],-.321)
        for j in range(9):
            x=330+sign*(51+16*j)
            h=76-j*7
            quill((x,160),(x-16*sign,160-h),7.6,-.141,coral if j%2 else seafoam,gilt,1.47)
            pearl(pos(x,155,-.339),.057,ember)
    rosette(330,112,64,satin,-.771)
    spire((330-512)/64,(288-52)/64,.41,-.71,gilt)
    # 10 folds in shot silk with beaded gold braid. Drawn twice, mirrored.
    ox,oy=714,74
    def fold(u,v):
        wave=tau*(10*u+.231*v*sin(u*pi*4))
        x=ox+u*255
        y=oy+v*(328+11*sin(pi*u)+6*cos(wave))
        d=.137*cos(wave)+.059*sin(pi*3*v+u*4)
        return x,y,d
    verts=[pos(*fold(i/160,k/16)) for i in range(161) for k in range(17)]
    mesh("velvet",verts,[(i,i+1,i+18,i+17) for i in range(160*17) if i%17!=16],silk)
    for y in [.062,.092,.889,.94,.984]:
        tube([(x,z,d-.042) for x,z,d in [fold(i/160,y) for i in range(161)]],2.54,brass)
    for i in range(41):
        x,y,d=fold(i/40,.984)
        rod((x,y),(x,y+17),1.533,gilt,d-.047)
        pearl(pos(x,y+19,d-.049),.046,seam)
    for j in range(7):
        ax=717+j*43
        rosette(ax,503,19,[silk,lagoon][j%2],0)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
