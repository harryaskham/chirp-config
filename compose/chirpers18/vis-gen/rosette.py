"""The Concertina. A parade dragon, scrollwork scales, the little fox musician."""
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
if beat==0:
    # Head, hinged jaw, rolling eye and two crests. All contours independent.
    for i in range(12):
        x=274+15*i;y=322-18*i
        u=29+i*21;v=416-32*i
        frond(x,y,u,v,27,[lantern,scarlet,moss,opal][i%4],-.024*i,2.57)
    shape("skull",[(136,249),(198,147),(311,96),(436,94),(501,128),(549,207),(608,224),(664,218),(671,201),(702,194),(730,227),(748,288),(699,329),(560,327),(467,306),(394,319),(377,380),(276,416),(214,358)],(393,240),-.319,79,scarlet)
    # Quilted cheeks.
    for i in range(4):
        for j in range(6-i):
            x=223+j*33+i*16;y=225+i*31-6*j
            lentil(x,y,-1.533-.027*j,20,8,23,[opal,moss,seaglass,lagoon][i],.452)
            arc(x,y,19,-1.752,2.441,gilt,.08,pi*.971)
    for i in range(9):
        x=338+44*i;y=316+7*sin(i*1.617)
        fang(x,y,14,34 if i!=7 else 61,-1.417)
    spine([(314,321),(391,306),(482,301),(547,312),(666,317),(729,304)],12,-1.827,plum)
    spine([(335,301),(416,287),(565,302),(644,303),(711,289)],6,-1.951,gilt)
    # A great carved nose, upturned nostrils and folds.
    lentil(679,245,-1.186,66,34,48,seafoam,-.363)
    lentil(695,233,-1.759,32,6,19,night,-.337)
    arc(688,242,32,-1.877,6.81,brass,pi,1.947*pi)
    for j in range(3):
        tube([(519,196+18*j),(566,236+17*j),(618,232+18*j),(649,207+19*j)],5,[corn,signal,seam][j],-1.631-.087*j)
    for j in range(15):pearl(pos(447+15*j,273+8*sin(j*.72),-1.911),.059,seam)
    # Forehead ornament and two arcs of eyebrow feathers.
    for j in range(5):
        plume((336,166-j*7),(135+31*j,122-j*24),17,[moss,gilt,coral,seafoam,satin][j],-1.827-j*.042,-2.866)
    for i in range(9):
        x=310+23*i;y=160-39*cos((i-4)*.431)
        frond(x,y,x-82+19*i,y-78-17*cos(i),13,[opal,moss,seaglass][i%3],-1.783-i*.017,2.44)
    for i in range(3):arc(418,205,88+7*i,-2.128-.056*i,5,[gilt,petrol,gilt][i],2.77,5.758)
    lentil(418,205,-2.136,83,17,82,willow)
    lentil(418,205,-2.341,75,26,74,milk)
    edge(418,205,76,brass,-2.514)
    # Freestanding pupil: the pearl will appear in the specular highlight.
    lentil(904,106,0,63,24,63,sugar)
    lentil(904,106,-.315,54,25,54,night)
    edge(904,106,52,gilt,-.461)
    pearl(pos(921,82,-.729),.162,milk)
    pearl(pos(935,112,-.689),.061,ember)
    swirl(309,341,57,-.517,-2.11,seafoam)
    swirl(242,315,33,1.143,-2.071,satin)
    stud(313,345,11,-2.286,ruby)
    for i in range(7):
        x=237+i*16;y=350+15*sin(i*.513)
        frond(x,y,x-68+13*i,409+23*sin(i*.591),11,[moss,coral,seaglass][i%3],-1.812-i*.032,2.38)
    # Lower jaw with tongue.
    shape("lower jaw",[(148,501),(196,463),(261,474),(351,481),(539,478),(596,452),(625,466),(584,511),(474,544),(221,531),(171,540)],(349,493),0,27,scarlet)
    lentil(387,485,-.359,191,9,19,plum)
    lentil(411,478,-.444,142,7,16,coral,-.036)
    for i in range(8):
        x=258+i*42
        fang(x,493,14,-32 if i!=6 else -55,-.628,-1)
    spine([(179,509),(314,513),(509,509),(573,491),(609,467)],8,-.817,gilt)
    spine([(177,494),(415,499),(559,489),(591,467)],6,-.761,plum)
    for i in range(12):stud(230+24*i,525-4*sin(.716*i),5,-.814,robin)
    # Antler and small independent ear.
    spine([(823,538),(853,465),(860,389),(944,292),(972,217)],13,.064,gilt)
    spine([(860,413),(821,354),(834,279)],9,.043,brass)
    spine([(899,341),(900,290),(933,222)],8,.051,tusk)
    for x,y in [(972,217),(834,279),(933,222)]:stud(x,y,13,-.217,coral)
    for i in range(7):rod((831+i*4,493-i*12),(856+i*4,501-i*12),2.721,signal,-.129)
    plume((955,537),(914,384),31,moss,-.638,-2.053)
    glint()
