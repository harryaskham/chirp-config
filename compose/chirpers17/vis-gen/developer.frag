#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate,history,chart;
uniform vec4 phase,hit,relay,melody,band,cue;
uniform bool reset;
float gauss(float x,float w){return exp(-x*x/(w*w));}
float fuzz(vec2 p){return textureLod(chart,p/512.,0.).r;}
float border(vec2 q,vec2 size){vec2 e=abs(q)-size;return max(e.x,e.y);}
// Fringing at the edge of the plate. An etched conductor forks on either side of each via.
vec3 etch(vec2 q,vec3 copper,vec3 enamel){
    vec2 sheet=q*vec2(14.22,8.);
    vec2 id=floor(sheet),v=fract(sheet)-.5;
    float random=fuzz(id+.5);
    if(random>.51)v.x=-v.x;
    if(random>.74)v=v.yx;
    vec2 dir=vec2(v.x,v.y-clamp(v.x,-.18,.18));
    float thin=.0;
    for(int j=0;j<5;j++){
        float i=float(j)-2.;
        thin+=gauss(dir.y+.055*i,.006)*(j==2?.68:.3);
    }
    float hole=length(v-vec2(.311,.187));
    float via=gauss(hole-.036,.009)+gauss(hole-.075,.006);
    float pulse=gauss(fract(random+phase.y*.136)-.5,.079);
    float light=.22+.78*abs(q.y-.5)*1.67;
    return light*(copper*(.029+relay.w*.051)*thin+enamel*(.048+.136*pulse)*via)*smoothstep(.12,.41,random);
}
void main(){
    float t=phase.x*240./156.;int shot=int(cue.x),gel=int(cue.y);
    vec3 oxide=vec3(.19,.67,.96),salt=vec3(.819,.899,.994),metal=vec3(1.,.59,.016),base=vec3(.009,.016,.031);
    if(gel==1){oxide=vec3(.67,.057,.266);salt=vec3(1.,.82,.48);metal=vec3(.179,.978,.918);base=vec3(.028,.002,.012);}
    if(gel==2){oxide=vec3(.367,.241,.697);salt=vec3(.89,.69,1.);metal=vec3(1.,.31,.018);base=vec3(.011,.003,.032);}
    if(gel==3){oxide=vec3(.079,.48,.492);salt=vec3(.646,.997,.931);metal=vec3(.99,.15,.043);base=vec3(.003,.016,.019);}
    if(gel==4){oxide=vec3(.227,.239,.251);salt=vec3(.859,.782,.637);metal=vec3(.854,.142,.023);base=vec3(.006,.006,.006);}
    vec2 p=uv-.5;vec2 xy=p*vec2(1.77778,1.);
    float drift=fuzz(vec2(floor(t*18.),8.));float field=fract(1.3*t+.021*phase.y);
    vec2 q=uv;
    float split=.0;
    if(shot==7){
        split=1.;q.y=fract(uv.y*2.);q.y=.5+(q.y-.5)*.67;
        q.x+=.10*(.5-cue.z)*sign(p.y);
    }else if(shot==6){
        q.x=fract(uv.x*3.);q.x=.5+(q.x-.5)*.38+.141*(floor(uv.x*3.)-1.);
        q.y+=.077*(floor(uv.x*3.)-1.);
    }
    float wipe=gauss(uv.y-field,.051);
    float noise=fuzz(vec2(13.*drift,floor(uv.y*311.)+.5))-.5;
    q.x+=.014*wipe*noise*(.23+relay.y+band.w)+.0011*phase.w;
    float wave=.31*sin(t*1.7)+.47;
    float beam=gauss(q.x-wave,.02)+gauss(q.x-wave,.165)*.29;
    vec4 film=textureLod(plate,q,0.);
    vec4 air=textureLod(plate,q,3.2);
    float silver=textureLod(plate,q+vec2(.021+.009*phase.z,-.086+.013*phase.w),0.).a;
    float dots=fuzz(gl_FragCoord.xy+.47)-.5;
    float dust=fuzz(uv*vec2(44.,24.))-.5;
    float offset=split*step(.5,uv.y);
    float grain=.61*dots+.39*dust;
    float structure=1.-exp(-film.x*.82);
    float current=1.-exp(-film.z*.57);
    float tissue=1.-exp(-film.y*1.14);
    float ghost=1.-exp(-silver*.67);
    float room=1.-smoothstep(.0,.94,length(xy));
    vec3 c=base*(.42+.68*room);
    float grid=gauss(fract(uv.x*32.+.5)-.5,.019)+gauss(fract(uv.y*18.+.5)-.5,.019);
    c+=oxide*(.007+.013*grid+.011*room)*(.49+.71*drift);
    float weave=fuzz(q*vec2(227.,432.)+11.)-.5;
    float marrow=fuzz(q*vec2(83.,710.))-.5;
    structure*=.91+.23*weave+.16*marrow;
    structure+=.19*max(.0,film.r-air.r)*(.87+weave);
    tissue+=max(.0,film.g-air.g)*.53;
    c+=oxide*tissue*(.34+.39*beam+.11*hit.z);
    c+=salt*(.91+.19*band.y)*structure*(.71+.54*beam+.16*hit.x);
    c+=metal*current*(1.24+.56*relay.w+.47*hit.y);
    c+=salt*max(0.,film.z-1.1)*.244;
    c+=metal*air.z*(.051+.046*melody.y)+oxide*air.x*.059;
    c+=metal*ghost*(.14+.23*relay.x+.271*relay.z);
    c*=1.-.39*ghost;
    if(offset>.5)c=base+salt*(1.-exp(-film.a*.91))+metal*current*.41;
    if(shot==6 && (uv.x<.3333||uv.x>.66667)){
        c=uv.x<.3333?base+metal*current+oxide*.47*structure:base+salt*ghost+oxide*tissue*.29+salt*current*.93+air.b*metal*.16;
    }
    vec2 board=uv+vec2(.021*sin(.31*phase.y),.067*cue.z*cue.w);
    c+=etch(board,oxide,metal)*(.71+band.x+relay.y);
    if(gel==4){
        float opacity=film.x*3.17+film.y*.83+film.z*2.3+silver*.31;
        c=vec3(1.,.84,.59)*exp(-opacity)*(1.-.53*grain)+vec3(.006,.004,.004);
        c+=metal*(current*.57+relay.w*air.z*.4);
    }
    // Silver salts and tiny corona breaks around the two contacts.
    float arc=fuzz(vec2(q.x*19.,drift*413.))-.5;
    float fault=gauss(q.y-.51-.12*sin(q.x*4.+t*7.)-.11*arc,.003);
    c+=metal*relay.z*fault*1.51;
    c+=oxide*wipe*.046*melody.x;
    c+=metal*beam*.028*(.14+melody.z+.17*hit.w);
    c*=1.+.11*grain+.033*cos(gl_FragCoord.y*3.126);
    c*=.91-.33*dot(xy,xy);
    c+=grain*.014;
    c=pow(max(vec3(.0),c/(.59+c)),vec3(.69));
    if(shot==7)c*=smoothstep(.006,.008,abs(p.y));
    if(shot==6)c*=smoothstep(.009,.013,abs(fract(uv.x*3.+.5)-.5));
    float edge=border(p,vec2(.485,.455));
    float ticks=gauss(fract(uv.x*119.)-.5,.049)*step(.432,abs(p.y))*step(abs(p.y),.445);
    c+=salt*.21*ticks;
    c+=salt*.24*gauss(edge,.0013);
    c*=1.-smoothstep(.0,.003,edge);
    c*=1.-smoothstep(127.56,127.918,phase.x);
    if(reset){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);
    vec3 dif=c-old.rgb;float peak=max(abs(dif.x),max(abs(dif.y),abs(dif.z)));
    float stepSize=mix(.43,.17,smoothstep(.51,2.19,old.a));
    float weight=min(.861,stepSize/max(.001,peak));
    color=vec4(old.rgb+dif*weight,old.a*.92+weight*peak);
}
