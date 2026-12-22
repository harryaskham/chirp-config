#version 330
#include night
#include spin
out vec2 uv;
flat out vec3 emission;
void main(){
    Piece piece=raiseGlass();
    vec2 q=vec2(float(gl_VertexID%2),float(gl_VertexID/2))*2.-1.;
    uv=q;
    vec3 lamp=vec3(-2.6,5.1,.62);
    vec3 L=normalize(lamp-piece.center);
    vec3 R=reflect(-L,piece.up);
    float distance=piece.center.y/max(.0001,-R.y);
    vec3 center=piece.center+R*distance;
    if(R.y>=-.05||distance>7.||distance<.03||piece.seal<.01){
        gl_Position=vec4(2.,2.,2.,1.);emission=vec3(0.);return;
    }
    // Foreshorten the footprint along the slant. Conserve power as the
    // grazing beam spreads over more of the parquet.
    vec2 axis=normalize(R.xz+vec2(.0001));
    float width=.081+.009*distance;
    vec2 offset=axis*width*q.x/abs(R.y)+vec2(-axis.y,axis.x)*q.y*width;
    center.xz+=offset;center.y=.004;
    float flux=abs(dot(L,piece.up)*R.y)*piece.seal*piece.seal;
    emission=mix(vec3(.11,.73,1.),milk,site.z)*flux*(.32+.71*piece.hit+seq[4].z);
    gl_Position=project(center);
}
