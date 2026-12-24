"""The Projectionist. Green Again, Open String."""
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

viridian=pigment("cinema enamel",(.014,.121,.098),.208,.49,45)
creamglow=pigment("marquee",(.987,.531,.169),.161,.01,0,2.63)
cellulose=pigment("nitrate",(.117,.035,.014),.211,.387,-83)
midnight=pigment("lapis",(.012,.027,.048),.207,.327,35)
def cylinder(x,y,length,r,m):
    o=lathe("engraved barrel",pos(x,y),[(0,0),(.95*r/64,0),(r/64,.049),(r/64,length/64-.039),(.95*r/64,length/64),(0,length/64)],m,72)
    o.rotation_euler.y=pi/2
def ribs(x,y,n,w,h,d,step,m):
    for j in range(n):slab(x+j*step,y,w,h,d,m,.103,.024)
def chasing(x,y,n,d,w):
    for j in range(n):
        u=x+13*j
        lentil(u,y,d,w,w*.79,w,creamglow)
if beat==0:
    # The arc lamp. Film magazines sit on the two raised arms.
    for x,j in [(203,-1),(514,1)]:
        p=[(x-j*102,197),(x-j*46,108),(x,68)]
        tube(p,21,greenblack)
        tube(p,11,gilt,-.263)
        tube(p,6,viridian,-.402)
        inlay(x,68,39,-.366)
        for k in range(6):
            bolt(x-13*j*k,68+k*13,4,-.451,argent)
    block("housing",pos(342,304),(8.844,1.83,4.886),midnight,.18)
    faceplate(342,304,554,295,-.935,viridian)
    for y in [151,441]:cornice(342,y,590,-.974)
    for i,x in enumerate([59,122,455,603]):
        slab(x,311,27,282,-1.123,brass,.23,.058)
        slab(x,311,18,275,-1.242,greenblack,.173,.043)
        for y in [191,426]:inlay(x,y,15,-1.31)
    for x in [91,532]:
        for y in [208,253,298,343,388]:
            if x==91:
                stud(x,y,9.71,-1.257,creamglow)
            else:
                for j in range(3):
                    slab(x,y+11*j,91,8,-1.268,ebony,.168)
                    rod((x-44,y+11*j),(x+44,y+11*j),1.73,brass,-1.374)
    faceplate(288,313,289,244,-1.258,cellulose)
    # Inlaid sunrise with a gilt harp across its opening
    for k in range(19):
        a=pi+k*pi/18
        u=cos(a);v=sin(a)
        quill((288+56*u,340+56*v),(288+131*u,340+126*v),9,-1.521,dorado,brass,.19)
        stud(288+125*u,340+118*v,3.69,-1.607,opal)
    arc(288,340,82,-1.602,7,brass,pi,tau)
    arc(288,340,99,-1.58,2.7,gilt,pi,tau)
    for i in range(3):
        slab(288,354+i*16,245-i*22,9,-1.513,viridian)
        rod((171+i*11,356+i*16),(405-i*11,356+i*16),2,gilt,-1.587)
    hatch(*pos(288,327,-1.651),.914)
    for j in [-1,1]:
        for k in range(3):fleur(288+j*(91+12*k),401,-11*j,-28,-1.672)
    for j in range(28):
        x=75+j*19
        bolt(x,146,3.84,-1.217,gilt,j*.36)
        bolt(x,464,3.84,-1.217,brass,j*.94)
    # Hinged shutter, prism and nickel focus rack
    for x,y in [(477,189),(477,405),(590,182),(589,421)]:hinge(x,y,17,-1.332,viridian)
    cylinder(607,282,337,52,ebony)
    for x,w,r,m in [(615,68,84,brass),(628,41,94,midnight),(679,136,64,dorado),(714,76,69,viridian),(816,95,81,shellac),(825,78,86,ink),(905,48,95,gilt),(916,19,102,viridian),(941,16,98,brass)]:
        cylinder(x,282,w,r,m)
    for i in range(12):cylinder(831+i*5,282,2.4,88,brass)
    for i in range(7):cylinder(719+i*11,282,3,72,gilt)
    for i in range(17):bolt(724+i*4,282,1.78,-1.136,argent)
    for x in [682,806,911,945]:cylinder(x,282,6,103 if x>851 else 82,brass)
    lentil(957,282,0,18,85,86,blueglass)
    tube([(617,423),(705,421),(707,345)],8.46,brass)
    tube([(609,131),(670,132),(699,188),(739,214)],7.2,copper)
    ribs(624,424,11,4,26,-.054,6,gilt)
    cog(681,409,29,-.216,18)
    # feet, vents and red power switch
    for x in [118,558]:
        for i in range(4):slab(x,477+12*i,48+i*12,13,-.226,[walnut,iron,brass,ebony][i],1,.047)
    for i in range(4):slab(358,135-8*i,179-8*i,6,-.456,[iron,brass][i%2],.39)
    boss(531,187,13,-1.418,signal)
    glint()

