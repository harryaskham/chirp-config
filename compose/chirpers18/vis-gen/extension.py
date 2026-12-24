"""Inside Lane. The Night Exchange, Second tap v12."""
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

biscuit=pigment("parian ware",(.928,.825,.623),.321,.048,39)
calico=pigment("spotted cream",(.79,.611,.383),.526,.031,134)
powder=pigment("powder blue cotton",(.14,.31,.35),.455,.059,93)
fawn=pigment("carved pear",(.386,.146,.048),.281,.201,-56)
bark=pigment("delphinium",(.021,.049,.075),.419,.176,151)
def rosette(x,y,r,d):
    band(x,y,r,2.35,d,brass)
    for i in range(6):
        a=i*pi/3
        stud(x+.52*r*cos(a),y+.52*r*sin(a),.284*r,d-.032,china)
    stud(x,y,.318*r,d-.082,flame)
def scallop(x,y,r,d,tilt,m):
    for i in range(4):
        t=tilt+i*.28-.42
        quill((x,y),(x+r*sin(t),y+r*cos(t)),r*.141,d-.006*i,m,brass,.21)
def drift(x,y,z,w,h,d,mat):
    lentil(x,y,z,w,d,h,mat)
if beat==0:
    # A barn owl. The blank round openings sit under two independent
    # glass eyes. Velvet pads on the operator's headband.
    for i in range(3):
        arc(356,331,294+i*6,.19,8,[brass,ebony,gilt][i],pi,tau)
    drift(356,286,0,287,224,74,bark)
    for sign in [-1,1]:
        x=356+sign*135
        drift(x,259,-.61,139,164,43,fawn)
        # envelope the disc with more than a hundred fine carved feathers
        for i in range(32):
            a=i*tau/32
            u=cos(a);v=sin(a)
            dx=123*u;dy=131*v
            x1=x+sign*dx;y1=260+dy
            if y1>266:x1-=sign*(y1-266)*.241
            q=(x1+sign*(u*41+v*24),y1+v*33-u*21)
            quill((x1-sign*u*46,y1-v*48),q,21,-1.238-i*.00071,[calico,biscuit,biscuit][i%3],fawn,.481*sign)
            if i%3==0:stud(x1,y1,4.73,-1.314,walnut)
    # heart-shaped cheek plate
    contour=[(356,483),(314,455),(211,409),(101,305),(102,193),(171,124),(240,117),(303,134),(356,193)]
    path=contour+[(712-x,y) for x,y in contour[-2:0:-1]]
    cut(path,356,297,-1.336,14,biscuit,3.8,gilt)
    for j in range(3):
        for i in range(13):
            u=i-6
            x=356+u*18;y=412+11*j-.53*u*u
            quill((x,y-38),(x-3*u,y),11,-1.363-.0091*j,[tusk,calico,biscuit][j],calico,-.098*u)
    for sign in [-1,1]:
        x=356+sign*113
        for j in range(23):
            ang=(j+1.5)*tau/26
            u=cos(ang);v=sin(ang)
            q=x+sign*121*u;h=253+111*v
            quill((x+sign*76*u,253+76*v),(q,h),12,-1.482-j*.001,biscuit,calico,.573)
            if j%2==0:stud(q,h,2.98,-1.528,fawn)
        for j in range(4):
            band(x,259,98-4*j,3,-1.501-.049*j,[walnut,brass,bark,brass][j])
        roundel(x,259,84,-1.653,ebony)
        for j in range(13):
            u=j/12
            quill((356+sign*(10+u*147),164-61*sin(u*2.45)),(356+sign*(52+u*159),101-28*cos(u*2.371)),15,-1.691+j*.006,[tea,fawn,biscuit][j%3],gilt,.633)
        # upholstered headset and its hinges
        x=356+sign*279
        for i,(w,h,m) in enumerate([(40,91,ebony),(34,85,brass),(26,82,marine),(18,76,viridian)]):
            drift(x+sign*i*5,265,-1-i*.29,w,h,24,m)
        for j in [-1,1]:
            hinge(x+8*sign,265+66*j,12,-2.007,brass)
        rosette(x,265,22,-2.182)
        for j in range(5):stud(x+sign*8,302+5*j,2.2,-2.19,gilt)
    # bridge, nares, bill and the little microphone at chin height
    cut([(333,287),(356,264),(379,287),(367,342),(356,377),(339,338)],355,304,-1.808,23,dorado,2,walnut)
    quill((356,271),(356,357),12,-1.946,gilt,brass)
    for side in [-1,1]:lentil(356+side*12,302,-2.09,3,2,6,ebony,side*.38)
    tube([(641,309),(635,383),(568,428),(483,426)],7,brass,-2.292)
    tube([(641,309),(635,383),(568,428),(483,426)],3.3,midnight,-2.378)
    hinge(640,306,17,-2.448,viridian)
    drift(471,424,-2.454,31,24,12,ebony)
    for k in range(-2,3):rod((451,424+6*k),(491,424+6*k),1.82,brass,-2.651)
    # Separate iris assembly. Compass tick marks are individual brass leaves.
    x=863;y=156
    roundel(x,y,123,0,ebony)
    for i,m in enumerate([brass,viridian,gilt]):band(x,y,118-5*i,4,-.082*i,m)
    drift(x,y,-.279,108,108,13,garnet)
    for i in range(84):
        a=i*tau/84
        u=cos(a);v=sin(a)
        r=rnd.uniform(61,83)
        rod((x+u*r,y+v*r),(x+u*104,y+v*104),2 if i%3 else 3,[dorado,gilt,fawn,flame][i%4],-.463)
    band(x,y,70,4,-.49,brass)
    drift(x,y,-.616,71,71,31,ebony)
    band(x,y,58,3,-.911,midnight)
    drift(x-25,y-27,-1.16,13,10,3,pearlwhite)
    stud(x-39,y-12,5,-1.178,creamglow)
    arc(x,y,78,-1.046,2.38,cream,.563,1.293)
    # one furrowed upper lid
    arc(864,470,93,0,14,walnut,pi,tau)
    for i in range(13):
        a=pi+.18+i*(pi-.36)/12
        u=cos(a);v=sin(a)
        quill((864+91*u,470+91*v),(864+132*u,475+118*v),18,-.121,calico,gilt,-.61)
    glint()

