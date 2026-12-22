#version 330
uniform vec4 music[18];
uniform mat3 basis;
uniform float lens;
uniform vec3 eye;
out vec2 uv;
flat out vec4 hue;
const float R=9.167324722,tau=6.2831853;
float rand(float i){return fract(4197.34*sin(i*38.73+.31));}
void main(){
    vec2 v[6]=vec2[6](vec2(0,0),vec2(1,0),vec2(0,1),vec2(0,1),vec2(1,0),vec2(1,1));
    vec2 s=v[gl_VertexID];float j=float(gl_InstanceID);float t=music[16].x;
    float brass=music[15].w,hot=music[12].y,pipe=music[12].x,edge=music[15].y;
    float note=music[17].x;
    bool wide=music[16].y>3.5;
    bool stream=j<(wide?5376.:1280.);
    vec3 p;vec2 size=vec2(0.);
    if(stream){
        float count=wide?768.:256.;
        float line=floor(j/count),u=(mod(j,count)+s.x)/count;
        float side=2.*s.y-1.;
        float phase=.471*t+line*2.39996;
        float a=phase+u*(wide?31.4:8.8)+.11*sin(32.*u+3.*t+line);
        float r=3.13+.99*sin(2.*a+.14*t+line)+.84*sin(27.*u-.712*t)+.748*brass;
        float tail=sin(3.141593*u);
        float w=line<1.?(.17+.28*brass):(.024+.039*edge);
        r+=w*side*tail*cos(6.*a);
        p=vec3(r*sin(a),R-r*cos(a),mix(-6.,4.,u)+pipe*1.8+.316*sin(3.*a)+w*side*tail*sin(a*6.));
        if(wide)p.z+=-76.*(1.-u)+4.;
        float trace=fract(7.*u-.17*note+.063*line);
        float lightning=exp(-22.*trace);
        vec3 color=line<1.?vec3(.127,.58,.94):vec3(1.,.288,.066);
        if(line>4.)color=vec3(.96,.064,.023);
        hue=vec4(color*(.23+brass*.51+hot*1.1+lightning*.97+.42*edge)*music[16].z*tail,1.);
        uv=vec2(u,side);
    }else{
        float life=fract(rand(j)+t*.083);float distance=rand(j+30.);
        float a=rand(j+19.)*tau+life*2.44;
        float r=3.+distance*(wide?12.:5.);
        p=vec3(r*sin(a),R-r*cos(a),life*14.-7.);
        if(wide)p.z=life*78.-68.;
        float flick=rand(j+98.);
        size=vec2(.006+.019*flick,.014+.027*flick+.033*music[14].x)*(wide?2.1:1.);
        hue=vec4(mix(vec3(1.,.25,.057),vec3(.28,.84,1.),step(.627,flick))*(.37+hot+.55*music[14].z+music[14].w)*sin(life*3.14159),0.);
        uv=2.*s-1.;
    }
    vec3 q=basis*(p-eye);
    q.xy+=size*uv;
    hue.rgb*=1.-.84*music[16].w;
    gl_Position=vec4(q.xy*vec2(1.125,2.)*lens,-1.00071*q.z-.101,-q.z);
}
