"""The Kite String. Woven ray, sea-light, reel and a station in the sky."""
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
def kite():
    # The curved bamboo fan: seven silk gores with breast and leading-edge trim.
    for sign in (-1,1):
        def foil(u,v,h=0):
            # Span from the keel to the horn. Folds bulge between seams.
            f=sin(pi*u)
            x=512+sign*488*u
            top=134+49*f-82*u**3-22*sin(tau*u)
            bot=461-325*u**.503+42*f-84*u**6
            y=top+(bot-top)*v
            d=.214*u+.121*sin(v*pi)-.383*(1-u)**2-.059*sin(v*pi*7)**2*(1-u)-.144*f-h
            return (x,y,d)
        def thread(ps,w,m):
            tube([foil(u,v,h) for u,v,h in ps],w,m)
        for k in range(7):
            verts=[pos(*foil(i/72,(k+j/8)/7)) for i in range(73) for j in range(9)]
            mesh("gore",verts,[(i,i+1,i+10,i+9) for i in range(648) if i%9!=8],
                [plum,coral,satin,robin,indigo,petrol,silk][k])
        for k in range(8):
            thread([(j/72,k/7,.024) for j in range(73)],2.88 if k in (0,7) else 1.36,brass)
            if k<7:thread([(j/72,k/7+.018,.034) for j in range(73)],.52,seam)
        for i in range(1,18):
            u=(i/18)**1.157
            thread([(u+.041*sin(j*pi/32)*(1-u),j/32,.076) for j in range(33)],.742,gilt)
            x,y,d=foil(u,.051,.093)
            pearl(pos(x,y,d),.0285,bone)
            x,y,d=foil(u,.89,.127)
            pearl(pos(x,y,d),.034,ember if i%4==0 else seam)
            if i<15:
                for k in range(2):
                    x,y,d=foil(u+.009*k,.26+.47*k,.117)
                    w=(1-u)**.81
                    diamond(x,y,6*w,11*w,d,[ruby,milk][k])
        for i in range(5):
            u=.282+i*.129
            x,y,d=foil(u,.502,.147)
            r=22-i*3.59
            boss(x,y,r,d,petrol)
            rosace(x,y,r*.876,d-.153)
            for j in range(9):
                a=j*tau/9
                pearl(pos(x+1.28*r*cos(a),y+1.31*r*sin(a),d-.047),.018,seam)
        for j in range(3):
            thread([(u/120,.38+.05*j+.03*sin(.39*u),.148) for u in range(24,96)],.679,bone)
        # Raised scroll tips; a pair of cephalic fins curling from the mask.
        for i in range(7):
            quill((512+sign*83,167),(512+sign*(153-i*10),74-29*cos(i*.68)),11,-.393-.053*i,[silk,coral,plum,satin,coral,silk,plum][i],seam,sign*6)
        tube([(512+sign*(96+29*sin(.048*i)),161-i) for i in range(108)],2.65,gilt,-.824)
        pearl(pos(512+sign*69,54,-.84),.078,ember)
        for j in range(5):
            quill((512+sign*23,287+19*j),(512+sign*(103-j*9),249+j*18),9,-.812-.075*j,lapis,bone,sign*4)
    # Head shield and gill lashes
    oval(*pos(512,188,-.331),1.78,.53,1.112,petrol)
    oval(*pos(512,166,-.655),1.298,.381,.844,coral)
    tube([(512+i,197+13*cos(i*.022)) for i in range(-89,90)],9,ebony,-1.066)
    for j in [-1,1]:
        tube([(512+i,197+13*cos(i*.022)+j*8) for i in range(-92,93)],1.821,seam,-1.151)
        x=512+j*93
        for r,d,m in [(26,-.671,gilt),(22,-.814,indigo),(16,-.96,milk),(12,-1.094,ink)]:
            oval(*pos(x,167,d),r/64,.179,r/64,m)
        pearl(pos(x-4,163,-1.284),.064,pearlwhite)
        pearl(pos(x+3,171,-1.285),.025,glacier)
        for i in range(8):
            x=512+j*(24+i*7)
            pearl(pos(x,143+8*sin(i*.75),-1.057),.024,bone)
    for j in range(8):
        dy=22*j
        diamond(512,242+dy,28-3*j,22,-1.181+j*.071,[satin,silk,coral,lagoon][j%4])
        pearl(pos(512,242+dy,-1.291+j*.071),.064,bone)
    diamond(512,143,14,23,-1.021,robin)
    ring(*pos(512,435,-.751),.212,.044,brass)
    glint()
