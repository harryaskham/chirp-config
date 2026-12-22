#version 330
uniform vec4 music[18];
uniform mat3 basis;
uniform vec3 eye;
uniform float lens;
out vec3 world;
out vec2 uv;
const float tau=6.2831853,R=9.167324722;
void main(){
    vec2 v[6]=vec2[6](vec2(0,0),vec2(1,0),vec2(0,1),vec2(0,1),vec2(1,0),vec2(1,1));
    float j=float(gl_InstanceID);
    bool longshot=music[16].y>3.5;
    vec2 s=v[gl_VertexID];float k=music[16].x*60.+8799.5;
    float t=music[16].x,drive=music[17].x;
    float u=(floor(j/9.)+s.x)/(longshot?896.:192.);
    float x=2.*(mod(j,9.)+s.y)/9.-1.;
    float rise=music[12].x,gate=music[12].z;
    float f=sin(u*3.141592);
    vec3 p;
    if(!longshot){
        float a=8.4*u-2.71*t;
        float height=1.21+f*(.382+.19*sin(17.*u-t*3.6)+.181*gate+rise*.484);
        p=vec3(10.*u-5.,1.326+.216*sin(a)+.221*sin(14.*u-t*2.)+rise*.833,height);
        p.yz+=x*(.197+.045*sin(a)+.092*gate)*vec2(sin(8.*u+.68*t),cos(8.*u+.68*t));
        float envelope=sin(3.14159*clamp((k-9768.)/332.,0.,1.));
        p.z+=.064*sin(7.*u+t);p.x+=12.*(1.-smoothstep(.0,.252,envelope));
    }else{
        float a=47.8*u-.221*drive;
        float w=(.89+.36*sin(5.*a+3.*t)+.071*x*x)*smoothstep(.0,.039,u);
        float radius=12.33+1.36*cos(1.78*a)+.49*sin(6.*a+1.47*t)+w*x*sin(a*2.+3.*t);
        if(music[16].y>4.5)radius=5.34+.529*cos(a*3.)+.7*x*sin(3.*a);
        p=vec3(sin(a)*radius,R-cos(a)*radius,-3.8-94.*u+w*x*cos(2.*a+3.*t)+.93*sin(1.41*a+1.7*t));
    }
    world=p;uv=vec2(u,x);
    vec3 q=basis*(p-eye);
    gl_Position=vec4(q.xy*vec2(1.125,2.)*lens,-1.00071*q.z-.101,-q.z);
}
