"""The Early Shadow. A curbside shelter, an heirloom umbrella and a night bus."""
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
if beat==0:
    # Victorian glass bus shelter, open arch, two iron posts at x=119,753.
    for x in [119,753]:
        lathe("cast column",pos(x,548),[(.417,0),(.423,.168),(.371,.228),(.351,.281),(.337,.443),(.297,.511),(.272,1.486),(.201,1.722),(.178,5.27),(.24,5.383),(.34,5.511),(.363,5.657),(.162,5.684)],petrol)
        for j in range(17):
            a=tau*j/17
            tube([(x+12*cos(a),201),(x+12*cos(a),443),(x+17*cos(a),475),(x+21*cos(a),515)],1.267,seafoam,.196*sin(a))
        for j in [0,1,2,3,4,5]:
            y=[543,518,456,433,211,197][j]
            rim(pos(x,y),[.461,.367,.316,.276,.221,.286][j],.023,brass)
        diamond(x,327,16,51,-.211,soot)
        diamond(x,327,11,41,-.259,gilt)
        diamond(x,327,9,37,-.314,lagoon)
        flower(x,326,11,-.381)
        for u in [1,-1]:
            length=111 if (x<500)==(u==1) else 49
            rod((x,203+length),(x+length*u,203),3.631,petrol,.183)
            scroll(x,201,length*.633,u,.149)
            scroll(x,205+length*.563,length*.267,u,.161)
        lamp(x,158,-.461)
    # Curved glazed hood with scalloped leaded edge.
    for k in range(31):
        x=64+24*k
        y=146-88*sin(k*pi/31)
        z=146-88*sin((k+1)*pi/31)
        faces=[pos(x,y),pos(x+24,z),pos(x+24,166,-.367),pos(x,166,-.367)]
        mesh("leaded glass",faces,[(0,1,2,3)],[azure,blueglass,seafoam,blueglass,petrol][k%5],False)
        rod((x,y),(x,167),2.621,soot,-.411)
        rod((x+1,y),(x+1,167),.581,brass,-.457)
        rod((x,y),(x+24,z),4.611,petrol,-.053)
        arc(x+12,187,12,-.249,1.971,soot,0,pi)
        pearl(pos(x+12,199,-.268),.036,gilt)
        if k%2:diamond(x+12,142,8,14,-.479,cream)
        if k%3==0:
            spire((x-512)/64,(288-y)/64,.247,0,brass)
    for y,h,m in [(166,8,gilt),(177,16,soot),(187,4,seafoam)]:
        slab(436,y,778,h,-.197,m,.719)
    for k in range(73):pearl(pos(76+10*k,177,-.613),.029,brass)
    for j in [-1,1]:
        scroll(436+j*36,86,67,j,-.613)
        for k in range(3):
            q=(436+j*117,104+k*13)
            quill((436,129),q,9,-.628-.139*k,petrol,brass,.631)
    # Glass canopy crest has no words. Four lamps are the stop indicator.
    boss(436,106,48,-.667,soot)
    arc(436,106,36,-.857,2.094,brass,0,tau)
    for j in [-1,1]:
        for k in range(4):quill((436,115),(436+29*j,93+6*k),4,-.933-.041*k,gilt,cream,-j*2.11)
    pearl(pos(436,103,-1.13),.086,cream)
    # Slatted timber seat.
    for x in [177,447]:
        for j in [-1,1]:rod((x+8*j,449),(x+23*j,545),5.217,soot)
        rod((x,384),(x,464),6.914,petrol,.222)
        scroll(x-22,463,44,1,-.044)
        rod((x-32,546),(x+31,546),3.194,brass)
    for k in range(6):
        y=390+12*k
        slab(311,y,333,10.776,.105,walnut,.107,.031)
        for x in [177,447]:pearl(pos(x,y,.019),.048,brass)
    for k in [0,1]:slab(311,459+9*k,341,9,-.119,[oak,iron][k],.871)
    # Separate iron bus marker.
    lathe("stop",pos(917,550),[(.392,0),(.397,.111),(.23,.367),(.143,1.391),(.114,6.509),(.128,6.578)],soot)
    for k in range(16):rim(pos(917,451-k*17),.136,.021,gilt)
    for r,d,m in [(73,.032,iron),(69,-.021,brass),(66,-.086,signal),(49,-.164,milk),(39,-.238,azure)]:
        roundel(917,99,r,d,m)
    for j in [-1,1]:
        for k in range(4):quill((917,115),(917+j*(31-3*k),91+8*k),5,-.353-k*.091,cream,brass,-j*1.845)
    pearl(pos(917,94,-.71),.111,shade)
    faceplate(917,246,67,168,-.241,petrol)
    for k in range(4):boss(917,192+36*k,15,-.584,ink)
    glint()

