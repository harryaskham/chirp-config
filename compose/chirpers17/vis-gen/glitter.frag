#version 330
in vec2 uv;
flat in vec3 emission;
out vec4 color;
void main(){
    vec2 d=abs(uv);
    float spot=1.-smoothstep(.56,1.,max(d.x,d.y));
    color=vec4(emission*spot*(.26+.74*exp(-dot(d,d)*2.)),0.);
}
