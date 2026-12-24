"""Two hands of the same instrument, The Long Way Round, bars 65 to 76.
Blender 5.2.2, background, factory startup, CPU. World X points down the keyboard, Z up.
Run with -- OUTPUT.png [samples [width [beat]]]. Never save a .blend in production.
"""
import json
from math import cos, pi, sin, tau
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
scene.world.color=(.016,.035,.073)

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


from mathutils import Quaternion
from math import sqrt
ivory=pigment("porcelain",(.782,.814,.776),.197,.043,29)
ruby=pigment("garnet",(.424,.034,.018),.214,.308,0,.13)
walnut=pigment("burr walnut",(.436,.169,.058),.386,.03,-4)
cedar=pigment("rosewood",(.144,.031,.014),.348,.02,-7)
chine=pigment("crazed blue",(.016,.083,.207),.279,.084,58)
gold=pigment("incandescent",(.993,.644,.19),.293,.468,0,.72)
slate=pigment("dark enamel",(.009,.023,.048),.247,.14,35)
wine=pigment("wire",(.452,.023,.049),.775,0,34)
backing=pigment("haze",(.013,.056,.101),.83,0,5,.32)
old=pigment("oxidised",(.048,.117,.141),.533,.423,16)

def align(o,n):
    o.rotation_mode="QUATERNION"
    o.rotation_quaternion=Vector(n).to_track_quat("Z","Y")
    return o

def rod(a,b,r,mat,n=18):
    v=Vector(b)-Vector(a)
    return align(lathe("pin",a,[(0,0),(r,0),(r,v.length),(0,v.length)],mat,n),v)

def ring(a,n,r,w,mat):
    return align(rim(a,r,w,mat),n)

def screw(a,n,r):
    a=Vector(a);n=Vector(n).normalized()
    rod(a-n*r*.6,a+n*r*.36,r,brass,24)
    ring(a+n*r*.31,n,r*.79,r*.088,iron)
    u=Vector((.763,.04,.51));u=(u-u.dot(n)*n).normalized()
    rod(a+n*r*.35-u*r*.61,a+n*r*.35+u*r*.61,r*.081,iron,8)

def bone(a,b,r,q,mat,tip,pad):
    axis=b-a
    length=axis.length
    h=axis.normalized()
    s=.011
    prof=[(0,s),(.59*r,s),(.87*r,.074*length),(.995*r,.21*length),(r,.36*length),(.954*q,.77*length),(.903*q,.89*length)]
    prof+=([(.7*q,.962*length),(.42*q,.991*length),(0,length)]
           if tip else [(.66*q,.95*length),(0,.976*length)])
    body=align(lathe("knuckle",a,prof,mat,32),axis)
    for t,rr,m in [(.21,.992*r,brass),(.241,.996*r,pad),(.27,r,brass)]:
        ring(a+axis*t,h,rr,.0043,m)
    if not tip:
        ring(a+axis*.78,h,.957*q,.0062,brass)
    # A thin gold inlay set flush on the front of each carved segment.
    outside=Vector((0,-1,0));outside=(outside-h.dot(outside)*h).normalized()
    if abs(h.y)<.74:
        line("inlay",[a+axis*.32+outside*r,a+axis*.49+outside*(.69*r+.31*q),a+axis*.71+outside*q*.971],.0038,brass)
    if tip:
        peb=pearl(a+axis*.683+outside*q*.894,q*.52,pad)
        align(peb,axis)
        peb.scale=(.53,.28,1.23)
    else:
        pearl(b,q*.834,iron)
        screw(b+Vector((0,-q*.779,0)),(0,-1,0),q*.448)
    return body

