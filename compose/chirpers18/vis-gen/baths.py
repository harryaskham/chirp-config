"""The Penny Divers. Loose Change, Small change."""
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
if beat in [0,1]:
    coat,metal,lining,lustre,accent=(mustard,dorado,petrol,gilt,verdigris) if beat==0 else (poppy,argent,willow,celeste,signal)
    # Helmet x[8,474] y[2,448]. The lens stays dark for the moving fish.
    x=239;y=218
    for j in [-1,1]:
        u=x+j*181
        faceplate(u,y+12,49,126,-.116,metal)
        lentil(u+j*7,y+12,-.365,19,37,51,oxide)
        for k in range(7):
            slab(u+j*16,y+12+9*(k-3),16,3.8,-.956,brass)
        for k in [-1,1]:bolt(u,y+12+54*k,6,-.69,lustre)
    hose([(x-112,110),(x-176,65),(x-204,83),(x-213,154),(x-187,214)],13,0)
    valve(x-149,109,47,-1.27)
    for k in range(6):
        lentil(x,372+11*k,.24,119+8*k,52,14,[metal,brass,iron][k%3])
    lentil(x,y,.043,184,106,187,metal)
    for j in range(3):
        band(x,y,175-11*j,3.28,-.571-.144*j,[lustre,oxide,lustre][j])
    for j in range(48):
        a=tau*j/48
        rod((x+151*cos(a),y+151*sin(a)),(x+169*cos(a),y+169*sin(a)),1.396,iron,-.996)
    studs(x,y,163,16,-1.094,lustre,6.393)
    roundel(x,y,151,-1.293,iron)
    band(x,y,142,8,-1.412,lustre)
    band(x,y,126,11,-1.522,metal)
    roundel(x,y,116,-1.523,salt)
    band(x,y,110,4,-1.614,oxide)
    studs(x,y,134,24,-1.682,pewter,4.582)
    for j in [0,1,2]:
        a=j*2*pi/3
        u=x+144*cos(a);v=y+144*sin(a)
        lentil(u,v,-1.821,18,6,13,metal,a)
        bolt(u,v,7,-1.934,iron)
    for i in range(3):
        arc(x,y,98-i*4,-1.697,1.21,seafoam,3.56+i*.087,4.31)
    faceplate(x,48,74,53,-1.236,lining)
    stud(x,47,21,-1.565,amber)
    rod((x-8,47),(x+8,47),2.315,tusk,-1.785)
    rod((x,39),(x,55),2.315,tusk,-1.785)
    for i in [-1,1]:
        rod((x+54*i,408),(x+77*i,339),9,lining,-1.208)
        hinge(x+54*i,403,13,-1.306,lustre)
    for j in range(7):
        bolt(x+39*(j-3),424,4,-.687,brass)
    # Suit and air tanks. Shoulders 600,151 and 804,151.
    for j in [-1,1]:
        u=702+86*j
        lentil(u,213,.365,53,47,146,metal)
        for k in range(5):
            lentil(u,123+44*k,.272,56,51,10,iron if k%2 else brass)
        hose([(u,87),(u+24*j,61),(u+35*j,113),(u+48*j,170)],9,.042)
    outline=[(604,94),(785,94),(846,154),(808,226),(801,374),(617,374),(594,232),(552,154)]
    shape('duck',outline,(702,243),-.383,48,coat)
    for j in [-1,1]:
        u=702+92*j
        for k in range(3):
            lentil(u-8*j*k,166+59*k,-.326,34,27,32,coat)
        strap([(702+j*81,101),(702+j*47,173),(702+j*66,227),(702+j*55,329)],-1.223,10.6)
        faceplate(702+j*57,216,34,43,-1.481,lining)
        hinge(702+j*102,151,28,-1.019,metal)
        hinge(702+j*57,349,31,-1.057,metal)
    lentil(702,128,-.721,106,57,24,metal)
    lentil(702,134,-.904,87,51,12,lustre)
    faceplate(702,304,207,43,-1.366,tack)
    for j in range(5):
        faceplate(702+37*(j-2),304,31,48,-1.599,metal)
    roundel(702,219,47,-1.308,metal)
    band(702,219,42,4,-1.497,lustre)
    roundel(702,219,35,-1.444,linen)
    for j in range(15):
        a=pi*(.743+1.53*j/14)
        rod((702+24*cos(a),219+24*sin(a)),(702+30*cos(a),219+30*sin(a)),1.3,accent if j>11 else black,-1.52)
    rod((702,219),(713,201),2.3,wine,-1.582)
    bolt(702,219,5,-1.63,iron)
    for j in range(4):
        x=92+j*212
        y=510
        lentil(x+29,y,0,91,42,41 if j<2 else 49,coat)
        for k in range(5):
            u=x-16+23*k
            lentil(u,y,-.113,23,39,43 if j<2 else 49,coat,k*.049)
            if k in [0,4]:
                lentil(u,y,-.137,7,45,45 if j<2 else 51,lining)
                lentil(u+4,y,-.176,3,48,45 if j<2 else 51,brass)
        hinge(x-33,y,28,-.804,metal)
        hinge(x+94,y,21,-.784,metal)
    lentil(920,162,-.24,32,31,47,tack)
    for j in range(4):
        lentil(893+j*18,203-7*abs(1.5-j),-.219,11,14,31,lining,.069*(1.5-j))
    lentil(957,173,-.261,14,21,38,tack,-.461)
    faceplate(920,130,88,32,-.704,metal)
    shape('boot',[(888,276),(964,276),(953,329),(1007,345),(1002,378),(875,378)],(927,342),0,31,tack)
    for k in range(3):
        rod((902,293+11*k),(947,299+11*k),2.66,lustre,-.531)
    faceplate(940,374,148,31,-.557,metal)
    for k in range(8):slab(884+16*k,391,11,7,-.381,iron)
    glint()
