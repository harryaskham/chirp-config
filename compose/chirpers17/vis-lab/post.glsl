#version 430
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba8) writeonly uniform image2D dst;
uniform sampler2D src,bloom;
uniform int frame;
uniform float exposure,glow,grain,gate,fringe,vignette,contrast,saturation;
uniform vec3 tint;
vec3 agx(vec3 v){
    const mat3 m=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104);
    v=max(m*v,vec3(1e-10));v=clamp((log2(v)+12.47393)/16.5,0.,1.);
    vec3 a=v*v,b=a*a;
    v=15.5*b*a-40.14*b*v+31.96*b-6.868*a*v+.4298*a+.1191*v-.00232;
    float l=luma(v);v=pow(max(v,0.),vec3(contrast));l=luma(v);v=l+saturation*(v-l);
    const mat3 i=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116);
    return max(i*v,0.); // display-referred 2.2
}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    vec2 uv=(vec2(p)+.5)/vec2(s),f=uv-.5;f.x*=float(s.x)/float(s.y);
    float r2=dot(f,f);vec2 d=(uv-.5)*r2*fringe;
    vec3 c=vec3(textureLod(src,uv+d,0.).r,textureLod(src,uv,0.).g,textureLod(src,uv-d,0.).b);
    vec3 h=textureLod(bloom,uv,0.).rgb;
    c=mix(c,h,glow*vec3(1.,.72,.55)); // halation leans red like a film base
    c*=exposure*tint*mix(1.,1./sq(1.+1.7*r2),vignette);
    c=agx(c);
    rng(uvec2(p),uint(frame));
    float g=(rnd()+rnd()+rnd()+rnd()-2.)*.7;
    float l=luma(c);c+=g*grain*sqrt(max(l*(1.05-l),.0004));
    c+=(vec3(rnd(),rnd(),rnd())+vec3(rnd(),rnd(),rnd())-1.)/255.;
    imageStore(dst,p,vec4(clamp(c*gate,0.,1.),1.));
}