if beat==0:
    kite()

if beat==1:
    # Lighthouse, pier, windsock pole, pierced gallery, keepers' cottages.
    def arcaded(x,y):
        for k in range(2):
            faceplate(x+37*k,y,32,42,-.347,blueglass if k else alabaster)
            rod((x+37*k-10,y),(x+37*k+10,y),1.36,oak,-.624)
            rod((x+37*k,y-17),(x+37*k,y+17),1.36,oak,-.631)
    for j in range(16):
        x=36+63*j
        for k in [-1,1]:
            rod((x-16*k,423),(x+15*k,557),5.2,walnut,.021)
        rod((x,421),(x,561),9.2,reed)
        for y in (502,524,531):rod((x-11,y),(x+11,y),2.6,soot,-.133)
        if j:
            rod((x-62,512),(x,449),4.3,iron,.215)
            rod((x-62,449),(x,512),4.3,oak,.226)
    rail(511,437,998,27,-.235,seafoam)
    rail(511,453,1002,6,-.351,brass)
    for j in range(40):
        x=24+j*25
        rail(x,398,5,54,-1.923,petrol)
        if j%5==0:
            lamp(x,346,-1.923)
        pearl(pos(x,437,-.441),.067,gilt)
    for y in (374,402,425):
        rail(510,y,980,5,-1.972,brass)
    for sign in [-1,1]:
        for j in range(3):
            x=512+sign*(157+118*j)
            y=291+24*(j%2)
            h=427-y
            rail(x,y+h/2,114,h,0,[seafoam,signal,lagoon][j])
            mesh("gable",[pos(x-57,y,-.146),pos(x,y-50,-.146),pos(x+57,y,-.146)],[(0,1,2)],paper)
            slab(x-27,y-29,15,44,.019,claret)
            for k in [-1,1]:
                for i in range(7):
                    rod((x,y-57+i*2),(x+k*66,y+i*2),2.8,[ink,petrol,petrol,petrol,lagoon,gilt,plum][i],-.228-.014*i)
            for k in range(11):slab(x-51+10*k,y+h/2,1.81,h,-.153,brass,.032)
            boss(x,y-14,10,-.201,alabaster)
            arcaded(x-18,y+36)
            faceplate(x,397,42,62,-.331,walnut)
        for j in [0,1]:
            x=512+sign*(187+246*j)
            ring(*pos(x,403,-2.093),.285,.061,coral)
            for k in range(4):arc(x,403,18.2,-2.101,4.12,cream,k*pi/2-.166,k*pi/2+.166)
    # Porcelain and red lacquer tower. Lantern sits at x512 y102
    for j in range(5):
        r=1.45-.121*j
        lathe("band",pos(512,425-55*j),[(r,0),(r-.121,.863)],milk if j%2==0 else signal)
        rim(pos(512,425-55*j),r,.032,brass)
    lathe("platform",pos(512,151),[(.865,0),(.982,.066),(1.43,.136),(1.43,.251),(1.32,.29)],petrol)
    lathe("top",pos(512,72),[(1.116,0),(1.116,.088),(.916,.169),(.746,.352),(.567,.414),(.26,.462),(.126,.539)],seafoam)
    spire(0,(288-41)/64,.393,0,gilt)
    for j in range(23):
        a=j*tau/23
        rod((512+86*cos(a),137,1.341*sin(a)),(512+86*cos(a),112,1.341*sin(a)),1.84,soot)
        if j%2==0:pearl(pos(512+86*cos(a),112,1.341*sin(a)),.042,gilt)
    for y in [112,125,134,143]:rim(pos(512,y),1.353,.026,gilt)
    for i in range(10):
        a=i*tau/10
        rod((512+61*cos(a),68,.95*sin(a)),(512+61*cos(a),134,.95*sin(a)),3.041,iron)
    for k in range(9):
        r=34-12*((k-4)/4)**2
        lathe("fresnel",pos(512,129-6*k),[(r/64,0),((r-4)/64,.081)],alabaster)
    for y in [182,242,299]:hatch(0,-1.189-(y-182)/340,(288-y)/64,.227)
    for j in [-1,1]:
        rod((512+j*67,424),(512+j*61,302),3.814,brass,-1.619)
        for i in range(9):slab(512+j*66,394-11*i,17,2.53,-1.659,gilt)
    faceplate(512,384,71,86,-1.656,petrol)
    glint()