if beat==2:
    # The pilots. Dorsal, forked tail and pectoral fans veined in gold.
    marmalade=pigment('paradise',(.972,.174,.013),.208,.25,27,.423)
    comet=pigment('aurora',(.028,.439,.617),.31,.177,54,.288)
    for j in range(2):
        col,lo,hi,tip,spot=(marmalade,signal,satin,tusk,shutter) if not j else (comet,azure,robin,china,indigo)
        x=203;y=144+288*j
        for i in range(12):
            u=i/11
            a=x+70-159*u
            q=a+9-77*u
            b=y-123+58*u-13*sin(pi*u)
            quill((a,y-45),(q,b),18,.33-i*.07,hi if i%2 else col,tip,-.72)
        outline=[(26,y-42),(97,y-14),(151,y-107),(258,y-98),(321,y-72),(378,y+4),(321,y+68),(245,y+91),(174,y+68),(117,y+17),(26,y+49)]
        shape('pilot',outline,(x,y),0,62,col)
        # Scale courses run up to each cheekbone.
        for i in range(13):
            u=76+i*14
            height=13+65*sin(pi*i/17)
            for k in range(-5,6):
                v=(k+.5*(i%2))*15
                if abs(v)>height-.3*max(0,150-u):continue
                d=-.561-i*.036+.000056*v*v
                m=rnd.choice([lo,col,col,hi]) if v<23 else rnd.choice([tip,hi,hi,hi])
                lentil(u,y+v,d,13.5,4,10.3,m,.004*v)
                arc(u,y+v,9.32,d-.069,.869,brass,pi*.69,pi*1.312)
        lentil(292,y,-.453,63,52,64,col,.114)
        arc(303,y-7,61,-1.416,2.37,hi,2.186,3.458)
        # Little cheek patch and two lips.
        lentil(298,y+25,-1.264,24,8,12,coral)
        for k in [-1,1]:
            lentil(353,y+13+5*k,-.693,13,7,6.7,hi,k*.29)
        # Eyes and a surprised eyebrow.
        roundel(303,y-19,35,-1.36,lo)
        lentil(303,y-19,-1.426,33,21,31,tip)
        lentil(311,y-19,-1.716,24,16,25,ink)
        lentil(317,y-29,-1.932,6,6,6,milk)
        pearl(pos(303,y-24,-1.949),.044,shade)
        tube([(271,y-62),(286,y-66),(303,y-65)],3.61,spot,-1.264)
        for k in range(3):pearl(pos(270+11*k,y+37+4*sin(k),-1.42),.036,tip)
        for k in [-1,1]:
            for i in range(10):
                u=i/9
                q=426+46*sin(pi*u)-16*u
                v=y+k*(134*(1-u)+14*sin(u*2*pi))
                quill((682,y+k*(11-8*u)),(q,v),26,-.031*i,[tip,col,lo,hi,hi,col,col,lo,col,hi][i],tip,-1.7*k)
            arc(670,y,31,-.518,2.3,brass,-1.294,1.294)
        for i in range(9):
            u=i/8
            quill((949,y-12),(754+69*u,y-71+164*u),28,-.056*i,[tip,hi,col][i%3],tip,-.94)
        stud(946,y-13,15,-.516,hi)
    glint()