if beat==1:
    # Upper deck, coachwork and open stair. Wheels at 194,452 and 737,452.
    slab(522,403,932,73,.217,iron,.616,.174)
    slab(513,144,966,224,.26,signal,.818,.541)
    slab(519,153,947,173,-.126,cream,.221,.297)
    slab(482,318,788,232,.014,signal,.641,.237)
    slab(464,305,781,139,-.281,cream,.343,.261)
    slab(485,397,792,103,-.301,signal,.381,.197)
    # Wooden rails and beading.
    for y,w,h,m in [(42,939,9,brass),(52,955,6,soot),(71,968,5,iron),(184,965,13,walnut),(197,967,7,gilt),(214,963,21,signal),(233,968,6,iron)]:
        slab(513,y,w,h,-.319,m,.22)
    for x in range(56,980,17):
        pearl(pos(x,211,-.459),.033,brass)
        if x<869:pearl(pos(x,397,-.591),.029,gilt)
    # Rain gutter and roof.
    for k in range(4):
        slab(513,38-k*4,939-22*k,5,-.194,cream if k%2 else milk,.423,.023)
    def window(x,y,w,h,i):
        for j,m in enumerate([soot,brass,walnut,shade if i%5 else blueglass]):
            slab(x,y,w-j*4,h-j*4,-.514-.122*j,m,.132,.062)
        slab(x,y-h*.279,w-10,4,-.996,soot)
        rod((x-w*.42,y-h*.181),(x-w*.42,y+h*.36),1.866,brass,-1.011)
        for k in range(3):
            a=x-w*.321+k*.31*w
            slab(a,y+h*.289,w*.249,h*.179,-1.054,claret,.151,.072)
        # Silhouettes occupy alternating rows.
        if i%4!=2:
            a=x+[-9,10,0,-13][i%4]
            c=night if i%2 else soot
            oval(*pos(a,y+2,-1.048),.151,.151,.191,c)
            oval(*pos(a+1,y+21,-1.041),.259,.161,.234,c)
            if i%3==0:
                slab(a,y-4,33,4,-1.204,iron)
                slab(a,y-10,21,12,-1.21,iron)
            if i%3==1:
                tube([(a-13,y+19),(a-18,y+4),(a-8,y-8),(a,y-11),(a+7,y-7)],3.314,copper,-1.253)
            rod((a-9,y+13),(a+8,y+16),1.419,signal,-1.263)
        for j in range(2):
            rod((x-w*.399+j*15,y-h*.42),(x-w*.336+j*15,y-h*.33),.669,cream,-1.352)
    for j in range(10):window(96+92*j,128,86,97,j)
    for j in range(6):window(291+92*j,298,86,107,j+8)
    # Driver's cab.
    window(162,298,136,107,3)
    slab(107,292,6,98,-1.321,iron)
    slab(160,347,129,6,-1.316,brass)
    rod((178,319),(200,348),3.66,soot,-1.391)
    rod((171,316),(189,328),3.137,brass,-1.403)
    # Radiator with headlamps, twin mudguards and a cloud-blue upper destination box.
    slab(67,387,94,103,-.104,signal,.723,.267)
    slab(42,374,51,81,-.534,petrol,.201,.091)
    for x in range(27,66,6):rod((x,341),(x,405),1.642,pewter,-.667)
    slab(93,431,154,11,-.633,iron)
    slab(93,428,166,4,-.706,gilt)
    boss(52,373,18,-.731,shade)
    boss(114,375,11,-.653,ruby)
    for x in [194,737]:
        for j,m in enumerate([signal,soot,signal,gilt,soot]):
            arc(x,452,74-j*4,-.819-j*.076,4.971,m,pi,tau)
    for k in [0,1]:
        slab(466,356+7*k,594,5,-.711,brass if k==0 else iron)
        slab(463,425+8*k,374,6,-.731,brass if k==0 else iron)
        slab(461,460+8*k,352-49*k,9,-.521,signal if k==0 else gilt)
    # No lettering. Raised wings on an enamelled panel.
    faceplate(465,391,341,52,-.711,lapis)
    for d in [-1,1]:
        for j in range(5):
            quill((465,399),(465+d*(139-j*12),373+j*7),4.59,-1.052-j*.093,gilt,cream,-1.419*d)
    pearl(pos(465,386,-1.482),.093,ember)
    # Back boarding platform, 8 brass-bound spiral treads.
    slab(876,462,231,31,-.073,iron,.327)
    slab(905,474,184,13,-.316,signal)
    slab(892,363,77,183,.306,garnet,.231)
    for i in range(8):
        x=905-53*sin(pi*i/7)
        y=446-25*i
        slab(x,y,110,16,.109,oak,.141)
        slab(x,y-8,112,4,-.236,brass)
        rod((x+51,y),(x+51,y-49),2.669,soot,-.128)
    for x in [822,976]:
        slab(x,345,12,222,-.523,signal)
        rod((x-1,246),(x-1,438),2.463,gilt,-.659)
        for y in [251,429]:pearl(pos(x,y,-.649),.062,brass)
    for y in [446,471]:slab(907,y,172,6,-.621,brass)
    lamp(888,249,-.756)
    boss(980,419,12,-.723,ruby)
    glint()