if beat==2:
    # Fly reel, 36 drilled sockets, glimpses of twisted line under spokes.
    x,y=281,288
    for r,d,m in [(247,.096,petrol),(234,.016,brass),(221,-.039,plum),(188,-.104,ebony)]:
        roundel(x,y,r,d,m)
    for j in range(36):
        a=tau*j/36
        ax=x+227*cos(a);ay=y+227*sin(a)
        roundel(ax,ay,10,-.148,iron)
        ring(*pos(ax,ay,-.18),.149,.022,gilt)
        if j%3==0:pearl(pos(ax,ay,-.171),.093,bone)
        else:
            rod((x+202*cos(a),y+202*sin(a)),(x+216*cos(a),y+216*sin(a)),1.67,seam,-.131)
        ring(*pos(x,y,-.161),(.917+j*.056),.033,coral if j%3 else garnet)
    for j in range(9):
        a=tau*j/9
        for side in [-1,1]:
            pts=[(x+(72+i*6.67)*cos(a+side*.2*sin(pi*i/19)),y+(72+i*6.67)*sin(a+side*.2*sin(pi*i/19))) for i in range(20)]
            tube(pts,8,petrol,-.36)
            tube(pts,2,seam,-.49)
        ax=x+192*cos(a);ay=y+192*sin(a)
        boss(ax,ay,16,-.424,lagoon)
        flower(ax,ay,12,-.631)
    for r,d,m in [(91,-.454,brass),(83,-.529,petrol),(57,-.641,brass),(51,-.711,seafoam)]:
        roundel(x,y,r,d,m)
    for i in range(18):
        a=tau*i/18
        pearl(pos(x+71*cos(a),y+71*sin(a),-.634),.078,gilt)
    rod((x,y),(x+159,y),12.74,brass,-.879)
    rod((x,y),(x+159,y),6.25,reed,-1.044)
    boss(x,y,34,-1.049,coral)
    rosace(x,y,31,-1.164)
    boss(x+149,y,26,-1.201,walnut)
    # A lit carriage divided into four tiny shadow-boxes.
    x,y=774,175
    faceplate(x,y,416,161,.164,seafoam)
    for i in range(4):
        ax=x+(i-1.5)*96
        faceplate(ax,y-11,95,107,-.163,alabaster if i!=1 else blueglass)
        for k in [-1,1]:
            oval(*pos(ax+19*k,y+15,-.459),.223,.131,.209,ink)
            oval(*pos(ax+19*k,y+3,-.507),.127,.146,.149,iron)
            if (i+k)%2:
                slab(ax+19*k,y-6,25,4,-.598,plum)
                slab(ax+19*k,y-11,15,11,-.568,plum)
        rail(ax,y-27,84,5,-.511,brass)
        rail(ax,y-9,5,97,-.545,brass)
        diamond(ax,y+56,23,9,-.125,milk)
    for sign in [-1,1]:
        lamp(x+sign*208,y+21,-.522)
        rod((x+sign*202,94),(x+sign*171,63),8.11,petrol,-.121)
        button(x+sign*132,46,31,-.179)
    for i in range(4):slab(x,84-7*i,441-i*32,8,-.193,[gilt,petrol,iron,lagoon][i])
    # A bow tied to the line, an amber float and a ruby port light.
    for sg in [-1,1]:
        for i in range(4):
            quill((681,418),(681+sg*91,364+36*i),24,-.164*i,[plum,coral,silk,plum][i],brass,-.779*sg)
    boss(681,418,23,-.832,gilt)
    diamond(681,418,9,16,-.971,lagoon)
    ring(*pos(904,337),.316,.061,brass)
    oval(*pos(904,418),1.161,1.121,1.089,alabaster)
    for i in range(9):
        a=pi*i/8
        tube([(904+76*sin(j*pi/48)*cos(a),418-71*cos(j*pi/48),-1.162*sin(a)*sin(j*pi/48)) for j in range(49)],2.148,brass)
    for sg in [-1,1]:slab(904,418+69*sg,61,15,-.327,lagoon)
    glint()
cam=put("camera",bpy.data.cameras.new("camera"))
cam.data.type="ORTHO";cam.data.ortho_scale=size
cam.location=(0,-37,target[2]);cam.rotation_euler=(pi/2,0,0)
scene.camera=cam
bpy.context.view_layer.update()
print("objects",len(scene.objects),flush=True)
bpy.ops.render.render(write_still=True)
