"""The Third Hand. The piano through the looking water."""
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
if beat==0:
    # Upper case opens like a theatre; the empty register takes another
    # plate for the action and its house. Separate key slips for animation.
    slab(512,227,758,372,0,greenblack,.357,.127)
    cornice(512,22,829,-.221)
    cornice(512,292,801,-.328)
    slab(512,340,721,52,-.18,ebony,.203)
    slab(512,383,743,27,-.32,ink,.25)
    for side in [-1,1]:
        x=512+side*351
        for j in range(3):
            u=x-21+21*j
            slab(u,166,18,221,-.206,[wenge,shellac,wenge][j],.251,.101)
            for k in [-1,1]:
                rod((u+5*k,57),(u+5*k,268),1.061,brass,-.417)
        for i in [-1,1]:
            rosace(x,166+91*i,28,-.541)
            fleur(x,166+59*i,0,-42*i,-.421)
        stud(x,166,12,-.487,plum)
        # Candle holders come round in front of the wall.
        u=x+89*side
        strap([(x,208),(x+side*17,208),(x+side*49,226),(u,195),(u,173)],-.644,6)
        scroll(x,189,67,side,-.792)
        stud(x,211,14,-.812,opal)
        candle(u,166,78,-.797)
        slab(x,357,55,82,-.367,shellac,.221,.067)
        slab(x,358,46,75,-.471,wenge,.187,.062)
        for i in range(3):diamond(x,333+25*i,23,19,-.621,[gilt,cream,brass][i])
        for k in [-1,1]:stud(x+17*k,359,3,-.713,lantern)
        lamp(x,459,-.398)
    # Thin gilt fillet, alternating square and oval veneers.
    faceplate(512,169,620,237,-.201,greenblack)
    for j in range(31):
        x=222+19.28*j
        diamond(x,275,11,8,-.532,gilt if j%2 else milk)
        diamond(x,63,10,7,-.518,coral if j%2 else seam)
    slab(512,168,579,191,-.527,ebony,.12)
    slab(512,319,651,7,-.812,shutter)
    cornice(512,399,804,-.711)
    for i in range(49):
        stud(154+i*14.92,411,3,-.931,gilt)
    # Key slips at 43 px centres, chromatics offset by half a slip.
    slab(62,339,42,75,0,linen,.26,.031)
    slab(62,363,41,31,-.132,pale,.158,.026)
    rod((42,348),(82,348),1.052,cream,-.243)
    slab(26,324,22,51,-.116,ink,.517,.046)
    slab(26,341,21,14,-.317,night,.186,.031)
    # Mooring raft with green glass rowlights and brass pedals.
    shape("raft",[(169,452),(857,452),(821,516),(778,537),(206,537)],(512,491),.08,17,wenge)
    for i in range(4):
        slab(512,450+i*13,708-23*i,12,-.312,[gilt,shellac,greenblack,brass][i],.26,.062)
    for i in range(26):
        x=211+i*24
        diamond(x,508,19,21,-.333,pool)
        stud(x,508,5,-.432,ember)
    for x in [453,512,571]:
        rod((x,489),(x,544),5.1,brass,-.642)
        lentil(x,547,-.773,18,9,16,gilt)
        for i in range(5):rod((x-9+4*i,543),(x-9+4*i,554),1.17,iron,-.923)
    glint()
