#version 430
// One generation. The rule is two bit masks; dead cells pass through a few refractory states before they can be born again.
layout(local_size_x=8,local_size_y=8,local_size_z=8) in;
#include "common.glsl"
layout(binding=0,rgba16f) writeonly uniform image3D dst; // state 1 alive..0 empty, born s, died s, generation
uniform sampler3D src;
uniform int live,born,faces,seedKind,gen;uniform float states,now;
bool on(ivec3 p){ivec3 s=textureSize(src,0);return texelFetch(src,(p+s)%s,0).r>.999;} // the world is a torus: no edges, no centre
void main(){
    ivec3 p=ivec3(gl_GlobalInvocationID),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    if(seedKind>0){
        ivec3 q=abs(2*p+1-s)/2;bool a=false; // eightfold symmetric about the centre
        if(seedKind==1)a=all(lessThan(q,ivec3(1)));
        if(seedKind==2)a=all(lessThan(q,ivec3(7)))&&hash(vec3(q)+.5)>.55;
        if(seedKind==3)a=((q.x<1&&q.y<1)||(q.y<1&&q.z<1)||(q.x<1&&q.z<1))&&hash(vec3(q.x+q.y+q.z,1.,2.))>.35;
        if(seedKind==4){int m=max(q.x,max(q.y,q.z));a=m==s.x/5&&hash(vec3(q)+.5)>.93;}
        if(seedKind==5)a=hash(vec3(q/2)+.5)>.505;
        if(seedKind==6)a=(q.y<1&&hash(vec3(q.x/3,q.z/3,3.))>.80)||(q.x<1&&q.z<1);
        imageStore(dst,p,a?vec4(1.,now,-9.,0.):vec4(0.,-9.,-9.,0.));return;}
    vec4 c=texelFetch(src,p,0);int n=0;
    if(faces==1)n=int(on(p+ivec3(1,0,0)))+int(on(p-ivec3(1,0,0)))+int(on(p+ivec3(0,1,0)))+int(on(p-ivec3(0,1,0)))+int(on(p+ivec3(0,0,1)))+int(on(p-ivec3(0,0,1)));
    else for(int z=-1;z<=1;z++)for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++)if(x!=0||y!=0||z!=0)n+=int(on(p+ivec3(x,y,z)));
    if(c.r>.999){if((live>>n&1)==0){c.r=1.-1./states;if(states<1.5)c.r=0.;c.b=now;}}
    else if(c.r>.001)c.r=max(0.,c.r-1./states);
    else if((born>>n&1)==1){c=vec4(1.,now,-9.,float(gen));}
    imageStore(dst,p,c);
}
