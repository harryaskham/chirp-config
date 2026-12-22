#version 330
uniform sampler2D chart;
in vec2 st;
flat in vec4 tint;
out vec4 result;
void main(){
    float a=max(0.,1.-dot(st,st));
    float vapor=texture(chart,st*.011+tint.w*.311).r;
    result=vec4(a*a*tint.rgb*(.32+vapor),0.);
}
