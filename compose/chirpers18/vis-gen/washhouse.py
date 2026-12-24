"""The Wash Line. Last Light on the Estate, One long E."""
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
rnd=random.Random(1838)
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

willow=pigment("willow pattern",(.007,.037,.133),.217,.13,84)
china=pigment("ivory glaze",(.911,.846,.703),.221,.014,78,.067)
cobalt=pigment("cobalt",(.013,.079,.327),.183,.212,62,.041)
tack=pigment("oxblood",(.154,.022,.014),.447,.04,-69)
def lentil(x,y,d,a,b,c,m,t=0):
    o=oval(*pos(x,y,d),a/64,b/64,c/64,m)
    o.rotation_euler.y=t
    return o
def shape(name,outline,centre,d,depth,m):
    # Loft carved wood from the profile, keep the glaze continuous at the rim.
    poly=outline[:]
    for _ in range(3):
        poly=[(a+(x-a)*q,b+(y-b)*q) for (a,b),(x,y) in zip(poly,poly[1:]+poly[:1]) for q in (.25,.75)]
    verts=[];faces=[];n=len(poly)
    u,v=centre
    for i in range(17):
        a=pi*(.0001+.9998*i/16)
        r=sin(a)**.47
        for k,(x,y) in enumerate(poly):
            verts.append(pos(u+(x-u)*r,v+(y-v)*r,d+cos(a)*depth/64))
            if i:
                j=(i-1)*n+k;g=(i-1)*n+(k+1)%n
                faces.append((j,g,g+n,j+n))
    mesh(name,verts,faces,m)
    return poly
def bloom(x,y,r,d,petals=7):
    for i in range(petals):
        t=tau*i/petals
        lentil(x+r*.57*cos(t),y+r*.57*sin(t),d,.47*r,2,.237*r,[cobalt,willow][i%2],t)
    lentil(x,y,d-.041,r*.29,1.42,r*.29,gilt)
def slip(x,y,r,d):
    for i in range(4):
        a=tau*i/4
        bloom(x+r*.701*cos(a),y+r*.701*sin(a),.18*r,d)
    arc(x,y,r,d,1.471,cobalt,0,tau)
    arc(x,y,r*.934,d,1.72,gilt,0,tau)
    bloom(x,y,.438*r,d-.041,11)
def strap(p,d,w):
    tube(p,w,tack,d)
    tube(p,.38*w,gilt,d-w/64)
    for (x,y),(u,v) in zip(p,p[1:]):
        n=max(2,int(sqrt((x-u)**2+(y-v)**2)/9))
        for j in range(n):
            s=j/n
            pearl(pos(x+(u-x)*s,y+(v-y)*s,d-w/53),.023,seam)
def plume(a,b,w,col,d,k):
    x,y=a;u,v=b
    quill(a,b,w,d,col,brass,k)
    dx=u-x;dy=v-y
    r=sqrt(dx*dx+dy*dy)
    for j in range(10):
        t=.16+.067*j
        def vane(z,h):
            off=w*(h*sin(pi*z)**.7*(1.341-.851*z)+k*z*(1-z))
            return (x+z*dx-dy/r*off,y+z*dy+dx/r*off)
        for i in [-1,1]:
            tube([vane(t,0),vane(t+.042,i*.491),vane(t+.104,i*.912)],.411,argent,d-.064)
scarlet=pigment("dyed paper",(.847,.027,.012),.561,.036,119,.283)
lantern=pigment("lit silk",(.958,.243,.041),.419,.065,-54,.681)
moss=pigment("verdigris",(.022,.334,.223),.411,.147,57,.143)
seaglass=pigment("pale jade",(.211,.725,.512),.372,.169,76,.237)
tusk=pigment("ivory",(.941,.804,.53),.293,.017,46,.347)
opal=pigment("painted scales",(.009,.101,.112),.273,.419,76,.053)
def edge(x,y,r,m,d):
    ring(*pos(x,y,d),r/64,r/833,m)
