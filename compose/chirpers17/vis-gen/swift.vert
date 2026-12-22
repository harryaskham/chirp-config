#version 330
in vec3 point,corner,shaft;
in vec2 tag;
uniform vec3 eye;
uniform mat3 camera;
uniform bool lost;
uniform vec4 flight,hands,wire,band,key,cue;
out vec3 p,q,bary;
uniform vec4 ages,dive;
flat out float barb;
flat out int ink,animal;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
void main(){
    int i=gl_InstanceID;animal=i;
    if(lost&&i==0){gl_Position=vec4(4.,0.,0.,1.);return;}
    ink=int(tag.x);bary=corner;
    float j=float(i),s=sign(tag.y),part=abs(tag.y);
    float t=flight.x;
    float phase=flight.z-j*.73;
    p=point;q=p;
    barb=0.;
    if(part==2.||part>=4.){
        float stroke=.36+.64*sin(phase)+.38*flight.w+.24*wire.z;
        float angle=stroke*(.92-.3*abs(p.z))+.16*sin(phase-2.*abs(p.z));
        if(t>=48.&&t<56.)angle=.09+.22*flight.w+.093*cos(phase*1.72);
        if(cue.y==4.)angle+=.75*(1.-cue.z);
        p.z-=s*.107;
        p.yz=rot(-s*angle)*p.yz;
        p.z+=s*.107;
        p.x+=abs(p.z)*(.186*sin(phase-.7)+.123*(s<0.?hands.z:hands.w));
    }else if(part==3.){
        float h=abs(p.x+.26);
        p.y+=h*(.11*sin(phase-3.71*h+2.*s)+.051*cos(phase*1.7-4.82*h)+.062*wire.w);
        p.z+=h*(.181*sin(1.41*phase-3.13*h)+s*.093*wire.x);
        p.xy=rot(-.026*h*h)*p.xy;
    }else if(p.x<-.32){
        p.y+=(p.x+.32)*(.21*cos(phase-2.)+.077*hands.x);
    }
    p.xy=rot(.16*sin(phase*.43)+.071*wire.w)*p.xy;
    p.yz=rot(.31*cos(phase*.36)+.13*wire.z)*p.yz;
    p.y+=.12*sin(phase-.61)+.036*hands.y;
    vec3 offset=vec3(0.);
    if(i!=0){
        float side=(i%2==0)?-1.:1.;
        float row=ceil(j*.5);
        float a=sin(phase+j);
        p*=1.-.4*min(1.,row/5.);
        offset=vec3(-row*(1.24+.17*sin(t)),side*(.51+.17*row)+.29*a,(1.81*row+.23*a)*side);
        p+=offset;
        if(cue.y==1.)p.y-=1.4;
    }
    vec3 v=camera*(p-eye);
    if(i==0 && dive.x>0.){
        // Flight breaks into a fan of harpoons, made from the actual fourteen
        // folded primaries. Compose them in lens space across the cut to profile.
        v.y-=.16*dive.y-.15*dive.z;
        if(part>=4. && s>0.){
            float n=part-4.;
            int group=min(3,int(n/3.));
            float age=ages[group];
            if(age>=0.){
                float j=float(group);
                float wind=sin(1.87*age+.37*n);
                float tine=n-3.*j;
                float a=max(0.,age-.023*tine);
                float peel=smoothstep(0.,.31,a);
                float spring=dive[2+(group%2)];
                vec3 blade=shaft;
                float tilt=.081*(tine-1.)+.125*j+.15*wind;
                float ringing=.25*exp(-5.*a)*sin(33.*a);
                blade.yz*=vec2(1.87,1.45);
                blade.yz=rot(1.16+3.*tine+2.9*peel+.79*sin(5.*age)+spring*4.)*blade.yz;
                blade.xy=rot(-1.84+tilt+ringing+spring*.8)*blade.xy;
                float dist=.72+.09*tine;
                float x=-.53+.352*j+.065*tine-.038*age;
                float y=.36-.063*j+.027*tine-.114*age+.06*wind+1.78*spring*spring;
                float size=.28+.06*wind+.049*cos(n*2.43);
                vec3 dart=dist*(vec3(x,y,-1.)+blade*vec3(size,size,.16));
                v=mix(v,dart,peel);
                v.y+=.42*sin(peel*3.14159);
                barb=peel;
                p=transpose(camera)*v+eye;
            }
        }
    }
    if(i>0 && (camera*(offset-eye)).z>-.79*length(eye)){gl_Position=vec4(4.,0.,0.,1.);return;}
    gl_Position=vec4(v.x*1.11,v.y*1.97333,-1.001*v.z-.052,-v.z);
}
