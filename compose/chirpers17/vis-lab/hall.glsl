#version 430
// A mirrored room, its floor a grid of mirror-sided charges on springs. Everything is exact: slabs, a cell walk, a faceted sphere.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) uniform image2D acc;
uniform sampler2D mines;      // height, glow, hue, -
uniform int frame,sample_,spp;
uniform vec3 eye;uniform mat3 cam;uniform float lens,focus,aperture;
uniform vec3 room;            // half extents; floor at -room.y
uniform vec4 globe;           // centre, radius
uniform float gust,spin,facets,beams,smoke,strobe,wash,shatter;
uniform vec3 inkA,inkB,inkC;uniform vec4 bead;uniform float rim;
const float G=16.;
vec3 ink(float h){return h<.3333?mix(inkA,inkB,h*3.):h<.6667?mix(inkB,inkC,h*3.-1.):mix(inkC,inkA,h*3.-2.);}
struct Hit{float t;vec3 n;vec3 glow;float mirror;float rough;};
void grid(vec3 o,vec3 d,inout Hit h){
    // Walk the cells between floor and the tallest charge.
    float top=-room.y+1.45,t=0.;
    if(o.y>top){if(d.y>=0.)return;t=(top-o.y)/d.y;}if(t>h.t)return;
    vec2 size=2.*room.xz/G;vec3 p=o+d*(t+1e-5);vec2 c=clamp(floor((p.xz+room.xz)/size),vec2(0.),vec2(G-1.));
    vec2 st=sign(d.xz),nx=((c+max(st,0.))*size-room.xz-o.xz)/d.xz,dt=abs(size/d.xz);float now=t;vec3 side=vec3(0);
    for(int i=0;i<40;i++){
        vec4 m=texelFetch(mines,ivec2(c),0);float y=-room.y+m.x;float leave=min(nx.x,nx.y);
        vec2 mid=(c+.5)*size-room.xz;vec2 half_=size*.5-.035;
        // Inset box of this cell.
        vec3 bo=vec3(mid.x,(-room.y-.5+y)*.5,mid.y),bh=vec3(half_.x,(y+room.y+.5)*.5,half_.y);
        vec3 a=(-sign(d)*bh+bo-o)/d,b=(sign(d)*bh+bo-o)/d;float in_=max(max(a.x,a.y),a.z),out_=min(min(b.x,b.y),b.z);
        if(in_<out_&&in_>1e-4&&in_<h.t){
            h.t=in_;h.n=-sign(d)*step(a.yzx,a.xyz)*step(a.zxy,a.xyz);vec3 q=o+d*in_;vec3 col=ink(m.z);
            if(h.n.y>.5){vec2 e=abs(q.xz-mid)/half_;float rim=smoothstep(.80,.93,max(e.x,e.y));float ring=smoothstep(.05,.0,abs(length(q.xz-mid)/half_.x-.55)-.03);
                h.glow=col*m.y*(.5+7.*rim+9.*ring)+col*.03*rim;h.mirror=.55;h.rough=.05;}
            else{float down=y-q.y;h.glow=col*m.y*5.*exp(-down*5.);h.mirror=.86;h.rough=.012;}
            return;}
        if(leave>h.t)return;
        if(nx.x<nx.y){c.x+=st.x;now=nx.x;nx.x+=dt.x;}else{c.y+=st.y;now=nx.y;nx.y+=dt.y;}
        if(any(lessThan(c,vec2(0.)))||any(greaterThanEqual(c,vec2(G))))return;
        if(d.y>0.&&o.y+d.y*now>top)return;
    }
}
vec3 facet(vec3 n){ // flat glass tiles on latitude rows
    float la=asin(clamp(n.y,-1.,1.)),rows=facets;float i=floor(la/PI*rows+.5);float a=i*PI/rows;
    float cols=max(3.,floor(2.*rows*cos(a)));float lo=atan(n.z,n.x)+spin;float j=floor(lo/TAU*cols);float b=(j+.5)*TAU/cols-spin;
    vec3 f=vec3(cos(a)*cos(b),sin(a),cos(a)*sin(b));
    vec3 jit=hash3(vec3(i,mod(j,cols),1.))-.5;return normalize(f+jit*(.05+shatter));}
vec3 beam(int k,out vec3 col){
    float h=float(k);float la=asin(2.*fract(h*.61803)-1.)*.9,lo=h*2.39996-spin*1.;col=ink(fract(h*.381));return vec3(cos(la)*cos(lo),sin(la),cos(la)*sin(lo));}