if beat==1:
    # Body. Ivory epaulettes and double-breasted bottle-green wool.
    drift(261,300,0,218,241,85,bark)
    for j in range(4):
        for i in range(-5,6):
            x=261+31*i
            y=133+73*j+.648*(25-i*i)
            quill((x,y),(x+i*7,y+161),36,-1.457-j*.021,[oxide,viridian,opal,bark][j],brass,.125*i)
    for sgn in [-1,1]:
        for j in range(7):
            x=261+sgn*(63+21*j)
            y=102+2*j*j
            tube([(x-12,y-6),(x+6,y),(x+6,y+39)],5,brass,-1.691)
            quill((x,y-7),(x+sgn*29,y+68),15,-1.733,tusk,dorado,sgn)
        cut([(261+sgn*u,v) for u,v in [(0,222),(96,81),(154,171),(57,235),(119,243),(3,367)]],261+sgn*67,224,-1.87,12,powder,3,gilt)
        for j in range(3):
            hinge(261+sgn*51,321+j*54,13,-2.153,gilt)
        for i in range(2):
            drift(261+sgn*69,175+i*39,-2.13,71-i*17,36,12,[claret,silk][i])
            quill((261,191),(261+sgn*83,168+i*52),11,-2.488,wine,vermilion,.239)
    rosette(261,192,32,-2.686)
    # Two working wing sections. Centre of upper joint 595,112,
    # elbow 904,112. Lower starts at 595,327, hand at 933,328.
    for j in range(2):
        y=115+221*j;x=596
        drift(742,y,0,213,81,48,bark)
        for k in range(2):
            for i in range(5):
                a=(x+122*k-39,y+24*i-58)
                q=(x+212+151*k-i*9,y+31*i-44)
                quill(a,q,24,-.81-i*.031+k*.225,[marine,petrol,oxide,powder,fawn][(i+j)%5],gilt,.67)
                for r in range(3):
                    u=a[0]+(q[0]-a[0])*(.419+.121*r)
                    v=a[1]+(q[1]-a[1])*(.419+.121*r)
                    rod((u,v),(u+14,v+7),1.33,argent,-1.02+k*.225)
        for p in [(x,y),(x+311,y)]:
            inlay(*p,47,-1.071)
            bolt(*p,16,-1.351,brass,.671)
    # Stacked stylus feathers serving as three fingers.
    for i in range(4):
        x=544+116*i
        quill((x+3,460),(x+88,555),23,0,biscuit,gilt,-.91)
        rod((x+8,466),(x+37,487),6,fawn,-.128)
        hinge(x+12,464,10,-.306,brass)
    glint()

