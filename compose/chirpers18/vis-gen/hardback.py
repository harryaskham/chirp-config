"""The Returning. Four paper houses, a gilt-edged street atlas, a garden and a bookmark."""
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

hide=pigment("book cloth",(.047,.171,.156),.379,.155,133)
page=pigment("paper grain",(.917,.771,.474),.616,.086,-19)
ashes=pigment("burnished",(.271,.073,.038),.447,.327,67)
edging=pigment("fore-edge",(.671,.358,.089),.357,.576,126)
size=16
if beat==0:
    # Doubly curved leaves. Leave the gutter free for the silk bookmark.
    for side in [-1,1]:
        def leafpt(u,v,d=0):
            x=512+side*(379+93*v)*u
            y=171+207*v-78*sin(pi*u)**.53-31*u+6*sin(v*6+u*3)*u+d
            return pos(x,y,(v-.5)*-9)
        def skin(d,m):
            V=[leafpt(i/80,j/8,d) for i in range(81) for j in range(9)]
            mesh("leaf",V,[(i,i+1,i+10,i+9) for i in range(720) if i%9!=8],m)
        def binding(d,r,m):
            line("edge",[leafpt(k/112,1,d) for k in range(113)],r,m)
            line("edge",[leafpt(1,k/25,d) for k in range(26)],r,m)
        for i in range(5):
            d=63-i*4
            skin(d,hide)
            binding(d,.067,brass if i in [1,4] else hide)
        for j in range(12):
            d=44-j*4
            skin(d,page if j==11 else edging)
            binding(d,.037,[gilt,cream,edging,brass][j%4])
        for j in [0,1]:
            for t in [.054,.083,.116]:
                line("rule",[leafpt(i/100,abs(j-t),-1.37) for i in range(4,97)],.013,gilt)
        for i in [.044,.073,.918,.947]:
            line("border",[leafpt(i,k/57,-1.39) for k in range(2,56)],.015,gilt)
        for z in range(28):
            u=.094+z*.029
            line("mortar",[leafpt(u,j/79,-1.77) for j in range(15,65)],.008,buff)
            pearl(leafpt(u,.943,-1.38),.025,brass)
        for j in range(14):
            v=.207+.043*j
            line("plan",[leafpt(i/96,v,-1.56) for i in range(9,88)],.009,buff)
        for j in range(3):
            col=[marine,vermilion,leaf][j]
            line("river",[leafpt(u/110,.491+.228*sin(u*.096+side+j*2.19),-2.043) for u in range(11,99)],.017,col)
        for j in range(5):
            u=.136+.167*j
            y=.737+.069*cos(j*3)
            line("roundel",[leafpt(u+.039*cos(i*.15708),y+.084*sin(i*.15708),-2.37) for i in range(41)],.032,gilt)
            pearl(leafpt(u,y,-2.3),.073,brass)
        for j in range(4):
            x=512+side*(97+j*108)
            y=425-78*sin(pi*(97+j*108)/472)**.53-31*(97+j*108)/472
            diamond(x,y,16,17,-4.86,hide)
            pearl(pos(x,y,-4.977),.069,brass)
    for i in range(4):
        tube([(478,414+i*6),(496,446+i*5),(512,451+i*5),(534,443+i*5),(546,417+i*6)],.9,brass,-4.836)
    for j in range(14):
        v=j/14
        rod((509,161+220*v),(517,178+220*v),1.647,wine,4.33-9*v)
    tube([(512,323,-3.411),(512,401,-5.174),(546,452,-5.611),(554,488,-5.972),(539,521,-6.45)],8,wine)
    for j in range(12):
        tube([(539,517),(543+2*j,536),(507+j*4,556+4*sin(j*2))],.976,vermilion if j%2 else brass,-6.62)
    button(539,515,11,-6.847)
    glint()

