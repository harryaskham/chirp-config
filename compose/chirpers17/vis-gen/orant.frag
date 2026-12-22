#version 330
uniform sampler2D die,leaf,sunMap,grainMap;
uniform vec4 score[8];
uniform mat3 sun;
uniform vec3 eye;
uniform bool depthOnly;
in vec3 wp;
in vec2 pos;
in float mould;
out vec4 color;
const vec3 flame=vec3(1.,.156,.017),sunlight=vec3(1.,.65,.31),night=vec3(.056,.27,.37);
float sq(float x){return x*x;}
float gauss(float x){return exp(-x*x);}
float grain(vec2 p){return texture(grainMap,p).r-.5;}
float shade(vec3 p,float c){
    vec3 v=sun*p;
    vec2 q=.5+v.xy/vec2(5.36,4.44);
    float z=.5-v.z/8.-.00061-.00114*(1.-c);
    vec2 d=vec2(.00044,.00027),b=vec2(-d.y,d.x);
    vec4 f=vec4(texture(sunMap,q-d).r,texture(sunMap,q+d).r,texture(sunMap,q+b).r,texture(sunMap,q-b).r);
    vec4 g=vec4(texture(sunMap,q-d*2.71).r,texture(sunMap,q+d*2.71).r,texture(sunMap,q-b*2.71).r,texture(sunMap,q+b*2.71).r);
    return .084+.1145*dot(smoothstep(vec4(z-.00073),vec4(z+.00073),f)+smoothstep(vec4(z-.00123),vec4(z+.00123),g),vec4(1.));
}
float surface(vec2 t){
    vec2 h=texture(die,t).rg;
    return h.x*mould+h.y;
}
void main(){
    if(depthOnly){color=vec4(0.);return;}
    vec4 h=texture(die,pos),data=texture(leaf,pos);
    vec4 clock=score[0],bronze=score[1],kit=score[3],wire=score[4],taper=score[5],bow=score[6],exitCue=score[7];
    float t=clock.x,back=clock.w;
    vec2 p=(pos-.5)*vec2(5.6,3.5);
    float r=length(p);
    float a=atan(p.y,p.x);
    vec2 q=vec2(abs(p.x+.004*sin(5.*p.y)),p.y+.009*p.x);
    vec2 eyeLine=q-vec2(.229,.119);
    float u=eyeLine.x/.157;
    float arc=max(0.,1.-u*u);
    float raise=back*(.08+.92*exitCue.x)*(1.-.44*bow.w);
    float lid=eyeLine.y-.027*u+.024*arc;
    float eyeOpen=raise*arc;
    float slit=smoothstep(-.004,.002,min(.123*eyeOpen-lid,lid+.045*eyeOpen))*smoothstep(.01,.138,arc);
    // Reconstruct the smooth gradient from the full engraving, not from
    // the lower-resolution tessellation that throws the moving shadow.
    vec2 dx=vec2(.00042,0.),dy=vec2(0.,.00067);
    float dl=surface(pos-dx),dr=surface(pos+dx),db=surface(pos-dy),dt=surface(pos+dy);
    float pit=grain(p*.452),tool=grain(p*vec2(.082,.53));
    vec2 slope=vec2(dl-dr,db-dt)/.00469-.066*p;
    slope+=.112*vec2(pit,tool)+.091*data.x;
    slope.y+=1.56*raise*arc*gauss((lid-.113*eyeOpen)/.017);
    vec3 N=normalize(vec3(slope,1.));
    vec3 V=normalize(eye-wp),L=transpose(sun)[2];
    vec3 R=reflect(-V,N),H=normalize(L+V);
    float nl=max(0.,dot(N,L)),ns=max(.0,dot(N,H)),fr=pow(clamp(1.-dot(V,N),0.,1.),4.);
    float ao=exp(-clamp(183.*(.25*(dl+dr+db+dt)-h.x*mould-h.y),0.,1.51));
    float vis=shade(wp,nl);
    float verdigris=smoothstep(.096,.54,data.x+.28*pit+.071*tool+.21*(1.-h.z));
    vec3 metal=mix(vec3(.282,.113,.042),vec3(.009,.108,.101),verdigris);
    vec3 chalk=vec3(.629,.534,.398)*(.93+.24*data.x+.04*pit);
    vec3 base=mix(metal*(.26+.79*h.z),chalk,back*h.z);
    base=mix(base,vec3(.824,.477,.179),h.w);
    float shine=pow(ns,38.+179.*h.w);
    float cut=gauss((R.y-.483)*16.)+.66*gauss((R.x+.614)*31.);
    float window=gauss((R.x+.17*sin(t*.98))/.124)*gauss((R.y-.34)/.62);
    float turned=.55+.45*cos(317.*r+13.*tool+4.*sin(5.*a));
    float fill=pow(max(0.,dot(N,normalize(vec3(.94,-.23,.31)))),3.);
    float fibre=sin(671.*p.y+18.*data.x+5.*tool);
    vec3 diffuse=base*(.052+.146*night+nl*vis*vec3(1.13,.87,.61))*(.92+.31*pit+.116*tool+.044*fibre);
    vec3 spec=mix(base,vec3(1.,.869,.66),.53)*(.14+1.31*h.w+.48*fr);
    vec3 col=diffuse+spec*(.44*cut+shine*vis*(.63+kit.z)+.38*fr);
    col+=window*(.18+turned*.24)*spec*(.24+.93*h.z)*(1.-.7*back);
    col+=mix(night,sunlight,turned)*(.015+.21*h.w)*pow(abs(R.x),7.);
    col+=night*fill*(.136+fr+.37*back)+sunlight*(.14*fr+.014)*h.z;
    col*=ao;
    col*=.81+.19*h.z;
    col+=.21*night*pow(max(.0,dot(N,normalize(vec3(-.56,.79,.24)))),3.7)*h.z;
    col*=1.-.57*smoothstep(1.03,1.79,r);
    // Four struck seals in the corners of the die, each feeding a different
    // quarter of the leaf. Pair them by pitch, not by position in a bar.
    for(int i=0;i<4;i++){
        vec2 at=vec2(i<2?-.937:.937,i%2==0?.469:-.469);
        vec2 v=p-at;
        float b=length(v),polar=atan(v.y,v.x);
        float pulse=bronze[i];
        float rim=gauss((b-.119-.007*cos(13.*polar))/.005)+.5*gauss((b-.089)/.004);
        float petal=pow(.5+.5*cos(7.*polar+1.7*b),3.)*gauss((b-.054)/.026);
        float inside=1.-smoothstep(.113,.124,b);
        float enamel=sqrt(max(0.,1.-sq(b/.118)));
        col=mix(col,vec3(.026,.009,.006)+sunlight*.16*petal+night*.29*enamel,inside*.94);
        col+=sunlight*(rim*.21+gauss((b-.02)/.008)*.4);
        vec3 lamp=mix(flame,vec3(.134,.71,.79),float(i==1||i==2));
        col+=lamp*pulse*(inside*(.91+1.33*petal)+.46*rim+.34*gauss(b/.38));
        col+=sunlight*(.18+.39*wire.z)*h.w*pulse*gauss((b-.79*(1.-pulse))/.116);
    }
    // Hairline gold runs are dry until Taper bites. The fired mould
    // keeps the cooled network after the second bell plate.
    float front=taper.z*.91+.33*taper.w+.077*taper.x;
    float fired=smoothstep(-.015,.108,front-r+.13*data.x);
    float crack=data.w*fired;
    col*=1.-.79*crack;
    col+=crack*mix(flame,sunlight,.33)*(.93+3.37*taper.y+3.1*taper.w)*(1.-.91*back);
    col+=h.w*sunlight*(.059+.49*wire.x+.43*wire.y+.12*wire.w);
    col+=base*back*h.z*(.035+.173*pow(max(N.z,0.),2.));
    float matte=pow(max(0.,dot(N,normalize(vec3(-.44,.79,.37)))),1.4);
    col+=vec3(.041,.089,.136)*matte*h.z*(.23+.77*back);
    col*=1.-.59*back*h.z*data.w;
    col+=sunlight*crack*back*(.16+.397*wire.y);
    col*=1.-.84*max(data.y,data.z);
    col+=flame*(.077+bow.x*3.14+taper.w*.81)*data.z;
    col+=sunlight*data.y*(.07+1.94*bow.x+.43*bow.y);
    // Two cavities, cut into the reverse. The glass bead turns opposite
    // ways to track the upper and lower voices. Both catch the same lamp.
    vec2 iris=eyeLine-vec2(sign(p.x)*(.016+.079*exitCue.z),.011+.019*bow.y);
    float radius=length(iris),angle=atan(iris.y,iris.x);
    float flamelet=.61+.31*sin(angle*27.+13.*radius)+.17*cos(angle*58.-.48*t);
    vec3 ember=vec3(.011,.004,.002)+sunlight*(.47*gauss((radius-.043)/.018)*flamelet+1.04*gauss((radius-.063)/.003));
    ember+=flame*gauss((radius-.042)/.017)*(.44+bow.w*2.7+wire.x+wire.y);
    ember+=vec3(2.9)*exp(-dot(iris-vec2(-.023,.024),iris-vec2(-.023,.024))/.000047);
    ember+=sunlight*gauss((radius-.056)/.004)*.66;
    ember*=1.-.75*gauss(radius/.022);
    float socket=gauss((lid-.028)/.087)*arc;
    col*=1.-back*.71*socket;
    col=mix(col,ember,slit);
    // Raked thread on the two lips of the cavity. Tiny incisions and a
    // moving glint, never a painted lid floating over an open eye.
    float edgeTop=lid-.123*eyeOpen;
    float lip=gauss(edgeTop/.008)+gauss((lid+.045*eyeOpen)/.005);
    float lash=gauss((edgeTop-.019)/.021)*pow(max(.0,cos(199.*u-147.*lid)),5.);
    col+=sunlight*raise*arc*(.48*lip+.29*lash);
    float side=sign(p.x);
    float stream=eyeLine.x+.054+.017*sin(19.*q.y-3.*t+side*.78)+.011*cos(34.*q.y+1.1*t+.973*side);
    float lengthUp=exitCue.x*(.29+.043*side)+bow.z*.55;
    float tear=gauss(stream/(.0041+.0048*sq(sin(24.*q.y-4.*t))))*smoothstep(.06,.087,eyeLine.y)*(1.-smoothstep(lengthUp-.04,lengthUp,eyeLine.y));
    float droplet=length(vec2(stream,eyeLine.y-lengthUp+.021));
    float bead=(1.-smoothstep(.011,.016,droplet))*smoothstep(.074,.093,lengthUp);
    col=mix(col,col*.16+vec3(.94,.263,.006),max(tear,bead));
    col+=sunlight*bead*gauss((droplet-.009)/.004);
    col+=sunlight*tear*(.83+.78*sin(q.y*67.-7.*t));
    float drips=fract((t-8.)*.77+side*.19);
    vec2 offset=vec2(stream+.043*sin(17.*drips+side),eyeLine.y-.09-.67*drips);
    float flick=exp(-sq(offset.x/.009)-sq(offset.y/.021));
    col+=flame*flick*exitCue.x*sq(sin(drips*3.14159265))*3.;
    col+=night*pow(max(dot(R,normalize(vec3(-.9,.1,.56))),0.),16.)*(.31+.76*bow.x);
    col+=sunlight*kit.w*(.035+.094*h.w);
    col+=flame*gauss((r-.32-.94*exitCue.x)/.092)*back*kit.w*.79;
    float rim=gauss((length(p*vec2(1.49,1.)-vec2(0.,.029))-.807)/.023);
    col+=sunlight*rim*h.z*(.18+.36*bow.x+.19*back);
    color=vec4(max(col,vec3(.0)),length(eye-wp));
}
