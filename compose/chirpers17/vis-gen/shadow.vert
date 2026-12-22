#version 330
in vec3 point;
in vec2 tag;
uniform mat4 bones[84];
void main(){
    vec3 p=(bones[int(tag.y)+gl_InstanceID*28]*vec4(point,1.)).xyz;
    gl_Position=vec4((p.xz+vec2(.6,.8)*p.y+1.)/6.5,-p.y*.2,1.);
}
