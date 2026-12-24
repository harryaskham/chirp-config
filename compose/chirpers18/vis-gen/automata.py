"""The Glassblower. A walking kettle with a bellows hidden inside a chimney pot."""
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
if beat==0:
    # Rounded rump, engraved shell, deck and furnace. Pivot at (335,345).
    oval(*pos(336,345),4.47,2.52,2.823,copper)
    oval(*pos(325,338,-.877),4.214,1.65,2.679,petrol)
    for i in [0,1,2]:
        tube([(335+cos(a)*[279,270,259][i],345+sin(a)*[171,160,156][i]) for a in [tau*j/96 for j in range(97)]],3.69-i*.59,[iron,gilt,copper][i],-1.746-i*.279)
    for j in range(61):
        a=tau*j/61
        pearl(pos(335+263*cos(a),345+153*sin(a),-2.449),.058,brass)
    # Hinged cabinet over the belly, overlapping copper plates each side.
    for sign in [-1,1]:
        for k in range(5):
            x=331+sign*(122+18*k)
            o=oval(*pos(x,345,-2.179+k*.169),.772-k*.034,.337,2.128-.158*k,copper if k%2==0 else brass)
            o.rotation_euler.y=sign*(.118*k-.069)
        for k in range(3):
            tube([(331+sign*(139+22*k),233+k*12),(331+sign*(156+20*k),332),(331+sign*(132+22*k),458-k*12)],2.37,brass,-2.667+.113*k)
        for k in range(9):
            y=264+19*k
            pearl(pos(331+sign*(164+7*sin(pi*k/8)),y,-2.605),.052,alabaster)
    faceplate(331,342,242,225,-2.502,azure)
    for sign in [-1,1]:
        for j in range(5):
            x=331+103*sign;y=264+j*37
            diamond(x,y,9,17,-2.824,pewter if j%2 else gilt)
            pearl(pos(x,y,-2.943),.061,ruby)
    # The circular firebox reflects the room it is carrying.
    for r,d,m in [(94,-2.798,brass),(84,-2.877,iron),(76,-2.963,gilt),(66,-3.01,lapis),(62,-3.077,tea)]:
        roundel(331,342,r,d,m)
    for j in range(36):
        a=tau*j/36
        pearl(pos(331+89*cos(a),342+89*sin(a),-2.893),.056,cream)
    for j in range(7):
        x=331+(j-3)*15
        h=49*sqrt(1-((j-3)/3.8)**2)
        rod((x,342-h),(x,342+h),4.21,ember,-3.17)
    for sign in [-1,1]:
        for j in range(5):
            quill((331+sign*4,391-j*17),(331+sign*45,375-j*16),6,-3.257,iron,gilt,.413)
    boss(331,342,16,-3.308,ruby)
    for j in range(7):
        x=331+(j-3)*27
        tube([(x-16,453),(x,471),(x+16,453)],1.27,brass,-2.801)
        pearl(pos(x,474,-2.812),.067,pearlwhite)
    # Porcelain chimney with a little observation car behind it.
    for y,w,h,m in [(201,349,17,iron),(187,362,11,gilt),(175,312,21,oak),(162,331,7,cream)]:
        slab(323,y,w,h,-.774,m,1.496,.033)
    for i in [0,1,2]:
        x=236+76*i
        faceplate(x,115,78,91,-.11,shade)
        for d in [-1,1]:
            rod((x+11*d,78),(x+11*d,151),2.111,ebony,-.412)
            arc(x,98,23,-.421,2.74,brass,pi,tau)
        slab(x,117,59,5,-.433,brass)
    for j in range(4):slab(314,67-j*7,277-j*29,8,-.22,[gilt,paint,pewter,ink][j],1.57,.053)
    for x in [220,308,396]:spire((x-512)/64,(288-42)/64,.35,-.24,brass)
    lathe("fluted funnel",pos(477,184,-1.11),[(.428,0),(.464,.196),(.233,.421),(.293,1.253),(.487,1.846),(.497,1.971),(.376,1.991),(.326,1.645)],azure)
    for i in range(8):
        rim(pos(477,155-i*13,-1.11),.258+.026*i,.036,gilt)
    for i in range(4):
        tube([(182-i*4,159),(159-i*8,116),(132-i*8,116),(107-i*7,212),(137,261+i*21)],3.174,brass,-1.369)
    # A free running wind-up key and the two cogs below it.
    for x in [756,913]:ring(*pos(x,118),1.041,.151,gilt)
    slab(834,216,21,143,.011,copper,.171)
    button(834,144,31,-.121)
    for y in [243,264,287]:slab(834,y,84,18,-.021,brass)
    cog(721,406,66,-.2,24)
    cog(922,417,49,-.2,18)
    glint()