if beat==3:
    # A diving machine. Vertical travel on two chain drives, sprung
    # over the edge on a single long bone-and-ebony piano key.
    x=260
    for sign in [-1,1]:
        u=x+173*sign
        for a,r,m in [(-8,14,iron),(2,11,oxide),(5,6,brass),(13,3,ink)]:
            rod((u+a,44),(u+a,516),r,m,-.17-.01*a)
        for y in range(81,512,39):
            lentil(u,y,-.126,29,27,7,brass)
            bolt(u,y-7,4,-.409,gilt)
        for y in [39,523]:
            lentil(u,y,.051,54,31,18,iron)
            lentil(u,y-6,-.051,51,31,11,brass)
            lentil(u,y-13,-.185,39,32,12,lagoon)
            band(u,y-21,16,5,-.764,brass)
        for y in range(51,492,19):
            u1=u+39*sign
            if y%2:
                path=[(u1+7*cos(k*tau/12),y+14*sin(k*tau/12)) for k in range(13)]
                tube(path,2.73,brass)
            else:
                rod((u1,y-14),(u1,y+14),4.414,iron)
        scroll(u,147,63,-sign,-.87)
    for j in range(9):
        y=120+j*45
        for r,m in [(8,iron),(6,brass),(3,seafoam)]:
            rod((96,y-r*.317),(424,y-r*.317),r,m,.431+r*.017)
    # Flushing tiles, a tiny relief of a pearl in a cockle shell.
    faceplate(x,315,241,210,-.232,petrol)
    for i in range(9):
        for j in range(8):
            u=164+i*24;v=230+j*24
            slab(u,v,23,23,-.439,[lapis,seafoam,oxide][(i+j)%3],.084)
            if j in (0,7) or i in (0,8):diamond(u,v,11,14,-.567,tusk)
    for j in range(13):
        a=-pi/2+(j-6)*.194
        v=123-28*abs(sin(a+pi/2))
        p=(x+v*cos(a),362+v*sin(a))
        quill((x,370),p,17,-.588-.037*j,china if j%2 else tusk,brass,-.367)
        pearl(pos(*p,-1.018),.046,ember)
    lentil(260,337,-1.32,32,31,32,pearlwhite)
    lentil(260,366,-1.437,60,18,12,gilt)
    # Right-pointing diving key. Position origin at the ballast.
    for i,(w,h,y,m) in enumerate([(478,66,78,wenge),(465,51,69,brass),(460,42,62,china),(460,12,45,pale)]):
        slab(758,y,w,h,.26-i*.144,m,.16,.029)
    for i in range(7):
        slab(555+55*i,75,34,27,-.362,greenblack,.151,.042)
        bolt(554+55*i,75,5,-.543,brass)
    hinge(555,81,38,-.514,gilt)
    # Teardrop escapement, roller and counterweight.
    cog(611,207,74,-.21,22)
    valve(612,207,49,-.615)
    faceplate(857,202,289,129,-.125,lagoon)
    for i in range(7):
        u=738+i*39
        stud(u,178,14,-.437,alabaster)
        fleur(u-3,243,6,-40,-.659)
    # The washer with a small ring of cabochons.
    x=692;y=424
    for r,w,d,m in [(121,25,.13,brass),(129,12,-.171,dorado),(105,5,-.205,gilt),(141,3,-.091,iron)]:
        band(x,y,r,w,d,m)
    for i in range(36):
        a=i*pi/18
        u=x+121*cos(a);v=y+121*sin(a)
        if i%3==0:stud(u,v,7,-.372,[ruby,blueglass][i%2])
        else:bolt(u,v,4.62,-.253,brass,a)
    lamp(914,458,-.097)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
