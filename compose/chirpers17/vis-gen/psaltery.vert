#version 330
// One parametric frame at each ring of the spine, string, lancets and wire bindings.
in vec3 ring;
uniform int kind;
uniform vec3 strings[6],bow,eye;
uniform mat3 basis;
uniform vec4 clock;
uniform float pin;
uniform vec2 roll;
out vec3 P,N,T,carve;
flat out vec4 voice;
const float PI=3.14159265;

vec3 rib(float u,float side,float j,float depth,vec3 hit){
    float q=j/5., node=sin(PI*u), t=clock.x-80.;
    float wind=.09*sin(1.37*t-3.9*u+q)+.063*clock.z;
    float open=.51+.42*smoothstep(0.,1.67,t)-.36*smoothstep(7.1,8.,t);
    float flex=hit.x*(.4+.16*side*hit.z);
    float x=.69+.33*q+(5.27-1.6*q)*u-.67*node+.11*hit.x*u;
    float y=-.51+.25*q+(2.94-4.17*q)*open*u+node*(.48+.13*q+.062*bow.x);
    y+=u*(.16*bow.z+wind+flex)-.37*sin(PI*2.*u)*open;
    float z=-.37+.88*q+node*(.68+.13*side*bow.y)+u*(.43*wind+.26*flex+.16*side);
    float latch=smoothstep(.0,.2,roll.x-min(j,4.)*.2);
    float turn=latch*(.98+.07*j)+.063*roll.y;
    float root=.69+.33*q;
    z-=(x-root)*sin(turn);
    x=root+(x-root)*cos(turn);
    return vec3(side*x,y,z+depth);
}
vec3 shaft(float u,float side,float j,float at,vec3 hit){
    if(kind==0)return rib(u,side,j,.0,hit);
    if(kind==1){
        vec3 a=rib(.025,side,j,.168,hit),b=rib(.954,side,j,.043,hit);
        vec3 p=mix(a,b,u);
        p.y+=sin(PI*u)*(.217*hit.x+.037*bow.x);
        p.z+=sin(PI*u)*(.17+.12*hit.y)+.024*sin(PI*(j+2.)*u)*hit.y;
        return p;
    }
    if(kind==2){
        vec3 a=rib(at,side,j,.0,hit);
        float length=.42+.66*sin(PI*at)+.15*hit.y;
        vec3 tip=vec3(side*length,.12-.46*j*.2-.21*length,-.26-.077*j);
        return a+u*tip+sin(PI*u)*vec3(.0,.139,.097);
    }
    if(kind==3)return rib(at+(u-.5)*.009,side,j,.0,hit);
    if(kind==4)return mix(vec3(.69*side,-.51,-.37),vec3(1.02*side,-.26,.51),1.38*u-.21);
    // The open rim sits forward of the shared spindle. A separate crown of pins turns under it.
    vec3 centre=vec3(side*1.09,-.211,.775);
    float angle=(kind==5?u:at)*2.*PI+side*(.19*clock.y+.08*pin);
    float radius=kind==5?.283:.237+u*(.093+.053*pin);
    return centre+radius*vec3(cos(angle),sin(angle),0.);
}
void main(){
    int id=gl_InstanceID%12;
    float side=id<6?-1.:1.;int slot=id%6;
    float j=float(slot),u=ring.x;
    float index=float(gl_InstanceID/12);
    float at=kind==2?.077+.034*index:.064+.048*index;
    if(kind>=4){side=gl_InstanceID%2==0?-1.:1.;at=float(gl_InstanceID/2)/12.;}
    vec3 hit=strings[slot];
    float forte=hit.y*(.7+.3*side*hit.z);
    vec3 p=shaft(u,side,j,at,hit);
    T=normalize(shaft(u+.002,side,j,at,hit)-shaft(u-.002,side,j,at,hit));
    vec3 b=normalize(cross(vec3(0.,0.,1.),T));
    vec3 n=cross(T,b);
    float tilt=kind==2?.28+.49*at-.23*u+.16*hit.x:
               .24*sin(j+u*5.+clock.x*1.33)+.061*bow.x;
    if(kind>=4)tilt=.0;
    vec3 U=cos(tilt)*b+sin(tilt)*n,V=cos(tilt)*n-sin(tilt)*b;
    vec2 size=vec2(.137,.102)*(.4+.91*(1.-u));
    if(kind==1)size=vec2(.012+.003*bow.y+.004*forte);
    if(kind==2)size=vec2(.082,.034)*(.44+.56*sin(PI*pow(u,.65)))*(1.12-.56*u);
    if(kind==3)size=vec2(.137,.102)*(1.5-.81*at);
    if(kind==4)size=vec2(.161,.155)*(.96+.09*cos(33.*u));
    if(kind==5)size=vec2(.052,.093);
    if(kind==6)size=vec2(.025,.079);
    if(kind!=5)size*=max(.003,smoothstep(.0,.041,u)*smoothstep(.0,.116,1.-u));
    P=p+U*size.x*ring.y+V*size.y*ring.z;
    N=normalize(U*size.y*ring.y+V*size.x*ring.z);
    carve=vec3(u,ring.y,index);
    voice=vec4(forte,side,j,hit.x);
    vec3 q=basis*(P-eye);
    gl_Position=vec4(q.xy*vec2(.5625,1.)*2.48,-1.002*q.z-.121,-q.z);
}
