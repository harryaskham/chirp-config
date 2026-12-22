#version 330
#include night
#include spin
in vec4 corner;
in float material;
out vec3 P;
out vec2 st;
out float bevel;
flat out vec3 N,edge;
flat out vec4 data;
flat out int face;
void main(){
    Piece tile=raiseGlass();
    vec2 local=corner.xy;vec2 a=normalize(site.xy);
    // Compensate for unequal radial and azimuthal scales approaching the
    // pole, but leave a crown opening rather than fold slivers over the top.
    float horizontal=sqrt(max(.118,1.-.965*dot(site.xy,site.xy)));
    vec2 stretch=mix(vec2(1.),vec2(.904/horizontal,.904*horizontal),tile.seal);
    vec2 uv=vec2(dot(a,local),dot(vec2(-a.y,a.x),local))*stretch*radius;
    P=tile.center+tile.across*uv.x+tile.along*uv.y+tile.up*corner.z;
    N=tile.up;edge=tile.along;data=vec4(tile.seal,tile.edge,tile.hit,site.z);
    face=int(material);st=(site.xy+local)*radius;bevel=corner.w;
    gl_Position=project(P);
}
