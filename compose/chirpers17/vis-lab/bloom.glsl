#version 430
// 13-tap downsample / tent upsample pyramid; energy conserving, with firefly weighting on the first level.
layout(local_size_x=8,local_size_y=8) in;
layout(binding=0,rgba16f) uniform image2D dst;
uniform sampler2D src;
uniform int up,first;
uniform float spread;
uniform vec2 aniso;
vec3 t(vec2 u){return min(textureLod(src,u,0.).rgb,vec3(4e3));}
vec3 k(vec3 a,vec3 b,vec3 c,vec3 d){
    if(first==0)return .25*(a+b+c+d);
    vec4 w=1./(1.+vec4(dot(a,vec3(.3333)),dot(b,vec3(.3333)),dot(c,vec3(.3333)),dot(d,vec3(.3333))));
    return (a*w.x+b*w.y+c*w.z+d*w.w)/dot(w,vec4(1.));}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    vec2 uv=(vec2(p)+.5)/vec2(s),x=aniso/vec2(textureSize(src,0));vec3 o;
    if(up==0){
        vec3 a=t(uv+x*vec2(-2,2)),b=t(uv+x*vec2(0,2)),c=t(uv+x*vec2(2,2)),d=t(uv+x*vec2(-2,0)),e=t(uv),f=t(uv+x*vec2(2,0)),g=t(uv+x*vec2(-2,-2)),h=t(uv+x*vec2(0,-2)),i=t(uv+x*vec2(2,-2));
        vec3 j=t(uv+x*vec2(-1,1)),l=t(uv+x*vec2(1,1)),m=t(uv+x*vec2(-1,-1)),n=t(uv+x*vec2(1,-1));
        o=.5*k(j,l,m,n)+.125*(k(a,b,d,e)+k(b,c,e,f)+k(d,e,g,h)+k(e,f,h,i));
    }else{
        o=4.*t(uv);
        o+=2.*(t(uv+x*vec2(1,0))+t(uv-x*vec2(1,0))+t(uv+x*vec2(0,1))+t(uv-x*vec2(0,1)));
        o+=t(uv+x)+t(uv-x)+t(uv+x*vec2(1,-1))+t(uv+x*vec2(-1,1));
        o=mix(imageLoad(dst,p).rgb,o/16.,spread);
    }
    imageStore(dst,p,vec4(o,1.));
}
