#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate,history,chart;
uniform vec4 clock,gates,choir,teeth,band,cue;
uniform bool reset;
float n(vec2 p){return textureLod(chart,p/512.,0.).r;}
float cloud(vec2 p){return n(p)*.51+n(p*2.19)*.28+n(p*4.31)*.14+n(p*9.39)*.07;}
float glint(float d,float w){return 1./(1.+d*d/(w*w));}
float figure(vec2 v){
    float coat=max(abs(v.x)-.17+.09*v.y,abs(v.y-.52)-.29);
    float hat=max(abs(v.x)-.126,abs(v.y-.936)-.014);
    float rim=length(v-vec2(.0,.897))-.104;
    float legs=max(abs(abs(v.x)-.062)-.033,abs(v.y-.15)-.156);
    float bag=max(abs(v.x-.182)-.086,abs(v.y-.35)-.074);
    return min(min(coat,rim),min(min(legs,bag),hat));
}
void main(){
    vec2 xy=(uv-.5)*vec2(1.77778,1.);
    vec4 p=textureLod(plate,uv,0.);float depth=p.w;
    float t=clock.x*5./3.;
    float distance=length(xy);
    vec3 sun=vec3(1.,.193,.042),haze=vec3(.068,.003,.016);
    if(cue.y==1.){sun=vec3(1.,.081,.013);haze=vec3(.004,.049,.073);}
    if(cue.y==2.){sun=vec3(1.,.65,.31);haze=vec3(.21,.013,.003);}
    if(cue.y==3.){sun=vec3(.372,.766,1.);haze=vec3(.004,.016,.027);}
    if(cue.y==4.){sun=vec3(.79,.888,1.);haze=vec3(.022,.039,.063);}
    float wind=cloud(xy*vec2(6.,13.)+vec2(-.4*clock.y,.053*t));
    float cloudbank=pow(wind,2.4);
    float disc=.151+.029*gates.x+.021*choir.y;
    float corona=glint(distance-disc,.009);
    vec3 sky=haze*(.51+2.94*cloudbank)+sun*glint(distance-disc,.17)*(.19+cloudbank);
    if(distance<disc)sky=mix(vec3(.003,.002,.005),sky,.138);
    sky+=sun*corona*(.81+choir.x);
    sky+=sun*glint(xy.y,.004)*glint(xy.x,.291)*(.41+band.z);
    if(cue.x==4.){
        float u=clock.x-80.;
        vec2 walk=xy-vec2(.03*u-.133,.0);
        float plunge=pow(max(.0,u-5.),2.)*.021;
        float witness=min(figure(walk/.062),figure((walk+vec2(.061,plunge))/.046));
        sky=mix(sky,vec3(.007,.007,.012),1.-smoothstep(-.009,.016,witness));
        sky+=sun*glint(witness,.018)*.36;
    }
    vec3 defocus=textureLod(plate,uv,2.7).rgb;
    float coc=smoothstep(.32,.83,abs(depth-cue.w)/cue.w);
    vec3 enamel=mix(p.rgb,defocus,.51*coc);
    float farFog=smoothstep(.19,1.6,(depth-cue.w)/cue.w);
    enamel=mix(enamel,sky*.51,farFog*.86);
    vec3 c=depth==0.?sky:enamel;
    vec3 wash=textureLod(plate,uv,5.2).rgb;
    c+=.091*defocus+.167*wash;
    c+=sun*(.043+.17*teeth.y)*glint(distance-disc,.035)*cloudbank;
    for(int j=0;j<3;j++){
        float z=float(j);
        vec2 cell=xy*(16.+z*9.)+vec2(-t*1.11,clock.y*1.36+z*71.);
        float seed=n(floor(cell)+.5);
        float dotD=length((fract(cell)-.5)*vec2(1.71,.48));
        c+=sun*smoothstep(.91,1.,seed)*glint(dotD,.026)*(.17+choir.z+gates.w);
    }
    c*=1.31-.69*distance;
    c=pow(c/(.49+c),vec3(.71));
    c+=.022*(n(gl_FragCoord.xy)-.5);
    c*=1.-smoothstep(.426,.432,abs(xy.y));
    if(reset){color=vec4(c,.0);return;}
    vec4 old=texture(history,uv);vec3 d=c-old.rgb;
    float peak=max(max(abs(d.x),abs(d.y)),abs(d.z));
    float weight=min(.92,mix(.51,.163,smoothstep(.37,2.02,old.a))/max(.001,peak));
    color=vec4(old.rgb+d*weight,old.a*.91+weight*peak);
}