if beat==1:
    # Two six-spoked reel cheeks over separately wound film.
    for j in range(2):
        x=243+j*520;y=245
        a=[gilt,pewter][j]
        band(x,y,209,11.7,0,iron)
        for r in [193,201,218]:band(x,y,r,4.43,-.229,a)
        for k in range(6):
            t=k*pi/3
            def pt(l,h=0):return (x+l*cos(t)-h*sin(t),y+l*sin(t)+h*cos(t))
            cut([pt(u,v) for u,v in [(41,-26),(112,-22),(161,-25),(181,-64),(194,-74),(211,-17),(211,17),(194,74),(181,64),(161,25),(112,22),(41,26)]],*pt(128),0,10,a,2,iron)
            tube([pt(52),pt(108),pt(139),pt(171)],12,viridian,-.107)
            rod(pt(62),pt(159),3.84,gilt,-.301)
            for d in [-1,1]:
                tube([pt(77,16*d),pt(151,18*d),pt(177,39*d),pt(187,54*d)],2.3,brass,-.163)
            bolt(*pt(195),6.94,-.267,iron,t)
            for i in range(5):stud(*pt(67+22*i),4.17,-.303,cream)
        studs(x,y,207,42,-.248,a,3.86)
        roundel(x,y,62,-.33,iron)
        band(x,y,56,5,-.382,a)
        inlay(x,y,44,-.472)
        cog(x,y,27,-.707,12)
    # intermittent motion rollers and flicker shutter
    for j in range(8):
        x=66+j*127;y=520
        k=j%4
        roundel(x,y,48,0,[ink,viridian,iron,ebony][k])
        band(x,y,44,3.6,-.071,gilt)
        if k==0:cog(x,y,32,-.091,15)
        if k==1:valve(x,y,33,-.129)
        if k==2:
            for i in range(3):
                a=i*tau/3
                arc(x,y,24,-.169,18,dorado,a,a+.811)
            button(x,y,14,-.299)
        if k==3:
            inlay(x,y,30,-.141)
            bolt(x,y,14,-.443,argent)
    glint()
if beat==2:
    # Front element, aperture leaves, slide and release handle.
    x=274;y=288
    for j,(r,m) in enumerate([(253,ebony),(241,viridian),(228,gilt),(214,midnight),(204,viridian),(176,iron),(153,blueglass)]):
        roundel(x,y,r,-.081*j,m)
        band(x,y,r,3.3,-.079*j-.044,brass)
    for i in range(96):
        a=i*pi/48
        u=x+224*cos(a);v=y+224*sin(a)
        if i%4==0:
            bolt(u,v,7.39,-.266,iron,a)
        else:
            rod((u,v),(u+13*cos(a),v+13*sin(a)),1.29,gilt,-.261)
    for i in range(24):
        a=i*pi/12
        stud(x+192*cos(a),y+192*sin(a),6.32,-.471,creamglow if i%2==0 else blueglass)
    lentil(x,y,-.469,151,37,151,salt)
    arc(x,y,137,-.754,4.19,celeste,3.62,4.89)
    arc(x,y,141,-.769,2.41,gilt,.65,1.28)
    # One leaf with its own pin: twelve copies under the rim.
    cut([(589,56),(689,27),(822,34),(932,91),(991,193),(933,156),(768,123),(627,127)],780,78,0,7,midnight,2.78,brass)
    rod((625,83),(798,84),3,slate,-.134)
    inlay(621,86,18,-.19)
    bolt(621,86,8,-.457,brass)
    for i in range(3):
        x=631+i*142
        cylinder(x-24,271,48,61,brass)
        inlay(x,270,42,-1.01)
        stud(x,270,21,-1.313,[ruby,flame,seaglass][i])
    for y in [407,514]:
        slab(777,y,407,36,0,viridian,.319,.136)
        for k in range(15):
            x=586+k*27.12
            if y==407:inlay(x,y,11,-.217)
            else:rod((x,y-12),(x,y+12),2,brass,-.243)
        boss(591,y,36,-.252,gilt)
        inlay(961,y,36,-.284)
    glint()

feather=pigment("chased silver white",(.934,.822,.649),.244,.147,171,.034)
throat=pigment("pearl shadow",(.423,.522,.511),.283,.267,127)
apricot=pigment("fired orange",(.981,.147,.009),.178,.321,58,.137)
def shaft(x,y,w,d):
    for i in range(4):
        slab(x,y+7*i,w-8*i,6,d-.02*i,[brass,viridian,gilt,greenblack][i],.167)
