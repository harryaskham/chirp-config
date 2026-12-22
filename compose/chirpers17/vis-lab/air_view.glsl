#version 430
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform sampler3D dye,light,vel;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec3 half_;            // world half extents of the tank
uniform vec3 lampA,lampB,inkA,inkB,slab,slabHalf;
uniform float knife,stain,thick,amb,sheet,sheetPower,dark;uniform vec3 laser,back;uniform vec4 bead;
bool cube(vec3 o,vec3 d,vec3 c,vec3 h,out float a,out float b,out vec3 n){vec3 l=(-sign(d)*h+c-o)/d,u=(sign(d)*h+c-o)/d;a=max(max(l.x,l.y),l.z);b=min(min(u.x,u.y),u.z);
    n=-sign(d)*step(l.yzx,l.xyz)*step(l.zxy,l.xyz);return a<b&&b>0.;}
float hg(float c,float g){return (1.-g*g)/(4.*PI*pow(1.+g*g-2.*g*c,1.5));}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 wall(vec3 d){return back*(.35+.65*exp(-sq((d.y-.02)*1.6)))*(.8+.2*d.x);}
vec3 through(vec3 o,vec3 d,float far,inout float T){
    vec3 c=vec3(0.);float a,b;vec3 n;if(!cube(o,d,vec3(0),half_,a,b,n))return c;a=max(a,0.);b=min(b,far);
    float ha=mix(hg(dot(d,lampA),.55),hg(dot(d,lampA),-.2),.35),hb=mix(hg(dot(d,lampB),.7),hg(dot(d,lampB),-.2),.3);
    float h=2.*half_.x/float(textureSize(dye,0).x)*1.15,t=a+h*rnd();
    for(int i=0;i<260&&t<b;i++){vec3 q=(o+d*t)/half_*.5+.5;vec4 s=textureLod(dye,q,0.);s*=s.a/(s.a+.22);
        if(s.a>.004){vec2 l=textureLod(light,q,0.).rg;vec3 al=clamp(s.rgb/s.a,0.,1.);al=mix(al,vec3(.020,.024,.045)*(.6+al),stain);
            float k=s.a*thick*float(textureSize(dye,0).x)/(2.*half_.x);float e=1.-exp(-k*h);
            // Powdered edge: thin smoke is brighter than thick where it faces the lamp.
            vec3 L=al*(inkA*l.r*ha*14.+inkB*l.g*hb*14.+amb*back);
            c+=T*e*L;T*=1.-e;}
        // The laser sheet: a plane of light a few cells thick, only visible where there is something to light.
        if(sheetPower>0.){float z=abs(q.z-sheet);float g=exp(-sq(z*float(textureSize(dye,0).z)/1.9));if(g>.01){float w=length(textureLod(vel,q,0.).xyz);c+=T*laser*sheetPower*g*(1.-exp(-s.a*3.5))*h*70.*(.30+w*w*.8);}}
        if(T<.01)break;t+=h;}
    return c;}
// Schlieren: no lamp on the smoke at all. Light is bent by the slope of the air's density, and a coloured stop turns the angle into hue.
vec3 schlieren(vec3 o,vec3 d){
    float a,b,e,far=20.;vec3 n;vec3 n3=vec3(textureSize(dye,0)),sc=(slab/n3*2.-1.)*half_,sh=slabHalf/n3*2.*half_;bool solid=false;
    if(cube(o,d,sc,sh,a,e,n)&&a>.0005){far=a;solid=true;}
    float g=ball(o,d,bead);if(g>0.&&g<far){far=g;solid=true;}
    vec2 G=vec2(0.);float D=0.;
    if(cube(o,d,vec3(0),half_,a,b,n)){a=max(a,0.);b=min(b,far);float h=2.*half_.x/n3.x*1.3,t=a+h*rnd();
        for(int i=0;i<230&&t<b;i++){vec3 q=(o+d*t)/half_*.5+.5;vec3 k=1.4/n3;
            float c=textureLod(dye,q,0.).a;vec3 v=vec3(textureLod(dye,q+vec3(k.x,0,0),0.).a,textureLod(dye,q+vec3(0,k.y,0),0.).a,textureLod(dye,q+vec3(0,0,k.z),0.).a)-c;
            G+=vec2(dot(v,cam[0]),dot(v,cam[1]));D+=c*h;t+=h;}}
    G*=knife;float m=1.-exp(-length(G));float w=atan(G.y,G.x);
    vec3 hue=.5+.5*cos(w+vec3(0.,2.1,4.2));hue=hue*hue*1.5;
    vec3 c=mix(vec3(.20,.21,.23)*(1.-.35*dot(d.xy,d.xy)),hue*(.55+.9*m),m)*exp(-D*.55);
    return solid?vec3(.002)+c*.03:c;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=vec3(0.),t=vec3(1.);
    if(knife>0.)c=schlieren(o,d);else{
    vec3 n3=vec3(textureSize(dye,0));vec3 sc=(slab/n3*2.-1.)*half_,sh=slabHalf/n3*2.*half_;
    for(int b=0;b<3;b++){
        float a,e;vec3 n;float far=20.;int what=0;
        if(cube(o,d,sc,sh,a,e,n)&&a>.0005){far=a;what=1;}
        float g=ball(o,d,bead);if(g>0.&&g<far){far=g;what=2;n=normalize(o+d*g-bead.xyz);}
        float T=1.;c+=t*through(o,d,far,T);t*=T;
        if(what==0){c+=t*wall(d);break;}
        vec3 x=o+d*far;
        if(what==1){
            // A plate of dead black stone, honed: nearly nothing but its reflections.
            vec3 q=(x/half_*.5+.5);vec2 li=textureLod(light,q+n*.012,0.).rg;float grit=fbm(x*70.,3);
            c+=t*vec3(.013)*(inkA*li.r*sat(dot(n,lampA))+inkB*li.g*sat(dot(n,lampB)))*(.5+grit)*3.;
            vec3 h=ggx(-d,n,.10+.08*grit,rnd2());t*=schlick(sat(-dot(h,d)),.045);d=reflect(d,h);if(dot(d,n)<0.)break;
        }else{t*=mix(vec3(.62),vec3(1.),pow(1.-sat(-dot(n,d)),5.));d=reflect(d,n);}
        o=x+n*.001;if(max(t.x,t.z)<.01)break;
    }
    }
    if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+min(c,vec3(40.))/float(spp),1.));
}
