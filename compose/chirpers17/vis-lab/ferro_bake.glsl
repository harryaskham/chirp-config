#version 430
// Rosensweig instability: below a critical field the oil is a mirror, above it each lattice site erupts.
// Unwrapped torus: x = position on the wheel (material, not space), y = around the tube. L above, R below.
layout(local_size_x=8,local_size_y=8) in;
#include "common.glsl"
layout(binding=0,rgba16f) writeonly uniform image2D dst;
uniform sampler2D store; // columns of recorded spectrum; rg = left/right, b = age in turns
uniform vec2 cells;      // sites around the wheel, sites around the tube
uniform float swell,critical,reach,forget,calm;
uniform vec4 shock[14];  // place on the wheel, age in seconds, power, width
float wave(float x){     // crests racing both ways round from every recent blow
    float h=0.;for(int i=0;i<14;i++){if(shock[i].z<=0.||shock[i].y>.9)continue;
        float d=abs(fract(x-shock[i].x+.5)-.5),u=(d-shock[i].y*.95)/shock[i].w;
        h+=shock[i].z*exp(-shock[i].y*4.2)*(1.-.7*u*u)*exp(-.5*u*u);}
    return clamp(h,-.7,1.2);}
float site(vec2 c,out float age){
    vec2 q=vec2((c.x+.5*mod(c.y,2.)+.5)/cells.x,(c.y+.5)/cells.y);
    float side=q.y*2.-1.;                       // -1..1, 0 = outermost
    float band=pow(abs(side),.82)*.93+.02;
    vec4 s=textureLod(store,vec2(band,fract(q.x)),0.);
    age=s.b;
    float v=side>0.?s.r:s.g;
    float jitter=.86+.28*hash(vec2(mod(c.x,cells.x),c.y));
    float w=wave(q.x);
    float over=max(0.,v*jitter-critical+max(w,0.)*(.20+.45*v))/(1.-critical)*(1.+.35*min(w,0.));
    return min(pow(over,1.35)*exp(-age*forget)*calm+.22*max(w,0.)*jitter,1.3);
}
void main(){
    ivec2 p=ivec2(gl_GlobalInvocationID.xy),s=imageSize(dst);if(any(greaterThanEqual(p,s)))return;
    vec2 g=(vec2(p)+.5)/vec2(s)*cells-.5;
    float row=floor(g.y);float h=0.,mass=0.,top=0.;
    for(int j=-1;j<=2;j++){
        float y=row+float(j),yy=mod(y+cells.y,cells.y);
        float shift=.5*mod(yy,2.);
        float x0=floor(g.x-shift);
        for(int i=-1;i<=2;i++){
            vec2 c=vec2(x0+float(i),yy);
            vec2 d=vec2(g.x-shift-c.x,(g.y-y)*.8660254);
            float age;float a=site(vec2(mod(c.x+cells.x,cells.x),yy),age);
            float r=length(d);
            // Concave flanks, blunt capillary tip, and the trough each peak drains around itself.
            float w=mix(.62,.95,sat(a*1.4));
            float k=max(0.,1.-r/w);
            float tip=pow(k,1.75)*(1.-.10*exp(-r*r*90.));
            h=max(h,a*tip)+.18*min(h,a*tip);
            mass+=a*exp(-r*r*1.9);top=max(top,a*exp(-r*r*6.));
        }
    }
    float base=swell*.05+.035*mass*reach;
    float moat=-.020*sat(mass*1.6)*(1.-sat(top*2.2));
    imageStore(dst,p,vec4(h*reach+base*.35+moat+.030*wave((float(p.x)+.5)/float(s.x)),top,mass,1.));
}
