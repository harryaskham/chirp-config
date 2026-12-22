#version 330
uniform mat4 vp;
uniform float now;
in vec4 strike;
out vec3 heat;
out vec2 at;
float rand(float f){return fract(52.982*fract(.06711056*f+.00583715*floor(f*5.4)));}
void main(){
    float id=float(gl_VertexID/6)+173.*floor(strike.x*60.)+13.*strike.y;
    float a=strike.y*1.57079633+(rand(id)-.5)*.29;
    vec3 n=vec3(cos(a),sin(a),0.), t=vec3(-n.y,n.x,0.);
    float age=now-strike.x+.014-.012*rand(id+4.);
    float life=.08+.44*rand(id+1.)*strike.z;
    if(age<0. || age>life){gl_Position=vec4(2.,2.,2.,1.);return;}
    vec3 origin=n*2.245+vec3(0.,0.,1.16);
    vec3 vel=(-n*(rand(id+11.)*8.-1.)+t*(rand(id+53.)*22.-8.)+vec3(0.,0.,rand(id+23.)*3.))*strike.z;
    vec3 p=origin+vel*age+vec3(0.,-5.8*age*age,0.);
    int v=gl_VertexID%6;
    float x=(v==0||v==3||v==5)?0.:1.;
    float y=(v==0||v==1||v==3)?-1.:1.;
    at=vec2(x,y);
    vec3 side=normalize(cross(vel,vec3(.01,.04,1.)));
    gl_Position=vp*vec4(p-vel*x*min(.018,age)+y*side*(.003+.011*rand(id+6.)),1.);
    heat=mix(vec3(1.,.22,.01),vec3(1.,.71,.3),rand(id+2.))*pow(1.-age/life,1.9)*7.;
}