def swirl(x,y,r,a,d,m):
    def path(j):
        u=a+j*.11;l=r*(1-.0112*j)
        return (x+l*cos(u),y+l*sin(u))
    tube([path(j) for j in range(78)],r*.117,m,d)
    tube([path(j) for j in range(78)],r*.033,gilt,d-.086)
    pearl(pos(*path(77),d-.051),.057,gilt)
def spine(p,w,d,m):
    tube(p,w,m,d);tube(p,w*.24,brass,d-w/63)
def frond(x,y,u,v,w,m,d,k):
    quill((x,y),(u,v),w,d,m,gilt,k)
    quill((x,y),(x+(u-x)*.77,y+(v-y)*.74),w*.46,d-.076,lantern,brass,k)
def fang(x,y,w,h,d,flip=1):
    shape("fang",[(x-w,y),(x+w,y),(x+w*.27,y+h*.649),(x+flip*w*.72,y+h),(x-w*.71,y+h*.641)],(x,y+h*.271),d,w*.661,tusk)
def stud(x,y,r,d,m=lantern):
    roundel(x,y,r,d,brass)
    lentil(x,y,d-.056,r*.84,r*.41,r*.84,m)
greenblack=pigment("ebonised rosewood",(.012,.054,.058),.214,.239,-11)
shellac=pigment("shellac",(.184,.031,.009),.271,.263,-17)
wenge=pigment("bookmatched macassar",(.048,.011,.004),.274,.226,-3)
pale=pigment("unglazed porcelain",(.863,.899,.847),.367,.045,126,.118)
pool=pigment("celadon",(.076,.417,.394),.247,.31,104,.127)
shutter=pigment("oxblood velvet",(.268,.009,.019),.773,.011,121)
butter=pigment("candlewax",(.941,.768,.526),.416,.012,7,.151)
def cornice(x,y,w,d):
    for i,(m,r) in enumerate([(brass,5.6),(wenge,12),(shellac,9),(brass,3.4),(greenblack,6.6)]):
        slab(x,y+6*i,w-4*i,r,d+i*.027,m,.31,.033)
def fleur(x,y,u,v,d):
    a=quill((x,y),(x+u,y+v),14,d,pool,gilt,.724)
    for j in [-1,1]:
        quill((x,y),(x+u+j*13,y+v*.824),7,d-.044,gilt,brass,2.3*j)
    stud(x,y,5,d-.171,cream)
def candle(x,y,h,d):
    slab(x,y-h/2,14,h,d,butter,.16,.037)
    for i in range(7):
        r=rnd.uniform(2,18)
        lentil(x-6+2*i,y-h+r/2,d-.116,1.4,1.3,r*.52,butter)
    rod((x,y-h+1),(x-1,y-h-9),1.156,iron,d-.126)
    for i in range(4):
        slab(x,y-5+i*6,23+9*sin(pi*i/4),8,d-.15,[brass,iron,brass,shellac][i],.22)
    pearl(pos(x,y+22,d-.12),.113,brass)
# Nautilus and Argonaut. Water-filled helms for two fish who'd
# like to know what it feels like to dive through air.
dorado=pigment("hammered amber",(.829,.326,.049),.274,.774,59)
celeste=pigment("morning",(.227,.502,.621),.222,.716,76)
mustard=pigment("twill",(.863,.381,.047),.681,.055,135)
poppy=pigment("waxed cotton",(.571,.021,.027),.494,.061,122)
oxide=pigment("green patina",(.025,.134,.128),.527,.409,51)
salt=pigment("bottle green",(.007,.096,.124),.248,.455,9,.087)
def bolt(x,y,r,d,m,a=0):
    wheel(*pos(x,y,d),r/64,.047,m,6)
    rod((x-.64*r*cos(a),y-.64*r*sin(a)),(x+.64*r*cos(a),y+.64*r*sin(a)),.764,iron,d-.053)
def band(x,y,r,width,d,m):
    ring(*pos(x,y,d),r/64,width/64,m)
def studs(x,y,r,n,d,m,w):
    for j in range(n):
        a=j*tau/n
        bolt(x+r*cos(a),y+r*sin(a),w,d,m,a+.47)
