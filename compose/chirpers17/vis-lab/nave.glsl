#version 430
// One inversion repeated eight times is the whole building. The drums change its strength, so the piers breathe.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec3 fold;uniform float inversion,fog,grow,lampOn,windows,radius;
uniform vec4 train[12];       // z, brightness, length, side
uniform vec4 lampPos;         // travelling headlamp
uniform vec3 inkA,inkB,inkC,sky;uniform vec4 bead;
vec4 trap;
// An Apollonian packing (after Quilez): period two on every axis, piers at even x and z, round vaults between.
float map(vec3 p){
    float s=1.;trap=vec4(9.);
    for(int i=0;i<8;i++){p=-1.+2.*fract(.5*p+.5);float r2=dot(p,p);trap=min(trap,vec4(abs(p),r2));float k=inversion/r2;p*=k;s*=k;}
    return .25*abs(p.y)/s;}
vec3 normal(vec3 p,float e){vec2 q=vec2(e,-e);return normalize(q.xyy*map(p+q.xyy)+q.yyx*map(p+q.yyx)+q.yxy*map(p+q.yxy)+q.xxx*map(p+q.xxx));}
float march(vec3 o,vec3 d,float far,int n){float t=.0;for(int i=0;i<n;i++){float h=map(o+d*t);if(h<.0006*(.4+t))return t;t+=h*.96;if(t>far)return -1.;}return t;}
float seen(vec3 p,vec3 q){vec3 d=q-p;float l=length(d);d/=l;float t=.01,v=1.;for(int i=0;i<34&&t<l;i++){float h=map(p+d*t);v=min(v,h*26./t);if(v<.01)return 0.;t+=max(h*.95,.008);}return sat(v);}
// Trains: bars of light running along two rails of the nave.
vec3 trains(vec3 o,vec3 d,float far){vec3 c=vec3(0.);
    for(int i=0;i<12;i++){vec4 e=train[i];if(e.y<=.001)continue;
        vec3 a=vec3(e.w,lampPos.w,e.x),b=vec3(0,0,1);vec3 w=o-a;float bd=d.z,k=1.-bd*bd;float s,u;
        if(k<1e-4)continue;s=(bd*w.z-dot(w,d))/k;u=clamp((w.z-bd*dot(w,d))/k,0.,e.z);s=clamp(dot(a+b*u-o,d),0.,far);
        vec3 x=o+d*s-(a+b*u);float r2=dot(x,x);vec3 ink=i%3==0?inkA:i%3==1?inkB:inkC;
        c+=ink*e.y*(.00016/(r2+.00004)+.0014/(r2+.02))*exp(-s*fog*.8);}
    return c;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    float t=march(o,d,34.,190);float far=t<0.?34.:t;vec3 c=vec3(0.);
    vec3 b=o-bead.xyz;float bb=dot(b,d),bh=bb*bb-dot(b,b)+bead.w*bead.w;bool orb=false;if(bh>0.){float u=-bb-sqrt(bh);if(u>0.&&u<far){far=t=u;orb=true;}}
    if(t>0.){
        vec3 x=o+d*t,n=orb?normalize(x-bead.xyz):normal(x,.0007*(.5+t));if(!orb)map(x);vec4 tr=trap;
        if(orb){d=reflect(d,n);float u=march(x+n*.002,d,5.,60);c+=.6*trains(x,d,u<0.?5.:u);x=x+d*max(u,0.);n=normal(x,.001);map(x);tr=trap;}
        float grime=fbm(x*17.,4);
        vec3 stone=mix(vec3(.10,.092,.088),mix(inkC,vec3(.5),.55)*.34,sat(tr.x*.9))*(.45+.9*grime);
        float gold=smoothstep(.050,.012,tr.z)*.8*step(.02,x.y);stone=mix(stone,vec3(.62,.40,.13),gold);
        float ao=0.;for(int i=1;i<6;i++){float h=.016*float(i*i);ao+=max(0.,h-map(x+n*h))/h;}ao=exp(-ao*.62);
        // Headlamp, with a real shadow.
        vec3 w=lampPos.xyz-x;float r2=dot(w,w);w/=sqrt(r2);float v=seen(x+n*.002,lampPos.xyz);
        vec3 h=normalize(w-d);float gl=pow(sat(dot(n,h)),mix(24.,90.,gold));
        c+=(stone*sat(dot(n,w))+gl*(.05+gold*1.2)*stone*8.)*v*lampOn*mix(inkA,vec3(1.,.93,.84),.5)*7./(r2+.6);
        // One sampled train per path lights the masonry it passes.
        int i=int(rnd()*12.)%12;vec4 e=train[i];if(e.y>.01){vec3 a=vec3(e.w,lampPos.w,e.x+rnd()*e.z);w=a-x;r2=dot(w,w);w/=sqrt(r2);
            vec3 ink=i%3==0?inkA:i%3==1?inkB:inkC;c+=12.*stone*ink*sat(dot(n,w))*seen(x+n*.002,a)*e.y*.10/(r2+.02);}
        c+=stone*ao*(sky*(.6+.4*n.y)*1.2+inkB*.10*windows+inkA*.05*(.35+windows)*exp(-x.y*.7));
        // Glass, set where the orbit comes closest to the fold's own origin.
        float pane=smoothstep(.030,.012,abs(tr.w-.052))*smoothstep(.25,.6,ao);c+=pane*windows*1.8*mix(inkA,inkB,fract(floor(x.z*.5+.5)*.37+floor(x.x*.5+.5)*.61))*2.6;
        c*=mix(.35,1.,ao);
        if(!orb&&n.y>.93){vec3 w=reflect(d,normalize(n+.03*(hash3(x*700.)-.5)));float u=march(x+n*.004,w,16.,90);float F=schlick(sat(-dot(n,d)),.06);
            vec3 g=trains(x,w,u<0.?16.:u);if(u>0.){vec3 y=x+w*u,m=normal(y,.002);map(y);vec4 q=trap;vec3 z=lampPos.xyz-y;float r=dot(z,z);g+=vec3(.12,.11,.10)*sat(dot(m,z/sqrt(r)))*lampOn*5./(r+.6)+smoothstep(.030,.012,abs(q.w-.052))*windows*inkA*2.;}
            c+=F*g*exp(-max(u,0.)*fog);}
    }
    c=c*exp(-far*fog)+sky*.45*(1.-exp(-far*fog));
    // Single scatter from the headlamp, equi-angular along the view ray.
    {vec3 w=lampPos.xyz-o;float m=dot(w,d),D=sqrt(max(dot(w,w)-m*m,1e-6));float a=atan(-m/D),e=atan((far-m)/D);
        float u=D*tan(mix(a,e,rnd())),z=u+m;vec3 x=o+d*z;float pdf=D/((e-a)*(D*D+u*u));
        c+=lampOn*mix(inkA,vec3(1.,.93,.84),.4)*seen(x,lampPos.xyz)*.42*fog/(D*D+u*u+.08)/pdf*exp(-z*fog)*(.3+1.2*fbm(x*1.6+vec3(0,0,float(frame)*.006),4));}
    c+=trains(o,d,far);
    if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+min(c,vec3(40.))/float(spp),1.));
}
