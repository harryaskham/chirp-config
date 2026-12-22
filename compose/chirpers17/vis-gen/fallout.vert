#version 330
#include night
uniform vec3 eye;
uniform float lens;
uniform mat3 camera;
uniform vec4 rain[16];
uniform mat4 rig[15];
out vec3 emission;
float hash(float i){return fract(49.271*fract(.0345821*i)*(fract(.0293*i)+13.83));}
vec2 vertex(int j){return j==0?vec2(-1.,0.):(j==1?vec2(1.,0.):(j==2?vec2(-1.,1.):vec2(1.,1.)));}
void main(){
    int i=gl_InstanceID;
    vec2 corner=vertex(gl_VertexID);
    vec3 p;
    float q=float(i),a=hash(q+.3),b=hash(q+1.),c=hash(q+2.),d=hash(q+3.);
    vec3 right=transpose(camera)[0];
    if(i<2048){
        vec4 burst=rain[i/128];
        float t=burst.z-.08*a;
        if(t<=.0||t>1.24||burst.w==0.){gl_Position=vec4(-3.,-3.,0.,1.);emission=vec3(0.);return;}
        // Mirror pieces come out of a shoeprint, with a single rebound. The brightest are hair-thin.
        vec2 radial=vec2(cos(a*6.283),sin(a*6.283));
        float v=(2.6+5.7*b)*burst.w;
        float bounce=v*.141;
        float j=t>bounce?t-bounce:t;
        float vy=t>bounce?.29*v:v;
        vec2 x=burst.xy+radial*(.058+t*(.327+1.19*c));
        float height=j*(vy-7.1*j);
        if(height<.0){gl_Position=vec4(-3.,-3.,0.,1.);emission=vec3(0.);return;}
        p=vec3(x.x,height,x.y);
        float spin=t*(21.+a*12.)+11.*b;
        float shine=pow(max(0.,cos(spin)),12.);
        vec3 dir=normalize(vec3(radial.x,(vy-14.2*j),radial.y));
        float streak=.017*abs(vy-14.2*j);
        vec3 side=normalize(cross(p-eye,dir));
        p+=dir*corner.y*(.008+streak*d)+side*corner.x*(.0013+.006*b*b)*(.64+.36*sin(spin));
        emission=mix(ink(),milk,.06+.91*shine)*(.18+5.4*shine+1.38*(1.-corner.y))*(1.-smoothstep(.11,1.16,t));
    }else if(i<2176){
        int wire=(i-2048)/16;
        int j=(i-2048)%16;
        float t=(float(j)+corner.y)/16.;
        int joint=wire==0?4:(wire==1?10:(wire==2?5:(wire==3?11:(wire==4?7:(wire==5?13:2)))));
        float side=wire%2==0?-1.:1.;
        vec3 at=rig[joint][3].xyz;
        if(joint==2)at+=vec3(.15*side,.09,0.);
        vec3 hitch=vec3(side*(.91+.4*float(wire/2)),5.5,-1.68);
        p=mix(at,hitch,t);
        p.x+=sin(pi*t)*(.07*sin(7.*t+score.y*5.)+.14*score.z);
        p.z-=sin(pi*t)*.33;
        p+=right*corner.x*(.0019+.0011*club.y);
        float ht=smoothstep(34.,38.,score.x)*(1.-smoothstep(46.,48.,score.x))+smoothstep(55.5,56.,score.x);
        if(cue.y==4.||cue.x==3.)ht=0.;
        if(ht<.02){gl_Position=vec4(-3.,-3.,0.,1.);emission=vec3(0.);return;}
        emission=(mix(vec3(.008),ink(),.061*ht)+fill()*ray(fract(t-score.y*.61)-.5,.081)*.62)*ht;
    }else{
        // The house is full of specular dust, even when the floor has been extinguished.
        float z=5.8*(c-.86);
        p=vec3((a-.5)*9.+.24*sin(score.y*.9+z),fract(b-.034*score.y)*3.46,z);
        float wink=pow(max(0.,cos(4.*score.y+q)),16.);
        float size=.002+.005*d*d+.016*wink*club.y;
        p+=right*corner.x*size+transpose(camera)[1]*(corner.y-.5)*size*2.;
        emission=mix(fill(),milk,a)*wink*(.26+2.5*club.y+1.2*club.z)*float(cue.x!=3.);
        if(wink<.17){gl_Position=vec4(-3.,-3.,0.,1.);return;}
    }
    vec3 v=camera*(p-eye);
    gl_Position=vec4(lens*.5625*v.x,lens*v.y,-1.001*v.z-.08004,-v.z);
}
