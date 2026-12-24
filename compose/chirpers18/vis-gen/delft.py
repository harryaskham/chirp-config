"""The Horse Painter. Delft mare, walking gear and a travelling paint box."""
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
if beat==0:
    # Shoulder (164,414), poll (389,124).
    shape("neck",[(45,379),(77,265),(127,161),(198,93),(257,71),(338,66),(410,94),(398,147),(330,176),(297,246),(276,324),(276,438),(244,494),(162,526),(63,488)],(197,259),0,65,china)
    for j in range(26):
        t=j/25
        x=373-308*t**.876;y=96-74*t+298*t**2.68
        quill((x,y),(x-111+45*t,y-33+102*t),12.6,-.285-j*.009,[willow,indigo,cobalt][j%3],gilt,1.661)
    tube([(64,349),(117,210),(179,129),(267,89),(347,91),(386,107)],6,cobalt,-.702)
    for k in range(10):
        x=111+26*k;y=232-254*(k/9)+118*(k/9)**2
        bloom(x,y,7 if k%2 else 11,-.887)
    for j in range(5):
        x=133+j*27
        quill((201,302),(x,216+abs(2-j)*16),10,-1.054,willow,brass,(2-j)*.577)
    strap([(73,301),(141,302),(225,335),(274,382),(282,415),(269,471)],-1.042,23)
    tube([(78,312),(144,313),(219,344),(261,392),(270,421),(262,479)],3.228,signal,-1.393)
    for j in range(6):
        x=101+34*j;y=301+2.971*j*j
        boss(x,y,11,-1.422,cream)
    slip(164,414,44,-1.043)
    # Head facing right. Eyelids and ears receive separate tiles.
    outline=[(585,119),(618,94),(688,89),(731,108),(761,149),(772,185),(808,232),(879,288),(895,325),(858,368),(815,354),(795,344),(729,319),(681,287),(654,279),(605,292),(563,265),(559,212),(569,159)]
    shape("cheek",outline,(714,223),-.031,68,china)
    shape("velvet nose",[(797,272),(837,252),(888,286),(899,333),(872,365),(833,372),(799,353),(775,317)],(838,318),-.331,42,shadow)
    lentil(861,307,-1.052,18,3,9,night,.817)
    tube([(848,313),(845,295),(853,290),(867,295)],2.613,gilt,-1.111)
    tube([(804,329),(824,349),(856,351),(877,344)],2.3,iron,-1.064)
    for j in range(9):
        k=rnd.uniform(-3,4)
        rod((847+j*4,345+k),(856+j*4,367+k),.391,sugar,-1.112)
    strap([(593,119),(621,161),(654,221),(721,268),(768,303)],-1.134,8)
    strap([(596,135),(660,130),(698,127),(740,113)],-.905,11)
    strap([(756,307),(778,269),(813,241),(829,235)],-1.129,10)
    boss(648,212,21,-1.311,signal)
    ring(*pos(773,299,-1.39),.29,.049,gilt)
    bloom(615,238,21,-1.065)
    for j in range(6):
        quill((618+18*j,106),(571+18*j,138+23*sin(j*.721)),11,-1.235,[willow,cobalt,indigo][j%3],brass,-.79)
    for j in range(3):
        tube([(689,165-j*3),(712,149-j*3),(736,149-j*3)],2.42-j*.332,[willow,cobalt,gilt][j],-1.051)
    for j in range(4):bloom(686+11*j,223+6*j,4.631,-1.13)
    for j in range(2):
        x=614+115*j;y=472
        if not j:
            lentil(x,y,0,29,7,19,willow,-.149)
            lentil(x+1,y,-.108,26,6,16,milk,-.149)
            lentil(x+6,y,-.163,16,5,16,tea)
            lentil(x+6,y,-.226,13,5,12,night)
            pearl(pos(x+12,y-5,-.327),.063,milk)
            pearl(pos(x+4,y+4,-.327),.031,ember)
        tube([(x-29,y+1),(x-14,y-14+27*j),(x+4,y-17+31*j),(x+26,y-6+11*j)],2.831,ebony,-.261)
        for i in range(4):
            rod((x-19+i*3,y-7+j*15),(x-38+i*5,y-16+19*j-i*3),.81,night,-.247)
    for j in range(2):
        x=883+j*77
        shape("ear",[(x-12,548),(x-27,499),(x-17,460),(x+8,410),(x+22,458),(x+19,522),(x+12,549)],(x,493),.136,16,[bone,willow][j])
        quill((x,538),(x+7,430),13,-.282,[tack,petrol][j],gilt,-.747)
        tube([(x-18,528),(x,534),(x+15,528)],3,gilt,-.364)
        pearl(pos(x,534,-.48),.078,coral)
    for j in range(3):
        x=364+j*53
        plume((x,528),(x,381-j*31),17,[willow,coral,seafoam][j],-.151,1.87)
    glint()