elif beat in [1,2]:
    for it in range(2):
        ix=int(beat-1)*2+it
        x=256+it*512
        paint=[wine,lagoon,indigo,vermilion][ix]
        mat=[brick,verdigris,slate,plaster][ix]
        lights=[alabaster,shade,glacier,ember]
        # Rusticated piers, leaded bay, angled entrance to the bookshop.
        slab(x,351,388,379,.31,mat,.58,.036)
        for j in range(23):
            y=174+j*16
            for i in range(10):
                u=x-170+i*38+(j%2)*15
                if abs(u-x)<121 and 197<y<334:continue
                if abs(u-x)>178:continue
                slab(u,y,36,14,rnd.uniform(-.029,.006),mat if rnd.random()<.836 else ashes,.048,.019)
        for j in [-1,1]:
            for i in range(12):
                slab(x+j*182,188+i*30,22+12*(i%2),28,-.131,buff if ix%2 else cream,.284,.044)
            rod((x+158*j,171),(x+158*j,539),4.613,iron,-.266)
            for i in range(6):slab(x+158*j,185+63*i,13,6,-.293,brass)
        for y in [168,181,354,362,526,537]:
            slab(x,y,405,10,-.341,ink if y%2 else cream,.533,.037)
            rod((x-199,y-3),(x+199,y-3),1.31,brass,-.641)
        # The opening is filled in the projection pass, not painted in here.
        slab(x,267,282,157,-.141,ink,.171)
        for j in [-1,1]:
            slab(x+132*j,266,12,153,-.403,cream,.313,.029)
            rod((x+125*j,186),(x+125*j,339),2,gilt,-.582)
            for i in range(3):slab(x+j*132,327+6*i,22,6,-.539,brass)
            for i in range(6):
                diamond(x+j*143,207+i*21,6,10,-.343,pearlwhite)
        for j in range(11):
            u=x-120+24*j
            slab(u,188,22,12,-.644,brass if j%2 else paint)
            if j%2:flower(u,189,8,-.761)
        slab(x,342,296,12,-.481,cream,.367,.028)
        for k in range(3):
            n=x-114+k*114
            door=k==ix%3
            if door:
                slab(n,461,84,139,-.31,paint,.183,.019)
                arc(n,410,41,-.488,5,cream,pi,tau)
                for j in range(7):
                    a=j*pi/6
                    rod((n,408),(n+37*cos(a),408-36*sin(a)),1.583,gilt,-.379)
                for sign in [-1,1]:
                    slab(n+sign*43,470,8,122,-.48,cream)
                    for j in [436,484]:slab(n+18*sign,j,29,41,-.44,hide,.113,.041)
                slab(n,461,32,8,-.631,brass)
                pearl(pos(n+27,462,-.702),.063,gilt)
                for j in range(3):
                    slab(n,531+8*j,86+11*j,8,-.761-.137*j,slate,.417,.023)
                button(n,421,9,-.556)
            else:
                slab(n,436,83,108,-.147,cream,.217)
                slab(n,436,75,99,-.303,ink)
                for i in [-1,1]:
                    for j in range(3):slab(n+17*i,405+j*31,29,27,-.402,lights[ix] if (i+j+ix)%3 else tea)
                for j in range(3):
                    slab(n,386-j*6,88-9*j,7,-.529,cream if j==1 else paint)
                slab(n,491,96,11,-.567,brass)
                # Window boxes with enamel leaves and white blossom.
                for j in range(6):
                    u=n+14*j-36
                    quill((u,493),(u+7*sin(j+ix),470+9*cos(2*j)),6,-.617,leaf)
                    if j%2:flower(u,479+8*sin(j*3.7),8,-.718)
        # Overlapping roof tiles and gilded ridge; one attic lantern.
        for j in range(7):
            y=71+j*14
            for i in range(10):
                u=x+(i-4.5)*(32+j*1.81)
                slab(u,y,31+j*1.81,18,.11-.081*j,slate if (i+j+ix)%4 else ink,.151,.031)
        for j in range(3):slab(x,58+j*5,327,5,.016,gilt if j==1 else ink)
        for n in [-113,113]:
            if n>0 and ix==1:continue
            slab(x+n,58,56,74,.419,ashes,.463)
            for j in range(4):slab(x+n,28+j*12,58,3,.157,copper)
            for j in [-15,0,15]:
                lathe("flue",pos(x+n+j,29,.38),[(.081,0),(.102,.263),(.119,.273),(.119,.321),(.073,.322)],plaster,16)
            slab(x+n,31,63,10,.126,cream)
        if ix in [1,3]:
            for j in range(3):
                tube([(x-82+j*6,141),(x,43+6*j),(x+82-j*6,141)],4,cream if j%2 else gilt,-.681,False)
            slab(x,116,83,79,-.48,paint)
            hatch(*pos(x,114,-.675),.416)
        else:
            for j in [-1,1]:
                u=x+54*j
                slab(u,122,61,71,-.413,paint)
                hatch(*pos(u,124,-.71),.342)
                tube([(u-41,99),(u,64),(u+41,99)],4,cream,-.741,False)
    glint()