if beat in (1,2,3):
    # The player, the organist and the reflection. Individual finger
    # bones have both hinge centres, so any key is reachable at any zoom.
    n=int(beat)-1
    skin=[oak,pale,pool][n]
    back=[shellac,willow,opal][n]
    trim=[sugar,seafoam,scarlet][n]
    stitch=[gilt,cobalt,seam][n]
    strapmat=[plum,willow,greenblack][n]
    # Wrist and broad metacarpal plate, pointing east.
    shape("palm",[(37,91),(172,68),(255,34),(431,46),(484,80),(484,223),(452,261),(321,269),(212,318),(136,248),(42,222)],(268,167),.046,48,skin)
    for i in range(4):
        y=88+i*45
        u=443+sin(pi*i/3)*16
        lentil(u,y,0,38,29,29,back,-.09)
        lentil(u,y,-.46,30,17,23,skin)
        strap([(224,156+(i-1.5)*21),(283,154+(i-1.5)*30),(u-5,y)],-.783,3.381)
        stud(u,y,13,-.921,brass)
        rod((u-5,y+5),(u+5,y-5),1.83,iron,-1.057)
        for j in range(6):pearl(pos(u-26-12*j,y+(.77-i)*j,-.908),.024,stitch)
    # The three enamel medallions have different petals.
    for i,r in enumerate([87,81,76,64]):
        roundel(252,172,r,-.812-i*.066,[back,gilt,trim,strapmat][i])
    for j in range(12):
        a=j*pi/6
        stud(252+72*cos(a),172+72*sin(a),4,-1.061,ember if j%3==0 else brass)
    for j in range(5+n):
        a=tau*j/(5+n)
        x=252+52*cos(a);y=172+52*sin(a)
        quill((252,172),(x,y),13,-1.127,skin,gilt,-.665)
        stud(x,y,5,-1.204,trim)
    stud(252,172,18,-1.296,gilt)
    stud(252,172,12,-1.432,trim)
    for i in [-1,1]:
        swirl(343,173+73*i,24,i*.737,-.873,trim)
        swirl(152,169+63*i,24,i*1.544,-.853,brass)
    for j in range(3):
        x=69+29*j
        slab(x,161,36,155+j*16,-.893,[strapmat,trim,back][j],.239,.17)
        for i in [-1,1]:rod((x+13*i,76),(x+13*i,249),3,brass,-1.046)
        for i in range(7):stud(x,99+i*22,6,-1.148,tusk if j==1 else brass)
    stud(284,268,31,-.584,trim)
    edge(284,268,21,brass,-.719)
    # One lower arm, narrow enough that the cuff overlaps the wrist.
    shape("gauntlet",[(19,370),(107,362),(293,395),(440,383),(458,521),(338,532),(107,554),(18,550)],(213,461),.06,34,back)
    for i in range(9):
        x=54+44*i
        slab(x,460,21,141-4*i,-.541,strapmat,.123,.082)
        for k in [-1,1]:
            rod((x-19,460+k*(72-i*2)),(x+19,460+k*(71-i*2)),3,brass,-.562)
            diamond(x,460+k*39,15,37,-.698,trim)
        rosace(x,460,19,-.78)
    for i in [0,1]:
        x=44+376*i
        rod((x,382),(x,534),9,gilt,-.803)
        for j in range(13):
            stud(x,391+11*j,4,-.991,back)
    for j in range(3):
        x=589
        y=72+116*j
        length=[264,207,164][j];r=36-j*3
        u=x+length
        shape("carved phalanx",[(x-25,y-r),(u-13,y-r+4),(u+39,y),(u-8,y+r),(x-21,y+r),(x-46,y)],(x+length*.49,y),0,27,skin)
        for i in [-1,1]:
            rod((x,y+i*(r-4)),(u-3,y+i*(r-8)),2.432,stitch,-.417)
        for i in range(3):
            a=x+54+26*i
            rod((a,y-r+4),(a,y+r-4),3.831 if i!=1 else 6.53,[gilt,trim,brass][i],-.473)
        for a in ([x,u] if j<2 else [x]):
            roundel(a,y,r-4,-.478,strapmat)
            stud(a,y,r-8,-.516,gilt)
            stud(a,y,r-17,-.676,back)
            stud(a,y,r-21,-.81,cream)
            rod((a-6,y-6),(a+6,y+6),2.47,iron,-.989)
        if j<2:
            for i in range(3):
                diamond(x+134+17*i,y,13,19,-.596,trim)
        else:
            lentil(u-16,y-9,-.391,33,8,19,cream)
            arc(u-14,y-8,17,-.562,2.22,brass,.397,3.272)
        # Detached hinge cap for the bend on the interphalangeal joint.
        stud(955,y,38,0,back)
        edge(955,y,29,gilt,-.481)
        rosace(955,y,26,-.564)
    # Raised damask cuff: in the foreground at the edge of the water.
    slab(745,467,332,162,0,strapmat,.47,.221)
    for j in range(23):
        x=580+j*15
        lentil(x,468,-.263,13,17,82,skin,.087*sin(j))
        rod((x,392),(x,539),1.154,gilt,-.549)
    for j in [0,1]:
        x=596+j*303
        slab(x,468,37,178,-.461,back,.27,.061)
        for i in range(11):stud(x,395+14*i,6,-.709,brass if i%2 else trim)
    glint()
