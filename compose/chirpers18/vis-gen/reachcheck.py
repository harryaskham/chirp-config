# Test swept contacts on rendered poses using evaluated world triangles.
import bpy,time,sys,numpy as np
from mathutils.bvhtree import BVHTree
sc=bpy.context.scene
groups={"mask":"head eye1 eye-1 lid1 lid-1 whistle","lock":"signal","shutters":"door1 door-1","house":"room passenger waving","bird":"swift wing1 wing-1 tip1 tip-1","pin":"pin","hand":"wrist-1 finger0 finger1 finger2 finger3"}
sceneParts={k:[] for k in groups}
deps=bpy.context.evaluated_depsgraph_get()
for obj in sc.objects:
    if obj.type not in ['MESH','CURVE']:continue
    for k,parts in groups.items():
        if obj.parent_bone not in parts.split():continue
        current=obj.evaluated_get(deps)
        mesh=current.to_mesh()
        if not mesh or not mesh.vertices:continue
        vs=np.ones((len(mesh.vertices),4),np.float32)
        vs[:,:3]=np.asarray([v.co[:] for v in mesh.vertices])
        triangles=np.asarray([tuple(p.vertices) for p in mesh.loop_triangles],dtype=np.int32)
        if len(triangles):sceneParts[k].append((obj,vs,triangles))
        current.to_mesh_clear()
print({k:len(p) for k,p in sceneParts.items()},flush=True)
def bake(k):
    xyz=[];tris=[];offset=0
    for o,vs,tr in sceneParts[k]:
        xyz.append(vs@np.array(o.matrix_world,dtype=np.float32)[:3].T)
        tris.append(tr+offset);offset+=len(vs)
    a=np.concatenate(xyz)
    return (a.min(axis=0),a.max(axis=0),a,np.concatenate(tris))
pairs=[('mask','lock'),('bird','house'),('pin','house'),('pin','shutters'),('mask','shutters'),('mask','house'),('shutters','house'),('bird','lock'),('bird','shutters'),('house','lock'),('hand','mask')]
bads={pair:[] for pair in pairs}
for n in range(sc.frame_start,sc.frame_end+1):
    sc.frame_set(n)
    boxes={k:bake(k) for k in groups};trees={}
    for x,y in pairs:
        a,A,*_=boxes[x];b,B,*_=boxes[y]
        if any(a>B) or any(b>A):continue
        for k in (x,y):
            if k not in trees:trees[k]=BVHTree.FromPolygons(boxes[k][2].tolist(),boxes[k][3].tolist(),all_triangles=True)
        ct=len(trees[x].overlap(trees[y]))
        if ct:bads[x,y].append((n,ct))
print('nonempty',[(k,len(v),v[0],v[-1],max(v,key=lambda pair:pair[1])) for k,v in bads.items() if v],flush=True)
