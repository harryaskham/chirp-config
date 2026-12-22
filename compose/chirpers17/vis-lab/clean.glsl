#version 430
// Patch-matched averaging of sampling noise, before bloom and grade. A pixel only borrows from neighbours whose surroundings look the same.
layout(local_size_x=8,local_size_y=8) in;
layout(binding=0,rgba16f) writeonly uniform image2D dst;
uniform sampler2D src;uniform float sigma,lone;
ivec2 S;
vec3 tone(ivec2 p){vec3 c=texelFetch(src,clamp(p,ivec2(0),S-1),0).rgb;return c/(1.+max(c.r,max(c.g,c.b)));}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy);S=textureSize(src,0);if(any(greaterThanEqual(p,S)))return;
    vec3 me[9];for(int i=0;i<9;i++)me[i]=tone(p+ivec2(i%3-1,i/3-1));
    vec3 sum=me[4]*.35;float w=.35;
    for(int y=-3;y<=3;y++)for(int x=-3;x<=3;x++){if(x==0&&y==0)continue;
        float d=0.;for(int i=0;i<9;i++){vec3 e=tone(p+ivec2(x,y)+ivec2(i%3-1,i/3-1))-me[i];d+=dot(e,e);}
        float k=exp(-max(d/27.-2.*sigma*sigma,0.)/(.6*sigma*sigma))*exp(-float(x*x+y*y)/14.);
        sum+=k*tone(p+ivec2(x,y));w+=k;}
    vec3 c=sum/w;
    if(lone>0.){ // a pixel brighter than all but one of its neighbours is sampling, not light
        vec3 a=vec3(0.),b=vec3(0.);for(int i=0;i<9;i++)if(i!=4){vec3 v=me[i];b=max(b,min(v,a));a=max(a,v);}
        c=mix(c,min(c,b),lone);}
    c/=max(1.-max(c.r,max(c.g,c.b)),1e-3);
    imageStore(dst,p,vec4(c,1.));
}