def marquetry(x,y,w,d):
    for i in range(8):
        y0=y+6*cos(i*pi/7)
        slab(x,y0,w+13*sin(i*pi/7),2,d-.021*i,[brass,shellac][i%2],.228)
def socket(x,y,d):
    roundel(x,y,29,d,walnut)
    roundel(x,y,25,d-.042,brass)
    roundel(x,y,21,d-.091,ebony)
    band(x,y,16,2.33,d-.145,dorado)
    band(x,y,10,1.18,d-.167,argent)
    for sign in [-1,1]:bolt(x+sign*31,y,2.66,d-.179,brass,.71*sign)
    stud(x,y-33,6.57,d-.085,pearlwhite)
if beat==2:
    # Polished exchange. Thirty-two jacks, eight piano-key rockers,
    # four bells on the lintel. Centre (162+98*i,152+83*j)
    faceplate(512,318,941,464,.271,shellac)
    for i in range(4):
        faceplate(211+196*i,272,194,351,-.017,bark)
        for j in range(2):
            x=162+98*(2*i+j)
            for k in range(4):socket(x,152+k*83,-.251)
            for h in range(4):stud(x-30+20*h,433,3,-.329,dorado)
            slab(x,476,77,38,-.412,brass,.112,.05)
            slab(x,476,63,26,-.571,cellulose)
            for sign in [-1,1]:
                bolt(x+sign*32,476,3.57,-.657,biscuit,.51)
            hinge(x,477,11,-.692,ink)
    for x in [82,940]:
        slab(x,302,46,434,-.253,gilt,.311,.126)
        slab(x,302,38,419,-.481,walnut,.211,.079)
        for j in range(4):
            rosette(x,156+83*j,16,-.627)
        for y in [102,458]:inlay(x,y,23,-.811)
        for k in range(3):
            slab(x,497+k*7,59+k*8,6,-.114,[brass,iron,gilt][k],1.42,.041)
    for y in [86,523]:cornice(512,y,970,-.477)
    for j in range(2):
        x=512+(-1)**j*124
        for i in range(2):
            u=x+(i*2-1)*63
            drift(u,64,-.37,57,38,36,brass)
            tube([(u-58,76),(u,80),(u+58,76)],5,midnight,-.827)
            bolt(u,41,7,-.941,ebony)
    for x in [198,824]:
        faceplate(x,59,126,51,-.375,viridian)
        for j in [-1,0,1]:stud(x+j*31,59,9,-.688,[lantern,china,ruby][j])
    glint()