if beat==4:
    # The upper register: a small theatre of speaking pipes with
    # two independently turning clock trains and an opening sun.
    slab(507,156,965,307,0,wenge,.19,.021)
    for j in range(26):
        side=j//13
        k=j%13
        x=48+26*k+side*608
        h=116+103*abs(cos(k*.262+side*pi))
        y=264-h
        slab(x,255-h*.5,22,h,-.274,greenblack,.136,.072)
        for i in [-1,1]:
            rod((x+i*8,247),(x+i*8,y+3),1.632,brass,-.423)
        lentil(x,y+8,-.314,10,9,17,[brass,pewter,copper][k%3])
        slab(x,249-h*.5,16,h-19,-.376,[pewter,pool,brass][k%3],.171,.062)
        for a in [y+17,201,237]:
            slab(x,a,22,5,-.511,brass)
        shape("lip",[(x-8,209),(x+8,209),(x+6,226),(x,239),(x-5,226)],(x,217),-.676,3,ink)
        rod((x-7,216),(x+7,216),2.741,gilt,-.747)
        stud(x,264,7,-.644,cream)
    for j in range(2):
        x=194+608*j
        for y in [34,280]:
            slab(x+8,y,333,6,-.741,brass)
            for k in range(12):
                stud(x-146+k*28,y,3,-.931,butter)
        for u in [-1,1]:
            swirl(x+u*118,79,34,pi*.5*u,-.91,shutter)
            fleur(x+u*89,78,-u*79,-24,-.987)
    for i,r in enumerate([151,143,138,121,114,102]):
        roundel(507,154,r,-.416-i*.118,[brass,greenblack,brass,wenge,gilt,night][i])
    for i in range(48):
        a=tau*i/48
        x=507+129*cos(a);y=154+129*sin(a)
        if i%4==0:
            rosace(x,y,13,-.914)
        else:
            stud(x,y,3.4,-.847,alabaster)
    for i in range(9):
        x=71+99*i
        y=447
        if i==0:
            for k in range(4):
                tube([(x-38+13*k,y-83),(x-29+11*k,y+24),(x-21+9*k,y+63)],3.1,brass,-.122*k)
            lentil(x-15,y-96,-.45,34,19,24,linen)
            stud(x-11,y+62,19,-.563,wenge)
        if i==1:
            cog(x,y,67,0,32)
        if i==3:
            cog(x,y,87,0,19)
        if i==5:
            # clock door: the reflection pushes the star-shaped
            # shutters apart to reveal the other house.
            for j in range(12):
                a=j*pi/6
                x1=x+99*cos(a);y1=y+99*sin(a)
                quill((x,y),(x1,y1),28,-.042*j,[shutter,greenblack,pool][j%3],gilt,1.34)
                lentil(x+76*cos(a),y+76*sin(a),-.66,15,5,6,brass,a)
            edge(x,y,83,brass,-.812)
            stud(x,y,36,-.879,wenge)
            rosace(x,y,32,-1)
        if i==7:
            # Telescoping hammer, nodding bird on the stop.
            lentil(x+41,y+4,-.175,57,23,32,tusk,-.21)
            lentil(x+82,y-21,-.108,26,19,25,pale)
            lentil(x+92,y-22,-.467,6,3,6,ink)
            pearl(pos(x+94,y-24,-.524),.019,milk)
            quill((x+95,y-17),(x+153,y-6),8,-.174,brass,gilt,-.55)
            for k in range(5):
                quill((x+9,y+14),(x-47,y+13*k-49),13,-.12*k,[moss,tusk,opal][k%3],gilt,-1.4)
            for k in [-1,1]:
                rod((x+54+11*k,y+26),(x+44+18*k,y+54),2.113,brass,-.197)
            slab(x+41,y+56,131,10,-.217,shellac)
    for k in range(7):
        quill((958,526),(899+15*k,399-37*sin(k*.43)),18,-.043*k,[pool,pale,tusk][k%3],gilt,1.75)
    glint()
