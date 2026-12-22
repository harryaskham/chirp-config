#version 330
in vec4 a,b;
in vec2 kind;
uniform vec3 center;
uniform float width;
uniform mat3 axis;
out vec2 point;
flat out vec4 ends;
flat out vec4 data;
void main(){
    vec3 p=axis*(a.xyz-center),q=axis*(b.xyz-center);
    vec2 e=q.xy-p.xy;
    float m=length(e);
    vec2 dir=m<.0001?vec2(1,0):e/m;
    float pad=max(a.w,b.w)+.055;
    float u=(gl_VertexID%2==0)?-.5:.5;
    float v=(gl_VertexID<2)?-1.:1.;
    vec2 pos=.5*(p.xy+q.xy)+dir*u*(m+2.*pad)+vec2(-dir.y,dir.x)*pad*v;
    point=pos;ends=vec4(p.xy,q.xy);data=vec4(a.w,b.w,kind);
    gl_Position=vec4(pos*vec2(2.,3.55555556)/width,0.,1.);
}