if beat==1:
    # One repeat of a silk body, with its own roof flame. Half of the
    # body is tucked under the next repeat when the bellows are closed.
    for j in range(3):
        x=148+j*304
        m=[scarlet,opal,lantern][j]
        frond(x+30,176,x-111,31,46,[coral,moss,lantern][j],.179,1.11)
        frond(x+61,168,x+15,42,33,[satin,seaglass,moss][j],.017,-1.21)
        lentil(x,249,0,133,64,139,m)
        arc(x+16,247,126,-.504,7.63,brass,1.109,4.986)
        for k in range(3):
            u=x+97-51*k
            r=80+21*k
            tube([(u+29,248+h) for h in (-r,-r*.513,0,r*.513,r)],3,gilt,-.81)
        for i in range(4):
            for k in range(5):
                u=x-76+37*k+13*(i%2)
                v=166+42*i
                col=[moss,scarlet,satin,tusk][(i+j)%4]
                lentil(u,v,-.978-.063*i,24,11,31,col,.208)
                arc(u,v+5,23,-1.226-.033*i,2.173,brass,.027,pi*.998)
                stud(u,v+12,4,-1.261-.04*i,plum)
        for k in range(3):
            h=12*k
            tube([(x-104,315+h),(x-71,344+h),(x,351+h),(x+69,344+h),(x+102,313+h)],6,[brass,signal,opal][k],-1.286)
        if j==2:
            faceplate(x,232,121,129,-1.45,plum)
            slab(x,232,88,96,-1.782,lantern)
            for k in range(3):
                rod((x-39+39*k,184),(x-39+39*k,282),2.709,gilt,-1.942)
                rod((x-44,190+39*k),(x+44,190+39*k),2.709,gilt,-1.942)
            tube([(x-73,171),(x,128),(x+71,171)],9.7,opal,-1.91)
            tube([(x-73,165),(x,122),(x+71,165)],2.88,gilt,-2.121)
    for j in range(7):
        u=37+48*j
        frond(405,485,u,414+19*j,19,[opal,seaglass,coral,satin][j%4],-.116*j,(-3+j)*.655)
    # An articulated claw and a striped lantern on a silk tassel.
    lentil(568,473,.032,95,18,26,moss,-.276)
    for j in range(8):stud(511+17*j,486-4.7*j,10,-.279,lantern)
    button(492,496,19,-.544);button(649,451,19,-.557)
    for j in range(3):
        x=766+j*43;y=469+11*j
        spine([(733,432),(x,464),(x+13,490)],9,-.11*j,scarlet)
        fang(x+13,480,9,51,-.481)
    button(734,432,17,-.571)
    for j in range(12):
        a=tau*j/12
        lentil(941+32*sin(a),460,.45*cos(a),15,19,44,scarlet if j%2 else lantern)
    for j in [-1,1]:slab(941,460+j*39,58,11,-.671,gilt,.136)
    for j in range(9):rod((935+j*1.54,501),(922+j*4.8,555),2,[silk,gilt][j%2],-.333)
    glint()