if beat==3:
    # Painted swan hull, deck edge on y=310, pivot of the neck 892,330.
    cut([(22,135),(82,222),(221,290),(652,305),(811,289),(889,246),(960,250),(996,332),(962,429),(889,506),(279,511),(128,448),(37,302)],539,374,0,89,viridian,4,ebony)
    cut([(22,115),(83,195),(241,270),(566,298),(795,284),(931,215),(978,267),(977,361),(939,438),(830,473),(202,469),(69,372)],543,343,-.716,74,throat,4,brass)
    # carved crest of the tail
    for i in range(8):
        u=36+i*14
        quill((331,349),(u,42+i*29),44,-1.851-i*.096,feather if i%2 else china,gilt,.76)
    # opaline tail carved into the side of the boat
    cut([(26,69),(89,172),(326,297),(568,321),(886,317),(923,427),(774,476),(278,474),(156,431),(63,328)],468,386,-1.774,27,feather,3,brass)
    for j in range(3):
        y=321+j*46
        for i in range(11):
            x=187+58*i+j*21
            quill((x+79,y+31),(x-105+i*6,y-43+13*j),31,-2.23-.092*j-.008*i,[throat,china,feather][j],brass,.76)
    tube([(68,316),(153,408),(293,448),(789,453),(899,428),(965,386)],10,gilt,-2.717)
    tube([(129,426),(242,465),(434,481),(821,476),(945,426)],8,greenblack,-2.587)
    for i in range(22):
        angle=(i-10.5)/10.5
        stud(571+angle*306,464-9*angle**2,5.27,-2.811,creamglow)
    shaft(506,279,699,-2.176)
    for i in range(12):
        x=208+i*55
        rod((x,204),(x,276),3.45,brass,-1.812)
        scroll(x,219,51,1,-1.929)
        stud(x,204,6.251,-1.945,gilt)
    rod((195,209),(822,209),4.75,viridian,-1.888)
    for x in [202,807]:
        lamp(x,177,-1.993)
        inlay(x,279,19,-2.337)
    # sunset badge, and the mount of the neck
    for x in [322,513,707]:
        inlay(x,376,34,-2.591)
        for sign in [-1,1]:
            for i in range(3):
                quill((x+sign*29,372+i*6),(x+sign*(86-i*11),352+i*22),9,-2.761,viridian if i==1 else brass,gilt,.321*sign)
    inlay(895,331,65,-2.861)
    glint()
if beat==4:
    # Neck and head: ivory profile, independent lower bill, silver eyelid.
    cut([(71,523),(88,467),(241,383),(254,302),(184,196),(189,133),(227,87),(291,79),(329,117),(309,207),(380,326),(344,436),(225,514),(139,553)],267,327,0,27,feather,3,gilt)
    tube([(117,491),(294,396),(315,326),(284,251),(226,173),(242,123),(284,116)],7.8,china,-.427)
    tube([(129,491),(296,405),(329,328),(295,233),(258,197),(249,148)],4.1,throat,-.511)
    for i in range(8):
        quill((292-i*13,419+i*11),(184-i*15,404+i*13),16,-.577-i*.011,china,brass,.357)
    for i in range(7):
        u=i/6
        x=245+63*u;y=212+119*u
        quill((x-5,y),(x+46,y+27),9,-.625,feather,gilt,.17)
    inlay(153,476,54,-.677)
    # long brow with gold custodian's crown
    cut([(438,229),(478,106),(566,82),(662,99),(744,141),(729,239),(621,286),(512,294),(449,270)],582,199,0,42,feather,3,brass)
    cut([(589,199),(645,147),(735,132),(773,176),(763,244),(693,251)],697,194,-.641,17,ebony,1.7,iron)
    cut([(723,150),(765,160),(801,197),(955,261),(981,286),(874,263),(734,231)],802,219,-.684,14,apricot,2.21,iron)
    tube([(754,184),(787,209),(880,244),(933,269)],2.48,cream,-.938)
    lentil(703,136,-.738,43,29,34,ebony)
    lentil(800,212,-.932,11,3,4,iron,.386)
    for i in range(3):
        quill((641,211+9*i),(480,181+28*i),11,-.711,china,gilt,.472)
    # crown on its brow
    for i in range(5):
        x=495+i*31
        y=45-27*sin(i*pi/4)
        diamond(x,78,26,78-y,-.576,gilt)
        stud(x,73,10,-.677,[ruby,viridian][i%2])
        stud(x,y,8,-.621,creamglow)
    tube([(476,109),(544,90),(646,105)],8,brass,-.646)
    for j in range(9):boss(484+19*j,105-11*sin(j*pi/8),5.65,-.798,robin)
    # Two eye plates, beak and cuff.
    inlay(505,384,49,0)
    band(505,384,33,3,-.363,gilt)
    lentil(511,383,-.457,26,12,27,ebony)
    lentil(521,370,-.671,6,2,5,butter)
    cut([(631,346),(700,347),(867,388),(941,427),(839,416),(694,399),(642,384)],764,383,0,11,apricot,2.13,iron)
    rod((688,360),(862,399),4,ebony,-.268)
    for i in range(6):
        x=509+76*i
        cut([(x-42,484),(x+19,468),(x+39,528),(x+12,548),(x-26,541)],x,508,0,11,viridian,1,gilt)
        rosace(x,505,23,-.279)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
