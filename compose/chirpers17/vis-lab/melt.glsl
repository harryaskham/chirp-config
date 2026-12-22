#version 430
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
layout(binding=1,r32ui) uniform uimage2D sparks;
uniform sampler2D pool,bessel;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec4 mode[8];    // order m, k, amplitude, phase
uniform float tall,fire,glowAir,kiln,rimHot;uniform vec4 bead;
const float WALL=1.02,LIP=.045;
float modes(vec2 x){float r=length(x),a=atan(x.y,x.x),h=0.;
    for(int i=0;i<8;i++){if(abs(mode[i].z)<1e-4)continue;
        h+=mode[i].z*textureLod(bessel,vec2(mode[i].y*r/60.,(mode[i].x+.5)/16.),0.).r*cos(mode[i].x*a+mode[i].w);}
    return h;}
float height(vec2 x){return tall*(textureLod(pool,x*.5+.5,0.).x*1.0+modes(x));}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
// The hall: one furnace mouth, one high window, soot.
vec3 hall(vec3 d){
    vec3 c=vec3(.006,.0045,.004)*(1.+2.*sat(d.y));
    vec3 w=d*basis(normalize(vec3(-.8,.42,-.45)));if(w.z>0.){vec2 e=abs(w.xy/w.z);c+=kiln*vec3(1.,.38,.10)*4.*smoothstep(.34,.26,e.x)*smoothstep(.30,.22,e.y);}
    w=d*basis(normalize(vec3(.55,.9,.4)));if(w.z>0.){vec2 e=abs(w.xy/w.z);c+=vec3(.26,.40,.62)*1.8*smoothstep(.07,.05,abs(fract(e.x*3.)-.5)-.25)*smoothstep(.6,.55,e.x)*smoothstep(.95,.9,e.y);}
    return c;}
vec3 emit(float heat,float skin){float k=mix(1120.,1900.,heat)+330.*smoothstep(.80,1.,heat)*smoothstep(.05,.0,skin)-780.*smoothstep(.10,.62,skin);
    vec3 e=blackbody(k)*pow(k/1900.,10.)*fire;
    // The film turns every bright thing pale, so the metal is given its colour back, except where it is hottest.
    e=mix(e.r*vec3(1.35,.33,.035),e,.06+.60*smoothstep(1980.,2230.,k));
    return e/(1.+.14*e.r);} // white heat keeps its hue and its ripples instead of burning out
float march(vec3 o,vec3 d){
    float top=tall*1.7;float t=0.;if(o.y>top){if(d.y>=0.)return -1.;t=(top-o.y)/d.y;}
    // Clip to the crucible cylinder.
    float A=dot(d.xz,d.xz),B=dot(o.xz,d.xz),C=dot(o.xz,o.xz)-1.,D=B*B-A*C;if(D<0.)return -1.;D=sqrt(D);t=max(t,(-B-D)/A);float end=(-B+D)/A;
    if(d.y<0.)end=min(end,(-top-o.y)/d.y);
    for(int i=0;i<110;i++){if(t>end)return -1.;vec3 p=o+d*t;float h=p.y-height(p.xz);if(h<.0006*(1.+t))return t;t+=max(h*.55,.0012);}
    return t;}
