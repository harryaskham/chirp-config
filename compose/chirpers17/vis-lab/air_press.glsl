#version 430
// mode 0: divergence; 1: red-black relaxation; 2: subtract gradient.
layout(local_size_x=8,local_size_y=8,local_size_z=8) in;
layout(binding=0,rgba16f) uniform image3D vel;
layout(binding=1,rg32f) uniform image3D pre;   // pressure, divergence
uniform int mode,parity;
uniform vec3 slab,slabHalf;
ivec3 s;
bool solid(ivec3 p){vec3 q=abs(vec3(p)+.5-slab)-slabHalf;return max(q.x,max(q.y,q.z))<0.||any(lessThan(p,ivec3(0)))||any(greaterThanEqual(p,s));}
float P(ivec3 q,float c){return solid(q)?c:imageLoad(pre,q).r;}
void main(){
    s=imageSize(vel);ivec3 p=ivec3(gl_GlobalInvocationID);if(any(greaterThanEqual(p,s)))return;
    const ivec3 X=ivec3(1,0,0),Y=ivec3(0,1,0),Z=ivec3(0,0,1);
    if(mode==0){
        #define U(q,c) (solid(q)?0.:imageLoad(vel,q).c)
        float d=.5*(U(p+X,x)-U(p-X,x)+U(p+Y,y)-U(p-Y,y)+U(p+Z,z)-U(p-Z,z));
        imageStore(pre,p,vec4(imageLoad(pre,p).r*.92,d,0,0));
    }else if(mode==1){
        if(((p.x+p.y+p.z)&1)!=parity)return;
        vec2 c=imageLoad(pre,p).rg;
        float n=P(p+X,c.r)+P(p-X,c.r)+P(p+Y,c.r)+P(p-Y,c.r)+P(p+Z,c.r)+P(p-Z,c.r);
        imageStore(pre,p,vec4(mix(c.r,(n-c.g)/6.,1.55),c.g,0,0));
    }else{
        float c=imageLoad(pre,p).r;vec3 v=imageLoad(vel,p).xyz;
        v-=.5*vec3(P(p+X,c)-P(p-X,c),P(p+Y,c)-P(p-Y,c),P(p+Z,c)-P(p-Z,c));
        imageStore(vel,p,vec4(solid(p)?vec3(0.):v,0.));
    }
}
