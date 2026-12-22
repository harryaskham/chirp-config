#version 330
in vec3 world,n,stock;
in float heat,cold;
flat in int part,kind;
uniform vec4 cue[10];
uniform vec3 eye;
uniform mat3 sun;
uniform bool depthOnly;
uniform sampler2D shadow,grain;
out vec4 color;
const vec3 fire=vec3(1.,.196,.036),arc=vec3(.039,.603,1.),brass=vec3(.71,.327,.096);
float sq(float x){return x*x;}
float stripe(float d,float w){return 1.-smoothstep(w,w+max(.00009,.93*fwidth(d)),abs(d));}
float noise(vec2 q){return texture(grain,q).r-.5;}
float shade(vec3 P,float slope){
    vec3 v=sun*P;
    vec2 q=.5+v.xy/12.;
    if(max(abs(q.x-.5),abs(q.y-.5))>.495)return 1.;
    float z=.5-v.z/24.-.00037-.0012*(1.-slope);
    vec2 dx=vec2(.00046,.00018);vec2 dy=vec2(-dx.y,dx.x);
    vec4 depths=vec4(texture(shadow,q-dx).r,texture(shadow,q+dx).r,texture(shadow,q-dy).r,texture(shadow,q+dy).r);
    return .11+.2225*dot(step(vec4(z),depths),vec4(1.));
}
vec3 environment(vec3 r,float g){
    float edge=exp(-sq((r.y-.38)*10.))+exp(-sq((r.y+.59)*21.));
    float slot=exp(-sq((r.x+.67)*16.))+.38*exp(-sq((r.x-.59)*44.));
    float arch=pow(max(0.,-r.z),9.);
    return vec3(.033,.047,.074)+vec3(.53,.78,1.)*(edge*.79+arch*1.21)+vec3(1.,.49,.27)*slot*g;
}
void main(){
    if(depthOnly){color=vec4(0.);return;}
    vec3 V=normalize(eye-world);
    float dist=length(eye-world);
    vec3 N=normalize(n);
    if(dot(N,V)<0.)N=-N;
    vec2 q=vec2(stock.x+.57*stock.z,stock.y-.47*stock.z);
    float m=length(stock.xy);
    if(part==1||part==3)q=vec2(atan(stock.y,stock.x)*3.,m+stock.z*.81);
    float scoring=noise(q*vec2(.025,.87));
    float pit=noise(q*.317);
    float wear=clamp(.54+noise(q*.017)*1.2+.3*pit,0.,1.);
    vec3 tangent=normalize(cross(N,abs(N.z)<.86?vec3(0.,0.,1.):vec3(0.,1.,0.)));
    N=normalize(N+.113*(scoring+.39*pit)*tangent+.059*pit*cross(tangent,N));
    vec3 L=transpose(sun)[2];
    float c=max(.0,dot(N,L));float incidence=max(.0,dot(V,N));
    float visibility=shade(world,c);
    float F=.06+.94*pow(clamp(1.-incidence,0.,1.),4.);
    vec3 R=reflect(-V,N);
    vec3 H=normalize(V+L);
    float anis=exp(-sq(dot(H,tangent)*8.)-sq(dot(H,cross(N,tangent))*27.));
    vec3 tint=mix(fire,arc,cold);
    vec3 oxide=.5+.5*cos(vec3(1.,1.19,1.36)*(9.+13.*incidence+2.6*wear)+vec3(0.,.7,1.45));
    vec3 steel=mix(vec3(.047,.071,.098),vec3(.011,.013,.021),wear);
    vec3 base=kind==0?steel:(kind==1?mix(vec3(.273,.296,.31),brass,wear):vec3(.34,.17,.053));
    if(kind==5)base=vec3(.009,.012,.021);
    vec3 env=environment(R,.74+.48*cue[2].x);
    float back=pow(max(0.,dot(R,normalize(-world+vec3(0.,0.,-7.)))),6.);
    vec3 surface=base*(.093+.118*N.y+.84*c*visibility);
    surface+=mix(base,vec3(.63),F)*env*(.23+.69*visibility)*(1.28-.48*wear);
    surface+=vec3(1.,.821,.573)*anis*visibility*(kind==0?.46:1.77)+arc*back*(.091+.33*F);
    surface*=1.+.49*pit+.51*scoring;
    if(kind==1||kind==2)surface+=oxide*.069*(wear+.56)*(.63+F);
    // Light from the orbiting wire and the axial furnace. Thin recut rings
    // retain a wide grazing reflection after the forging pulse decays.
    float radial=length(world.xy);
    float halo=exp(-sq((radial-2.16)*1.53)-sq((world.z-.6)*1.16));
    vec3 lamp=mix(fire,arc,cue[1].z);
    float gate=1.-.83*max(cue[3].x,cue[3].y);
    surface+=lamp*halo*gate*(.033+.163*cue[1].y)*(.17+F+.46*heat);
    if(kind==2)surface+=tint*(.083+.34*heat)*(1.+.41*oxide);
    if(part==2)surface+=tint*(1.04+1.89*heat)*heat*(kind==3?1.:.33);
    else if(kind==3)surface+=mix(tint,vec3(1.,.75,.41),.21)*heat*(part==0?1.41:3.4);
    if(kind==4)surface+=vec3(1.,.061,.007)*(.47+3.28*heat);
    if(part>=10&&part<20){
        float ribs=stripe(fract(stock.x*27.+.48)-.5,.11);
        float notch=abs(stock.y)-.119+.021*sin(stock.x*42.);
        float thread=stripe(notch,.014);
        surface+=tint*heat*(.151+.44*ribs)+vec3(.49,.156,.07)*heat*heat*.21;
        surface+=vec3(1.,.74,.45)*thread*heat*1.57;
        surface+=vec3(.18,.47,.74)*stripe(stock.y,.027)*(.3+.54*heat);
        surface+=brass*pow(max(.0,dot(R,normalize(vec3(.7,-.4,.8)))),15.);
    }
    if(kind==5)surface=surface*.032+vec3(.036,.079,.121)*F+.017*oxide.r;
    if(kind==6)surface*=.4;
    if(kind==7)surface=vec3(1.,.016,.003)*(.17+.93*heat)*(.027+F+.46*wear);
    // The broad unlit areas of the pillars must stay black. Only thin
    // bevels, burnished ribs and the rim around the furnace see the sky.
    if(part==0){
        float fall=exp(-.011*dot(world.xy,world.xy));
        float ladder=stripe(fract(.67*stock.y+.239*stock.x)-.53,.012);
        surface*=(.039+.251*F+.31*fall+.112*ladder);
        surface+=arc*(.036*F+.05*ladder)*fall;
    }
    if(part==1||part>=10){
        float groove=stripe(fract(41.*q.x+2.*q.y)-.5,.116);
        surface*=.71+.19*groove+.33*F;
    }
    float fog=1.-exp(-.041*max(0.,dist-4.7));
    vec3 mist=mix(vec3(.013,.032,.048),vec3(.088,.17,.26),smoothstep(6.,28.,dist));
    surface=mix(surface,mist,fog*.34);
    color=vec4(max(vec3(.0),surface),dist);
}
