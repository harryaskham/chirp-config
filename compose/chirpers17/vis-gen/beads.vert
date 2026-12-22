#version 330
in vec2 centre,radii;
in float depth;
out vec2 position;
flat out float height;
void main(){
    position=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;
    vec2 p=centre+position*radii;
    gl_Position=vec4(p.x/32.,p.y/65.-1.,0.,1.);
    height=depth;
}