if beat==2:
    # Five gores of waxed crimson silk shot through with tiny brass swifts.
    def parasol(x,v):
        a=int(min(4,x*5));q=x*5-a
        l=sin(pi*q)
        r=(sin(pi*x)*.87+.13)**.577
        return (374+(x-.5)*676*v,82+v**1.86*(213-51*r-19*l),-.28*v-.34*l*v)
    for k in range(5):
        def uv(u,v):return parasol((k+u)/5,v)
        def point(u,v,h=0):
            x,y,d=uv(u,v)
            return pos(x,y,d+h)
        vs=[point(i/20,j/24) for i in range(21) for j in range(25)]
        fs=[(x,x+1,x+26,x+25) for x in range(500) if x%25!=24]
        mesh("spun silk",vs,fs,[claret,silk,signal,silk,claret][k])
        for v in [.271,.784,.918,.961,1]:
            line("seam",[point(i/40,v,-.073) for i in range(41)],.023 if v==1 else .014,gilt if v>.82 else garnet)
        for j in range(8):pearl(point((j+.43)/8,.946,-.091),.039,cream)
        for u in [0,1]:
            line("rib",[point(u,j/32,-.037) for j in range(33)],.032,brass)
            pearl(point(u,1,-.072),.063,shade)
        x,y,d=uv(.5,.699)
        pearl(pos(x,y-6,d-.05),.061,cream)
        for sign in [-1,1]:
            for i in range(4):quill((x,y),(x+sign*(34-i*5),y-21+5*i),4,d-.106-i*.029,gilt,cream,sign*1.974)
        for u in [.25,.75]:pearl(point(u,.427,-.063),.069,gilt)
    lathe("cap",pos(374,85),[(.397,0),(.409,.09),(.173,.27),(.099,.347),(.059,.736),(0,.889)],gilt)
    # Crooked wooden grip on the same atlas.
    rod((817,39),(817,450),8.18,oak)
    rod((814,39),(814,450),1.116,brass,-.148)
    arc(879,447,62,0,14.211,walnut,0,pi)
    arc(879,447,62,-.198,3.122,gilt,0,pi)
    for i in range(7):rim(pos(817,371+11*i),.164,.031,brass)
    boss(941,444,16,-.157,ruby)
    # Rubber road tyre and eighteen hubs.
    for r,d,m in [(116,0,rubber),(101,-.052,soot),(89,-.133,iron),(86,-.186,milk),(82,-.291,ink),(62,-.354,signal)]:
        roundel(176,428,r,d,m)
    for i in range(18):
        a=tau*i/18
        rod((176+42*cos(a),428+42*sin(a)),(176+78*cos(a+.11),428+78*sin(a+.11)),5.117,pewter,-.431)
        pearl(pos(176+49*cos(a),428+49*sin(a),-.563),.064,brass)
    boss(176,428,39,-.63,signal)
    button(176,428,24,-.904)
    # Plane leaves lying in the gutter. Fare tickets travel back in the rain.
    for k,x in enumerate([433,626]):
        for i in range(7):
            a=-.468*pi+.316*i
            quill((x,419),(x+78*sin(a),419-(105-9*abs(3-i))*cos(a)),25,-.127*i,[saddle,corn,rose,brick,gilt,plaster,walnut][(i+3*k)%7],brass,1.924)
        rod((x,419),(x+9,487),2.537,oak,-.986)
    glint()
if beat==3:
    # The lamp hidden inside the umbrella: cut-out terraced houses.
    for i in range(5):
        x=112+199*i
        y=336-(i%3)*28
        mat=[lagoon,claret,azure,paint,plum][i]
        faceplate(x,y-53,156,167,.019,mat)
        for j in range(6):
            slab(x,y-143-j*8,174-j*21,9,-.341,soot if j%2 else slate)
            slab(x,y-139-j*8,174-j*21,2.2,-.446,brass)
        for j in [-1,1]:
            for z in range(2):
                a=x+j*34;h=y-98+61*z
                faceplate(a,h,54,61,-.391,shade if (i+j+z)%3 else blueglass)
                slab(a,h,3,51,-.639,walnut)
                slab(a,h-6,41,3,-.639,walnut)
        for j in range(7):
            diamond(x-60+j*20,y+14,8,9,-.339,gilt)
            pearl(pos(x-60+j*20,y+26,-.351),.047,cream)
        lamp(x,y-188,-.422)
    # A tiny key, separate from the windows.
    for x in [101,201]:ring(*pos(x,464),.753,.114,gilt)
    for j in range(7):slab(257+j*38,464,8,38,-.063,brass)
    slab(416,464,341,26,.021,gilt)
    for i in range(4):slab(495+26*i,491,19,49+9*(i%2),.032,brass)
    boss(151,464,31,-.067,petrol)
    flower(151,464,26,-.261)
    # Two halves of a winged brass token.
    for i in range(13):
        quill((623,497),(758+16*i,518-11*i),14,-.093*i,[brass,milk,gilt,pewter][i%4],brass,-2.91)
    boss(623,497,17,-1.256,ruby)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
