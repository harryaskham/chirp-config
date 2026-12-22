#version 330
uniform vec4 beat,kit,peal,trade,audio,cue,ages;
uniform vec3 eye;
uniform float lens;
uniform mat3 camera;
out vec2 xy;
out vec3 pigment;
float hash(float a){vec3 p=fract(vec3(a)*vec3(.1031,.103,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
const vec2 plane[6]=vec2[](vec2(-1,-1),vec2(-1,1),vec2(1,1),vec2(1,1),vec2(1,-1),vec2(-1,-1));
void main(){
    int i=gl_InstanceID;
    float id=float(i);
    vec3 seed=vec3(hash(id),hash(id+312.),hash(id+57.));
    xy=plane[gl_VertexID];
    vec3 vel=vec3(.0,.0,.0);
    vec3 p=vec3(.0);
    float size=.014;
    vec3 flame=vec3(1.,.33,.047);
    if(i<1200){
        float side=i<600?-1.:1.;
        float age=side<0.?ages.x:ages.y;
        if(age>.42 || cue.x==3.||cue.x==5.){gl_Position=vec4(4.,0.,0.,1.);return;}
        float a=6.283185*seed.x;
        float speed=1.+8.*seed.y;
        vel=vec3(side*(seed.z-.28),sin(a),cos(a))*speed;
        p=vec3(2.34*side,.32,0.)+vel*age;
        p.y-=7.*age*age;
        vel.y-=14.*age;
        pigment=flame*(.13+.87*seed.z)*3.82*exp(-6.41*age);
        size*=.32+seed.y;
    }else if(i<2600){
        float a=6.283185*seed.x+.07*beat.y;
        float age=min(ages.z,ages.w+.207);
        float t=age*2.9;
        float radius=2.37+age*4.31;
        if(cue.x==3.)radius=1.097+age*3.;
        float node=sin(4.*a+beat.z)*(.25+.84*audio.z);
        p=vec3(sin(a)*radius,.12+node*t+(.5-seed.y)*.36,cos(a)*radius);
        pigment=mix(flame,vec3(.77,.93,1.),seed.z)*max(0.,1.-1.28*t)*.83;
        size=.021+seed.y*.011;
        if(cue.x==3.){p.y+=2.4;size*=.48;}
    }else{
        float a=6.283185*seed.x+.023*beat.y;
        float t=fract(seed.y+beat.x*(.06+.37*seed.z));
        float radius=2.82+seed.z*1.31+sin(a*4.+t*8.)*.41;
        p=vec3(sin(a)*radius,-4.06+t*6.81,cos(a)*radius);
        vel.y=1.68;
        pigment=flame*seed.z*(.71+.34*audio.w)*sin(3.14159*t);
        size=.011+seed.z*.009;
        if(cue.x==3.){p.xz*=.46;p.y=-p.y;vel.y*=-1.;pigment*=.38;size*=.62;}
    }
    vec3 v=camera*(p-eye);
    vec2 streak=(camera*vel).xy;
    vec2 u=normalize(streak+vec2(.001));
    v.xy+=u*xy.x*(size+length(streak)*.006)+vec2(-u.y,u.x)*xy.y*size;
    gl_Position=vec4(v.x*lens*.5625,v.y*lens,-1.001*v.z-.08004,-v.z);
}
