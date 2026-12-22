#version 430
layout(local_size_x=8,local_size_y=8,local_size_z=8) in;
layout(binding=0,r8) writeonly uniform image3D dst;
uniform sampler3D src;uniform float now;
void main(){ivec3 p=ivec3(gl_GlobalInvocationID),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;float m=0.;
    for(int z=0;z<4;z++)for(int y=0;y<4;y++)for(int x=0;x<4;x++){vec4 c=texelFetch(src,p*4+ivec3(x,y,z),0);if(c.r>.999||now-c.b<.4)m=1.;}
    imageStore(dst,p,vec4(m));}
