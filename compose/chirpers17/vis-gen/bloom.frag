#version 330
// A printer's proof of the mill. Ink follows the tool marks; no idle screen noise in Restart.
in vec2 uv;
uniform sampler2D src,history;
#ifdef INDUCTOR
uniform sampler2D macro;
uniform float fieldFocus;
#endif
uniform vec4 hits,music,bands,pulse,reply,brake;
uniform bool reset;
uniform vec2 ratchet;
uniform float resolveLOD;
out vec4 color;
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973)); v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float stripe(float d,float w){return 1./(1.+d*d/(w*w));}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 grade(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
float span(float t,float a,float b){return smoothstep(a-.13,a+.03,t)*(1.-smoothstep(b-.14,b+.01,t));}
float luma(vec3 x){return dot(x,vec3(.24,.67,.09));}
// All radii below are in final-picture pixels. Start one mip down when the
// mesh was rasterised at twice the delivery resolution.
vec4 tap(vec2 p,float offset){return textureLod(src,p,resolveLOD+offset);}
float plate(vec2 p){return tap(p,0.).w;}
float keyway(vec2 p){
    float d=max(abs(p.y)-.177,abs(p.x)-.058-.12*p.y);
    d=max(d,.027-length(p-vec2(0.,.11)));
    d=max(d,min(.017-abs(abs(p.y+.006)-.031),p.x-.037));
    return d;
}
float d3(vec3 p){
    vec2 d=vec2(keyway(p.xy),abs(p.z)-.019);
    return min(max(d.x,d.y),.0)+length(max(vec2(0.),d))-.003;
}
vec3 normal(vec3 p){
    vec2 e=vec2(.0009,.0);
    return normalize(vec3(d3(p+e.xyy)-d3(p-e.xyy),d3(p+e.yxy)-d3(p-e.yxy),d3(p+e.yyx)-d3(p-e.yyx)));
}
const vec3 fire=vec3(1.,.161,.022),ice=vec3(.176,.691,1.);
void main(){
    float beat=music.x,b=pulse.x;
    float carbon=span(b,4.8,7.)+span(b,24.,28.)+span(b,54.,56.);
    float block=span(b,10.,12.)+span(b,44.,48.)+span(b,86.,90.);
    float high=span(b,32.,44.);
    float damage=span(b,48.,60.);
    float drift=span(b,60.,68.);
    float restart=span(b,76.,84.);
    float burnout=span(b,96.,112.);
    float arrest=smoothstep(112.,119.7,b);
    vec2 p=uv-.5,xy=p*vec2(1.77778,1.);
    float r=length(xy),a=atan(xy.y,xy.x);
    float grain=hash(gl_FragCoord.xy+floor(beat*19.));
    float notch=hash(vec2(floor(uv.y*58.),floor(beat*9.)))-.5;
    vec2 film=xy;
    if(b>=24.&&b<28.){
        float flip=sign(xy.x);
        film.x=abs(xy.x)-.447;
        film=turn(flip*.063*reply.y)*film;
        film*=.93;
    }
    film=turn(.084*damage*pulse.z+.031*burnout*sin(21.*r-beat*2.))*film;
    vec2 q=.5+film*vec2(.5625,1.)*(.954+.087*r*r);
    q.x+=notch*(.012*hits.w*carbon+.031*damage*reply.x);
    vec4 s=tap(q,0.);
    vec2 shift=p*(.0015+.005*music.w+.002*hits.y)+vec2(.007*damage*pulse.y,0.);
    vec3 ink=vec3(tap(q+shift,0.).r,s.g,tap(q-shift,0.).b);
    float occ=0.,rim=0.;vec3 glow=vec3(0.),steam=vec3(0.);
    vec2 dir=vec2(cos(grain*6.28),sin(grain*6.28));
    for(int i=1;i<=8;i++){
        float f=float(i),level=min(f,6.);
        vec2 d=dir*vec2(.0012,.0021)*f;
        float dz=s.a-plate(q+d);
        dir=mat2(-.737,.675,-.675,-.737)*dir;
        occ+=smoothstep(.037,.19,dz)*(1.-smoothstep(.29,1.53,dz));
        rim+=smoothstep(.12,.64,abs(dz))/f;
        vec3 g=tap(q,level).rgb;
        glow+=max(vec3(0.),g-.157)*.061;
        vec2 slide=vec2(.0011*exp2(level),0.);
        glow+=max(vec3(0.),tap(q+slide,level*.62).rgb+tap(q-slide,level*.62).rgb-.81)*.019;
        steam+=tap(mix(q,vec2(.5),(f+grain)*.036),2.5).rgb*.125;
    }
    ink*=1.-.093*occ;
    ink+=glow*(.69+.51*reply.z+.42*burnout)+steam*(.042+.19*high+.121*burnout)*(.51+.37*grain);
    ink+=ice*stripe(film.y-.051*sin(beat*.61),.002)*(.015+.37*hits.z)*stripe(film.x,.37);
    vec3 c=pow(grade(ink*(.71-.57*r*r)),vec3(.51));
    float l=luma(c);
    float engraving=smoothstep(.016,.18,length(vec2(dFdx(l),dFdy(l))));
    vec3 cyan=mix(vec3(.008,.025,.052),vec3(.26,.91,1.),.56*engraving+pow(l,3.)*.67+.037*rim);
    cyan+=fire*smoothstep(.25,.59,c.r-c.g);
    c=mix(c,cyan,carbon*.94);
    if(b>=24.&&b<28.)c*=smoothstep(.003,.009,abs(xy.x));
    float hatch=smoothstep(.2,.8,fract((q.x*1.777+q.y)*146.));
    vec3 paper=mix(vec3(.011,.012,.014),vec3(.88,.8,.63),smoothstep(.27,.37,l+.19*engraving+.11*hatch));
    paper=mix(paper,vec3(.98,.115,.01),smoothstep(.18,.37,c.r-c.g));
    c=mix(c,paper,block*.97);
    c=mix(c,vec3(.027,.029,.118)+vec3(.47,.61,1.)*c.b+vec3(1.,.41,.017)*pow(c.r,2.)+.033*ice*rim,high*.86);
    if(drift>0.){
        // The first tooth has fallen out of register. A sodium inspection lamp follows it down.
        float u=(b-60.)/8.;
        vec2 v=turn(.43-.83*u+reply.z*.08)*(xy-vec2(.18*cos(u*5.),.43-.67*u));
        c=mix(c,c*.46+ice*.043+fire*stripe(length(v),.149)*(.29+bands.x),drift);
        if(abs(v.x)<.127 && abs(v.y)<.217){
            vec3 ro=vec3(v,.28),rd=vec3(0,0,-1);
            mat2 yaw=turn(1.06*sin(9.1*u)+u*6.28+.03*pulse.z);
            mat2 pitch=turn(-.21+.34*u+.062*pulse.w);
            ro.yz=pitch*ro.yz;rd.yz=pitch*rd.yz;
            ro.xz=yaw*ro.xz;rd.xz=yaw*rd.xz;
            float dist=.04;
            for(int j=0;j<36;j++){
                vec3 hit=ro+rd*dist;float dd=d3(hit);
                if(dist>.61)break;
                if(dd<.00024){
                    vec3 n=normal(hit);
                    float cut=keyway(hit.xy);
                    float tool=hash(floor(hit.xy*vec2(520.,3180.)));
                    float edge=stripe(cut+.007,.0013)+stripe(cut+.013,.0006);
                    float rib=stripe(abs(hit.x)-.011,.0013)*step(hit.y,.04);
                    float annulus=stripe(length(hit.xy-vec2(.0,.11))-.044,.0011);
                    vec3 reflected=reflect(rd,n);
                    float bar=stripe(reflected.x-.23-.7*hit.y,.112);
                    vec3 steel=vec3(.49,.34,.19)*(.24+.37*abs(n.x)+.25*tool+.39*bar);
                    steel+=ice*(.51*bar+.19*tool+.37*edge+.31*rib);
                    steel+=fire*(.36+.84*bands.x)*(.29+annulus+stripe(cut,.003));
                    steel*=.71+.29*abs(n.z);
                    c=mix(c,steel,drift);break;
                }
                dist+=dd*.94;
            }
        }
    }
    if(restart>0.){
        // The first four bars have long rests. Nothing sweeps on a timer:
        // the previous exposure dies out in one quadrant until the next catch.
        float age=ratchet.x;
        float open=smoothstep(79.93,80.06,b);
        float trace=exp(-age*5.);
        float ring=abs(r-.11-.35*mix(1.-trace,fract((b-76.)*.5),open));
        float flash=.31+.92*max(pulse.w,hits.w)+.59*hits.y;
        vec3 wash=ice*(.44*engraving+.19*rim+.41*l)+fire*stripe(ring,.008);
        wash+=vec3(.087,.131,.211)*stripe(r-.38,.31)+fire*.17*stripe(film.y,.006);
        float quadrant=pow(max(0.,cos(a-2.28-ratchet.y*1.570796)),5.);
        float after=exp(-age*2.8);
        vec3 cold=wash*(.14+.82*trace+.61*quadrant*after)+ice*engraving*.083*after;
        c=mix(c,mix(mix(cold,wash*flash,open),c,smoothstep(80.,84.,b)),restart);
    }
    c+=burnout*(.047+.11*hits.x)*fire*rim;
    c=mix(c,vec3(l)*vec3(.94,.96,1.)+fire*pow(c.r,4.)*.72,arrest);
    if(b>=112. && b<116.){
        float side=sign(brake.x);
        float contact=stripe(xy.x-.39*side+.11*xy.y,.018+.14*abs(brake.x));
        float filaments=pow(max(0.,cos(360.*(r+.018*sin(12.*a))+b*9.)),8.);
        c+=mix(fire,ice,step(0.,side))*abs(brake.x)*contact*(.071+.64*filaments+.16*rim);
        c+=ice*brake.y*(.34*stripe(r-.21,.009)+.24*stripe(xy.y,.007));
        c+=fire*brake.z*stripe(r-.36+.13*brake.w,.023)*(.36+.49*engraving);
    }
    #ifdef INDUCTOR
    if(fieldFocus>0.){
        vec4 iron=textureLod(macro,uv,1.);
        vec3 spill=textureLod(macro,uv,4.4).rgb;
        float dark=textureLod(macro,uv+vec2(-.007,.018),5.1).a;
        // Rack focus off the engraved wheel, leaving a dim rotating key light.
        vec3 rear=tap(q,3.7).rgb;
        c=mix(c,.17*c+ice*(.11*luma(rear)+.036*rim)+.05*rear,fieldFocus);
        c*=1.-.52*dark;
        c=mix(c,grade(iron.rgb/max(iron.a,.001)),iron.a);
        c+=.184*spill+.14*max(spill-.18,vec3(.0));
    }
    #endif
    c+=(grain-.5)*(.032+.013*bands.w);
    c*=1.-smoothstep(119.63,119.98,b);
    if(reset){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);vec3 diff=c-old.rgb;
    float peak=max(max(abs(diff.r),abs(diff.g)),abs(diff.b));
    float w=min(.91,mix(.46,.159,smoothstep(.64,2.,old.a))/max(.001,peak));
    color=vec4(old.rgb+w*diff,.91*old.a+peak*w);
}
