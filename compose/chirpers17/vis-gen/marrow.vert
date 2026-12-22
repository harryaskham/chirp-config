#version 330
// Camera-space slab bounds and a rigid shaft frame. No volume swims when a finger flexes.
in vec4 base;
in vec3 tip;
in vec2 path;
uniform mat3 axis;
uniform vec3 center;
uniform float width;
out vec3 start;
flat out vec3 ray;
flat out vec2 station;
flat out float doseScale;
void main(){
    vec3 x=normalize(tip-base.xyz);
    vec3 z=normalize(cross(x,vec3(0.,1.,0.)));
    vec3 y=cross(z,x);
    mat3 local=transpose(axis*mat3(x,y,z));
    vec3 a=axis*(base.xyz-center),b=axis*(tip-center);
    float diameter=3.2*base.w;
    vec3 unit=vec3(length(tip-base.xyz),diameter,diameter);
    vec2 along=b.xy-a.xy;
    float len=length(along);
    vec2 dir=len>.0001?along/len:vec2(1.,0.);
    vec2 edge=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
    vec2 q=(a.xy+b.xy)*.5+dir*(.5*len+.5*diameter)*edge.x+vec2(-dir.y,dir.x)*.5*diameter*edge.y;
    start=(local*vec3(q-a.xy,0.))/unit+vec3(0.,.5,.5);
    ray=local[2]/unit;
    station=path;
    doseScale=1./base.w;
    gl_Position=vec4(q*vec2(2.,3.55555556)/width,0.,1.);
}
