#version 330
in vec2 st;
flat in vec3 energy;
out vec4 color;
void main(){color=vec4(energy*max(0.,1.-dot(st,st)),0.);}