def valve(x,y,r,d):
    band(x,y,r,r*.127,d,wine)
    for j in range(6):
        a=j*tau/6
        rod((x,y),(x+r*cos(a),y+r*sin(a)),r*.086,gilt,d)
    stud(x,y,.3*r,d-.113,ink)
def hose(p,r,d):
    tube(p,r,rubber,d)
    for (x,y),(u,v) in zip(p,p[1:]):
        n=int(sqrt((x-u)**2+(y-v)**2)/7.7)
        for j in range(1,n+1):
            a=j/n
            pearl(pos(x+a*(u-x),y+a*(v-y),d),r*1.071/64,brass if j%6==0 else slate)
def hinge(x,y,r,d,metal):
    roundel(x,y,r,d,iron)
    roundel(x,y,r*.91,d-.058,metal)
    band(x,y,r*.753,1.93,d-.131,brass)
    bolt(x,y,r*.493,d-.144,argent,.61)

pitch=pigment('burnished midnight',(.013,.019,.046),.311,.193,-14)
silhouette=pigment('cut felt',(.021,.027,.048),.551,.012,183)
smoke=pigment('bloom',(.051,.091,.128),.377,.289,71)
cadmium=pigment('dyed satin',(.664,.021,.016),.327,.161,69)
flame=pigment('lamp honey',(.978,.511,.059),.199,.269,58,.391)
blueblack=pigment('blue-black',(.009,.016,.026),.407,.161,17)
def cut(outline,x,y,d,r,m,w=.9,g=slate):
    p=shape("carving",outline,(x,y),d,r,m)
    tube(p+[p[0]],w,g,d,False)
def inlay(x,y,r,d):
    roundel(x,y,r,d,iron)
    band(x,y,r*.956,1.61,d-.038,gilt)
    stud(x,y,r*.609,d-.088,aqua)
    for i in range(7):
        a=i*tau/7
        stud(x+.789*r*cos(a),y+.789*r*sin(a),r*.079,d-.09,cream)
def hatchfur(x,y,u,v,w,r,d,g):
    for i in range(r):
        a=i/(r-1)
        x0=x+a*u;y0=y+a*v
        q=2*abs(a-.5)
        quill((x0,y0),(x0-w*(.741+rnd.random()*.38),y0+(a-.394)*w*.841),rnd.uniform(.6,2.1),d-i*.001,g,g,.341)