if beat==3:
    # Ivory plugs, travelling carriages, rocker switches.
    for j in range(4):
        x=84+j*122
        m=[ruby,slate,viridian,dorado][j]
        for i,(w,y,h,g) in enumerate([(12,59,62,brass),(16,29,19,argent),(22,88,9,iron),(29,102,34,brass),(40,126,22,m),(39,148,22,m),(37,170,22,m),(32,187,18,m),(32,198,13,brass),(15,221,42,ebony)]):
            slab(x,y,w,h,0,g,.366,.049)
        for i in range(7):
            slab(x,113+12*i,44-1.1*i,4,-.227,[brass,iron,gilt][i%3],.112)
        for i in range(7):slab(x,209+5*i,26-1.76*i,2.78,-.137,brass)
        stud(x,145,8,-.329,pearlwhite)
        hinge(x,309,42,0,m)
        bolt(x,309,15,-.344,brass)
        slab(x,446,31,99,0,[calico,walnut,brass,cream][j],.277,.084)
        hinge(x,412,12,-.221,m)
        drift(x,501,-.242,28,39,22,m)
        band(x,505,19,4,-.574,gilt)
    x=759;y=265
    for i,m in enumerate([walnut,gilt,ebony,viridian,brass,ebony]):
        roundel(x,y,226-9*i,-i*.04,m)
        band(x,y,225-9*i,3,-.038-i*.04,gilt)
    studs(x,y,197,43,-.264,brass,3)
    roundel(x,y,176,-.252,dorado)
    for j in range(10):
        a=.87+5.238*j/10
        u=x+137*cos(a);v=y+137*sin(a)
        roundel(u,v,29,-.319,iron)
        roundel(u,v,24,-.363,midnight)
        band(u,v,25,2.41,-.441,gilt)
        stud(x+92*cos(a),y+92*sin(a),6,-.531,biscuit)
        rod((x+165*cos(a),y+165*sin(a)),(x+175*cos(a),y+175*sin(a)),2.74,pewter,-.362)
    inlay(x,y,69,-.381)
    # Hand guard and needle.
    cut([(854,298),(955,328),(942,362),(877,342)],916,336,-.56,6,brass,1.36,gilt)
    rod((741,529),(935,529),5.91,brass)
    diamond(926,529,21,17,-.121,ruby)
    hinge(755,529,19,-.116,viridian)
    glint()

pillar=pigment("pillar box",(.607,.013,.009),.264,.121,-44)
lip=pigment("vermilion glaze",(.739,.024,.018),.238,.23,33)
def trunk(x,y,h,d):
    for i in range(6):
        slab(x,y+6*i,32-1.9*i,4,d,[cream,cream,tea][i%3],.256,.031)
    rod((x,y-6),(x,y+h),5,gilt,d+.131)
def cap(x,y,d):
    # glass and brass crown, a tiny swift instead of lettering
    cut([(x-155,y),(x-107,y-27),(x,y-35),(x+107,y-27),(x+155,y),(x+154,y+41),(x-154,y+41)],x,y,d,21,pillar,2,gilt)
    faceplate(x,y+17,292,41,d-.422,creamglow)
    for j in [-1,1]:
        quill((x,y+22),(x+j*74,y+7),8,d-.681,pillar,brass,j)
        quill((x,y+18),(x+j*22,y+31),3.5,d-.682,pillar,brass,j)
        for i in range(3):
            rosette(x+j*(89+14*i),y+18,5,d-.779)
        stud(x+j*115,y-10,4,d-.436,gilt)
    drift(x,y+16,d-.758,5,11,4,midnight)
    slab(x,y+47,321,13,d-.217,lip,.667,.067)
    slab(x,y+39,327,6,d-.435,pillar,.511,.031)
    for j in range(21):bolt(x+(j-10)*14,y+48,2.13,d-.724,brass,.83*j)