elif beat==3:
    # The cast footbridge across the gutter, lampposts, and a pair of
    # moving belts of privet with a tortoiseshell garden gate.
    for i in [-1,1]:
        x=512+103*i
        lathe("lantern",pos(x,319),[(.337,0),(.326,.307),(.212,.373),(.171,.842),(.102,1.019),(.069,2.783),(.119,3.291),(.231,3.401),(.171,3.626)],ink)
        for y in [257,124,112,99]:
            for j in [0,1]:
                rim(pos(x,y+j*4),.153,.027,brass)
        lathe("milk",pos(x,93),[(.219,0),(.319,.72),(.231,.79)],shade,6)
        for j in [-1,0,1]:
            rod((x+16*j,93),(x+23*j,46),1.961,iron,-.334)
        lathe("witch hat",pos(x,45),[(.399,0),(.412,.044),(.134,.231),(.063,.236),(0,.385)],ink)
        pearl(pos(x,19),.067,gilt)
        for sign in [-1,1]:
            tube([(x,180),(x+sign*11,152),(x+sign*33,128),(x+sign*21,113),(x+sign*14,131)],3,iron)
        button(x,161,8,-.111)
    for j in range(11):
        x=510+24*(j-5)
        y=290-29*cos((j-5)*.298)
        slab(x,y,26,17,.173,walnut,.76,.031)
        rod((x,y),(x,y-48),2,iron,-.386)
        pearl(pos(x,y-49,-.386),.053,brass)
    for j in [0,1,2]:
        tube([(510+24*i,240+19*j-29*cos(i*.298)) for i in range(-5,6)],2.9 if j==0 else 1.986,gilt,-.437)
    for x in [152,869]:
        for i in range(14):
            y=294-i*13
            slab(x,y,43-i*2,12,.063,walnut)
        for j in range(105):
            a=j*2.39996
            x0=x+96*cos(a)*sqrt(j/105)
            y=138+102*sin(a)*sqrt(j/105)
            d=rnd.uniform(-.5,.58)
            oval(*pos(x0,y,d),rnd.uniform(.173,.354),.281,rnd.uniform(.16,.392),[leaf,leaf2,verdigris,lagoon][j%4])
            if j%2:quill((x0-5,y+12),(x0+13,y-19),8,d-.227,leaf2 if j%3 else leaf,cream)
            if j%4==0:flower(x0,y,11,d-.352)
    for j in range(37):
        x=26+j*27
        slab(x,484,16,126,.017,cream,.21,.033)
        diamond(x,414,11,17,-.11,cream)
        button(x,454,5,-.167)
        if j>3 and j<33:
            quill((x,537),(x+21,461+29*sin(j*3.74)),14,-.316,leaf)
            quill((x+8,537),(x-11,467+25*sin(j*1.99)),12,-.344,leaf2)
            if j%2:flower(x+8,471+27*sin(j*2.39),13,-.494)
    for y in [454,519]:slab(512,y,1012,17,.217,walnut)
    glint()
else:
    # A pair of silver feathers supporting a miniature brass reading lamp.
    for i in range(9):
        quill((471,256),(69+20*i,286-23*i),21,.422-.07*i,pewter if i%2 else ink,gilt,.958)
        quill((552,256),(955-20*i,286-23*i),21,.422-.07*i,pewter if i%2 else ink,gilt,-.958)
    for r,d,w,m in [(143,-.249,17,gilt),(127,-.476,8,iron),(116,-.556,6,brass),(102,-.424,6,cream),(162,-.457,6,brass)]:
        ring(*pos(512,279,d),r/64,w/64,m)
    for j in range(64):
        a=tau*j/64
        x=512+141*cos(a);y=279+141*sin(a)
        if j%4==0:diamond(x,y,11,17,-.588,paint)
        pearl(pos(x,y,-.687),.071,cream if j%2 else alabaster)
    for sign in [-1,1]:
        for i in range(4):
            tube([(512+89*sign,385),(512+sign*(134+i*18),419+i*15),(512+sign*(197+i*15),385),(512+sign*172,364),(512+sign*152,386)],2.49,pewter,-.64-i*.06)
    for i in range(4):
        silkcol=[wine,indigo,paint,gilt][i]
        tube([(505+i*5,393),(498+i*17,461),(542-i*8,527)],5,silkcol,.287)
    for j in range(5):
        button(512,103-j*17,11,-.5)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
