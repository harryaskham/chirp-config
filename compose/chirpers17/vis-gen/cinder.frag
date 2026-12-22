#version 330
in vec2 st;
in vec3 flux;
out vec4 color;
void main(){color=vec4(flux*exp(-3.*dot(st,st)),0.);}