if beat==0:
    # Profile and two freely swivelling ears. The eye, its lids
    # and the whiskers are composited independently.
    outline=[(108,237),(135,149),(247,87),(381,95),(471,151),(496,213),(498,256),(555,304),(583,321),(563,343),(559,378),(544,397),(519,406),(501,441),(419,473),(324,470),(269,514),(159,485),(81,444),(55,356)]
    cut(outline,323,298,0,96,pitch,4,blueblack)
    cut([(66,374),(205,352),(337,397),(472,405),(515,421),(469,462),(365,451),(265,512),(133,487)],315,437,-.711,36,silhouette)
    # russet carved cheek, white chin and lip
    cut([(332,397),(417,366),(516,364),(547,389),(513,429),(464,456),(406,462)],445,411,-1.158,22,smoke)
    cut([(359,388),(437,361),(523,383),(546,396),(503,429),(439,441),(392,421)],461,403,-1.49,12,tusk)
    cut([(310,311),(377,315),(446,283),(527,308),(565,334),(567,366),(538,396),(483,400),(401,378)],465,343,-1.474,21,silhouette)
    tube([(427,359),(455,382),(486,395),(535,396),(552,387)],3.2,blueblack,-1.876)
    tube([(425,363),(454,388),(501,399),(535,396)],1.41,basket,-1.938)
    cut([(519,298),(570,309),(586,317),(559,349),(542,339)],554,323,-1.821,13,iron,1.3,copper)
    tube([(529,304),(551,311),(577,317)],2.64,saddle,-2.031)
    for j in range(3):
        for k in range(4):
            lentil(449+21*k+j*4,332+14*j+6*cos(k),-1.871,2.74,2,2.88,slate)
    cut([(248,227),(372,176),(454,185),(472,219),(468,287),(391,315),(334,279)],398,239,-1.485,18,blueblack,1.3,iron)
    tube([(288,202),(353,181),(408,176),(446,185)],3.81,smoke,-1.794)
    tube([(336,179),(399,170),(441,177)],1.27,brass,-1.819)
    hatchfur(372,311,-49,77,86,37,-1.63,smoke)
    hatchfur(261,253,35,85,93,32,-1.572,silhouette)
    hatchfur(309,389,-25,31,95,18,-1.594,slate)
    for j in range(3):
        tube([(382,125+17*j),(334,154+23*j),(287,162+21*j),(243,157+18*j)],3.36,smoke,-1.611)
    # pupil mechanism
    cut([(625,131),(652,70),(722,58),(736,70),(731,129),(689,162),(651,156)],685,111,0,19,flame,3.6,brass)
    for i in range(54):
        a=i*tau/54
        rod((690+27*cos(a),109+32*sin(a)),(690+rnd.uniform(33,43)*cos(a),109+rnd.uniform(34,43)*sin(a)),.82,brass,-.292)
    lentil(703,106,-.345,13,8,43,ebony,-.194)
    lentil(690,84,-.514,9,3,7,butter)
    lentil(709,92,-.51,3,2,4,pearlwhite)
    for k in range(2):
        x=711+196*k
        p=[(x-62,492),(x-77,383),(x-58,211),(x-47,193),(x-28,211),(x+47,319),(x+94,462),(x+76,498)]
        cut(p,x,385,.0,33,pitch,3,blueblack)
        cut([(x-47,422),(x-51,261),(x+34,397),(x+36,440)],x-10,382,-.51,9,plum,1.4,rose)
        for i in range(14):
            q=i/13
            quill((x-21+76*q,467),(x-34+q*37,319+q*77),3.7,-.706,smoke,slate,-.58)
        tube([(x-68,344),(x-59,228),(x-46,205)],2.3,slate,-.39)
        if k==0:
            band(x+36,396,30,4,-.74,brass)
            stud(x+32,431,8,-.82,aqua)
    glint()