if beat==1:
    # Withers (514,114), hip (161,184). A Delft landscape under the saddle.
    shape("barrel",[(40,182),(54,112),(112,76),(202,74),(305,104),(423,93),(506,63),(565,104),(612,186),(572,264),(492,310),(383,341),(267,327),(187,298),(122,310),(53,257)],(328,209),0,112,china)
    slip(153,181,62,-1.648)
    slip(496,192,60,-1.781)
    for x in (101,572):
        for j in range(5):
            bloom(x+7*sin(j),110+j*32,6.131,-1.256)
    for j in range(8):
        k=202+j*35
        r=11+j%3*3
        bloom(k,275+21*sin(j*pi/7),r,-1.736)
        quill((k,274),(k+25,296),6,-1.715,willow,brass)
    for j in (-1,1):
        x=333+j*102
        strap([(x,107),(x+13*j,175),(x+26*j,261),(x+20*j,293)],-1.753,8)
        strap([(x,171),(x+j*53,181),(x+j*102,189),(x+j*148,201)],-1.848,7)
        button(x+j*73,187,15,-1.997)
        ring(*pos(x+148*j,203,-2.066),.276,.043,gilt)
    # Scalloped saddle cloth and tassels. A miniature willow pattern.
    edge=[(207,100),(256,97),(335,107),(408,96),(447,92),(449,201),(428,227),(396,228),(375,242),(335,269),(298,247),(263,226),(229,230),(211,209)]
    outline=shape("saddlecloth",edge,(333,172),-1.932,8,willow)
    tube(outline+[outline[0]],3.63,brass,-2.052)
    for j in range(14):
        x=222+16*j
        y=209+34*cos((x-334)/48)
        rod((x,y),(x,y+27),1.667,seam,-2.107)
        lentil(x,y+27,-2.16,3,3,7,ruby)
    slip(331,172,55,-2.086)
    for j in (-1,1):
        for r in range(4):
            x=328+j*95
            quill((x,212),(x+j*(11-r*11),117+r*9),8,-2.078-r*.01,[milk,robin,coral,gilt][r],brass,(1-r)*.45)
    strap([(241,84),(264,108),(352,104),(412,95),(436,66)],-2.112,13)
    for sign in (-1,1):
        x=340+sign*91
        lamp(x,63,-2.14)
    # Tail sweeps left. Pivot 581,436.
    for j in range(39):
        a=j/38
        col=[cobalt,willow,azure,gilt,lagoon,willow,petrol,indigo][j%8]
        x=585-8*sin(j)
        y=421+31*a
        u=52+127*a+13*sin(13*a)
        v=392+139*a+17*cos(17*a)
        d=-.021*j
        def curl(t):
            return (x+(u-x)*t,y+(v-y)*t+sin(t*tau*1.077+a*1.994)*49*sin(pi*t))
        tube([curl(k/30) for k in range(31)],4.41-1.6*a,col,d)
        tube([curl(k/30) for k in range(30)],.61,gilt,d-.077)
    strap([(526,401),(536,430),(528,455)],-.956,7)
    boss(542,432,15,-1.165,signal)
    # Upper arm/thigh on two pivots. Knee and hock gear below.
    for j in range(2):
        x=729+179*j
        shape("ceramic",[(x-63,96),(x-56,50),(x-27,27),(x+36,29),(x+75,94),(x+56,148),(x+16,247),(x-16,256),(x-37,162)],(x,122),0,46,china)
        for u in range(5):
            quill((x,117),(x-31+17*u,179-19*abs(u-2)),8,-.751,willow,brass,(u-2)*.47)
        boss(x,85,42,-.784,lapis)
        slip(x,85,32,-.981)
        for k in range(3):
            tube([(x-21,190+6*k),(x,194+6*k),(x+25,190+6*k)],2.157,[brass,willow,brass][k],-.713)
        button(x,231,19,-.361)
        # Lower leg, 145 between joints, sock and ferrule.
        x=682+j*97
        shape("cannon",[(x-24,320),(x-15,282),(x+17,283),(x+26,307),(x+12,347),(x+16,462),(x-16,466),(x-12,355)],(x,376),0,20,china)
        quill((x,317),(x,434),11,-.348,willow,brass,0)
        for k in range(4):
            tube([(x-15,343+25*k),(x,347+25*k),(x+15,343+25*k)],1.78,[brass,cobalt][k%2],-.369)
        boss(x,305,19,-.359,gilt)
        button(x,450,15,-.308)
        # Flaring fetlock and dark shod hoof.
        x=916;y=313+j*132
        for k in range(8):
            quill((x,y),(x-49+11*k,y+58+11*sin(k)),8,-.018*k,[bone,milk][k%2],gilt,.631)
        shape("shoe",[(x-27,y+45),(x,y+28),(x+40,y+39),(x+67,y+87),(x+18,y+94),(x-36,y+81)],(x+10,y+56),-.253,25,petrol)
        tube([(x-31,y+78),(x+16,y+87),(x+59,y+83)],4.051,brass,-.631)
        for k in range(4):bloom(x-17+18*k,y+64,6,-.673)
        boss(x,y,17,-.371,coral)
    glint()