if beat==1:
    # Head, pivot at 295,267. Bellows at 109,330. Eye is separately inlaid.
    oval(*pos(302,270),3.751,2.543,3.164,azure)
    oval(*pos(263,255,-.412),2.921,2.371,2.937,milk)
    oval(*pos(186,315,-.557),1.886,2.184,1.767,azure)
    for i in range(6):
        tube([(127+i*19,249),(109+i*22,210-i*13),(152+i*23,134-i*10),(213+i*25,88),(346+i*28,90+i*16)],2.69,[gilt,ink,milk][i%3],-1.757-i*.211)
    for j in range(9):
        x=167+j*26
        y=155-29*sin(j*pi/8)
        tube([(x-14,y-41),(x,y+3),(x+14,y-48)],2.25,brass,-2.664)
        diamond(x,y,12,16,-2.744,azure)
        pearl(pos(x,y,-2.892),.066,ruby)
    # Collar, studded brocade with pin and jewels.
    for i in range(3):
        tube([(364+i*16,106),(428+i*15,195),(422+i*14,314),(363+i*16,423),(285+i*17,445)],7.779,[brass,ruby,gilt][i],-2.489)
    for j in range(17):
        a=pi*(j/22-.347)
        pearl(pos(303+148*cos(a),268+178*sin(a),-2.676),.091,pearlwhite)
    for j in range(3):rosace(334+j*32,350-37*j,21,-2.816)
    # Observatory lens, separate catch-light and lid later.
    for r,d,m in [(53,-2.809,ink),(49,-2.863,brass),(44,-2.926,copper),(38,-3.018,ebony)]:
        roundel(236,247,r,d,m)
    for j in range(19):
        a=tau*j/19
        pearl(pos(236+47*cos(a),247+47*sin(a),-2.993),.032,brass)
    for j in range(4):
        arc(236,253,53+j*6,-3.04,2.443,gilt if j==0 else lapis,pi*1.11,pi*1.874)
    oval(*pos(230,246,-3.04),.497,.233,.469,brass)
    oval(*pos(225,246,-3.231),.391,.172,.401,ink)
    pearl(pos(216,232,-3.398),.098,pearlwhite)
    pearl(pos(224,263,-3.417),.034,alabaster)
    for j in range(3):
        arc(255,312,38+j*13,-2.881,2.914,[brass,azure,gilt][j],.239,2.891)
    # Expression
    tube([(148,369),(193,401),(237,410),(278,398),(302,371)],3.31,ink,-2.683)
    arc(296,374,9,-2.742,3.33,copper,3.8,6.776)
    # Studs around the flexible hose.
    boss(108,330,55,-2.701,azure)
    for j in range(14):
        a=tau*j/14
        pearl(pos(108+51*cos(a),330+51*sin(a),-2.822),.053,brass)
    for y in [420,431,442]:
        tube([(337,y),(317,y+31),(294,y+51)],2.14,gilt,-2.263)
    boss(295,501,24,-2.696,ruby)
    for j in range(5):rod((295,516),(271+12*j,551-2*(j-2)**2),2.61,brass,-2.505)
    # Ear like the fan of a peacock's tail. Dark fluting between panels.
    for i in range(23):
        a=(i/22-.332)*pi*.721
        r=335-149*(i/22)**2
        q=(625+cos(a)*r,245+sin(a)*r)
        quill((607,229),q,38,-.4-.074*i,[azure,petrol,lapis,azure][i%4],gilt,1.43)
    for j in range(13):
        a=(j/12-.332)*pi*.721
        r=335-149*(j/12)**2
        u=cos(a);v=sin(a)
        for k in range(3):
            q=608+(r-77+k*21)*u,235+(r-77+k*21)*v
            quill((608+(r-148+k*13)*u,235+(r-148+k*13)*v),q,19-k*2,-2.261-.131*k,[milk,gilt,aqua][k],gilt,0)
        pearl(pos(608+(r-36)*u,235+(r-36)*v,-2.642),.081,ruby)
        tube([(608,235),(608+70*u,235+70*v),(608+(r-156)*u,235+(r-156)*v)],1.42,brass,-2.47)
    boss(621,238,41,-2.764,lapis)
    rosace(621,238,29,-2.965)
    # Porcelain tusk, made by lofting decreasing round sections.
    verts=[];faces=[]
    for i in range(33):
        u=i/32
        p=(910-267*u,494+50*sin(u*pi)-46*u)
        r=36*(1-u)**.736+.216
        for k in range(24):
            a=k*tau/24
            verts.append(pos(p[0]+.401*r*cos(a)*cos(pi*u),p[1]+r*cos(a),r*sin(a)/64))
            if i:
                j=(i-1)*24+k;z=(i-1)*24+(k+1)%24
                faces.append((j,j+24,z+24,z))
    mesh("smile",verts,faces,bone)
    for j in range(4):
        tube([(914-j*10,456+j*7),(897-j*10,503+j*5),(903-j*10,526+j*5)],4.891,brass,-.687)
    glint()