if beat==1:
    # Centres of hip, shoulder and collar (143,158) (481,149) (603,91).
    p=[(31,151),(39,112),(88,61),(166,39),(354,53),(457,37),(555,24),(630,14),(665,44),(662,117),(587,203),(518,253),(466,258),(370,223),(258,195),(194,214),(129,242),(66,224)]
    cut(p,351,133,0,47,pitch,2.6,silhouette)
    hatchfur(417,101,-48,58,126,36,-.757,smoke)
    hatchfur(320,155,-54,33,83,24,-.741,slate)
    hatchfur(226,104,19,83,130,27,-.773,silhouette)
    for k in range(8):
        x=168+k*37
        quill((x,60),(x-52,88+17*cos(.7*k)),8,-.789,smoke,blueblack,.147)
    # Sailor's collar tied over the breast
    cut([(535,25),(590,21),(660,133),(622,174)],604,87,-.836,8,cadmium,1.6,brick)
    for i in range(2):
        tube([(544+20*i,31),(573+18*i,71),(593+19*i,117),(619+19*i,161-i*11)],2,brass,-.989)
    for i in range(9):
        a=i/8
        stud(563+68*a,38+108*a,4,-1.059,cream)
    for x,y,r in [(143,158,48),(481,149,41)]:
        inlay(x,y,r,-.761)
    # Bow tails, ball bell and independent mechanism.
    for i in [-1,1]:
        x=814
        cut([(x,85),(x+i*126,33),(x+i*129,147),(x+i*114,163),(x+i*35,117)],x+i*71,101,0,25,cadmium,2,gilt)
        for j in range(3):
            tube([(x+i*21,97),(x+i*64,95+(j-1)*11),(x+i*97,98+(j-1)*26)],1.64,claret,-.392)
    shape("knot",[(788,65),(843,65),(845,134),(787,134)],(813,102),-.397,14,poppy)
    inlay(814,98,15,-.648)
    band(772,206,15,4,-.07,gilt)
    lentil(772,253,0,45,42,44,brass)
    tube([(732,263),(771,277),(814,266)],3,gilt,-.627)
    tube([(751,283),(768,285),(802,276)],1.84,ebony,-.638)
    roundel(751,283,5,-.66,iron)
    roundel(801,276,5,-.66,iron)
    cog(922,246,51,0,24)
    # Four independent limb sections, all oriented along positive X.
    for k in range(4):
        x=66+244*k;y=394
        w=[54,29,44,23][k]
        q=[(-w,0),(-.77*w,-w),(49,-.969*w),(111,-29),(148,-18),(159,0),(144,23),(105,21),(52,.876*w),(-.64*w,w)]
        cut([(x+a,y+b) for a,b in q],x+53,y,0,18,pitch,1.84,blueblack)
        tube([(x+14,y-w*.581),(x+67,y-16),(x+116,y-12)],1.41,smoke,-.284)
        tube([(x+7,y+w*.759),(x+66,y+17),(x+103,y+11)],1.12,brass,-.284)
        inlay(x,y,w*.638,-.319)
        if k%2==1:
            for i in range(3):
                tube([(x+81+9*i,y-24),(x+86+9*i,y),(x+81+9*i,y+24)],2.79,rose if i==1 else gilt,-.301)
        hinge(x+127,y,14,-.317,ink)
    for j in range(2):
        x=50+203*j;y=514
        cut([(x-25,y-34),(x+9,y-41),(x+32,y-12),(x+85,y+4),(x+84,y+32),(x-29,y+32)],x+27,y,0,18,pitch,1.45,iron)
        cut([(x+17,y+11),(x+74,y+6),(x+87,y+34),(x+1,y+34)],x+48,y+23,-.263,6,linen,1.14,sugar)
        for k in range(3):
            lentil(x+36+k*21,y+19,-.424,15,7,12,china,-.32)
        inlay(x,y,13,-.334)
    # Link and tapered cap for tail.
    for k in range(2):
        x=505+241*k;y=517
        cut([(x-41,y),(x-28,y-33),(x+117,y-26),(x+168,y),(x+131,y+28),(x-28,y+33)],x+60,y,0,21,silhouette,2.4,blueblack)
        for j in range(3):
            rod((x+14+26*j,y-12),(x+46+24*j,y+12),2.71,smoke,-.337)
        if k:
            lentil(x+134,y,-.324,41,11,24,china)
            band(x+91,y,21,4,-.457,gilt)
    glint()

if beat==2:
    # Pegs and rattan airship cradles
    for j in range(2):
        x=101+182*j
        for k in [-1,1]:
            def pt(u,v):return (x+k*u,v)
            p=[pt(u,v) for u,v in [(4,28),(9,12),(34,18),(27,59),(17,167),(31,221),(57,324),(46,347),(38,351),(10,297),(0,243),(0,169),(9,125)]]
            cut(p,x+k*15,158,0,11,[sugar,reed][j],1.31,basket)
            tube([pt(u,v) for u,v in [(16,32),(15,97),(11,198),(42,331)]],1.07,oak,-.183)
            rod(pt(37,292),pt(19,187),2.74,slate,-.254)
            for n in range(5):rod(pt(14,51+11*n),pt(23,51+11*n),1.5,gilt,-.227)
        band(x,167,31,4,-.263,iron)
        band(x,167,25,4,-.381,pewter)
        boss(x,167,18,-.393,robin if j else garnet)
    for k in range(2):
        u=553+311*k
        for j in [-1,1]:
            rod((u+132*j,252),(u+68*j,71),4,gilt)
            tube([(u+68*j,71),(u+38*j,42),(u,27)],3.4,greenblack)
            scroll(u+j*66,182,47,j,-.072)
            lamp(u+j*123,204,-.226)
        band(u,28,14,3.8,-.103,gilt)
        for i in range(-13,14):
            x=u+i*8
            rod((x,328),(x+i*2,251),4.5,oak)
        for i in range(11):
            w=133-i*2.64
            tube([(u+x*w/24,251+i*8+sin(pi*x*.89+i*pi)*2.79) for x in range(-24,25)],4.83,[basket,reed,walnut][i%3],-.098,False)
        for j in [0,1]:
            rod((u-142+j*34,246+88*j),(u+142-j*34,246+88*j),6.6,gilt,-.236)
        for j in range(-5,6):
            x=u+j*21
            stud(x,261,5.11,-.218,[butter,robin,lantern][(j+k)%3])
            quill((x,321),(x+6,277),8.7,-.289,[indigo,cadmium][k],brass,.182)
        inlay(u,295,31,-.425)
    for j in range(4):
        x=141+238*j
        if j<2:
            roundel(x,469,94,0,[slate,greenblack][j])
            band(x,469,91,5,-.042,brass)
            band(x,469,82,3,-.087,iron)
            cog(x,469,61,-.122,27)
            studs(x,469,81,18,-.106,brass,3)
        else:
            tube([(x-78,536),(x-62,411),(x-37,393),(x+87,382)],8.42,soot)
            tube([(x-74,536),(x-58,411),(x-35,400),(x+87,387)],2.733,gilt,-.121)
            scroll(x-58,404,124,1,-.15)
            scroll(x-58,504,31,1,-.171)
            lamp(x+81,431,-.201)
            fleur(x-8,427,41,-20,-.41)
    glint()

