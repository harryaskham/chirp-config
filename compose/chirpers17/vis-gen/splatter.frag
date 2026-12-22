#version 330
in vec2 xy;
in vec3 pigment;
out vec4 color;
void main(){
    float heat=max(.0,1.-dot(xy,xy));
    color=vec4(pigment*heat*heat,0.);
}
