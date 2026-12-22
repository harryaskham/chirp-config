#version 330
in vec3 corner,normal,origin,dimensions,rotor,info;
uniform vec3 eye;
uniform mat3 basis,sun;
uniform bool depthOnly;
out vec3 tap;
uniform vec4 cue;
out vec3 P,N,local;
flat out vec3 tag,scale;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 warp(vec3 p){
    p.yz=rot(rotor.z)*p.yz;
    p.xz=rot(rotor.y)*p.xz;
    p.xy=rot(rotor.x)*p.xy;
    return p;
}
void main(){
    scale=dimensions*.5;
    float chamfer=min(.093,.231*min(scale.z,min(scale.x,scale.y)));
    local=sign(corner)*(scale-(2.-abs(corner))*chamfer);
    N=normalize(warp(normal));
    P=origin+warp(local);tag=info;
    vec3 q=basis*(P-eye);
    vec3 lamp=sun*(P-vec3(0.,0.,-6.))/vec3(19.,19.,-92.);
    tap=.5+.5*lamp;
    gl_Position=depthOnly?vec4(lamp,1.):vec4(q.xy*vec2(.5625,1.)*cue.x,-1.002*q.z-.121,-q.z);
}
