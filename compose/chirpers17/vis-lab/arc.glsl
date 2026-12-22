#version 430
// A charged acrylic block. Every ray is traced through real faces: refraction in, total internal reflection, out.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform sampler3D tree;       // distance (voxels), path, log flow, limb+order
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec4 shots[24];       // age s, strength, limb, speed
uniform vec4 inks[24];        // colour, reach of the pulse along the branch
uniform float grown,scar,edge,limbs,flash,floorY,bias;
uniform vec3 edgeInk,edgeInk2;uniform vec4 bead;uniform float rim;
uniform float polar;          // 0: the block in the dark. 1: between crossed polarisers, with a lamp behind it
uniform vec3 lamp;            // where that lamp is
uniform vec4 load;            // bend, twist, squeeze, how hard the branches wedge the resin apart
uniform vec4 blows[12];       // age s, strength, where on the block, speed
const vec3 H=vec3(.9,.5,.6);  // half size; 288:160:192 lattice
const float N=1.491;
vec4 cell(vec3 p){return textureLod(tree,(p/H*.5+.5),0.);}
vec3 room(vec3 d){
    float up=d.y;vec3 c=vec3(.0022,.0026,.0042)*(1.+2.*sat(up));
    // One dim window high behind the camera line, so the faces are seen to be there.
    vec3 w=d*basis(normalize(vec3(.25,.75,.62)));if(w.z>0.){vec2 e=abs(w.xy/w.z);c+=vec3(.05,.058,.075)*smoothstep(.42,.38,e.x)*smoothstep(.62,.55,e.y)*smoothstep(.012,.022,abs(e.x-.2))*smoothstep(.012,.022,abs(e.y-.2));}
    c+=edge*edgeInk*.10*smoothstep(.994,.999,dot(d,normalize(vec3(-.8,.5,.3))));
    c+=edge*edgeInk2*.08*smoothstep(.992,.999,dot(d,normalize(vec3(.7,.6,-.4))));
    return c;
}
// Strained resin splits light in two, and the two halves come out of step. Between crossed polarisers that lag is a colour;
// where nothing is strained nothing gets through, so the room goes black by itself. Lag is counted in waves of green.
vec2 pull(vec3 u,float m,vec3 a,vec3 b){float x=dot(u,a),y=dot(u,b);return m*vec2(x*x-y*y,2.*x*y);}
vec2 strain(vec3 o,vec3 d,float len){
    vec3 a=normalize(abs(d.y)<.95?cross(d,vec3(0,1,0)):cross(d,vec3(1,0,0))),b=cross(a,d);
    vec2 q=vec2(0.);const int M=26;float h=len/float(M),t=(.35+.3*rnd())*h;
    for(int i=0;i<M;i++,t+=h){
        vec3 p=o+d*t,w=p/H;
        q+=h*pull(vec3(1,0,0),load.x*(w.y+.8*w.z),a,b);                                  // bent like a ruler
        q+=h*pull(normalize(vec3(0,1,1)),load.y*w.x*w.z,a,b);                   // wrung
        vec3 g=w*w*w*w*w;q+=h*load.z*(pull(vec3(0,1,0),g.x,a,b)+pull(vec3(0,0,1),g.y,a,b)+pull(vec3(1,0,0),g.z,a,b)); // skin still tight from the mould
        vec4 c=cell(p);float grow_=1.-smoothstep(grown-.02,grown+.02,c.w);
        const float E=.016;vec3 n=vec3(cell(p+vec3(E,0,0)).x-c.x,cell(p+vec3(0,E,0)).x-c.x,cell(p+vec3(0,0,E)).x-c.x);
        float l=length(n);if(l>1e-4)q+=h*pull(n/l,load.w*(.25+.75*grow_)/(1.+c.x*.16),a,b);
        for(int j=0;j<12;j++){
            vec4 e=blows[j];if(e.y<.01)continue;
            vec3 z=p-vec3(-H.x+2.*H.x*e.z,0.,0.);float r=length(z)+1e-4,x=(r-e.x*e.w)/.10;
            q+=h*pull(z/r,e.y*exp(-x*x)*cos(x*3.)/(.35+r),a,b);
        }
    }
    return q;
}
vec3 fringes(vec2 q){
    float lag=length(q);vec3 k=lag*vec3(.84,1.,1.24);
    vec3 c=.5-.5*cos(6.2832*k)*exp(-k*k*.012);                                  // high orders wash out to pink and green, then white
    float axis=q.x*q.x/max(dot(q,q),1e-6);c*=mix(1.,axis,.22);return c*c*(1.35-.35*c)*mix(vec3(1.),vec3(1.06,.86,1.08),smoothstep(1.6,2.6,lag));
}
vec3 lampLight(vec3 d){return vec3(1.,.97,.92)*(.25+.75*smoothstep(-.5,.7,dot(d,lamp)));}
// Light along a chord of the block: discharge glow, plus fractures lit by the strips glued to the end faces.
vec3 chord(vec3 o,vec3 d,float len,out float shade){
    shade=0.;vec3 c=vec3(0.);float t=rnd()*.012;
    for(int i=0;i<150&&t<len;i++){
        vec3 p=o+d*t;float r=max(cell(p).x*.667,.0);
        float h=clamp(r*.0045,.0042,.028);
        if(r<4.5){
            vec4 q=texelFetch(tree,ivec3((p/H*.5+.5)*vec3(textureSize(tree,0))),0);
            float limb=floor(q.z),when=q.w,size=fract(q.z)/.96;
            if(when<grown){
                float core=1./(1.+r*r*14.),aura=exp(-r*1.15);shade+=h*core*(.4+1.6*size);
                float fresh=exp(-(grown-when)*70.);
                // Fracture surfaces scatter the edge light, flickering with facet angle.
                float facet=pow(hash(floor(p*140.)),5.);
                float side=exp(-(p.x+H.x)*1.35),other=exp(-(H.x-p.x)*1.35);
                c+=h*scar*(core*7.+.10*aura)*(.30+5.*facet)*(edgeInk*side+edgeInk2*other)*edge*(.25+1.5*size);
                c+=h*fresh*flash*vec3(.8,.7,1.)*core*30.;
                for(int j=0;j<24;j++){
                    vec4 e=shots[j];if(e.y<.004)continue;
                    float own=e.z<0.?1.:1.-smoothstep(.0,.06,abs(fract((limb*.61803+e.z)+.5)-.5)-.10);
                    if(own<=0.)continue;
                    float lag=e.x-q.y/e.w;if(lag<0.)continue;
                    float live=exp(-lag/inks[j].w)*own*e.y;
                    float jitter=.45+.55*hash1(uint(limb)*911u+uint(e.x*240.)+uint(j)*77u);
                    c+=h*live*jitter*(core*(vec3(.9)+inks[j].rgb)*(10.+60.*size*size)+aura*inks[j].rgb*(1.3+5.*size));
                }
            }
        }
        t+=h;
    }
    return c;
}
bool block(vec3 o,vec3 d,out float a,out float b,out vec3 na){
    vec3 i=1./d,n=i*o,k=abs(i)*H,t1=-n-k,t2=-n+k;a=max(max(t1.x,t1.y),t1.z);b=min(min(t2.x,t2.y),t2.z);
    if(a>b||b<0.)return false;na=-sign(d)*step(t1.yzx,t1.xyz)*step(t1.zxy,t1.xyz);return true;}