if beat==2:
    # A floating painter's box on a brass hull. The holes in the lid
    # are for a fold-out, hand-painted view of the next reach.
    boat=[(33,306),(130,331),(284,346),(548,344),(681,317),(787,279),(876,217),(958,176),(990,187),(943,232),(885,273),(849,337),(781,413),(671,430),(158,437),(104,411)]
    edge=shape("punt",boat,(463,377),0,35,willow)
    tube(edge+[edge[0]],5,gilt,-.493)
    tube([(48,320),(231,347),(613,342),(772,295),(931,191)],6,silk,-.593)
    # Brass lion at bow and little counterweight.
    for j in range(3):
        x=866+j*48;y=279-j*39
        flower(x,y,19-j*3,-.662)
        quill((x-20,y+11),(x-67,y+19),9,-.637,leaf,brass,.841)
    for i in range(28):
        x=139+i*23
        y=397-14*((x-437)/355)**2
        diamond(x,y,11,11,-.663,[robin,coral,milk][i%3])
        pearl(pos(x,y,-.772),.044,ember)
    for j in (0,1):
        x=177+501*j
        for k in range(7):
            ring(*pos(x-36+k*12,349,-.631),.09,.018,gilt)
    faceplate(443,333,624,77,-.746,oak)
    for j in range(2):
        x=193+501*j
        faceplate(x,333,63,51,-.981,plum)
        cog(x,332,20,-1.268,12)
        ring(*pos(x,333,-1.461),.441,.061,brass)
    for j in range(9):
        x=261+46*j
        faceplate(x,334,45,61,-1.117,lagoon)
        boss(x,335,11,-1.428,[ruby,satin,azure,china,indigo,seafoam,corn,tack,ebony][j])
    # Divided tray with raised colours in scallop shells.
    for j in range(8):
        x=243+54*j
        d=-.816
        lentil(x,291,d,29,28,9,gilt)
        m=[signal,cobalt,china,coral,lapis,leaf,seafoam,sugar][j]
        for i in range(7):
            a=tau*i/7
            lentil(x+10*cos(a),282+sin(a)*3,d-.046*i,13,7,8,m,a)
        pearl(pos(x,273,-.918),.109,m)
    for j in (-1,1):
        x=426+j*301
        lathe("solvent",pos(x,307,-.246),[(.431,0),(.433,.116),(.392,.681),(.347,.755),(.381,.92),(.345,.926)],brass)
        for k in range(8):
            t=k/7
            a=(t-.5)*.626
            y=149+31*sin(k*7)
            u=x+(293-y)*sin(a)
            rod((x,275),(u,y),3.508,[oak,petrol,ruby,gilt][k%4],-.047*k)
            rod((u-17*sin(a),y+17),(u,y),4.233,gilt,-.047*k)
            quill((u,y),(u+32*sin(a),y-45),7,-.047*k,willow,brass,.387)
        bloom(x,277,16,-.85)
    for j in (0,1):
        x=223+409*j
        for k in range(6):
            y=154-k*18
            quill((x,271),(x+27*sin(k),y),16,.212-.034*k,[leaf,seafoam][k%2],gilt,.862)
            flower(x+24*sin(k),y,17,-.182)
    for k in range(4):
        x=339+37*k
        strap([(x,242),(x+11,184),(x+33,91)],-.317,3.22)
    lamp(353,217,-.431)
    lamp(460,144,-.431)
    # Fountain brush. The point is (990,505) and ferrule is (766,505).
    tube([(29,505),(587,505),(752,505)],11,petrol,0)
    for i in range(48):
        x=61+i*11
        tube([(x,496),(x+5,505),(x+13,514)],1.557,gilt,-.184)
    for k in (-1,1):
        rod((43,505+10*k),(749,505+10*k),1.187,brass,-.077)
    boss(33,505,19,-.248,signal)
    for i in range(124):
        a=rnd.uniform(-1,1)
        b=rnd.uniform(-4.2,4.2)
        points=[]
        for j in range(19):
            t=j/18
            y=505+a*(21+13*sin(pi*t))*(1-t**3)+12*sin(t*pi*1.817)*t+b
            points.append((737+t*248,y))
        tube(points,rnd.uniform(.51,1.371),rnd.choice([soot,ebony,willow,willow,tea,gilt]),-.004*i)
    slab(688,505,149,44,-.628,brass,.422,.041)
    for j in range(6):
        slab(628+j*23,505,9,45,-.858,[willow,tack][j%2],.04)
    for k in range(2):slab(616+k*145,505,8,51,-.919,brass,.086)
    slip(685,505,19,-.937)
    glint()
