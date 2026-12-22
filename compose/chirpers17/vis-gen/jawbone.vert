#version 330
uniform mat3 basis,turn,sun;
uniform vec3 eye;
uniform vec4 music[9];
uniform float lens;
uniform bool shadow;
in vec3 point,normal,tag;
out vec3 world,N,rest;
flat out vec3 label;
mat2 spin(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    int j=int(tag.y+.5);float t=music[0].x,wind=music[0].y;
    vec3 p=point,n=normal;
    if(j==1||j==8){
        mat2 q=spin(music[8].x);
        vec2 hinge=vec2(-.219,.076);
        float stretch=j==8?smoothstep(.197,.49,-p.y):1.;
        p.yz=mix(p.yz,hinge+q*(p.yz-hinge),stretch);n.yz=q*n.yz;
    }
    if(j==2||j==3){
        float side=j==2?-1.:1.;
        mat2 q=spin(side*(-.095+.123*sin(3.*t+side)+.239*music[2][j-2]-.144*music[4].x));
        vec2 hinge=vec2(side*.515,.41);
        p.xy=hinge+q*(p.xy-hinge);n.xy=q*n.xy;
    }
    if(j==4){
        float a=.017*sin(8.*t+tag.z*33.)+.051*wind+.087*music[2].w+.082*music[5].y;
        p+=smoothstep(.54,1.31,length(p.xy))*a*vec3(sign(p.x),.28+tag.z,-1.);
    }
    if(j==7){
        float swell=.103*music[1].x+.081*music[3].z+.036*music[3].x;
        p.xz+=swell*vec2(p.x,p.z+.71)*smoothstep(-2.11,-.55,p.y);
    }
    if(j==5||j==6){
        float u=tag.z/29.,s=j==5?-1.:1.;
        float pull=music[2][j-5]+.48*music[4].z+.32*music[3].x;
        p.y+=u*(.14*sin(2.*t+5.*u)+1.51*pull+.58*music[6].y);
        p.z+=u*(.67*sin(s*3.*t-5.*u)+.51*music[5].z);
    }
    label=tag;world=turn*p;rest=point;N=turn*n;
    vec3 v=basis*(world-eye);
    if(shadow){v=sun*world;gl_Position=vec4(v.xy/2.44,-v.z/7.,1.);}
    else gl_Position=vec4(v.xy*vec2(1.125,2.)*lens,-1.002*v.z-.051,-v.z);
}
