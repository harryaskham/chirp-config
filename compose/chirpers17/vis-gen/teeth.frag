#version 330
in vec2 uv;
uniform vec4 score,kit,audio;
out vec4 color;
#define bar score.x
#define travel score.y
#define pick score.z
#define reply score.w
#define kick kit.x
#define crack kit.y
#define tick kit.z
#define bend kit.w
float machine,coil;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973)); v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float noise(vec2 p){vec2 i=floor(p),a=fract(p); a=a*a*(3.-2.*a);return mix(mix(hash(i),hash(i+vec2(1,0)),a.x),mix(hash(i+vec2(0,1)),hash(i+1.),a.x),a.y);}
float cloud(vec2 p){return .5*noise(p)+.27*noise(p*2.5)+.14*noise(p*5.7)+.09*noise(p*12.3);}
float pow2(float x){return x*x;}
float box(vec3 p,vec3 b){vec3 q=abs(p)-b;return min(0.,max(q.x,max(q.y,q.z)))+length(max(q,0.));}
// Two jaws. The same surfaces flatten into buses and silicon traces across the handoff.
vec2 map(vec3 p){
    p.xy=rot(.29*sin(.35*p.z)+.17*sin(.8*p.z+bar*3.)+machine*.58*sin(p.z*.31))*p.xy;
    float z=floor(p.z+.5);
    float id=hash(vec2(z,sign(p.y)));
    float h=abs(p.y)-1.98;
    float side=sign(p.x);
    float line=abs(p.x)-1.7;
    float u=p.z-z;
    float front=sin(z*1.04+bar*6.283);
    float k=clamp((2.12-abs(p.y))*.57,0.,1.);
    float tip=.39+.51*id+.31*front-.31*pick-.14*kick;
    float x=line+1.29*k*k+(.43*id-.22)*k;
    float y=abs(p.y);
    float width=mix(.004+.365*smoothstep(0.,1.65,y-tip),.22+.19*(1.-k),machine);
    float slope=u+.18*side*k;
    float blade=length(vec2(x,slope*.9))-width;
    float rail=box(vec3(x,h+.23,u),vec3(width,.99,.34))-.032;
    float d=mix(blade,rail,machine);
    d=max(d,tip-y);
    // Transverse growth lines, and an enamel sleeve at the root.
    float collar=abs(y-1.94-.12*id)-.095;
    float lip=max(collar,blade-.13);
    d=min(d,lip);
    float m=lip<=d?2.:1.;
    float track=box(vec3(line,h-.84,u),vec3(.91,.49,.48))-.05;
    if(track<d){d=track;m=3.;}
    float rod=length(vec2(line+.64,h-.35))-.09;
    if(rod<d){d=rod;m=4.;}
    // A falling electrical filament follows the saw, including pitches between guitar hits.
    float a=coil+.71*p.z+.3*sin(2.*p.z-bar*12.);
    float wire=length(p.xy-(.74+max(0.,2.-(p.z-travel)))*vec2(cos(a),sin(a))*(1.+bend*.72))-(.006+.035*reply);
    if(wire<d){d=wire;m=5.;}
    return vec2(d,m);
}
vec3 normal(vec3 p,float e){vec2 k=vec2(1.,-1.)*e;return normalize(k.xyy*map(p+k.xyy).x+k.yyx*map(p+k.yyx).x+k.yxy*map(p+k.yxy).x+k.xxx*map(p+k.xxx).x);}
void main(){
    machine=smoothstep(-.03,.16,bar);
    coil=bar*4.+bend*.9;
    vec2 v=(uv-.5)*vec2(1.77778,1.);
    float grain=hash(gl_FragCoord.xy+floor(bar*100.));
    float bank=1.5707963*smoothstep(-.33,.38,bar)+.14*sin(bar*3.2)+.045*crack;
    vec2 xy=rot(bank)*v;
    vec3 ro=vec3(.31*sin(bar*2.),.18*cos(bar*3.)+.07*crack,travel);
    vec3 rd=normalize(vec3(xy*(1.52-.19*kick-.11*audio.x)-ro.xy*.14,1.));
    vec3 red=mix(vec3(1.,.054,.014),vec3(.39,1.,.033),machine);
    vec3 ice=mix(vec3(.64,.78,1.),vec3(.46,.58,1.),machine);
    float r=length(rd.xy);
    vec2 skypos=rd.xy*5.+vec2(.9*bar,.4);
    float clouds=cloud(skypos*vec2(1.,3.));
    vec3 haze=red*(.008+pow(clouds,3.)*1.38+audio.w*.053);
    float sun=.116+.017*pick+.02*reply;
    vec3 bg=haze*(1.-r)+vec3(.008,.005,.012);
    bg+=red*.009/(abs(r-sun)+.018);
    if(r<sun) bg=vec3(.003,.003,.004)+red*.006/(sun-r+.01);
    bg+=vec3(1.,.94,.78)*(.8+tick)*exp(-abs(r-sun)*540.);
    bg+=ice*(.001+.027*reply)/(.013+abs(rd.y+.005*bend))*exp(-r*7.);
    float t=.05;
    vec2 g=vec2(100.,0.);
    float halo=0.;
    for(int i=0;i<108;i++){
        g=map(ro+rd*t);
        if(g.y>4.5) halo+=.004/(.02+abs(g.x))*min(.5,g.x+.012);
        if(g.x<.0011*t+.0003 || t>25.) break;
        t+=min(.36,g.x*.63);
    }
    vec3 col=bg;
    if(g.x<.0011*t+.0003 && t<=25.){
        vec3 p=ro+rd*t;
        vec3 n=normal(p,.0007*t+.001), refl=reflect(rd,n);
        float fres=pow(1.-max(0.,dot(-rd,n)),3.);
        float occl=clamp(map(p+n*.28).x/.28,.04,1.);
        float grooves=smoothstep(.68,.9,sin(length(p.xy)*92.+noise(p.xz*38.)*.81));
        float rim=pow2(max(0.,dot(n,normalize(vec3(-p.xy*.32,1.)))));
        float slit=exp(-20.*abs(refl.y-.54*sin(refl.z*3.+bar*2.)));
        float spec=pow(max(0.,dot(refl,normalize(vec3(-.4,.47,.72)))),24.);
        vec3 metal=vec3(.019,.023,.03)+ice*(slit*1.65+spec*3.5+.26*fres)*(1.+crack);
        metal+=red*(rim*1.3+.9*exp(-11.*abs(refl.x+.74))+.51*fres);
        metal*=.46+.73*cloud(p.xz*6.+p.y*2.);
        metal*=1.-grooves*.21;
        if(g.y==2.)metal=metal*.31+red*(.27+pick*1.9);
        if(g.y==3.)metal*=.37;
        if(g.y==4.)metal=red*(1.1+tick*4.);
        if(g.y==5.)metal=ice*(1.4+reply*12.+audio.z);
        col=mix(metal*(.18+.82*occl),haze,1.-exp(-.004*t*t));
    }
    col+=halo*ice*(.08+reply*1.6);
    col=mix(col,bg,smoothstep(7.,18.,t));
    col*=1.12-.68*dot(v,v);
    col=pow(col/(.86+col),vec3(.575));
    col+=(grain-.5)*.055;
    color=vec4(col,1.);
}
