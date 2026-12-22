#version 330
// pose
in vec3 point;
in vec2 coord,side;
out vec2 st,wing;
out vec3 position,local;
void main(){
    st=coord;wing=side;local=point;
    vec3 p=fan(point,side.x,side.y,coord.x);
    position=perch(p);
    gl_Position=plate(p);
}
