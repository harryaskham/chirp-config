#version 330
in vec2 uv,strength;
out vec4 density;
void main(){
    float w=max(0.,1.-dot(uv,uv));
    density=vec4(.27,.18,strength.y,.08)*w*strength.x;
}
