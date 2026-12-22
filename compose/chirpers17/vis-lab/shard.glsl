#version 430
// A clear solid cut by planes and let go. Exact convex pieces, exact refraction, one wavelength per path.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform int frame,sample_,spp,pieces;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
struct Piece{vec4 pos;vec4 q;vec4 ball;ivec4 span;}; // offset+heat, rotation, bounding sphere, first plane + count
layout(std430,binding=1) readonly buffer Pieces{Piece piece[];};
layout(std430,binding=2) readonly buffer Planes{vec4 plane[];}; // outward normal, distance (local)
uniform float cauchy,tintAmount,flash,wall,dusk;uniform vec3 glass,sun,paper,paper2,edgeInk;uniform vec4 bead,blade;uniform vec3 bladeAxis;
vec3 turn(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
vec3 unturn(vec4 q,vec3 v){return turn(vec4(-q.xyz,q.w),v);}
struct Hit{float t;vec3 n;int id;};
bool convex(int i,vec3 o,vec3 d,out float near,out float far,out vec3 nn,out vec3 nf){
    vec4 q=piece[i].q;vec3 a=unturn(q,o-piece[i].pos.xyz),b=unturn(q,d);near=-1e9;far=1e9;
    ivec4 s=piece[i].span;
    for(int k=s.x;k<s.x+s.y;k++){vec4 p=plane[k];float dn=dot(p.xyz,b),e=p.w-dot(p.xyz,a);
        if(abs(dn)<1e-7){if(e<0.)return false;continue;}
        float t=e/dn;if(dn<0.){if(t>near){near=t;nn=p.xyz;}}else if(t<far){far=t;nf=p.xyz;}
        if(near>far)return false;}
    nn=turn(q,nn);nf=turn(q,nf);return far>0.;}
Hit scene(vec3 o,vec3 d){
    Hit h=Hit(1e9,vec3(0),-1);
    for(int i=0;i<pieces;i++){vec3 c=o-piece[i].ball.xyz;float b=dot(c,d),r=piece[i].ball.w,D=b*b-dot(c,c)+r*r;if(D<0.||(-b+sqrt(D))<0.||-b-sqrt(D)>h.t)continue;
        float a,z;vec3 n,m;if(convex(i,o,d,a,z,n,m)&&a>1e-5&&a<h.t)h=Hit(a,n,i);}
    return h;}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
// A sweep of paper with a hard sun behind a slit, a black flag and one coloured gel; dispersion needs edges to show itself.
vec3 studio(vec3 o,vec3 d,bool seen){
    float t=(wall-o.z)/min(d.z,-1e-4);vec3 c=paper*(.42+.58*sat(d.y*.5+.5));
    if(d.z<0.){vec3 p=o+d*t;float r=length(p.xy*vec2(.62,1.));
        c=mix(paper,paper2,smoothstep(.2,3.4,r));
        float slats=smoothstep(-.02,.02,sin(p.x*3.1+p.y*.9)-.86);c*=1.-(seen?0.:.93)*slats;
    }else{
        vec3 w=d*basis(sun);if(w.z>0.){vec2 e=abs(w.xy/w.z);c+=vec3(26.)*(1.-dusk*.4)*smoothstep(.115,.10,e.x)*smoothstep(.5,.48,e.y);}
        c*=mix(1.,.10,smoothstep(.02,.04,abs(d.y-.05))*smoothstep(.5,.4,abs(d.y)));
    }
    c+=edgeInk*smoothstep(.84,.88,dot(d,normalize(vec3(-1.,.12,.32))))*mix(1.5,2.6,dusk);
    return c;}
// Whether light bounces or passes at a surface is spread evenly over a pixel's paths, one sequence per surface met, instead of rolled afresh each time.
uint pix;float path_;
const float STEP[8]=float[](.8986537126,.8075784952,.7257334129,.6521830259,.5860866975,.5266889867,.4733110133,.4253428);
float pick(int b){return b<8?fract(hash1(pix+uint(b)*7919u)+path_*STEP[b]):rnd();}
float trace(vec3 o,vec3 d,float nm,vec3 rgb){ // radiance at one wavelength
    float n=1.50+cauchy*(1./sq(nm*.001)-2.95),w=1.,c=0.;int in_=-1;bool seen=true;
    for(int b=0;b<14;b++){
        if(in_<0){
            Hit h=scene(o,d);float s=ball(o,d,bead);
            if(s>0.&&s<h.t){vec3 m=normalize(o+d*s-bead.xyz);w*=mix(.62,1.,pow(1.-sat(-dot(m,d)),5.));o+=d*s;d=reflect(d,m);seen=false;continue;}
            if(h.id<0){vec3 e=studio(o,d,seen);c+=w*dot(e*rgb,vec3(1.));break;}
            float F=fresnel(sat(-dot(h.n,d)),1./n);o+=d*h.t;
            if(b==0){float k=max(F,.25);if(pick(b)<k){w*=F/k;d=reflect(d,h.n);o+=h.n*1e-4;seen=false;continue;}w*=(1.-F)/(1.-k);}
            else{float k=b<6?clamp(F,.2,.8):F;if(pick(b)<k){w*=F/k;d=reflect(d,h.n);o+=h.n*1e-4;continue;}w*=(1.-F)/(1.-k);}
            d=refract(d,h.n,1./n);in_=h.id;seen=false;
        }else{
            float a,z;vec3 p,m;if(!convex(in_,o,d,a,z,p,m)){in_=-1;continue;}
            z=max(z,0.);vec3 absorb=glass*tintAmount;w*=exp(-z*dot(absorb*rgb,vec3(1.))/max(dot(rgb,vec3(1.)),.2));
            o+=d*z;
            // Fresh cuts glow at the kerf for a moment.
            float heat=piece[in_].pos.w;if(heat>.001)c+=w*heat*dot(edgeInk*rgb,vec3(1.))*pow(1.-abs(dot(m,d)),3.)*1.4;
            float F=fresnel(sat(dot(m,d)),n);
            // Faint reflections are tried more often than they deserve and counted for less: far fewer lone bright pixels.
            float k=F>.999?1.:(b<6?clamp(F,.2,.8):F);
            if(pick(b)<k){w*=F/k;d=reflect(d,-m);o-=m*1e-4;}else{w*=(1.-F)/(1.-k);d=refract(d,-m,n);o+=m*1e-4;in_=-1;}
        }
        if(b>6){if(rnd()>.8)break;w/=.8;}
    }
    return c;}
#ifdef GUIDE
// Which faces the light at a pixel crosses, in order, without chance: straight through, off the front, and once around inside.
layout(binding=1,rgba32ui) writeonly uniform uimage2D sig;
uint mark(uint h,int id,vec3 n){uvec3 u=floatBitsToUint(n);return pcg(h^pcg(uint(id+2)^pcg(u.x^pcg(u.y^pcg(u.z)))));}
uint walk(vec3 o,vec3 d,int turnAt){
    float n=1.50+cauchy*(1./sq(.55)-2.95);uint h=7u;int in_=-1;
    for(int b=0;b<8;b++){
        if(in_<0){Hit g=scene(o,d);float s=ball(o,d,bead);if(s>0.&&s<g.t)return h+91u;
            if(g.id<0){vec3 w=d*basis(sun);vec2 e=abs(w.xy/max(w.z,1e-4));bool lamp=d.z>=0.&&w.z>0.&&e.x<.11&&e.y<.49,ink=dot(d,normalize(vec3(-1.,.12,.32)))>.86;return pcg(h+(lamp?3u:0u)+(ink?5u:0u));}
            h=mark(h,g.id,g.n);o+=d*g.t;if(b==turnAt){d=reflect(d,g.n);o+=g.n*1e-4;}else{d=refract(d,g.n,1./n);in_=g.id;}
        }else{float a,z;vec3 p,m;if(!convex(in_,o,d,a,z,p,m)){in_=-1;continue;}
            o+=d*max(z,0.);h=mark(h,in_,m);vec3 t=refract(d,-m,n);if(b==turnAt||dot(t,t)<.5){d=reflect(d,-m);o-=m*1e-4;}else{d=t;o+=m*1e-4;in_=-1;}}
    }
    return h;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(sig);if(any(greaterThanEqual(p,s)))return;
    vec3 d=normalize(cam*vec3(((vec2(p)+.5)*2.-vec2(s))/float(s.y),-lens));
    imageStore(sig,p,uvec4(walk(eye,d,-1),walk(eye,d,0),walk(eye,d,1),walk(eye,d,2)));
}
#else
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    // Four wavelengths share each random path, so light that is not split adds back up to white.
    rng(uvec2(p),uint(frame*131+sample_/4));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    pix=pcg(uint(p.x)+pcg(uint(p.y)+pcg(uint(frame))));path_=float(sample_/4);
    float nm;float u=fract(hash1(uint(p.x+p.y*s.x))+(float(sample_%4)*float(spp/4)+float(sample_/4)+.5)/float(spp));
    vec3 ink=spectral(u,nm);vec3 gate=max(ink,0.);
    float e=trace(o,d,nm,gate/max(dot(gate,vec3(1.)),1e-4));
    vec3 c=ink*min(e,12.);if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+c/float(spp),1.));
}
#endif