if beat==5:
    # A whole parish in the clock. The town and its tarnished moon
    # are separate, so the bell can turn under the houses.
    roundel(290,277,253,.21,night)
    for i in range(5):
        edge(290,277,251-7*i,[brass,wenge,greenblack,brass,pool][i],.089-i*.038)
    for j in range(97):
        a=tau*j/97
        r=rnd.uniform(34,218)
        x=290+r*cos(a);y=277+r*sin(a)
        pearl(pos(x,y,-.269),rnd.uniform(.011,.037),[tusk,seam,glacier][j%3])
    for j in range(24):
        a=tau*j/24
        x=290+232*cos(a);y=277+232*sin(a)
        stud(x,y,6,-.361,satin)
        rod((290+242*cos(a),277+242*sin(a)),(290+253*cos(a),277+253*sin(a)),2.63,gilt,-.262)
    # Small stepped terrace.
    for i in range(7):
        x=146+48*i;y=343+11*cos(2*i)
        h=[52,68,97,144,123,81,45][i]
        slab(x,y-h*.5,49,h,-.381,[buff,wenge,marine,shellac,plum,lagoon,garnet][i],.166)
        slab(x+14,y-h-17,9,43,-.453,brick,.178)
        slab(x+14,y-h-37,14,4,-.591,iron)
        tip=y-h-19
        crease=[(x-26,y-h+2),(x,tip),(x+26,y-h+2)]
        mesh("eaves",[pos(xx,yy,-.64) for xx,yy in crease],[(0,1,2)],greenblack,False)
        tube(crease,3,brass,-.704,False)
        for j in range(int(h/24)):
            for k in [-1,1]:
                u=x+10*k;z=y-h+13+24*j
                slab(u,z,15,18,-.614,iron)
                slab(u,z,11,15,-.737,alabaster if rnd.random()>.17 else blueglass,.12)
                rod((u-6,z),(u+6,z),.87,greenblack,-.866)
                rod((u,z-7),(u,z+7),.87,greenblack,-.866)
        rod((x-18,y-2),(x+18,y-2),3.285,pool,-.571)
    # Concentric waves at the bottom of the dial.
    for j in range(17):
        x=290+(143-4*j)*sin(2*j);y=353+6*j
        u=(160-j*6)*.25
        stroke=[(x+u*.29*(k-3),y-2*sin(k*1.22+j)) for k in range(7)]
        tube(stroke,1.613,[brass,robin,gilt,tusk][j%4],-.843)
    for k in [-1,1]:
        x=290+k*181
        lamp(x,291,-.561)
        quill((x,279),(x-12*k,164),15,-.281,moss,gilt,-.71*k)
    # A new moon of beaten silver. Build a slender shell from ribs.
    vs=[];faces=[]
    for i in range(65):
        a=-pi*.65+i*pi*1.3/64
        x=740-124*cos(a);y=164+124*sin(a)
        m=sin(i*pi/64)**.83
        for j in range(9):
            u=j/8
            vs.append(pos(x+69*u*m,y-35*sin(a)*u*m,.041-.338*m*sin(u*pi)))
            if i and j:
                l=len(vs)-1
                faces.append((l-10,l-9,l,l-1))
    mesh("crescent",vs,faces,pearlwhite)
    for i in range(17):
        a=-pi*.45+i*pi*.9/16
        m=cos(a/1.36)**.89
        x=740-118*cos(a);y=164+114*sin(a)
        stud(x,y,4,-.417,brass)
    # A flying star; in macro, a brass lamp with a filament.
    for i in range(8):
        a=pi*i/4
        quill((912,157),(912+87*cos(a),157+87*sin(a)),15,-.046*i,tusk,brass,.47)
    edge(912,157,47,gilt,-.44)
    stud(912,157,21,-.527,ember)
    # Foxgloves and reeds to pass close by the eye.
    for j in range(6):
        x=635+j*65
        h=rnd.uniform(120,202)
        tube([(x,552),(x-13,533-h*.38),(x+12,552-h)],2.194,pool)
        for i in range(5):
            u=x+4-2*i;y=552-h+13*i
            shape("bell",[(u-7,y),(u+11,y-5),(u+16,y+4),(u+24,y+18),(u+18,y+16),(u+5,y+23)],(u+6,y+9),-.128*i,6,[tusk,coral,plum][j%3])
            pearl(pos(u+15,y+16,-.144*i-.121),.074,alabaster)
        for side in [-1,1]:
            quill((x,551),(x+side*38,467),11,-.131,seafoam,brass,side)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