if beat==2:
    # A pivoted leg and a shoe with three mother-of-pearl nails.
    for i in [-1,1]:
        x=157+i*49
        slab(x,170,27,210,.311,pewter,.341,.123)
        for j in range(6):slab(x,169+j*17,41,9,.002,brass,.861,.062)
        rod((x,76),(x,192),5.445,brass,-.377)
    slab(157,151,87,196,-.109,azure,.297,.174)
    for i in range(3):diamond(157,120+i*43,18,26,-.376,[copper,gilt,copper][i])
    for y in [92,237]:
        boss(157,y,68,-.493,azure)
        cog(157,y,41,-.698,18)
        diamond(157,y,12,14,-.964,ruby)
    lathe("shoe",pos(155,531),[(1.89,0),(1.916,.123),(1.918,.343),(1.683,1.012),(1.473,1.193),(1.073,1.768),(1.114,2.171),(0,2.242)],petrol)
    for j in range(7):
        rim(pos(155,524-j*19),[1.921,1.833,1.726,1.504,1.318,1.176,1.15][j],.067,brass if j!=3 else ruby)
    for x in [79,152,226]:
        oval(*pos(x,484,-1.631),.523,.327,.449,milk)
        arc(x,490,32,-1.951,2.116,gilt,pi,2*pi)
    for j in range(11):
        pearl(pos(56+20*j,521,-2),.051,gilt)
    # Bellows rings along the trunk. Segment points down. Trumpet points up.
    for q,x in enumerate([407,599,795]):
        lathe("cuff",pos(x,151),[(1.09,0),(1.141,.14),(1.108,.29),(.912,.33),(.957,1.439),(1.047,1.471),(1.102,1.611),(1.106,1.725),(0,1.736)],[azure,copper,ink][q])
        for j in range(5):
            rim(pos(x,140-22*j),[1.113,.956,.974,.955,1.12][j],.061,gilt)
        for k in [-1,1]:
            diamond(x+43*k,98,11,17,-1.01,milk)
        button(x,98,17,-1.032)
    lathe("mouthpiece",pos(462,474),[(0,0),(1.317,.111),(1.389,.353),(.698,.533),(.613,1.708),(.629,1.833),(.861,2.338),(1.736,3.366),(1.781,3.734),(1.603,3.764),(1.229,3.311),(.461,2.123)],copper)
    for j in range(9):
        rim(pos(462,459-j*26),[1.36,.697,.619,.611,.717,1,1.377,1.676,1.814][j],.081,[brass,lapis,gilt][j%3])
    for j in range(7):
        x=462+(j-3)*23
        pearl(pos(x,267,-1.748),.079,milk)
        tube([(x,286),(462+(x-462)*.66,307),(462+(x-462)*.44,343)],2.217,gilt,-1.413)
    # Counterweight, fluted sphere and plume.
    boss(819,309,61,-.8,azure)
    for j in range(6):
        quill((823,322),(721+j*41,532-abs(j-2.5)*27),29,-1.131+j*.124,[lapis,aqua,copper,milk,azure,ink][j],brass,-1)
    rosace(819,309,46,-1.248)
    glint()