if beat==2:
    ginger=pigment("foxed paper",(.912,.164,.029),.79,0,98,.122)
    redcoat=pigment("vermilion felt",(.492,.016,.013),.628,.011,149)
    # Little player; inlaid paper facets, an articulated dog-rose cockade.
    def crease(points,d,col):
        mesh("crease",[pos(x,y,d) for x,y in points],[tuple(range(len(points)))],col,False)
    for sign in [-1,1]:
        # ear
        a=[(127,114),(59,31),(62,129),(73,178),(138,137)]
        a=[(222+sign*(222-x),y) for x,y in a]
        shape("ear",a,(222-sign*116,108),.2,9,ginger)
        crease([(222+sign*(222-x),y) for x,y in [(133,127),(74,59),(80,143)]],-.07,plum)
        for j in range(9):
            u=222+sign*(132-j*5)
            quill((u,146),(u+sign*(14+j),119-j*2),3,-.093,linen,sugar,j*.24)
    shape("face",[(61,169),(104,98),(171,68),(247,66),(314,85),(361,131),(384,199),(437,219),(330,282),(247,337),(198,337),(161,271),(63,251),(17,201),(69,204),(36,169)],(226,184),0,49,ginger)
    for k in (-1,1):
        x=222+98*k
        u=222+175*k
        crease([(222,310),(x,181),(u,226),(222+77*k,279)],-.836,paper)
        crease([(222,318),(x,202),(222,232)],-.845,cream)
        crease([(222,250),(x,160),(222,118)],-.856,ginger if k==1 else lantern)
        for i in range(6):
            quill((222+62*k,249+i*2),(222+(185-i*13)*k,179+18*i),14,-.869-.011*i,tusk,linen,-.128)
        # Each eye has an inlaid brass surround.
        x=222+73*k
        lentil(x,184,-.991,27,11,29,plum)
        lentil(x,188,-1.033,22,16,25,tea)
        arc(x,187,25,-1.212,2.41,brass,.219,2.841)
        pearl(pos(x+6,180,-1.279),.086,milk)
        pearl(pos(x-6,196,-1.277),.039,satin)
        tube([(x-32,149+k*8),(x,141),(x+33,149-k*8)],4.227,garnet,-.978)
        for i in range(4):
            a=4.067+i*.382
            rod((x+23*cos(a),184+26*sin(a)),(x+35*cos(a)+k*8,184+34*sin(a)),1.32,ink,-1.261)
        for i in range(12):
            pearl(pos(222+k*(52+rnd.random()*41),201+34*rnd.random(),-1.249),.024,brick)
        for i in range(4):
            tube([(222+k*49,251+7*i),(222+k*118,239+14*i),(222+k*(179+i*6),236+18*i)],.587,linen,-1.361)
        tube([(222,288),(222+14*k,295),(222+30*k,283)],2.12,ink,-1.398)
    shape("snout",[(189,258),(223,254),(256,258),(246,281),(222,293),(197,275)],(222,271),-1.42,15,ink)
    lentil(234,263,-1.66,7,2,3,tusk)
    # little bandmaster cap
    shape("cap",[(123,89),(114,55),(94,33),(191,11),(324,31),(313,69),(305,96)],(215,53),-1.42,24,willow)
    for i in range(3):
        tube([(116,44+i*11),(212,36+i*11),(315,49+i*11)],3,[gilt,scarlet,gilt][i],-1.856)
    lentil(225,79,-1.995,97,18,17,ink)
    arc(223,54,23,-2.079,3.21,gilt,0,tau)
    rosace(223,54,22,-2.143)
    # Jacket, articulated sleeve + glove.
    shape("coat",[(546,61),(578,34),(769,34),(799,65),(776,154),(820,302),(755,314),(666,294),(557,314),(531,308),(558,143)],(665,149),0,61,redcoat)
    for j in (-1,1):
        x=668+j*92
        tube([(x,81),(668+j*67,139),(668+j*72,222),(668+j*108,295)],4,gilt,-1.023)
        strap([(668+j*113,74),(668+j*71,149),(668+j*41,267)],-1.045,9)
        for i in range(6):stud(668+27*j,109+i*31,8,-1.057,gilt)
        for i in range(13):
            rod((x+j*3*i,62),(x+j*(5*i+7),102-14*sin(i*.347)),2.24,gilt,-1.043)
        lentil(x+j*13,53,-1.056,56,8,16,satin,j*.15)
    strap([(541,287),(667,264),(799,286)],-1.05,9)
    for j in range(3):lentil(670,47+j*12,-1.063-j*.069,86,9,19,[opal,seaglass,moss][j])
    lentil(921,121,0,41,22,101,redcoat)
    slab(921,183,86,36,-.336,night)
    for j in [-1,1]:rod((878,183+14*j),(962,183+14*j),4,brass,-.526)
    for j in range(3):stud(896+24*j,183,6,-.548,gilt)
    lentil(922,257,0,43,22,42,iron)
    for j in range(4):
        lentil(895+19*j,278-3*cos(j*1.75),-.333,13,10,27,ink,.086*(j-2))
        lentil(895+19*j,298-3*cos(j*1.75),-.411,5,3,7,tusk)
    # Tail and boots.
    shape("brush",[(563,480),(421,534),(232,550),(68,464),(18,372),(154,404),(279,368),(408,391)],(321,461),.03,43,ginger)
    crease([(37,388),(205,405),(145,446),(217,458),(152,498),(76,448)],-.783,paper)
    for i in range(70):
        x=rnd.uniform(170,424);y=rnd.uniform(425,495)
        rod((x,y),(x-rnd.uniform(41,111),y-11),rnd.uniform(.5,2),[corn,silk,sugar][i%3],-.823)
    for j in [0,1]:
        x=652+j*201
        shape("boot",[(x-48,346),(x+44,346),(x+42,469),(x+126,475),(x+134,534),(x-59,534)],(x,456),0,27,ink)
        slab(x+39,532,173,13,-.429,oak)
        for y in [371,384,459]:rod((x-34,y),(x+39,y),4,brass,-.52)
        for i in range(5):stud(x+18,398+12*i,5,-.644,cream)
    glint()