def hand(sign):
    # Two silhouettes, not duplicate reversed hands. The near index fingers
    # touch the strand; each middle joint rests at a slightly different angle.
    def P(x,y,z):
        return Vector((sign*x,y,sign*z+(-.22*y if sign==1 else -.11*y)))
    mat,trim,decor=(walnut,cedar,ruby) if sign==1 else (ivory,chine,lapis)
    # A sleeve of brass rings rolled onto a tinted cuff.
    a=P(-3.61,0,-.786);w=P(-1.94,0,-.555)
    axis=w-a
    l=axis.length
    v=axis.normalized()
    sleeve=align(lathe("sleeve",w,[(.364,-l),(.398,-.705),(.364,-.55),(.326,-.461),(.274,-.296),(.266,-.075),(.236,0),(0,0)],trim),v)
    for t,r in [(-.607,.388),(-.503,.348),(-.454,.321),(-.358,.296),(-.181,.264),(-.109,.263),(-.038,.255)]:
        ring(w+v*t,v,r,.014,brass)
    for i in range(21):
        u=tau*i/21
        dv=Vector((0,1,0))*cos(u)+v.cross(Vector((0,1,0)))*sin(u)
        pearl(w-v*.247+dv*.27,.022,decor if i%3==0 else brass)
    pearl(w,.263,brass)
    screw(w+Vector((0,-.247,0)),(0,-1,0),.105)
    # Palm built in slices rounded off over a brass underframe.
    pts=[];faces=[]
    for j,(x,z,r,h) in enumerate([(-1.99,-.566,.141,.111),(-1.866,-.544,.258,.182),(-1.691,-.531,.331,.204),(-1.504,-.519,.37,.198),(-1.323,-.484,.389,.155),(-1.236,-.467,.373,.115),(-1.194,-.452,.29,.071),(-1.18,-.451,.001,.001)]):
        for i in range(48):
            t=tau*i/48
            y=r*cos(t)
            pts.append(P(x,y,z+h*sin(t)-.056*(y/.4)**2))
            if j:
                u=(j-1)*48+i;l=(j-1)*48+(i+1)%48
                faces.append((u,l,l+48,u+48))
    mesh("palm",pts,faces,mat)
    axis=[(-1.85,-.541,.247),(-1.67,-.516,.328),(-1.504,-.509,.371),(-1.32,-.485,.388),(-1.244,-.478,.376)]
    line("palm seam",[P(x,-r,z) for x,z,r in axis],.012,brass)
    for t in range(4):
        c=P(-1.736+t*.114,-.313-t*.024,-.541+t*.014)
        screw(c,(0,-1,0),.025)
    # Cupped second through fourth fingers, then the extended index.
    if sign==1:
        tips=[(-.263,-.256,-.161),(-.423,.036,-.337),(-.643,.235,-.412),(-.85,.408,-.444)]
        hinges=[(-.814,-.297,-.364),(-.845,-.059,-.536),(-.927,.172,-.591),(-1.02,.368,-.634)]
        lasts=[(-.49,-.297,-.252),(-.58,.007,-.497),(-.753,.232,-.589),(-.94,.399,-.593)]
    else:
        tips=[(-.254,-.296,-.135),(-.398,-.056,-.352),(-.646,.178,-.543),(-.842,.405,-.574)]
        hinges=[(-.789,-.301,-.318),(-.853,-.097,-.526),(-.945,.161,-.681),(-1.062,.379,-.657)]
        lasts=[(-.456,-.312,-.196),(-.546,-.056,-.492),(-.684,.183,-.675),(-.88,.401,-.689)]
    for i in reversed(range(4)):
        start=P(-1.263-.055*(i==3),-.29+i*.197,-.459-.011*i)
        chain=[start,P(*hinges[i]),P(*lasts[i]),P(*tips[i])]
        for j in range(3):
            p=.103-.007*i-.009*j
            bone(chain[j],chain[j+1],p,p*.882,mat,j==2,decor)
    a=P(-1.722,-.188,-.437)
    b=P(-1.413,-.408,-.238)
    c=P(-1.176,-.425,-.152)
    d=P(-.976,-.392,-.118 if sign==1 else -.196)
    for j,(a,b) in enumerate([(a,b),(b,c),(c,d)]):
        bone(a,b,.137-j*.017,.111-j*.012,mat,j==2,decor)
    return P(*tips[0])

left=hand(1)
right=hand(-1)
hands=set(scene.objects)

# Shadowed pipes of the old fairground organ, vanishing into rafters.
block("back",(0,4.8,0),(18,.23,10),backing)
for i in range(-21,22):
    x=i*.221
    y=3.21+.28*cos(i*.52)
    z=.851+.384*sin(i*.509)+.377*cos(i*.274)+.284*abs(x)
    mat=old if i%4 else copper
    rod((x,y,-4),(x,y,z),.086,mat)
    for h in [z-.034,z-.107,z-.279,-.829,-.88]:
        rim((x,y,h),.089,.006,brass)
    block("mouth",(x,y-.084,z-.161),(.092,.008,.048),ebony,.003)
    if i%3==0:
        block("lit slit",(x,y-.09,z-.168),(.077,.005,.009),ember,.001)
    if i%2:
        rod((x,1.761,-3),(x,1.761,2.91),.0026,brass,8)
for j in [-1,1]:
    for i in range(3):
        rad=1.843+.078*i
        line("gallery",[(j*(2.769-rad*cos(.047*k)),1.97,-.643+rad*sin(.047*k)) for k in range(39)],.012 if i!=1 else .032,brass if i!=1 else paint,False)
for j in range(89):
    p=(rnd.uniform(-3.6,3.6),rnd.uniform(.66,4.21),rnd.uniform(-1.995,2.15))
    pearl(p,rnd.uniform(.002,.015),ember)
cabinet=set(scene.objects)-hands
light((.4,1.16,2.11),(0,0,-.12),(1,.544,.245),204,1.29,.679)
light((-1.671,-1.221,1.317),(-1,0,-.243),(1,.617,.32),49,1.43,.288)
light((1.177,-1.56,1.925),(.972,0,.347),(.294,.583,1),98,1.933,1.21)
light((.91,1.321,-1.667),(1.21,0,.711),(.164,.439,1),117,1.71,1.508)
light((-.391,2.349,.037),(-.17,3.48,.513),(.173,.439,1),26,.923,1.186)
# Warm light held just in the gap. The thread is added through the lens.
point=bpy.data.lights.new("ember","POINT")
point.energy=3.391;point.color=(1,.431,.113);point.shadow_soft_size=.126
key=put("inside",point)
key.location=(0,-.325,0)
cam=put("the pin",bpy.data.cameras.new("organ loft"))
cam.data.lens=54
cam.location=(.013,-6.93,1.18)
focus=Vector((0,-.234,0))
cam.rotation_euler=(focus-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.dof.use_dof=True
cam.data.dof.focus_distance=(cam.location-focus).length
cam.data.dof.aperture_fstop=.44
cam.data.dof.aperture_blades=8
scene.camera=cam
bpy.context.view_layer.update()
def anchor(v):
    p=world_to_camera_view(scene,cam,Vector(v))
    return [round(p.x,7),round(1-p.y,7),round(p.z,6)]
pins={"cedar":left,"china":right,"centre":key.location}
receipt={k:anchor(v) for k,v in pins.items()}
receipt.update(objects=len(scene.objects),samples=samples,version=bpy.app.version_string)
if beat:
    for ob in hands:ob.hide_render=True
else:
    for ob in cabinet:ob.visible_camera=False
    scene.render.film_transparent=True
    scene.render.image_settings.color_mode="RGBA"
print(receipt,flush=True)
bpy.ops.render.render(write_still=True)
with dest.with_suffix(".json").open("x") as out:
    json.dump(receipt,out)
