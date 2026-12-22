#version 330
#include night
in vec3 corner;
in float alloy;
uniform vec3 eye,locks;
uniform float impacts[5];
uniform float lens;
uniform mat3 camera;
uniform mat4 head;
out vec3 p,n,q;
flat out int metal,actor,bone;
flat out mat3 basis;
void main(){
    // Leave room for the four rows of the original smoked glass visor.
    int col=gl_InstanceID%36, row=gl_InstanceID/36;
    int latitude=row<7?row-9:row-5;
    float lon=(float(col)+.5)*pi/18.;
    float lat=(float(latitude)+.5)*pi/18.;
    float seed=noise(vec2(float(col),float(row))+.5);
    float latch=locks[(col+2*row)%3];
    float wave=impacts[((13-row)*5)/14];
    float side=sign(lat);
    vec3 radial=vec3(sin(lon)*cos(lat),sin(lat),cos(lon)*cos(lat));
    vec3 right=vec3(cos(lon),0.,-sin(lon));
    vec3 up=cross(radial,right);
    // The first small move is a hinge. Only a tom can throw a panel clear.
    float lift=latch*(.021+.019*seed)+wave*(.043+.154*seed);
    vec3 centre=radial*(.161+lift);
    centre.x+=wave*(.071+.115*seed)*sin(lon);
    centre.y+=wave*(.033+.062*seed)*side;
    float arc=side*(latch*.158+wave*(.39+.72*seed));
    centre.xz=rot(arc)*centre.xz;
    vec3 scale=vec3(.01342*cos(lat),.01342,.010);
    vec3 local=corner*scale;
    vec3 normal=vec3(0.,0.,alloy==12.?-1.:1.);
    if(alloy==10.||alloy==11.){
        // A face has six vertices. The bevel and its cut edge share the same side.
        int sideIndex=(gl_VertexID-12)/12;
        vec2 direction=rot(float(sideIndex)*pi*.5)*vec2(0.,-1.);
        normal=normalize(vec3(direction,alloy==10.?1.4:0.));
    }
    mat2 yaw=rot(.34*latch*side+wave*(seed-.53)*6.1);
    mat2 tip=rot(latch*(seed-.5)*.48+wave*(seed-.31)*2.9);
    local.xz=yaw*local.xz;normal.xz=yaw*normal.xz;
    local.yz=tip*local.yz;normal.yz=tip*normal.yz;
    mat3 tangent=mat3(right,up,radial);
    local=tangent*local;normal=tangent*normal;
    local.xz=rot(arc)*local.xz;normal.xz=rot(arc)*normal.xz;
    p=(head*vec4(centre+local,1.)).xyz;
    basis=mat3(head);n=basis*normal;q=corner;
    actor=0;bone=2;metal=int(alloy);
    vec3 v=camera*(p-eye);
    gl_Position=vec4(lens*.5625*v.x,lens*v.y,-1.001*v.z-.08004,-v.z);
}
