#version 430
// Optical depth toward two lamps, integrated through the dye at half resolution.
layout(local_size_x=8,local_size_y=8,local_size_z=8) in;
layout(binding=0,rg16f) writeonly uniform image3D dst;
uniform sampler3D dye;
uniform vec3 lampA,lampB,slab,slabHalf;uniform float thick;
float block(vec3 o,vec3 d){vec3 a=(slab-slabHalf-o)/d,b=(slab+slabHalf-o)/d;vec3 l=min(a,b),h=max(a,b);float n=max(max(l.x,l.y),l.z),f=min(min(h.x,h.y),h.z);return n<f&&f>0.?0.:1.;}
void main(){
    ivec3 p=ivec3(gl_GlobalInvocationID),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    vec3 n=vec3(textureSize(dye,0)),x=(vec3(p)+.5)/vec3(s)*n;vec2 t=vec2(0.);
    for(int l=0;l<2;l++){vec3 d=l==0?lampA:lampB;float h=2.2,u=1.2;for(int i=0;i<34;i++){vec3 q=(x+d*u)/n;if(any(lessThan(q,vec3(0.)))||any(greaterThan(q,vec3(1.))))break;float a=textureLod(dye,q,0.).a;t[l]+=a*a/(a+.22)*h;u+=h;h*=1.04;}
        t[l]=exp(-t[l]*thick)*block(x,d);}
    imageStore(dst,p,vec4(t,0,0));
}
