#version 430
// Two species on one plate. The pack smells the quarry and itself; the quarry smells food and runs from the pack.
layout(local_size_x=256) in;
#include "common.glsl"
layout(std430,binding=0) buffer Agents{vec4 a[];}; // xy pixels, heading, charge
layout(binding=0,r32ui) uniform uimage2DArray drop;
uniform sampler2D scent;   // r pack, g quarry, b charge, a food
uniform int tick,start;
uniform vec4 pace;         // pack speed, quarry speed, sense distance, sense angle
uniform vec4 will;         // turn, panic, scatter, whip
uniform vec4 lure[12];     // xy pixels, radius, strength of the note just struck there
uniform vec2 wind;
void main(){
    uint i=gl_GlobalInvocationID.x;if(i>=uint(a.length()))return;
    vec2 size=vec2(textureSize(scent,0));seed_=pcg(i*747u+uint(tick)*2891u);
    bool prey=i%6u==0u;vec4 q=a[i];
    if(start==1){
        vec2 c=lure[i%12u].xy;float r=sqrt(rnd())*size.y*.22,t=rnd()*TAU;
        a[i]=vec4(mod(c+r*vec2(cos(t),sin(t)),size),t+PI*.5,0.);return;}
    float reach=pace.z*(prey?1.35:1.),ang=pace.w*(prey?1.3:1.);
    float s[3];
    for(int k=0;k<3;k++){
        float t=q.z+float(k-1)*ang;vec4 v=textureLod(scent,(q.xy+reach*vec2(cos(t),sin(t)))/size,0.);
        s[k]=prey?v.g*.55+v.a*1.6-v.r*will.y:v.r*.8+v.g*1.9+v.a*.5;
        s[k]+=(rnd()-.5)*.02;
    }
    float turn=will.x*(.6+.8*rnd());
    if(s[1]<s[0]&&s[1]<s[2])q.z+=(rnd()<.5?-1.:1.)*turn;
    else if(s[0]>s[2])q.z-=turn*step(s[1],s[0]);else q.z+=turn*step(s[1],s[2]);
    q.z+=(rnd()-.5)*will.z;
    // On a snare, a tenth of the pack is thrown square across its own line.
    if(rnd()<will.w)q.z+=(rnd()<.5?-1.:1.)*1.35;
    float v=(prey?pace.y:pace.x)*(.75+.5*hash1(i));
    q.xy=mod(q.xy+v*vec2(cos(q.z),sin(q.z))+wind,size);
    q.w*=.984;
    for(int k=0;k<12;k++){
        if(lure[k].w<=0.)continue;
        vec2 d=q.xy-lure[k].xy;d-=size*round(d/size);
        if(dot(d,d)<sq(lure[k].z))q.w=max(q.w,lure[k].w);
    }
    ivec2 p=ivec2(q.xy);
    imageAtomicAdd(drop,ivec3(p,prey?1:0),256u);
    if(q.w>.02)imageAtomicAdd(drop,ivec3(p,2),uint(q.w*256.));
    a[i]=q;
}
