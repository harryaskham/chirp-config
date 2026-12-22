#version 330
uniform vec4 music[18];
uniform mat4x3 bone[30];
uniform mat3 basis,sun;
uniform vec3 eye;
uniform float lens;
uniform bool shadow;
uniform int skip;
in vec3 point,normal,tag;
out vec3 N,world,rest;
flat out vec4 slot;
out float charge;
const float R=9.167324722;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    vec3 p=point,n=normal;
    int part=int(tag.y+.5),j=gl_InstanceID+skip-9;
    if(part==41) j=8*gl_InstanceID-9;
    float key=float(j),t=music[16].x,river=music[17].x;
    float dim=music[16].w;
    float distance=abs(key-4.5);
    float travel=mod(key-24.*river,80.);
    float echo=exp(-.199*travel)*(.13+music[14].x*.58+music[15].x);
    
    vec4 hit=(j>=0&&j<10)?music[j]:vec4(.44*echo,0.,echo,0.);
    float depth=.256*hit.x;
    if(part==45||part==46){
        // The surviving traveller catches the loose end of the unwinding braid.
        key=14.;hit=vec4(0.);
        if(part==46){
            p.y+=p.x*(.164*sin(6.*p.x-4.*t)+.13*music[13].x);
            p.z+=.281*p.x*sin(4.*p.x-1.731*t);
        }
        p=vec3(p.x,-p.z,p.y+.461)*2.73;
        n=vec3(n.x,-n.z,n.y);
        p+=vec3((key-4.5)*.72,-.36,.097-.113*exp(-.199*mod(key-24.*river,80.))*(.13+music[14].x*.58+music[15].x));
    }else if(part==40){
        p.x+=(key-4.5)*.72;
        p.z-=depth;
    }else if(part==41){
        p.x+=(key-4.5)*.72;
    }else if(part==42){
        // One of the original enamel blades. The pivot remains at the rail.
        p*=vec3(1.78,1.937,2.);
        mat2 b=rot(.94+.44*hit.x+.18*hit.w+.25*music[13].x+.126*sin(t+key*.61));
        p.yz=b*p.yz;n.yz=b*n.yz;
        p+=vec3((key-4.5)*.72,2.04,.18-depth);
    }else if(part>=31){
        int hand=part-31;
        p.z+=music[10+hand].x;
        if(tag.x==6.)p.z+=.063*music[10+hand].y;
        hit=vec4(.0,.0,music[10+hand].w,music[10+hand].z);
        key=float(hand*9);
    }else{
        mat4x3 m=bone[part-1];p=m*vec4(p,1.);
        n=mat3(m[0],m[1]/max(dot(m[1],m[1]),.001),m[2])*n;
        key=float((part-1)/3);hit=music[int(key)];
    }
    float angle=p.x/R;mat2 rotor=rot(angle);
    world=vec3(rotor*vec2(0.,p.y-R)+vec2(0.,R),p.z-angle*1.17774658);
    vec3 nn=vec3((n.x+.128472*n.z)*R/max(.15,R-p.y),n.yz);
    N=vec3(rotor*nn.xy,nn.z);
    rest=point;slot=vec4(tag,key);
    charge=hit.z+hit.w*2.;
    if(part==40&&j>=0&&j<10)charge+=.69*abs(music[10+j/5].y);
    if(shadow){vec3 q=sun*world;gl_Position=vec4(q.x/7.,q.y/5.25,-q.z/12.,1.);}
    else{
        vec3 q=basis*(world-eye);gl_Position=vec4(q.xy*vec2(1.125,2.)*lens,-1.00071*q.z-.101,-q.z);
    }
}