if beat==3:
    # Terrace casement. Hero opening x=133..624 y=80..461.
    for x in [81,676]:
        for i in range(13):
            for j in range(2):
                slab(x-31+62*j,41+i*40,59,37,.087,brick if (i+j)%2 else plaster,.33,.021)
        for i in [-1,1]:
            slab(x+i*38,270,18,504,-.063,shellac,.291)
            rod((x+i*41,26),(x+i*41,512),3.4,gilt,-.242)
        slab(x,261,62,479,-.062,greenblack,.287)
        for i in range(7):
            y=73+i*60
            for k in [-1,1]:
                scroll(x,y-23,27,k,-.275)
                quill((x,y+27),(x+22*k,y+4),5,-.349,brass,gilt)
            stud(x,y+10,5,-.357,butter)
        lamp(x,331,-.669)
    for i in range(3):
        y=[23,464,510][i]
        slab(378,y+12,725,37,-.278,greenblack,.54)
        cornice(378,y,724,-.538)
        if i:
            for j in range(29):
                x=48+j*23.5
                bolt(x,y+29,3.8,-.644,gilt,.581+j*.894)
    for j in range(5):
        x=142+118*j
        slab(x,67,13,52,-.112,greenblack,.289)
        if j<4:
            for k in [0,1]:
                slab(x+29.5+59*k,65,57,46,-.021,[blueglass,aqua,wine][(k+j)%3],.066)
                diamond(x+29.5+59*k,65,14,17,-.162,cream)
    slab(378,94,540,11,-.154,brass,.09)
    # window box along sill, among the bluebells
    for i in range(18):
        x=146+i*9 if i<9 else 540+i*5
        y=rnd.uniform(392,439)
        u=x+rnd.uniform(-23,28)
        tube([(x,470),(.5*(x+u),y+24),(u,y)],1.57,leaf,-.59)
        for j in [-1,1]:
            quill((x,460),(u+j*19,y+9),7,-.73,leaf2,leaf,.371)
        bloom(u,y,10,-.834,6)
    # hung sash and plate-glass lock
    for i in [-1,1]:
        slab(888+i*103,244,22,403,-.12,greenblack,.28)
        rod((888+i*109,42),(888+i*109,444),2,gilt,-.309)
        for j in range(5):
            bolt(888+i*101,61+92*j,4.42,-.391,brass,.196*j)
        slab(888,241+i*198,226,23,-.211,shellac,.29)
    slab(888,224,192,7,-.21,gilt)
    slab(888,242,8,394,-.214,gilt)
    slab(888,436,71,28,-.44,iron,.121,.071)
    boss(888,434,12,-.561,brass)
    rod((888,434),(911,420),3.1,pewter,-.661)
    for i in [-1,1]:
        x=887+53*i
        boss(x,508,37,0,smoke)
        rosace(x,508,28,-.227)
        inlay(x,508,11,-.35)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