if beat==3:
    # Lacquered silk fan: nine radial panels linked by bone stays.
    def fan(r,a,d):
        return pos(338+r*sin(a),493-r*cos(a),d)
    for i in range(18):
        a=(i-9)*.099
        b=a+.099
        d=.116*(1-(i%2)*2)
        for r,u,m in [(109,427,[indigo,willow][i%2]),(267,285,gilt),(291,398,[milk,bone][i%2]),(404,417,signal)]:
            mesh("fold",[fan(r,a,d),fan(r,b,-d),fan(u,b,-d),fan(u,a,d)],[(0,1,2,3)],m,False)
        line("fillet",[fan(1,a,d-.041),fan(427,a,d-.041)],.019,gilt)
        x=338+345*sin(a+.0495);y=493-345*cos(a+.0495)
        bloom(x,y,16.19,-.23,8)
        quill((338+129*sin(a+.0495),493-129*cos(a+.0495)),(338+258*sin(a+.0495),493-258*cos(a+.0495)),8,-.226,[coral,milk][i%2],gilt,.266)
        if i%2==0:
            for l in (297,386,422):
                r=5.741 if l==422 else 3.216
                pearl(fan(l,a,-.231),r/64,brass)
    for a in [-.891,.891]:
        line("guard",[fan(-35,a,-.374),fan(431,a,-.374)],.089,willow)
        line("gold line",[fan(-35,a,-.47),fan(431,a,-.47)],.027,brass)
    boss(338,493,37,-.527,signal)
    slip(338,493,23,-.761)
    # Floating lily lamp.
    for i in range(8):
        a=tau*i/8
        lentil(856+64*cos(a),422+14*sin(a),.334,67,8,19,[seafoam,leaf][i%2],.159*sin(2*a))
    for j in range(3):
        for i in range(9):
            a=pi*(i-4)/11
            h=113-19*j
            x=856+h*sin(a);y=413-h*cos(a)+17*j
            quill((856,420),(x,y),19-j,-.474*j-.039*i,[bone,coral,satin][j],brass,.186)
    pearl(pos(856,391,-1.961),.263,ember)
    # Hoop and row of coloured paints for the travelling studio.
    tube([(699,230),(718,156),(776,76),(845,57),(926,83),(991,223)],10,willow,0)
    tube([(699,230),(718,156),(776,76),(845,57),(926,83),(991,223)],4,brass,-.136)
    for i in range(13):
        a=pi*i/12
        x=845-142*cos(a);y=224-163*sin(a)
        quill((x,y),(x+27*cos(a),y+29*sin(a)),8,-.228,signal,brass)
        boss(x,y,9,-.26,milk)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
