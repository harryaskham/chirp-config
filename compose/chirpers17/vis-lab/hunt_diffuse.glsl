#version 430
layout(local_size_x=8,local_size_y=8) in;
layout(binding=0,r32ui) uniform uimage2DArray drop;
layout(binding=1,rgba16f) writeonly uniform image2D dst;
uniform sampler2D scent;
uniform vec4 keep;       // decay of pack, quarry, charge, food
uniform float weight,spread;
uniform vec4 bait[12];   // xy pixels, radius, amount laid down
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    vec4 c=texelFetch(scent,p,0),b=vec4(0.);
    for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++)b+=texelFetch(scent,(p+ivec2(x,y)+s)%s,0);
    vec4 v=mix(c,b/9.,vec4(spread,spread,.75,.6));
    vec4 d=vec4(0.);
    for(int k=0;k<3;k++){d[k]=float(imageLoad(drop,ivec3(p,k)).r)/256.;imageStore(drop,ivec3(p,k),uvec4(0));}
    v=v*keep+d*weight;
    for(int k=0;k<12;k++){vec2 q=vec2(p)+.5-bait[k].xy;q-=vec2(s)*round(q/vec2(s));v.a+=bait[k].w*exp(-dot(q,q)/(bait[k].z*bait[k].z));}
    imageStore(dst,p,min(v,vec4(60.)));
}