if beat==3:
    # Fretted rosewood cheek pieces, mother-of-pearl stops and
    # lacquered hand bellows. Each pleat paints its own shadow.
    for j in range(2):
        x=149+j*718
        shape("end",[(x-117,78),(x-32,24),(x+38,24),(x+124,78),(x+127,331),(x+44,389),(x-28,389),(x-116,331)],(x,217),.12,29,walnut)
        for i in range(3):
            v=3+i*6
            tube([(x-106+v,302),(x-106+v,91),(x-26,43+v),(x+28,43+v),(x+112-v,91),(x+112-v,318),(x+31,375-v),(x-29,375-v),(x-106+v,317),(x-106+v,297)],2.33,[brass,iron,cream][i],-.377,False)
        for k in [-1,1]:
            for h in [-1,1]:
                swirl(x+63*h,206+96*k,24,1.231*k,-.482,gilt)
                stud(x+79*h,208+111*k,4,-.53,tusk)
        for t in range(12):
            a=t*pi/6
            lentil(x+47*cos(a),206+47*sin(a),-.442,32,6,9,iron,a)
            lentil(x+43*cos(a),206+43*sin(a),-.537,17,2,4,brass,a)
        for k in range(-2,3):
            for h in [-1,1]:
                u=x+17*k;v=206+h*(116-12*abs(k))
                stud(u,v,9,-.477)
                lentil(u,v,-.594,6,4,6,paper)
        edge(x,206,78,gilt,-.537)
        edge(x,206,26,brass,-.594)
        rosace(x,206,23,-.626)
    slab(500,205,329,263,0,plum)
    for i in range(11):
        x=351+i*30
        for j in [-1,1]:
            mesh("fold",[pos(x,72,-.486),pos(x+15*j,83,-.111),pos(x+15*j,328,-.111),pos(x,341,-.486)],[(0,1,2,3)],scarlet if j==-1 else plum,False)
            for k in [-1,1]:
                v=206+113*k
                rod((x,206+124*k),(x+15*j,v),4,brass,-.519)
                rod((x,204+26*k),(x+15*j,206+17*k),1.88,tusk,-.519)
        rod((x,77),(x,333),2,sugar,-.51)
        for k in [-1,1]:stud(x,206+76*k,5,-.601,seam)
    # The detachable top-floor insert: leaded panes, curtain and piano.
    shape("sash",[(48,424),(277,424),(277,559),(48,559)],(161,492),0,8,lantern)
    for x in [66,165,266]:rod((x,429),(x,553),4,willow,-.152)
    for y in [428,465,548]:rod((62,y),(270,y),4,willow,-.177)
    for j in [-1,1]:
        for k in range(5):
            x=163+j*92
            quill((x-j*k*13,429),(x-j*k*3,553),11,-.26-.042*k,garnet,gilt,j*1.17)
    slab(165,515,91,46,-.396,walnut)
    for i in range(17):
        slab(126+4.75*i,525,4,11,-.484,cream,.044)
        if i%7 in [1,2,4,5,6]:slab(124+4.75*i,522,2.3,7,-.539,ink,.042)
    for x in [125,206]:rod((x,541),(x,549),4,walnut,-.543)
    tube([(64,560),(265,560)],6,gilt,-.634)
    # Glazed tile border. Along the road these small lights pass twice.
    for i in range(10):
        x=344+i*67
        faceplate(x,477,62,87,0,[garnet,paint][i%2])
        rosace(x,477,21,-.291)
        for y in [444,510]:stud(x,y,5,-.314,ember)
    glint()
