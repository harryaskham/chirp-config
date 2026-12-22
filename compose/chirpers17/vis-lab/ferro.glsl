#version 430
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform sampler2D relief,ceiling_;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform float turn,top,floorY,roll;
uniform vec4 key;    // softbox strengths: overhead, left strip, right strip, back
uniform vec3 warm;   // colour of the right strip
uniform vec4 bead;   // the witness
uniform float oil,haze;
const float R=1.,r0=.29;
// Studio: four soft sources and nothing else.
float box(vec3 d,mat3 b,vec2 half_,float soft){
    vec3 q=d*b;if(q.z<=.001)return 0.;vec2 e=abs(q.xy/q.z)-half_;
    return smoothstep(soft,-soft,max(e.x,e.y))*(.72+.28*cos(q.y/q.z*1.4));}
vec3 studio(vec3 d){
    vec3 c=vec3(.010,.012,.016)*(1.+3.*sat(d.y))+key.x*.030*vec3(.75,.88,1.)*pow(sat(d.y),2.);
    // A comb of narrow tubes: every cone shows a stack of highlights.
    float a=atan(d.z,d.x);c+=key.y*.16*vec3(.86,.93,1.)*smoothstep(.93,.985,cos(a*7.+.4))*smoothstep(.05,.12,d.y)*smoothstep(.62,.5,d.y);
    c+=key.x*vec3(.94,.97,1.)*box(d,basis(normalize(vec3(.12,1.,-.18))),vec2(.62,.16),.02);
    c+=key.x*.35*vec3(.9,.95,1.)*box(d,basis(normalize(vec3(-.5,1.,.7))),vec2(.05,.8),.015);
    c+=key.y*vec3(.80,.90,1.)*box(d,basis(normalize(vec3(-1.,.33,.25))),vec2(.09,1.1),.02);
    c+=key.z*warm*box(d,basis(normalize(vec3(1.,.22,.42))),vec2(.07,1.0),.02);
    c+=key.w*vec3(.86,.93,1.)*box(d,basis(normalize(vec3(.1,.16,-1.))),vec2(1.5,.05),.03);
    return c;
}
float height(vec3 p,out float d,out vec2 uv){
    float l=length(p.xz);vec2 q=vec2(l-R,p.y);d=length(q);
    uv=vec2((atan(p.z,p.x)+turn)/TAU,.5+atan(q.y,q.x)/TAU);
    return textureLod(relief,uv,0.).r;
}
float map(vec3 p){float d;vec2 uv;float h=height(p,d,uv);return d-r0-h;}
vec3 normal(vec3 p){vec2 e=vec2(.0011,-.0011);
    return normalize(e.xyy*map(p+e.xyy)+e.yyx*map(p+e.yyx)+e.yxy*map(p+e.yxy)+e.xxx*map(p+e.xxx));}
// Bounding torus as slab + two cylinders keeps rays out of empty space.
float ring(vec3 o,vec3 d,float far){
    float m=r0+top+.012,t=0.,b=far;
    if(abs(d.y)>1e-5){float a=(-m-o.y)/d.y,c=(m-o.y)/d.y;t=max(t,min(a,c));b=min(b,max(a,c));}else if(abs(o.y)>m)return -1.;
    float A=dot(d.xz,d.xz),B=dot(o.xz,d.xz),C=dot(o.xz,o.xz)-sq(R+m),D=B*B-A*C;if(D<0.)return -1.;
    D=sqrt(D);t=max(t,(-B-D)/A);b=min(b,(-B+D)/A);if(t>=b)return -1.;
    float last=1.;
    for(int i=0;i<110;i++){
        vec3 p=o+d*t;float l=length(p.xz),q=length(vec2(l-R,p.y))-r0;
        if(q>top+.004)t+=q-top+.002;
        else{
            vec2 uv=vec2((atan(p.z,p.x)+turn)/TAU,.5+atan(p.y,l-R)/TAU);
            float roof=textureLod(ceiling_,uv,0.).r;
            if(q>roof+.006)t+=min(q-roof+.003,.05); // cells reach at least .05 around their own texels
            else{float s=q-textureLod(relief,uv,0.).r;if(s<.0009)return t;t+=clamp(s*.42,.0016,.04);last=s;}
        }
        if(t>b)return -1.;
    }
    return last<.012?t:-1.;
}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 backdrop(vec3 d){float h=exp(-abs(d.y+.02)*7.);return vec3(.011,.0135,.018)*(.25+h)+key.w*.010*vec3(.7,.85,1.)*h;}
vec3 radiance(vec3 o,vec3 d){
    vec3 t=vec3(1.),c=vec3(0.);bool shy=false;
    for(int b=0;b<4;b++){
        float far=60.;int what=0;
        float f=d.y<-1e-4?(floorY-o.y)/d.y:-1.;if(f>.0005){far=f;what=1;}
        float s=ball(o,d,bead);if(s>0.&&s<far){far=s;what=2;}
        float g=ring(o,d,far);if(g>0.){far=g;what=3;}
        if(what==0){c+=t*(b==0||shy?backdrop(d):studio(d));break;}
        vec3 p=o+d*far,n;
        if(what==3){
            n=normal(p);if(dot(n,d)>0.)n=normalize(n-1.02*dot(n,d)*d);
            float q;vec2 uv;height(p,q,uv);vec4 m=textureLod(relief,uv,0.);
            float w=max(0.,-dot(n,d));
            // A few hundred nanometres of carrier oil, thinnest at the tips.
            vec3 f0=mix(vec3(.17),.115+.15*film(mix(520.,170.,sat(m.g*1.6))+90.*vnoise(vec3(uv*vec2(60.,20.),1.)),1.42,w),oil);
            vec3 F=f0+(1.-f0)*pow(1.-w,5.);
            c+=t*(1.-F)*vec3(.0026,.0016,.0011)*(key.x*sat(n.y)+.3*key.z*sat(n.x));
            t*=F;
        }else if(what==2){
            n=normalize(p-bead.xyz);float w=max(0.,-dot(n,d));t*=mix(vec3(.62,.61,.60),vec3(1.),pow(1.-w,5.));
        }else{
            float grit=fbm(vec3(p.xz*vec2(1.1,1.1),3.),3);n=vec3(0,1,0);
            vec3 h=ggx(-d,n,mix(.012,.045,smoothstep(.2,.8,grit)),rnd2());shy=b==0;float w=max(0.,-dot(h,d));
            d=reflect(d,h);if(d.y<=0.)break;t*=schlick(w,.05)*.95;o=p+n*.001;
            continue;
        }
        d=reflect(d,n);o=p+n*.0016;shy=false;
        float keep=max(t.x,max(t.y,t.z));if(b>0){keep=min(1.,keep*3.);if(rnd()>keep)break;t/=keep;}
    }
    return c;
}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    // Stratify pixel and aperture jointly over the exposure; scramble per pixel.
    vec2 sh=vec2(hash1(uint(p.x+p.y*s.x)),hash1(uint(p.x*7919+p.y)));
    vec2 a=fract(sh+float(sample_)*vec2(.7548776662,.5698402910)+vec2(frame%64)*vec2(.618034,.414214));
    vec2 px=vec2(p)+vec2(rnd(),rnd());
    vec2 f=(px*2.-vec2(s))/float(s.y);
    vec3 d=vec3(f,-lens)/lens;vec3 q=d*focus;vec2 l=disk(a)*aperture;
    vec3 o=eye+cam*vec3(l,0.);d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=min(radiance(o,d),vec3(40.));if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+c/float(spp),1.));
}
