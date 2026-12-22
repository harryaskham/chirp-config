#version 330
in vec2 position;
flat in float height;
out float surface;
void main(){
    float q=dot(position,position);
    // Clipped sphere, finite contact angle at the glass.
    surface=height*max(0.,(sqrt(max(0.,1.-.84*q))-.4)/.6);
}
