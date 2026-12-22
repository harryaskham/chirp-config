#version 330
uniform vec4 music[9];
uniform vec3 eye;
uniform mat3 turn,basis;
uniform float lens;
out vec2 st;
flat out vec4 tint;
float id(float v){return fract(sin(v*7.71+17.44)*9271.7);}
void main(){
    vec2 corners[6]=vec2[6](vec2(-1,-1),vec2(1,-1),vec2(1,1),vec2(-1,-1),vec2(1,1),vec2(-1,1));
    vec2 q=corners[gl_VertexID];float i=float(gl_InstanceID),s=mod(i,2.)*2.-1.;
    float t=music[0].x,life=fract(id(i)+t*(.463+.31*id(i+8.)));
    vec3 noise=vec3(id(i+19.),id(i+23.),id(i+5.))-.5;
    vec3 p;vec2 radius;
    float e=music[0].y+.68*music[0].w+.171*music[3].z;
    if(i<432.){
        float f=fract(1.42*t+id(i+17.));
        p=vec3(s*(.154+.88*f),.071+.119*f+.23*sin(3.*f+noise.z*1.74)*f,1.68+f*.814);
        p+=noise*f*vec3(.67,.56,.73);
        radius=vec2(.039+.234*f*f);
        tint=vec4(vec3(.28,.39,.38)*(.001+e*.046)*sin(f*3.14),i);
        p=turn*p;
    }else{
        p=vec3(6.4*noise.x,life*4.-1.88,4.*noise.z+.6);
        p.x+=.342*sin(t+life*5.+9.*noise.z);p.z+=music[2].z*.31;
        radius=vec2(.00174+.004*id(33.+i),.005+.019*life*life+.024*music[5].y);
        tint=vec4(vec3(1.,.19,.029)*(.14+music[4].w+.91*music[2].w+music[5].y)*sin(life*3.1415),i);
    }
    st=q;
    vec3 view=basis*(p-eye);
    view.xy+=radius*q;
    if(view.z>-.29||music[7].w>4.5) view.z=1.;
    gl_Position=vec4(view.xy*vec2(1.125,2.)*lens,-1.002*view.z-.051,-view.z);
}
