#version 430
// 3D air: advect velocity and dye (MacCormack on dye), add buoyancy, jets, vorticity confinement; solid plate at rest.
layout(local_size_x=8,local_size_y=8,local_size_z=8) in;
#include "common.glsl"
layout(binding=0,rgba16f) writeonly uniform image3D velOut;
layout(binding=1,rgba16f) writeonly uniform image3D dyeOut;
uniform sampler3D vel,dye;
uniform float dt,confine,lift,fade,clock;
uniform vec4 jetPos[10];   // xyz in cells, radius
uniform vec4 jetVel[10];   // xyz cells/step, dye strength
uniform vec4 jetInk[10];
uniform vec3 slab,slabHalf;uniform float still;
vec3 V(ivec3 p){return texelFetch(vel,clamp(p,ivec3(0),textureSize(vel,0)-1),0).xyz;}
vec3 curl(ivec3 p){vec3 x=V(p+ivec3(1,0,0))-V(p-ivec3(1,0,0)),y=V(p+ivec3(0,1,0))-V(p-ivec3(0,1,0)),z=V(p+ivec3(0,0,1))-V(p-ivec3(0,0,1));
    return .5*vec3(y.z-z.y,z.x-x.z,x.y-y.x);}
void main(){
    ivec3 p=ivec3(gl_GlobalInvocationID),s=imageSize(velOut);if(any(greaterThanEqual(p,s)))return;
    vec3 x=vec3(p)+.5,n=vec3(s);vec3 u=V(p);
    vec3 b=x-dt*texture(vel,(x-.5*dt*u)/n).xyz;
    vec3 v=texture(vel,b/n).xyz;
    vec4 d0=texture(dye,b/n);
    // Limited back-and-forth correction keeps filaments from blurring away.
    vec3 f=b+dt*texture(vel,b/n).xyz;vec4 e=texelFetch(dye,p,0)-texture(dye,f/n);
    vec4 lo=vec4(1e9),hi=vec4(-1e9);ivec3 g=ivec3(floor(b-.5));for(int i=0;i<8;i++){vec4 q=texelFetch(dye,clamp(g+ivec3(i&1,(i>>1)&1,i>>2),ivec3(0),s-1),0);lo=min(lo,q);hi=max(hi,q);}
    vec4 d=clamp(d0+.5*e,lo,hi);
    vec3 w=curl(p);vec3 gr=vec3(length(curl(p+ivec3(1,0,0)))-length(curl(p-ivec3(1,0,0))),length(curl(p+ivec3(0,1,0)))-length(curl(p-ivec3(0,1,0))),length(curl(p+ivec3(0,0,1)))-length(curl(p-ivec3(0,0,1))));
    v+=dt*confine*cross(gr/(length(gr)+1e-4),w);
    v.y+=dt*lift*d.a;
    for(int i=0;i<10;i++){float r=length(x-jetPos[i].xyz)/jetPos[i].w;if(r>2.5)continue;float a=exp(-r*r*1.6)*(.45+1.1*fbm(x*.34+vec3(clock*41.,-clock*29.,float(i)*9.),3));
        vec3 wob=.35*(hash3(vec3(floor(clock*30.),float(i),1.))-.5)*length(jetVel[i].xyz);
        v=mix(v,jetVel[i].xyz+wob,a*min(1.,length(jetVel[i].xyz)*2.));d+=vec4(jetInk[i].rgb,1.)*a*jetVel[i].w;}
    d*=fade;v*=.9988;
    vec3 q=abs(x-slab)-slabHalf;float in_=max(q.x,max(q.y,q.z));
    if(in_<0.){v=vec3(0.);d*=.7;}else if(in_<2.){v*=.6;}
    vec3 edge=min(x,n-x);float wall=min(edge.x,min(edge.y,edge.z));v*=smoothstep(0.,4.,wall);d*=mix(.9,1.,smoothstep(0.,6.,wall));
    imageStore(velOut,p,vec4(v,0.));imageStore(dyeOut,p,d);
}