if beat==3:
    # The Apprentice: two wings and a long sickle tail. Camera sees
    # their enamel veins edge on at the top of every stroke.
    for j in [0,1]:
        x=53+j*506
        quill((x,268),(x+431,45),86,0,petrol,brass,1.11)
        for k in range(19):
            u=k/18
            p=(x+u*121,262-71*u)
            a=(x+113+u*334,229-201*u**1.97)
            r=23+13*sin(pi*u)
            quill(p,a,r,-.26-.115*k,[gilt,lapis,milk,azure,aqua][(k+2*j)%5],gilt,1.24)
            quill(p,tuple(i*.17+l*.83 for i,l in zip(p,a)),r*.689,-.345-.115*k,[ink,blue,pewter,azure,aqua][(k+2*j)%5],brass,1.24)
            pearl(pos(a[0]*.749+p[0]*.251,a[1]*.749+p[1]*.251,-2.643),.041,shade)
        for k in range(11):
            u=k/10
            r=(x+94+u*144,276-131*u**1.71)
            quill((x,268),r,17,-2.741-.101*k,[aqua,gilt,azure][k%3],gilt,.676)
            pearl(pos(r[0]-11,r[1]+5,-3.951),.051,milk)
        boss(x,268,29,-3.59,lapis)
    # Beak to left, loupe over pupil.
    for d in [-1,1]:
        for i in range(4):
            quill((451,447),(820-37*i,447+d*(103-16*i)),21,.41-i*.14,azure if i%2 else gilt,brass,-d*1.64)
    oval(*pos(373,447),3.523,1.071,1.11,lapis)
    oval(*pos(301,478,-.551),1.928,.454,.585,milk)
    for j in range(17):
        a=pi*j/17
        for i in range(3):
            x=299+93*i+cos(a)*41
            y=436+54*cos(a)
            quill((x,y),(x+156-27*abs(cos(a)),441+44*cos(a)),12,-1.144-.221*(3-i)-.014*j,[gilt,aqua,azure,petrol][(j+i)%4],brass,.893)
    oval(*pos(207,428,-1.329),1.319,.921,.94,azure)
    for j in range(3):quill((157,444-6*j),(48,439),13,-1.934-j*.071,[copper,ebony,brass][j],gilt)
    boss(188,416,26,-2.292,ink)
    pearl(pos(181,407,-2.459),.054,cream)
    tube([(213,414),(264,418),(293,392)],2.69,brass,-2.419)
    for j in range(3):
        tube([(211+14*j,489),(294+13*j,474),(337+j*18,448)],2.412,gilt,-2.437)
    boss(326,461,21,-2.491,ruby)
    glint()
if beat==4:
    # Turntable. Separate ornamental raillets travel around its skirt.
    for r,y,h,d,m in [(481,257,162,.3,iron),(478,255,143,.14,walnut),(477,246,107,.08,petrol),(474,246,82,-.03,azure),(482,177,16,-.39,copper),(488,164,13,-.38,gilt),(490,151,13,-.29,iron),(493,142,8,-.29,brass),(486,305,12,-.29,brass),(486,329,21,-.29,ink),(486,341,9,-.29,gilt)]:
        slab(512,y,r*2,h,d,m,1.614,.057)
    for i in range(54):
        x=50+i*17.45
        for y in [185,315]:pearl(pos(x,y,-.931),.061,gilt)
        tube([(x-9,219),(x,203),(x+9,219)],1.6,copper,-.968)
        tube([(x-9,276),(x,291),(x+9,276)],1.6,copper,-.968)
    for i in range(27):
        x=57+35*i
        diamond(x,249,16,21,-.993,petrol)
        pearl(pos(x,248,-1.071),.079,milk)
    for j in range(4):
        x=118+256*j
        ring(*pos(x,461),1.324,.049,brass)
        for k in range(12):
            a=tau*k/12
            quill((x,461),(x+82*cos(a),461+82*sin(a)),16,-.062,[milk,azure,gilt,vermilion][(j+k)%4],brass,1.218)
        for k in range(8):
            a=tau*k/8
            pearl(pos(x+69*cos(a),461+69*sin(a),-.179),.081,pearlwhite)
        boss(x,461,34,-.21,[ruby,lapis,aqua,azure][j])
        rosace(x,461,29,-.321)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
