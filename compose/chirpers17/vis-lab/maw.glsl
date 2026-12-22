#version 430
// A throat of a thousand teeth: ring after ring, each turning on its own voice. Enamel is lit through, not only on.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
layout(std430,binding=1) readonly buffer Rings{vec4 ring[];}; // turn, bite (0 open..1 shut), glow, squeeze
uniform float gap,count,swallow,wet,within;uniform vec3 lampA,lampB,inkA,inkB,inner;uniform vec4 bead;
const float R=1.;
vec4 rg(float i){return ring[int(clamp(i,0.,float(ring.length()-1)))];}
float tube(float z){float i=z/gap;float a=floor(i);return mix(rg(a).w,rg(a+1.).w,smoothstep(0.,1.,fract(i)));}
// Rounded cone with a backward hook; p.y along the tooth.
float tooth(vec3 p,float len,float w){
    float u=clamp(p.y/len,0.,1.);p.z-=.34*len*u*u;p.x*=1.+.25*u;
    float r=w*(1.-pow(u,1.35))*(1.+.35*exp(-sq((u-.12)*9.)))+.004;
    vec2 q=vec2(length(p.xz)-r,max(-p.y-.05,p.y-len));return (min(max(q.x,q.y),0.)+length(max(q,0.)))*.62;}
vec2 map(vec3 p){
    float l=length(p.xy),a=atan(p.y,p.x);
    float sq_=tube(p.z);float rad=R*sq_;
    float z=p.z/gap;float i=floor(z+.5);
    // Gum: a wet ribbed wall, swollen at each root line.
    float rib=.055*cos(z*TAU)+.016*sin(a*9.+i*2.+z*3.)+.010*sin(a*23.-z*7.);
    float gum=(rad+.02-l-rib)*.8;
    float best=1e9;
    for(int k=-1;k<=1;k++){
        float n=i+float(k);vec4 g=rg(n);float zz=p.z-n*gap;float off=.5*mod(n,2.);
        float w=TAU/count;float b=(a-g.x)/w-off;float c=floor(b+.5);b=(b-c)*w;
        uint h=uint(c+count*4.)%uint(count)+uint(n)*97u;float s=.72+.55*hash1(h);
        float rr=R*g.w;vec3 q=vec3(l*sin(b),rr+.05-l*cos(b),zz);
        // They fold flat to the wall or stand up and shut.
        float an=mix(1.15,-.05,g.y);q.yz=rot(an)*q.yz;q.xy=rot((hash1(h+7u)-.5)*.3)*q.xy;
        best=min(best,tooth(q,.40*s*(.75+.35*g.y),.062*s*(1.+.2*hash1(h+3u))));
    }
    float d=smin(gum,best,.045);return vec2(d,smoothstep(-.012,.012,gum-best));}
vec3 normal(vec3 p){vec2 e=vec2(.0012,-.0012);return normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);}
float march(vec3 o,vec3 d,float far,int n){float t=0.;for(int i=0;i<n;i++){float h=map(o+d*t).x;if(h<.0008*(1.+t*.5))return t;t+=h*.82;if(t>far)return -1.;}return -1.;}
float shade(vec3 p,vec3 l,float far){float t=.02,v=1.;for(int i=0;i<22;i++){float h=map(p+l*t).x;v=min(v,h*11./t);if(v<.01)return 0.;t+=clamp(h,.012,.2);if(t>far)break;}return sat(v);}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 deep(vec3 d){return inner*pow(sat(d.z),5.)*.5+vec3(.002);}
vec3 surface(vec3 o,vec3 d,float t,bool full){
    vec3 p=o+d*t,n=normal(p);vec2 m=map(p);float i=floor(p.z/gap+.5);vec4 g=rg(i);
    float l=length(p.xy);vec3 in_=-vec3(p.xy/max(l,1e-3),0.);
    float grain=fbm(p*vec3(38.,38.,14.),3);
    vec3 enamel=mix(vec3(.80,.74,.60),vec3(.93,.92,.88),grain),flesh=mix(vec3(.24,.020,.030),vec3(.09,.006,.018),fbm(p*7.,3));
    // Roots stain, tips stay clean.
    float height=R*tube(p.z)-l;enamel*=mix(vec3(.50,.27,.15),vec3(1.),smoothstep(.02,.17,height));
    vec3 alb=mix(flesh,enamel,m.y);vec3 c=vec3(0.);
    float ao=0.;for(int k=1;k<5;k++){float h=.035*float(k);ao+=(h-map(p+n*h).x)/h;}ao=exp(-ao*.55);
    for(int k=0;k<2;k++){
        vec3 w=(k==0?lampA:lampB)-p;float r2=dot(w,w),r=sqrt(r2);w/=r;vec3 ink=(k==0?inkA:inkB)/(r2+.10);
        float v=full?shade(p+n*.004,w,r):.6;float nl=dot(n,w);
        // Thin tissue passes light: measure it along the lamp direction.
        float th=0.;if(m.y>.02){th=0.;for(int j=1;j<5;j++)th+=max(0.,-map(p-n*.004-(-w)*.024*float(j)).x);}
        vec3 sss=m.y*exp(-th*vec3(9.,17.,34.))*(.32+.3*sat(-nl))*vec3(1.,.70,.44);
        vec3 k3=vec3(.42,.20,.12)*(1.-m.y);vec3 wrap=clamp((nl+k3)/(1.+k3),0.,1.);
        c+=alb*ink*(wrap*v+sss*.55*mix(v,1.,.35));
        vec3 h=normalize(w-d);float a=mix(.20,.30,m.y);a*=a;float nh=sat(dot(n,h));float D=a*a/(PI*sq(nh*nh*(a*a-1.)+1.));
        c+=ink*v*sat(nl)*min(D,90.)*schlick(sat(dot(h,w)),.05)*.9*wet;
    }
    // Something behind the wall answers each ring's own voice.
    c+=(m.y*.8*exp(-height*9.)+(1.-m.y)*.55)*g.z*inner*(.25+.75*grain);
    c+=alb*(vec3(.005,.006,.010)+inner*.006)*ao;
    return c*mix(.3,1.,ao);}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=vec3(0.),t=vec3(1.);float u=ball(o,d,bead),h=march(o,d,14.,130);
    if(u>0.&&(h<0.||u<h)){vec3 n=normalize(o+d*u-bead.xyz);t*=mix(vec3(.6),vec3(1.),pow(1.-sat(-dot(n,d)),5.));o+=d*u+n*.002;d=reflect(d,n);h=march(o,d,14.,80);}
    if(h<0.)c=t*deep(d);
    else{
        c=t*surface(o,d,h,true);vec3 x=o+d*h,n=normal(x);
        // One wet bounce.
        float F=schlick(sat(-dot(n,d)),.04)*wet;vec3 r=reflect(d,normalize(n+.05*(hash3(x*900.)-.5)));float k=march(x+n*.006,r,5.,44);
        c+=t*F*(k<0.?deep(r):surface(x+n*.006,r,k,false));
        c=mix(c,deep(vec3(0,0,1))*.6,1.-exp(-h*h*.012));
    }
    if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+min(c,vec3(40.))/float(spp),1.));
}
