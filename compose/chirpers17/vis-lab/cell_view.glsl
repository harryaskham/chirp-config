#version 430
// Path-traced voxels: hierarchical walk, cells that swell in at birth and shrink out at death, one low sun, sky, fog.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform sampler3D cells,coarse,far_;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec2 path;uniform float bore;uniform float now,fog,heat,gone;uniform vec3 sunDir,sunInk,skyTop,skyLow,hot;uniform vec4 bead,lamp;uniform vec3 lampInk;
const float H=1.; // half extent
struct Hit{float t;vec3 n;float age;float gen;int kind;};
float size_(vec4 c,out float age){age=now-c.g;if(c.r>.999)return .93*smoothstep(-.02,.13,age);float d=now-c.b;return .93*(1.-smoothstep(0.,.28,d))*step(-.001,d);}
int wrap(int i,int n){return (i%n+n)%n;}
ivec3 wrap(ivec3 p,int n){return ivec3(wrap(p.x,n),wrap(p.y,n),wrap(p.z,n));}
Hit trace(vec3 o,vec3 d,float far){
    Hit h=Hit(1e9,vec3(0),0.,0.,0);
    int N=textureSize(cells,0).x;float C=float(N/4);float t=1e-5;vec3 st=step(0.,d),id=1./d;
    for(int i=0;i<230&&t<far;i++){
        vec3 g=floor(((o+d*t)*.5+.5)*C),e=((g+st)/C*2.-1.-o)*id;float leave=min(e.x,min(e.y,e.z));
        if(texelFetch(far_,wrap(ivec3(floor(g/4.)),N/16),0).r<.5){ // nothing in this 16-cell block: step over all of it
            vec3 G=floor(g/4.),E=((G+st)/(C/4.)*2.-1.-o)*id;t=max(min(E.x,min(E.y,E.z)),t)+1e-5;continue;}
        if(texelFetch(coarse,wrap(ivec3(g),N/4),0).r>.5){
            float s=t;
            for(int j=0;j<13&&s<leave&&s<far;j++){
                vec3 c=floor(((o+d*(s+1e-5))*.5+.5)*float(N)),f=((c+st)/float(N)*2.-1.-o)*id;float out_=min(f.x,min(f.y,f.z));
                vec4 v=texelFetch(cells,wrap(ivec3(c),N),0);
                if(v.r>.999||now-v.b<.3){float age;float k=size_(v,age);vec3 m=(c+.5)/float(N)*2.-1.;
                    // The way through is always kept clear.
                    if(k>.02&&length(m.xy-path)>bore){float w=k/float(N);
                    vec3 p=(-sign(d)*w+m-o)*id,q=(sign(d)*w+m-o)*id;float n=max(max(p.x,p.y),p.z),z=min(min(q.x,q.y),q.z);
                    if(n<z&&n>1e-5&&n<far){h.t=n;h.n=-sign(d)*step(p.yzx,p.xyz)*step(p.zxy,p.xyz);h.age=age;h.gen=v.a;h.kind=1;return h;}}}
                s=max(out_,s)+1e-5;}
        }
        t=max(leave,t)+1e-5;
    }
    return h;}
vec3 sky(vec3 d){float s=sat(dot(d,sunDir));return mix(skyLow,skyTop,smoothstep(-.12,.55,d.y))+sunInk*(.10*pow(s,8.)+.05*pow(s,60.));}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 radiance(vec3 o,vec3 d){
    vec3 c=vec3(0.),t=vec3(1.);
    for(int b=0;b<3;b++){
        Hit h=trace(o,d,b==0?11.:(b==1?5.:3.));float g=ball(o,d,bead);if(g>0.&&g<h.t){h.t=g;h.kind=2;h.n=normalize(o+d*g-bead.xyz);}
        if(b==0&&fog>0.){ // one scattering event in the haze, shadowed by the machine
            float far=min(h.t,11.);float s=-log(1.-rnd()*(1.-exp(-far*fog)))/fog;float p=1.-exp(-far*fog);vec3 x=o+d*s;
            vec3 j=normalize(sunDir+.03*(hash3(vec3(rnd(),rnd(),rnd()))-.5));float v=trace(x,j,5.).kind==0?1.:0.;float m=dot(d,sunDir);
            c+=p*(sunInk*v*(.10+.55*pow(sat(m),5.))+.30*mix(skyLow,skyTop,.4));t*=exp(-far*fog);}
        if(h.kind==0){c+=t*sky(d);break;}
        vec3 x=o+d*h.t;
        if(h.kind==2){t*=mix(vec3(.62),vec3(1.),pow(1.-sat(-dot(h.n,d)),5.));d=reflect(d,h.n);o=x+h.n*.001;continue;}
        float fresh=exp(-h.age/.10)+.022*exp(-h.age/.9);c+=t*mix(hot,.55+.45*hot,fresh*fresh*.6)*fresh*min(heat,b==0?99.:2.5);
        vec3 cell=floor((x-h.n*.001)*.5*float(textureSize(cells,0).x));float r=hash(cell);
        vec3 alb=mix(vec3(.70,.69,.67),vec3(.10,.105,.12),smoothstep(.70,.74,fract(h.gen*.0833+.05*r)))*(.82+.18*r);
        alb*=mix(vec3(1.),.62+.55*cos(6.2832*(h.gen*.043+vec3(.02,.12,.27))),.42); // strata: each generation takes a slightly different oxide
        o=x+h.n*.0004;
        vec3 j=normalize(sunDir+.018*(hash3(vec3(rnd(),rnd(),rnd()))-.5));float nl=dot(h.n,j);
        if(nl>0.&&trace(o,j,5.).kind==0)c+=t*alb*sunInk*nl;
        // A lamp goes ahead down the line; what it cannot see stays black.
        vec3 l=lamp.xyz+lamp.w*(hash3(vec3(rnd(),rnd(),rnd()))-.5)-x;float r2=dot(l,l),r1=sqrt(r2);l/=r1;float nk=dot(h.n,l);
        if(nk>0.&&trace(o,l,r1).kind==0)c+=t*alb*lampInk*nk/(r2+.02);
        if(rnd()<.06){d=reflect(d,normalize(h.n+.12*(hash3(vec3(rnd(),rnd(),rnd()))-.5)));t*=1.2;}
        else{d=cosine(h.n,rnd2());t*=alb;}
        if(b>0){float k=max(t.x,max(t.y,t.z));if(rnd()>k)break;t/=k;}
    }
    return c;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=min(radiance(o,d),vec3(30.));if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+c/float(spp),1.));
}
