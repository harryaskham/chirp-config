#version 430
// Liquid metal in a round crucible: struck waves, and a skin that freezes over still metal and tears where it moves.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba32f) writeonly uniform image2D dst; // height, velocity, skin 0..1, heat
uniform sampler2D prev;
uniform int tick,start;
uniform float dt,drag,freeze,pour,swirl,clock;
uniform vec4 hit[8];      // xy, radius, impulse
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    vec2 x=(vec2(p)+.5)/vec2(s)*2.-1.;float r=length(x);
    if(start==1){imageStore(dst,p,vec4(0.,0.,.7*fbm(vec3(x*5.,1.),4)+.2,.62));return;}
    vec4 c=texelFetch(prev,p,0);
    float n=0.;vec4 blur=vec4(0.);
    // Walls reflect: an outside neighbour is this cell.
    for(int i=0;i<4;i++){ivec2 q=p+ivec2(i==0?1:i==1?-1:0,i==2?1:i==3?-1:0);vec2 y=(vec2(q)+.5)/vec2(s)*2.-1.;
        vec4 v=dot(y,y)<.985?texelFetch(prev,q,0):c;n+=v.x;blur+=v;}
    float lap=n-4.*c.x;
    float v=c.y+dt*(lap*.42)-drag*c.y;
    float h=c.x+dt*v;h*=.9994;
    for(int i=0;i<8;i++){if(hit[i].z<=0.)continue;vec2 d=x-hit[i].xy;float q=dot(d,d)/sq(hit[i].z);v+=hit[i].w*(1.-q)*exp(-q);}
    // The skin rides a slow two-cell stir.
    vec2 w=swirl*(vec2(-x.y,x.x)*(.7-r)+.35*vec2(sin(x.y*5.+clock*.31),cos(x.x*5.-clock*.27)))*(1.-smoothstep(.85,1.,r));
    vec4 old=textureLod(prev,(x-w*.004)*.5+.5,0.);
    // Plates: the skin wants to close everywhere except along a moving net of cracks.
    vec2 y=x*7.+.9*vec2(fbm(vec3(x*3.,clock*.05),3),fbm(vec3(x*3.+9.,clock*.05),3))+w*3.*sin(clock*.05);float d1=9.,d2=9.;
    for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=floor(y)+vec2(i,j);vec3 q=hash3(vec3(g,3.));vec2 e=g+.5+.42*sin(clock*(.12+.2*q.z)+TAU*q.xy)-y;float l=dot(e,e);if(l<d1){d2=d1;d1=l;}else d2=min(d2,l);}
    float net=smoothstep(.03,.30,sqrt(d2)-sqrt(d1));float grain=fbm(vec3(x*22.,clock*.03),4);
    float tear=smoothstep(.004,.03,abs(v))+.7*smoothstep(.006,.04,abs(lap));
    float aim=net*(.55+.6*grain)*(.62+.4*smoothstep(.1,1.,r));
    float skin=old.z+freeze*3.*(aim-old.z)-tear*.10*(1.25-grain)-pour*exp(-r*r*5.)*.05;
    float heat=mix(old.w,blur.w*.25,.05)-.0016*(old.w-.50)+.010*tear*(.95-old.w)+pour*.05*exp(-r*r*5.)*(.95-old.w);
    imageStore(dst,p,r<1.?vec4(h,v,clamp(skin,0.,1.),clamp(heat,0.,1.)):vec4(0.,0.,1.,.2));
}
