#version 430
// Ballistic droplets, closed form from the strike that threw them. Drawn as exposure-length streaks.
layout(local_size_x=256) in;
#include "common.glsl"
layout(binding=1,r32ui) uniform uimage2D sparks;
uniform vec4 throw_[16];  // x, z, age s, strength
uniform vec3 eye;uniform mat3 cam;uniform float lens,shutter,gravity,focus,aperture;
void main(){
    uint i=gl_GlobalInvocationID.x;vec4 e=throw_[i%16u];if(e.w<=.01)return;
    seed_=pcg(i*911u+uint(abs(e.x)*4096.+abs(e.y)*77777.));
    float life=.35+1.1*rnd();if(e.z>life||rnd()>e.w*1.1)return;
    float a=rnd()*TAU,up=.8+2.6*pow(rnd(),1.6),out_=(.15+1.0*rnd()*rnd());
    vec3 v=vec3(cos(a)*out_,up,sin(a)*out_)*(.6+.6*e.w),p0=vec3(e.x,.02,e.y);
    ivec2 s=imageSize(sparks);float drag=1.1+rnd();
    for(int k=0;k<10;k++){
        float t=e.z+shutter*(float(k)+rnd())/10.;float g=(1.-exp(-drag*t))/drag;
        vec3 p=p0+v*g+vec3(0,-gravity*(t-g)/drag,0);
        if(p.y<0.&&dot(p.xz,p.xz)<1.05)return;
        vec3 q=transpose(cam)*(p-eye);if(q.z>-.05)continue;
        vec2 f=q.xy/-q.z*lens;float coc=aperture*abs(-q.z-focus)/focus/-q.z*lens*float(s.y)*.5;
        float heat=exp(-t*2.2/life);
        int n=coc>1.?6:1;
        for(int j=0;j<n;j++){vec2 z=(f*float(s.y)+vec2(s))*.5+disk(rnd2())*coc;
            ivec2 x=ivec2(z);if(all(greaterThanEqual(x,ivec2(0)))&&all(lessThan(x,s)))imageAtomicAdd(sparks,x,uint(256.*heat*min(3.,.45/(-q.z))/float(n)*2.2));}
    }
}