if beat==4:
    # The rose window is also the face of the instrument. A pair of
    # flying keys opens it to the rain on the far side of the arcade.
    x,y=312,286
    for i,r in enumerate([256,247,233,219,168,158,142,133]):
        ring(*pos(x,y,0),r/64,.091 if i%2 else .037,[brass,opal,gilt,plum][i%4])
    for i in range(24):
        a=tau*i/24
        u=cos(a);v=sin(a)
        def p(r):return x+r*u,y+r*v
        rod(p(129),p(251),5.447,opal,-.06)
        rod(p(129),p(251),1.16,brass,-.16)
        stud(*p(244),8,-.218,tusk if i%2 else ember)
        stud(*p(147),6,-.217,lantern)
        quill(p(156),p(224),19,-.067,[moss,seaglass,scarlet,lantern][i%4],gilt,0)
        lentil(*p(192),-.178,19,4,7,alabaster,a)
        if i%2:
            rosace(*p(227),14,-.184)
        else:
            quill(p(224),p(273),13,-.254,robin,gilt,0)
    # Flying doors. Keep the open centre of the wheel transparent.
    for i in range(10):
        a=tau*i/10
        quill((776,162),(776+128*cos(a),162+128*sin(a)),36,-.073*i,[scarlet,opal][i%2],brass,.917)
        lentil(776+96*cos(a),162+96*sin(a),-.861,24,4,11,lantern,a)
    rosace(776,162,68,-.942)
    edge(776,162,54,brass,-1.023)
    stud(776,162,19,-1.172,tusk)
    # Teardrop pendants.
    for j in range(3):
        u=664+j*122
        rod((u,332),(u,413),2,brass)
        for k in range(9):pearl(pos(u,334+9*k),.057,satin)
        shape("drop",[(u,387),(u-49,463),(u-32,501),(u,519),(u+32,501),(u+49,463)],(u,461),0,24,[robin,lantern,opal][j])
        for i in range(5):
            tube([(u,397),(u+16*(i-2),458),(u+12*(i-2),496),(u,514)],2.57,gilt,-.381)
        stud(u,515,12,-.371,ember)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
