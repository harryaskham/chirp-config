#version 430
// The plate as wet tissue under a raking lamp and over a light table; heightfield march, soft shadow, thickness transmission.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform sampler2D scent;
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec2 plate;          // world size of one tile
uniform float tall,table,lamp,charge;uniform vec3 lampDir,skin,prey,spark;uniform vec4 bead;
vec4 at(vec2 x,float l){return textureLod(scent,x/plate,l);}
float sheet(vec4 v){float a=1.-exp(-v.r*.085),b=1.-exp(-v.g*.16);return a*.9+b*.75-.35*a*b;}
float height(vec2 x,float l){return tall*sheet(at(x,max(l,.9)));}
vec3 normal(vec2 x,float e,float l){return normalize(vec3(height(x-vec2(e,0),l)-height(x+vec2(e,0),l),2.*e,height(x-vec2(0,e),l)-height(x+vec2(0,e),l)));}
float march(vec3 o,vec3 d,float far){
    if(d.y>=0.&&o.y>tall)return -1.;
    float t=o.y>tall?(tall-o.y)/d.y:0.;float end=d.y<0.?min(far,-o.y/d.y):far;float px=2./lens/720.;
    for(int i=0;i<90;i++){vec3 p=o+d*t;float l=log2(max(1.,t*px*float(textureSize(scent,0).x)/plate.x));
        float h=p.y-height(p.xz,l*.7);if(h<.00012*(1.+t))return t;t+=max(h*.55,.0004*(1.+t));if(t>end)return d.y<0.?end:-1.;}
    return t;}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 air(vec3 d){return vec3(.004,.005,.006)+lamp*.022*vec3(1.,.93,.82)*pow(sat(dot(d,lampDir)*.5+.5),6.)+table*.02*skin*exp(-abs(d.y)*9.);}
vec3 surface(vec3 o,vec3 d,float t){
    vec3 p=o+d*t;float px=t*2./lens/720.;float l=log2(max(1.,px*float(textureSize(scent,0).x)/plate.x));
    float e=max(plate.x/float(textureSize(scent,0).x)*1.2,px);
    vec4 v=at(p.xz,l);vec3 n=normal(p.xz,e,l);float h=height(p.xz,l);
    float a=1.-exp(-v.r*.085),b=1.-exp(-v.g*.16);
    // Raking lamp with a short screen-free shadow march.
    float sh=1.;vec3 q=vec3(p.x,h+.0006,p.z);float u=.0015+.002*rnd();
    for(int i=0;i<22;i++){vec3 r=q+lampDir*u;sh=min(sh,sat(1.+(r.y-height(r.xz,l+.5))/(u*.10+.0004)));if(sh<=0.||r.y>tall)break;u*=1.22;}
    float nl=sat(dot(n,lampDir));vec3 r=reflect(d,n);
    vec3 meat=mix(skin,prey,b/(a+b+.02));
    float thick=h/tall;
    vec3 ground=vec3(.012,.014,.014)*(.6+.8*vnoise(vec3(p.xz*90.,0.)));
    vec3 body=mix(ground,meat*(.30+.25*thick),smoothstep(.02,.22,a+b));
    vec3 c=body*lamp*(nl*sh*vec3(1.,.95,.86)*1.9+.03);
    // Backlight eaten by thickness: thin membranes glow, trunks go dark.
    vec3 sigma=(1.12-meat)*5.5;
    c+=table*exp(-sigma*thick*1.5)*(.05+.95*smoothstep(.0,.10,a+b)*exp(-.4*thick))*vec3(1.,.96,.88)*mix(vec3(.05),vec3(1.),smoothstep(.01,.09,a+b))*.55;
    // Struck notes ride the veins.
    float hot=1.-exp(-v.b*charge*.10);c+=spark*hot*(.25+1.1*thick)*1.1+vec3(1.,.90,.72)*pow(hot,4.)*1.6;
    float w=sat(-dot(n,d));float F=.028+.97*pow(1.-w,5.);
    vec3 half_=normalize(lampDir-d);float gloss=mix(60.,420.,sat(a+b));
    c+=lamp*sh*nl*pow(sat(dot(n,half_)),gloss)*gloss*.022*vec3(1.,.97,.92)*(.3+a+b);
    c+=F*air(r)*3.;
    return c;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c;float g=ball(o,d,bead);float t=march(o,d,9.);
    if(g>0.&&(t<0.||g<t)){vec3 b=o+d*g,n=normalize(b-bead.xyz);vec3 r=reflect(d,n);float u=march(b+n*.001,r,3.);
        c=(u<0.?air(r)*2.+lamp*3.*smoothstep(.985,.995,dot(r,lampDir)):surface(b,r,u))*mix(vec3(.62),vec3(1.),pow(1.-sat(-dot(n,d)),5.));}
    else if(t<0.)c=air(d);
    else{c=surface(o,d,t);float fog=1.-exp(-t*t*.055);c=mix(c,air(vec3(d.x,abs(d.y),d.z)),fog);}
    if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+min(c,vec3(40.))/float(spp),1.));
}
