#version 430
// Local maximum of the relief over 16x16 texels and their neighbours: lets rays skip the air between teeth.
layout(local_size_x=8,local_size_y=8) in;
layout(binding=0,r16f) writeonly uniform image2D dst;
uniform sampler2D relief;
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=textureSize(relief,0);float m=-1.;
    for(int y=-8;y<24;y+=2)for(int x=-8;x<24;x+=2)m=max(m,texelFetch(relief,(p*16+ivec2(x,y)+s)%s,0).r);
    imageStore(dst,p,vec4(m));
}