vec3 normal(vec2 x){float e=.0032;return normalize(vec3(height(x-vec2(e,0))-height(x+vec2(e,0)),2.*e,height(x-vec2(0,e))-height(x+vec2(0,e))));}
vec3 radiance(vec3 o,vec3 d){
    vec3 c=vec3(0.),t=vec3(1.);
    for(int b=0;b<4;b++){
        float m=march(o,d),g=ball(o,d,bead);
        // Rim: a fired lip lit by its own contents.
        float A=dot(d.xz,d.xz),B=dot(o.xz,d.xz),w=1e9;vec3 wn=vec3(0);
        for(int k=0;k<2;k++){float R=k==0?WALL:WALL+.16,C=dot(o.xz,o.xz)-R*R,D=B*B-A*C;if(D<0.)continue;D=sqrt(D);
            for(int j=0;j<2;j++){float u=(-B+(j==0?-D:D))/A;vec3 p=o+d*u;if(u>.001&&u<w&&p.y<LIP&&p.y>-.6&&((k==0)==(dot(p.xz,d.xz)>0.))){w=u;wn=vec3(p.x,0,p.z)/R*(k==0?-1.:1.);}}}
        float l=(LIP-o.y)/d.y;if(l>.001&&l<w){vec2 q=o.xz+d.xz*l;float r=length(q);if(r>WALL&&r<WALL+.16){w=l;wn=vec3(0,1,0);}}
        if(g>0.&&(m<0.||g<m)&&g<w){vec3 n=normalize(o+d*g-bead.xyz);t*=mix(vec3(.58),vec3(1.),pow(1.-sat(-dot(n,d)),5.));o+=d*g;d=reflect(d,n);continue;}
        if(w<1e8&&(m<0.||w<m)){
            vec3 p=o+d*w;float a=atan(p.z,p.x);float pit=fbm(vec3(a*22.,p.y*40.,length(p.xz)*30.),4);
            float near=wn.y>.5?exp(-(length(p.xz)-WALL)*22.):exp(-max(p.y,0.)*7.)*step(length(p.xz),WALL+.05);
            vec4 q=textureLod(pool,normalize(p.xz)*.47+.5,4.);
            vec3 k=emit(q.w,q.z);c+=t*(k*.20*near*(.3+pit)*rimHot+vec3(.030,.024,.022)*(.2+pit)*(.15+.5*sat(wn.y)));
            d=cosine(normalize(wn+.3*(pit-.5)),rnd2());o=p+wn*.002;t*=vec3(.12,.09,.075);continue;}
        if(m<0.){c+=t*(b==0?vec3(.006,.0042,.0036)*(1.+3.*exp(-abs(d.y)*6.)):hall(d));break;}
        vec3 p=o+d*m,n=normal(p.xz);vec4 q=textureLod(pool,p.xz*.5+.5,0.);
        // A standing wave cracks its own skin where the slope is greatest.
        float slope=1.-n.y;q.z=max(0.,q.z-slope*2.6);q.w=min(1.,q.w+slope*.9);
        float plate=smoothstep(.30,.62,q.z);
        float pit=fbm(vec3(p.xz*46.,q.z*2.),4);
        float rough=mix(.03,.45,plate);
        vec3 h=ggx(-d,normalize(n+plate*.35*vec3(pit-.5,0.,vnoise(p.xzx*60.)-.5)),rough,rnd2());
        float w2=sat(-dot(h,d));vec3 f0=mix(vec3(.62,.55,.48),vec3(.05,.045,.045),plate);
        // What a surface mirrors it cannot also shed: glow falls where the metal turns edge-on and reflects the hall.
        q.w*=1.-.55*smoothstep(-.06,.34,q.x+.35*(vnoise(vec3(p.xz*5.,q.x*4.))-.5)); // crests give their heat to the air first
        vec3 F=f0+(1.-f0)*pow(1.-sat(-dot(n,d)),5.);c+=t*emit(q.w,q.z)*(1.-.35*plate*pit)*(1.-F)*mix(2.2,1.05,plate);
        d=reflect(d,h);if(d.y<0.)d.y=-d.y;o=p+vec3(0,.0025,0);t*=f0+(1.-f0)*pow(1.-w2,5.);
        if(max(t.x,t.z)<.01)break;
    }
    return c;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=min(radiance(o,d),vec3(60.));if(any(isnan(c)))c=vec3(0.);
    if(sample_==0){float v=float(imageLoad(sparks,p).r)/256.;c+=float(spp)*(vec3(1.,.42,.10)*v+vec3(1.,.8,.5)*v*v*.5);imageStore(sparks,p,uvec4(0));}
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+c/float(spp),1.));
}
