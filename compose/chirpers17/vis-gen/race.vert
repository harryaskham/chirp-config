#version 330
uniform mat4 bones[84];
uniform mat3 camera;
uniform vec3 eye;
uniform float lens, mirror;
in vec3 point, normal;
in vec2 tag;
out vec3 p,n,local;
flat out int surface,actor;
void main(){
    actor=gl_InstanceID;
    surface=int(tag.x);
    mat4 tr=bones[int(tag.y)+actor*28];
    p=(tr*vec4(point,1.)).xyz;
    local=point;
    n=normalize(mat3(tr)*normal);
    vec3 q=camera*(vec3(p.x,p.y*mirror,p.z)-eye);
    gl_Position=vec4(q.x*.5625*lens,q.y*lens,-1.002*q.z-.1001,-q.z);
}