vec3 out_(vec3 p,vec3 d){ // where an inside ray leaves, as face normal
    vec3 t=(sign(d)*H-p)/d;vec3 n=vec3(0);if(t.x<t.y&&t.x<t.z)n.x=sign(d.x);else if(t.y<t.z)n.y=sign(d.y);else n.z=sign(d.z);return n;}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 radiance(vec3 o,vec3 d){
    vec3 c=vec3(0.),t=vec3(1.);bool in_=false;vec2 lag=vec2(0.);
    for(int b=0;b<11;b++){
        if(!in_){
            float a,e;vec3 n;bool hit=block(o,d,a,e,n)&&a>1e-4;
            float g=d.y<-1e-4?(floorY-o.y)/d.y:-1.;float s=ball(o,d,bead);
            if(s>0.&&(!hit||s<a)&&(g<0.||s<g)){vec3 p=o+d*s;n=normalize(p-bead.xyz);c+=rim*t*vec3(.020,.028,.046)*pow(1.-sat(-dot(n,d)),2.5);t*=mix(vec3(.6),vec3(1.),pow(1.-sat(-dot(n,d)),5.));d=reflect(d,n);o=p+n*.001;continue;}
            if(g>0.&&(!hit||g<a)){
                if(b>6)break;vec3 p=o+d*g;if(polar>0.)c+=polar*t*.8*fringes(lag);
                float dust=fbm(vec3(p.xz*2.,0.),3);
                vec3 h=ggx(-d,vec3(0,1,0),mix(.015,.07,dust),rnd2());d=reflect(d,h);if(d.y<0.)break;
                t*=schlick(sat(dot(d,h)),.05);o=p+vec3(0,.001,0);continue;}
            if(!hit){c+=t*room(d)*(1.-.8*polar);if(polar>0.)c+=polar*t*lampLight(d)*fringes(lag);break;}
            vec3 p=o+d*a;
            // Saw-cut edges are matt; they catch whatever the charge throws at them.
            vec3 q=abs(p/H);vec3 e3=(1.-q)*H;float rim=min(max(e3.x,e3.y),min(max(e3.y,e3.z),max(e3.x,e3.z)));
            if(rim<.0055){c+=t*(.05*edge*(edgeInk*sat(.6-p.x)+edgeInk2*sat(.6+p.x))+flash*.35*vec3(.6,.55,1.));if(rnd()<.6)break;}
            float F=fresnel(sat(-dot(n,d)),1./N);
            if(b==0){float pick=mix(.5,.12,polar);if(rnd()<pick){t*=F/pick;d=reflect(d,n);o=p+n*.0005;continue;}t*=(1.-F)/(1.-pick);}
            else if(rnd()<F){d=reflect(d,n);o=p+n*.0005;continue;}
            d=refract(d,n,1./N);o=p;in_=true;
        }else{
            vec3 n=out_(o,d);vec3 k=(sign(d)*H-o)/d;float len=min(k.x,min(k.y,k.z));
            float shade;c+=t*chord(o,d,len,shade);t*=exp(-polar*shade*150.);
            t*=exp(-len*vec3(.10,.055,.035));
            if(polar>0.)lag+=strain(o,d,len);
            vec3 p=o+d*len;
            float F=fresnel(sat(dot(n,d)),N);
            if(rnd()<F){d=reflect(d,-n);o=p-n*.0004;}
            else{d=refract(d,-n,N);o=p+n*.0004;in_=false;}
        }
        float keep=min(1.,max(t.x,max(t.y,t.z))*4.);if(rnd()>keep)break;t/=keep;
    }
    return c;
}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=min(radiance(o,d),vec3(60.));if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+c/float(spp),1.));
}