if beat==4:
    # A telephone kiosk with separate glazed door and clear back. The
    # front is only ironmongery. The traveller and sky go in between.
    x=193
    cap(x,61,0)
    for sign in [-1,1]:
        u=x+sign*141
        slab(u,306,28,407,.04,pillar,.861,.053)
        slab(u,306,8,376,-.427,lip,.122,.026)
        slab(u+9*sign,296,3,368,-.442,brass,.068)
        for v in (141,243,411,468):
            bolt(u,v,4,-.552,walnut,.447)
        for i in range(3):
            slab(u,116+10*i,32,9,-.117,[lip,brass,pillar][i],.86)
    for i in range(5):
        slab(x,499+11*i,303+i*7,13,-.097,[lip,pillar,brass,iron,ebony][i],1.044,.031)
    # Coaming, lamp and exterior scroll brackets.
    for side in [-1,1]:
        tube([(x+78*side,72),(x+92*side,27),(x+108*side,22)],3.1,gilt,-.121)
    x=514
    for sign in [-1,1]:
        u=x+sign*114
        slab(u,308,19,381,0,pillar,.341,.043)
        slab(u,308,5,379,-.218,lip,.073)
        slab(x+sign*62,293,7,317,.018,lip,.171)
        rod((x+sign*68,129),(x+sign*68,453),1.7,brass,-.084)
        for v in (156,272,391):
            hinge(u,v,5,-.286,brass)
    for j in range(9):
        slab(x,131+39*j,219,7,0,pillar,.171,.031)
        slab(x,128+39*j,219,2,-.091,brass,.074)
    faceplate(x,470,239,52,-.009,pillar)
    tube([(614,259),(603,272),(603,337),(614,346)],5,brass,-.39)
    for i in range(9):stud(432+i*20,471,3,-.374,brass)
    # Pair of driving wheels, suspension, isolators.
    for j in range(2):
        x=743+178*j
        roundel(x,104,78,0,midnight)
        cog(x,104,67,-.108,21)
        band(x,104,61,5,-.231,gilt)
        inlay(x,104,31,-.343)
        bolt(x,104,10,-.557,brass)
    for j in [-1,1]:
        for i in range(2):
            tube([(826+126*j,332),(826+113*j,291),(826,226),(826+105*j,237)],8-4*i,[iron,gilt][i],-.141*i,False)
        hinge(826+105*j,238,16,-.291,brass)
        trunk(826+126*j,298,36,-.166)
        scroll(826+39*j,265,51,j,-.197)
    slab(826,330,297,18,-.081,iron,.26,.052)
    inlay(826,227,26,-.361)
    # The private booth's mouthpiece and receiver.
    tube([(717,461),(737,432),(909,432),(936,460)],19,ebony)
    rod((759,426),(885,426),6.1,iron,-.277)
    for i in range(33):slab(778+3*i,431,1,21,-.317,walnut,.054)
    for x in [711,943]:
        drift(x,475,-.121,32,42,26,iron)
        for i in range(4):slab(x,476+i*9,62+6*i,6,-.497,[brass,ebony][i%2],.177)
    glint()

