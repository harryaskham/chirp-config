#version 330
uniform vec4 act[13],hands,wire;
uniform bool shadow;
in vec3 point,tag;
out vec3 world,cell;
flat out int seat;
flat out int kind;
const float pi=3.14159265;
mat2 turn(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec3 mount(vec3 p,float tilt,float swing,float scale,vec2 centre){
    p.yz=turn(tilt)*p.yz;
    p.xy=turn(swing)*p.xy*scale+centre;
    return p;
}
void main(){
    int j=gl_InstanceID;seat=j;kind=int(tag.z);cell=tag;
    vec4 cut=act[0],motor=act[1],drive=act[2+j],reply=act[7+j];
    float t=cut.x,fan=cut.y,back=cut.z,exit=cut.w;
    float f=float(j),s=f-2.;
    vec3 p=point;
    float closed=-1.49+.029*s+.032*hands.y+.053*wire.w;
    float tension=act[12].x*(1.-fan);
    closed+=tension*(.221-.112*s)+.066*act[12].y;
    float angle=mix(closed,-.561*s,drive.x)+drive.w*.39+.021*reply.z;
    // The five leaves slide back into the pivot toward the other bank.
    float fold=smoothstep(.036*f,.54+.087*f,exit);
    angle=mix(angle,1.51-.03*s,fold);

    float tilt=mix(.28,.054,fan)+.29*sin(back*pi)-.22*exit;
    float swing=-.23+.21*fan+.074*sin(1.48*t)+.019*motor.z+.092*back-.16*exit;
    float scale=.923+.362*(1.-fan)+.035*hands.x+.038*motor.w+.044*sin(t*.83);
    vec2 centre=vec2((-1.16+.46*act[12].y)*(1.-fan)+.072*sin(t*1.03),-.464*fan+.056*(1.-fan)+.036*motor.z+.061*back);
    centre+=vec2(.42,-1.31)*exit;
    centre.y-=.047*fan*(motor.x-motor.y);
    if((kind==4||kind==5)&&j!=0){gl_Position=vec4(-3.,0.,0.,1.);return;}
    if(kind>=9){
        // Depart at the pitch bend, not on the preceding bass onset.
        bool hero=exit>0.;
        float age=reply.x;
        if(hero?j!=2:(age<0.||age>.79)){gl_Position=vec4(-3.,0.,0.,1.);return;}
        float u=clamp(age/.79,0.,1.);
        float part=abs(tag.x);
        float phase=hero?6.7*t+2.1*act[12].w:age*23.+2.4*f;
        if(part==3.){
            float v=clamp((-p.x-.26)/3.4,0.,1.);
            p.z+=v*(.173*sin(phase*1.4-8.3*v+sign(tag.x))+.19*sign(tag.x));
            p.y+=v*.15*cos(phase*1.5-11.*v);
        }
        cell=vec3(p.x,p.z+.21*p.y,tag.x);
        float stroke=.55*sin(phase)+.18*wire.z+.14*hands.x+.24;
        if(part==2.||part>=4.){
            float signWing=sign(tag.x);
            p.z-=signWing*.106;
            p.yz=turn(-signWing*(stroke+.15*cos(phase-abs(p.z)*1.9)))*p.yz;
            p.z+=signWing*.106;
        }
        p.yz=turn(1.05+.41*cos(phase*.76))*p.yz;
        if(hero){
            float lift=act[12].w;
            float zoom=smoothstep(0.,.71,exit);
            p.xy=turn(.72-.58*zoom-.37*lift+.11*sin(t*5.1))*p.xy;
            p.xy*=zoom*(.339+.194*lift+.064*act[12].z);
            p.xy+=vec2(-.34+.63*zoom+.34*lift,.16+.074*sin(phase)-.27*lift);
            p.z=.94+p.z*.119;
        }else{
            float side=j==0||j==1?-1.:1.;
            float direction=j==1||j==3?1.:-1.;
            float lengthWing=(.048+.141*smoothstep(.0,.27,u))*(1.-smoothstep(.78,1.,u));
            p.x*=side;
            p.xy=turn(side*(direction*.61+.27*reply.z-.54*u))*p.xy;
            p.xy*=lengthWing;
            vec3 hole=vec3(turn(angle)*vec2(0.,1.021-.084*s*s),.026*(4.-f)+.06);
            vec2 launch=mount(hole,tilt,swing,scale,centre).xy;
            vec2 root=mix(launch,turn(-.561*s)*vec2(.0,.97)-vec2(.0,.501),smoothstep(.02,.24,u));
            p.xy+=root+vec2(1.25*side*u,u*direction*.39+.11*reply.z);
            p.z=.97+p.z*.087;
        }
        world=p;
        if(shadow)p.xy+=vec2(.386,-.427)*(p.z+.32);
        gl_Position=vec4(p.xy/(shadow?vec2(2.12,1.325):vec2(1.777778,1.)),.18-p.z*.65,1.);
        return;
    }
    if(kind>=6){
        if(reply.w<=0.){gl_Position=vec4(-3.,0.,0.,1.);return;}
        float u=tag.y,b=float(kind-7),a=reply.x;
        p.x+=reply.w*u*(.21*b+.092*sin(9.*u-13.*a)+.19*reply.z);
        p.y-=.41*u*(1.-reply.w)+.09*u*b;
        p.z+=u*reply.w*(.17+.22*sin(3.8*u-a*17.+b));
    }
    if(kind<4||kind>5){
        // The very thin edges are actually seen when the leaf flips.
        float crease=pi*drive.y+drive.w+.092*wire.w+.073*s*exit;
        crease+=.19*reply.z*smoothstep(.12,1.,p.y);
        p.xz=turn(crease)*p.xz;
        p.z+=.026*(4.-f)+.034*drive.z+p.y*p.y*(.023*sin(t*3.+s)+.077*reply.w);
        p.xy=turn(angle)*p.xy;
        p.y-=.11*drive.z*drive.x*(1.-drive.x);
    }
    p=mount(p,tilt,swing,scale,centre);
    world=p;
    vec2 screen=p.xy;
    float z=.18-p.z*.65;
    if(shadow)screen+=vec2(.386,-.427)*(p.z+.32);
    gl_Position=vec4(screen/(shadow?vec2(2.12,1.325):vec2(1.777778,1.)),z,1.);
}
