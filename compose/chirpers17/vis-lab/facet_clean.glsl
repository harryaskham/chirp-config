#version 430
// Averages sampling noise between pixels whose light crosses the same faces in the same order. Nothing is borrowed over an edge, seen directly or through the glass.
layout(local_size_x=8,local_size_y=8) in;
layout(binding=0,rgba32f) readonly uniform image2D src;
layout(binding=1,rgba32ui) readonly uniform uimage2D sig;
layout(binding=2,rgba32f) writeonly uniform image2D dst;
uniform int stride;uniform float keep;
vec3 tone(vec3 c){return c/(1.+max(c.r,max(c.g,c.b)));}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(src);if(any(greaterThanEqual(p,s)))return;
    uvec4 me=imageLoad(sig,p);vec3 c=imageLoad(src,p).rgb,a=c;float w=1.;
    for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++){if(x==0&&y==0)continue;ivec2 q=p+ivec2(x,y)*stride;if(any(lessThan(q,ivec2(0)))||any(greaterThanEqual(q,s)))continue;
        uvec4 u=imageLoad(sig,q);if(u.x!=me.x||u.y!=me.y)continue;
        vec3 v=imageLoad(src,q).rgb,e=tone(v)-tone(c);
        float k=exp(-float(x*x+y*y)*.22)*(u.z==me.z?1.:.12)*(u.w==me.w?1.:.4)*exp(-dot(e,e)*keep);a+=k*v;w+=k;}
    imageStore(dst,p,vec4(a/w,1.));
}