if beat==5:
    # Desk plinth, talons, red seal, tea and a stack of messages
    faceplate(505,83,945,109,-.231,shellac)
    for j in [0,1]:
        x=272+j*466
        faceplate(x,79,441,58,-.581,walnut)
        for k in [-1,1]:
            hinge(x+k*181,81,8,-.811,gilt)
        faceplate(x,79,104,39,-.827,viridian)
        stud(x,85,12,-1.201,dorado)
        arc(x,79,22,-1.246,2.87,gilt,0,pi)
    cornice(505,15,979,-.442)
    cornice(505,119,991,-.463)
    for x in [83,955]:
        for j in range(4):slab(x,144+6*j,61-7*j,7,0,[ebony,brass][j%2],.391)
    # feet: enamel cuffs, three golden toes and horn claws
    for x in [122,352]:
        drift(x,257,0,51,71,31,walnut)
        for i in range(3):slab(x,241+i*8,111,10,-.537,[gilt,viridian,brass][i],.37,.056)
        for j in [-1,0,1]:
            u=x+43*j
            drift(u,304,-.541,26,42,20,dorado)
            for i in range(4):rod((u-14,288+11*i),(u+15,288+11*i),2.31,brass,-.833)
            quill((u-12,319),(u+9,357),12,-.921,ebony,brass,.87)
    # Indigo tea service
    x=709
    drift(x,394,0,171,21,51,china)
    drift(x,385,-.117,144,15,31,midnight)
    band(x+108,316,37,9,-.051,brass)
    band(x+108,316,32,6,-.07,china)
    lathe("porcelain",pos(x,378),[(0,0),(1,0),(1,.111),(.811,.14),(1.461,.812),(1.66,1.535),(1.627,1.827),(1.633,1.927),(1.51,1.922),(1.369,1.375),(0,1)],china)
    for y,r in [(374,62),(265,105),(277,103)]:rim(pos(x,y),r/64,.038,gilt)
    for i in range(3):
        u=x+65*(i-1)
        rosette(u,302,18,-1.714+.372*(i-1)**2)
    for i in range(12):stud(x+12*i-66,334,3.39,-1.381,viridian)
    for i in range(7):
        x=255+5*sin(1.43*i)
        y=528-i*11
        slab(x,y,422,12,-.02*i,walnut,.841,.041)
        slab(x,y,409,10,-.02*i-.053,paper,.911,.046)
        rod((x-171,y),(x+138,y),.787,fawn,-.553)
    for i in range(3):slab(301+i*6,493,5,87,-.714,[tack,vermilion,tack][i],.102)
    inlay(309,481,22,-.917)
    # Pencil and pen
    for j in range(2):
        y=474+47*j
        slab(722,y,353,21,-.053,[mustard,marine][j],.178)
        slab(578,y,59,24,-.148,brass,.231)
        for i in range(6):slab(864+i*6,y,3,22,-.212,brass)
        quill((897,y),(975,y),13,-.193,[walnut,gilt][j])
        stud(903,y,5,-.344,ruby)
    glint()
if beat==6:
    # A cast-iron telegraph pole like a stave. Traversed in depth,
    # seen close enough to catch the flywheel's segmented teeth.
    x=231
    for i in range(3):
        slab(x,324,57-i*18,484,-.13*i,[walnut,viridian,bark][i],.162,.079)
    for j in range(3):
        y=112+98*j
        slab(x,y,414,21,-.32,viridian,.39,.041)
        slab(x,y-6,409,4,-.58,gilt)
        for sign in [-1,1]:
            rod((x,y+72),(x+sign*177,y),6.71,iron,-.26)
            scroll(x+sign*31,y+11,54,sign,-.371)
            for u in [74,134,193]:
                trunk(x+sign*u,y-52,61,-.387)
                bolt(x+sign*u,y,5,-.67,brass)
        inlay(x,y,27,-.547)
    lamp(x,56,-.087)
    for i in range(11):
        y=335+i*19
        rod((x,y),(x+(-1)**i*46,y),5.71,dorado,-.441)
    # overhead messenger wheel, insulator and lamp
    for i in range(2):
        x=604+i*273;y=161
        roundel(x,y,127,0,viridian)
        cog(x,y,111,-.127,28)
        inlay(x,y,52,-.319)
        band(x,y,118,3.39,-.44,gilt)
        studs(x,y,121,38,-.391,brass,3.01)
    for j in range(2):
        x=589+j*268
        for y,r in [(305,51),(327,73),(362,81),(393,53)]:
            drift(x,y,0,r,19,22,china)
            rod((x-r+9,y),(x+r-9,y),1.971,brass,-.421)
        for k in [-1,1]:scroll(x,477,83,k,0)
        lamp(x,505,-.4)
        hinge(x,546,17,-.437,gilt)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
