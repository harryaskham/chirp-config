#version 330
in vec4 stem,habit;
out vec2 section;
out float onset;
flat out vec4 prism;
void main(){
    float side=float(gl_VertexID/2)*2.-1.,u=float(gl_VertexID%2);
    vec2 along=vec2(cos(stem.z),sin(stem.z)),across=vec2(-along.y,along.x);
    float r=habit.x;
    vec2 p=stem.xy+stem.w*u*along+r*side*across;
    gl_Position=vec4(p/vec2(2.125,1.25),0.,1.);
    section=vec2(u,side);onset=mix(habit.y,habit.z,u);
    prism=vec4(across,r,habit.w);
}
