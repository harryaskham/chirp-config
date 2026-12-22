#version 330
uniform vec4 clockwork[4];
uniform mat3 basis;
uniform float lens;
uniform vec3 eye;
out vec2 st;
flat out vec3 energy;
float hash(float a){return fract(sin(a*37.14+14.3)*3135.61);}
void main(){
    float index=float(gl_InstanceID);
    vec4 drive=clockwork[0];
    float t=drive.x,m=drive.y;
    float a=hash(index),b=hash(index+3.7),c=hash(index+17.87),d=hash(index+37.23);
    st=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
    vec3 p,vel;
    float r=.002+.009*d;
    if(gl_InstanceID<768){
        p=vec3(9.*(a-.5),6.*(fract(b-t*(.87+.17*c)*(1.-m)+t*.09*m)-.5),5.*(c-.41));
        p.x+=.38*sin(t*1.31+b*6.);
        vel=mix(vec3(.63,-5.3,0.),vec3(.24,.64,.0),m);
        energy=mix(vec3(.13,.53,.83),vec3(.91,.23,.013),m)*(.107+.073*clockwork[2].z+.54*drive.z)*d;
        r*=.53;
    }else{
        int j=gl_InstanceID%3;
        float note=clockwork[3][j];
        float age=-log(max(.0001,note))*12./60.-.09*a;
        if(age<0.||age>.66){gl_Position=vec4(2.,2.,2.,1.);energy=vec3(0.);return;}
        vel=vec3((b-.5)*12.,(c-.4)*9.,(d-.21)*4.91);
        p=vec3(.0,.0,.43)+age*vel-vec3(0.,age*age*7.,0.);
        vel.y-=14.*age;
        energy=mix(vec3(.15,.81,1.),vec3(1.,.27,.033),step(.53,b+.32*m))*(.61+2.89*d)*exp(-age*5.);
    }
    vec3 v=basis*(p-eye);
    vec2 smear=(basis*vel).xy*.007;
    vec2 dir=normalize(smear+vec2(.00001));
    v.xy+=dir*st.x*(r+length(smear))+vec2(-dir.y,dir.x)*st.y*r;
    gl_Position=vec4(lens*.5625*v.x,lens*v.y,-1.001*v.z-.08004,-v.z);
}
