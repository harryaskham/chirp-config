#version 330
in vec3 pos,normal,tags;
in vec4 root,turn;
uniform mat3 basis,sun;
uniform vec3 eye;
uniform bool depthOnly;
out vec3 P,N,mark,atlas;
out float flare;
flat out int serial;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 world(vec3 v){
    v.xz=rot(turn.z)*v.xz;
    v.yz=rot(turn.y)*v.yz;
    v.xy=rot(turn.x)*v.xy;
    return v;
}
void main(){
    P=root.xyz+root.w*world(pos);
    N=world(normal);mark=tags;flare=turn.w;serial=gl_InstanceID;
    vec3 light=sun*P/vec3(13.,13.,-24.);
    atlas=.5+.5*light;
    vec3 q=basis*(P-eye);
    gl_Position=depthOnly?vec4(light,1.):vec4(q.xy*vec2(1.31,2.329),-1.004*q.z-.302,-q.z);
}