// Closed-form glow of thin rays of light seen across a segment of haze.
vec3 haze(vec3 o,vec3 d,float len){
    vec3 c=vec3(0.);
    for(int k=0;k<15;k++){vec3 col;vec3 b=beam(k,col);vec3 w=o-globe.xyz;float bd=dot(b,d),e=1.-bd*bd;if(e<1e-4)continue;
        float s=(bd*dot(w,b)-dot(w,d))/e,u=(dot(w,b)-bd*dot(w,d))/e;s=clamp(s,0.,len);u=max(u,globe.w);
        vec3 x=o+d*s,y=globe.xyz+b*max(dot(x-globe.xyz,b),globe.w);float r2=dot(x-y,x-y);
        float on=hash1(uint(k)*31u+uint(gust)*61u);if(on<.45)continue;
        c+=col*.00011/(r2+.000022)/sqrt(e)*(on-.35)*exp(-.12*u);}
    return c*beams*smoke+wash*.0016*mix(inkA,inkC,.5+.5*d.y)*(1.-exp(-len*.16));}
float ball(vec3 o,vec3 d,vec4 s){vec3 q=o-s.xyz;float b=dot(q,d),h=b*b-dot(q,q)+s.w*s.w;if(h<0.)return -1.;h=-b-sqrt(h);return h>.0005?h:-1.;}
vec3 radiance(vec3 o,vec3 d){
    vec3 c=vec3(0.),t=vec3(1.);
    for(int b=0;b<16;b++){
        vec3 k=(sign(d)*room-o)/d;Hit h=Hit(min(k.x,min(k.y,k.z)),vec3(0),vec3(0),.93,.0);
        if(k.x<k.y&&k.x<k.z)h.n.x=-sign(d.x);else if(k.y<k.z)h.n.y=-sign(d.y);else h.n.z=-sign(d.z);
        vec3 p=o+d*h.t;
        if(h.n.y==0.){ // wall panels: thin black seams, and a lit skirting line
            vec2 q=vec2(h.n.x!=0.?p.z:p.x,p.y);vec2 e=abs(fract(q/vec2(1.2,1.3))-.5);float seam=smoothstep(.488,.494,max(e.x,e.y));
            h.mirror=mix(.92,.05,seam);h.glow=vec3(0.);
        }else if(h.n.y<0.){vec2 e=abs(fract(p.xz*.5)-.5);float tube=smoothstep(.018,.008,abs(e.x-.25))*step(e.y,.42);
            h.glow=tube*(vec3(1.)*strobe*5.+wash*.35*mix(inkB,vec3(1.),.4));h.mirror=.75;h.rough=.02;}
        grid(o,d,h);
        float g=ball(o,d,globe);if(g>0.&&g<h.t){h.t=g;vec3 n=normalize(o+d*g-globe.xyz);h.n=facet(n);if(dot(h.n,d)>0.)h.n=n;h.glow=vec3(0.);h.mirror=.92;h.rough=0.;
            float la=asin(clamp(n.y,-1.,1.))/PI*facets,ci=floor(la+.5),co=max(3.,floor(2.*facets*cos(ci*PI/facets)));vec2 e=abs(vec2(la-ci,fract((atan(n.z,n.x)+spin)/TAU*co)-.5));if(max(e.x,e.y)>.455)h.mirror=.03;}
        g=ball(o,d,bead);if(g>0.&&g<h.t){h.t=g;h.n=normalize(o+d*g-bead.xyz);h.glow=rim*vec3(.030,.036,.060)*pow(1.-sat(-dot(h.n,d)),2.5);h.mirror=mix(.7,.85,rim);h.rough=0.;}
        c+=t*haze(o,d,h.t);
        t*=exp(-h.t*.05*smoke);
        c+=t*h.glow;
        o+=d*h.t+h.n*2e-4;
        vec3 m=h.rough>0.?ggx(-d,h.n,h.rough,rnd2()):h.n;d=reflect(d,m);if(dot(d,h.n)<0.)d=reflect(d,h.n);
        t*=h.mirror*vec3(.985,1.,.99);
        float keep=min(1.,max(t.x,max(t.y,t.z))*3.);if(rnd()>keep)break;t/=keep;
    }
    return c;}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(acc);if(any(greaterThanEqual(p,s)))return;
    rng(uvec2(p),uint(frame*131+sample_));
    vec2 f=((vec2(p)+rnd2())*2.-vec2(s))/float(s.y);
    vec3 q=vec3(f,-lens)/lens*focus;vec2 l=disk(rnd2())*aperture;
    vec3 o=eye+cam*vec3(l,0.),d=normalize(cam*(q-vec3(l,0.)));
    vec3 c=min(radiance(o,d),vec3(40.));if(any(isnan(c)))c=vec3(0.);
    vec4 old=sample_==0?vec4(0.):imageLoad(acc,p);
    imageStore(acc,p,vec4(old.rgb+c/float(spp),1.));
}
