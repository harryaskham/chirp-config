#version 330
in vec2 uv;
out vec4 color;
uniform vec4 score,strike,heat,tune,band,cue;
uniform sampler2D chart;
uniform vec3 eye;
uniform float focal;
uniform mat3 basis;
const float pi=3.14159265;
vec3 frost,hot,shadow;
float t,spin;
float n(vec2 p){return textureLod(chart,p/512.,0.).r;}
float ray(float d,float r){float x=d/r;return 1./(1.+x*x);}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float cloud(vec2 p){mat2 r=mat2(1.81,1.04,-1.04,1.81);return .55*n(p)+.25*n(r*p)+.14*n(r*r*p)+.06*n(r*r*r*p);}
float bandpass(float x,float r){return 1.-smoothstep(.83*r,r,abs(x));}
float square(vec2 v,vec2 size){vec2 q=abs(v)-size;return max(q.x,q.y);}
float rod(vec2 p,vec2 a,vec2 b,float r){vec2 e=b-a;return length(p-a-e*clamp(dot(p-a,e)/dot(e,e),0.,1.))-r;}
float passenger(vec2 v,float age){
    v.y/=1.-.186*age;
    v.x+=age*.228*max(v.y-.81,0.)+.021*sin(t*1.79)*v.y;
    float hood=length((v-vec2(.013,1.69))*vec2(1.,.81))-.101;
    float hat=square(v-vec2(.014,1.722),vec2(.094,.063));
    float brim=square(v-vec2(.034,1.69),vec2(.141,.009));
    float collar=square(v-vec2(.0,1.54),vec2(.064,.086));
    float lapel=rod(v,vec2(-.12,1.508),vec2(.12,1.508),.037);
    float coat=square(v-vec2(.0,.919+.015*sin(v.x*46.)),vec2(.164-.046*(v.y-.91)+.019*cos(v.y*9.),.544));
    float legs=square(vec2(abs(v.x)-.093+.01*v.y,v.y-.23),vec2(.037,.221));
    float feet=square(vec2(abs(v.x-.02)-.092,v.y-.024),vec2(.071,.024));
    float push=.34*(.5+.5*sin(.61*t))*(.41+.21*heat.z);
    float arm=rod(v,vec2(.124,1.476),vec2(.218,1.14),.054);
    arm=min(arm,rod(v,vec2(.218,1.14),vec2(.296,.858),.037));
    arm=min(arm,rod(v,vec2(-.115,1.474),vec2(-.238,1.163),.062));
    float reach=smoothstep(61.,67.,score.x)*(1.-smoothstep(69.,72.,score.x));
    vec2 hand=vec2(-.293-push-.105*reach,1.30+push*.71+.26*reach);
    arm=min(arm,rod(v,vec2(-.238,1.163),hand,.041));
    arm=min(arm,length(v-hand)-.051);
    for(int i=0;i<4;i++)arm=min(arm,rod(v,hand,hand+vec2(-.125+.032*float(i),.07+.016*float(i)),.009));
    float caseD=square(v-vec2(.29,.673),vec2(.111,.118));
    caseD=min(caseD,rod(v,vec2(.288,.791),vec2(.293,.859),.029));
    return min(min(min(hood,brim),min(hat,collar)),min(min(coat,lapel),min(min(legs,feet),min(arm,caseD))));
}
vec3 hatch(vec2 q,float z,float index){
    // Parallel grinding, condensation and cup-shaped pits use different spatial frequencies.
    float d=length(q),a=atan(q.y,q.x);
    vec2 polar=vec2(a*57.,d*91.);
    float rough=cloud(q*21.);
    float mill=n(vec2(a*37.,d*718.));
    float damp=cloud(q*vec2(37.,1.71));
    float key=max(0.,cos(a-.24+.12*index));
    float cut=fract(a*7.63944+.5);
    float fine=fract(a*57.29578);
    float rim=ray(d-3.447,.014)+ray(d-3.654,.008)+.65*ray(d-3.021,.046);
    float slope=pow(abs(cos(a*2.0+.134*index)),18.);
    float glint=slope*(.048+rim*.83+.156*mill)*(.65+rough);
    float spark=ray(sin(a+spin*.84-index*.71),.11)*(.52+1.9*heat.w+2.4*strike.y);
    glint+=spark*(.11+.17*mill+.35*rim);
    vec3 c=shadow*(.15+1.04*rough+.67*damp)+frost*(.004+.014*mill+.021*key+.022*rough)*glint;
    c+=frost*glint*.17;
    c+=hot*ray(d-3.16,.012)*(.14+.48*heat.y+.13*strike.y);
    c+=frost*ray(d-3.512,.009)*bandpass(cut-.51,.32)*(.24+.91*heat.x);
    if(d>3.188&&d<3.48){
        float socket=length(vec2((cut-.5)*.46,d-3.327));
        c*=.19+.71*smoothstep(.047,.056,socket);
        c+=frost*ray(socket-.046,.0031)*(.11+.41*key);
        c+=hot*bandpass(fine-.5,.088)*bandpass(d-3.432,.039)*(.16+strike.z);
    }
    if(d>3.71){
        vec2 plate=abs(fract(q*vec2(.71,.344))-.5);
        c*=.27+.84*damp;
        c+=frost*.014*ray(max(plate.x,plate.y)-.49,.003);
        c+=hot*ray(abs(q.x)-4.22,.023)*bandpass(q.y,.81)*(.17+.65*strike.w);
    }
    c*=.73+.47*n(polar);
    return c;
}
vec3 iris(vec2 q,float throat){
    float d=length(q),a=atan(q.y,q.x);
    float phase=fract(6.*a/pi+.5);
    float rough=cloud(q*28.);
    float contact=fract(phase-.271*d+.53*log(max(d,.08)));
    float groove=abs(contact-.5);
    float tooth=smoothstep(.24,.46,abs(phase-.5));
    float shine=pow(max(.0,cos(a*3.-.51+contact*.46)),13.);
    float brushed=n(vec2(78.*phase,d*483.));
    vec3 c=shadow*(.14+.6*contact+.13*rough);
    c+=frost*(.011+.082*shine)*(.27+.86*brushed)*(.67+contact*.33);
    c+=frost*ray(groove-.473,.009)*(.021+.22*shine);
    c+=hot*ray(groove-.456,.006)*(.13+.22*strike.y);
    c+=hot*ray(d-throat,.024)*(.51+heat.y+heat.z);
    c+=frost*ray(d-2.77,.016)*tooth*(.062+.31*heat.w);
    c+=frost*ray(d-2.88,.042)*bandpass(phase-.5,.27)*.14;
    c+=hot*ray(d-2.94,.008)*(.17+.51*heat.w);
    c+=hot*ray(groove-.418,.011)*ray(d-2.54+1.67*strike.x,.41)*strike.x;
    c+=frost*.28*ray(sin(a-2.27*spin),.044)*(.09+.51*strike.y)*rough;
    return c*(.62+.6*rough);
}
// Endoscope inside the lock: opposing helical drums, rolling opposite ways.
vec3 jaws(vec2 p){
    p=rot(.17*sin(.81*spin))*p;
    float gap=.18+.06*sin(spin*3.)-.104*strike.x;
    float side=sign(p.y),y=abs(p.y)-gap;
    float u=p.x*1.62+side*.95*spin;
    float slot=fract(u+.25*(side+1.));
    float knurl=bandpass(slot-.50,.245);
    y+=.216*knurl;
    vec3 c=shadow*.34+hot*ray(p.y,.041)*(.18+.51*heat.w);
    if(y>.0){
        float a=acos(clamp(1.-y,-1.,1.));
        float strip=fract(4.*a/pi+side*spin*.76+.12*u);
        float core=n(vec2(u*1.91,a*281.));
        float light=pow(max(.0,cos(4.*a-.17*u)),12.);
        float pit=length(vec2(slot-.5,strip-.5));
        float dark=bandpass(strip-.5,.44)*smoothstep(.065,.096,pit);
        c=shadow*(.16+.94*dark);
        c+=frost*light*dark*(.161+.391*core);
        c+=hot*(ray(strip-.031,.014)+ray(y-.011,.009))*(.21+.65*strike.y);
        c+=frost*ray(pit-.091,.009)*(.046+.34*strike.z);
        c+=hot*ray(slot-.06,.006)*.39;
        c*=.34+.66*n(vec2(u*77.,strip*55.));
    }
    return c;
}
void main(){
    t=score.x*60.*4./164.;spin=score.y;
    int bath=int(cue.y);
    shadow=vec3(.018,.036,.031);frost=vec3(.271,1.,.711);hot=vec3(1.,.24,.021);
    if(bath==1){frost=vec3(.607,.652,.811);hot=vec3(1.,.037,.007);shadow=vec3(.029,.029,.036);}
    if(bath==2){frost=vec3(1.,.82,.43);hot=vec3(.374,.78,1.);shadow=vec3(.047,.036,.021);}
    if(bath==3){frost=vec3(1.,.16,.031);hot=vec3(1.,.707,.33);shadow=vec3(.042,.012,.011);}
    if(bath==4){frost=vec3(.46,.803,.97);hot=vec3(1.,.583,.243);shadow=vec3(.013,.026,.047);}
    vec2 pos=(uv-.5)*vec2(3.55556,2.);
    if(cue.x==11.){color=vec4(jaws(pos),3.1);return;}
    vec3 r=normalize(transpose(basis)*vec3(pos,-focal));
    vec3 o=eye;
    float water=-o.y/min(r.y,-.00001);
    vec2 pool=o.xz+water*r.xz;
    bool wet=r.y<0.&&pool.y>-.19;
    float ripple=0.;
    if(wet){
        vec2 wave=pool*vec2(3.,22.);
        ripple=n(wave+vec2(t*.51,t*1.29))-.5;
        float dist=length(pool-vec2(0.,1.45));
        float wake=cos(53.*dist-21.*t)*ray(dist-2.*fract(t*.684),.13);
        o.y*=-1.;r.y=-r.y;
        r.y+=ripple*(.013+.024*band.x)+wake*.023;
        r.x+=.008*(n(wave*2.1)-.5);
    }
    float depth=o.z/max(.0001,-r.z);
    vec2 q=o.xy+depth*r.xy-vec2(0.,3.58);
    float throat=clamp(3.042*cue.z+.061*score.z+.094*heat.z-.078*strike.x,.042,3.042);
    float d=length(q);
    if(score.x>=60.&&score.x<64.)throat*=.18+.82*smoothstep(60.,60.77,score.x);
    vec2 fixedQ=q;
    float wobble=cos(atan(q.y,q.x)*12.)*.021;
    vec3 c;
    if(d>3.)c=hatch(q,0.,0.);
    else if(d>throat+wobble)c=iris(fixedQ,throat);
    else{
        vec2 far=q/(throat+.1);
        float s=cloud(q*vec2(1.3,3.)+vec2(.12*t,.0));
        c=frost*(.53+.84*s+.55*heat.z)*(.86-.49*far.y);
        c+=hot*ray(far.x+.39,.081)*(.11+.64*heat.z);
        c*=1.-.83*bandpass(abs(far.x)-.54,.023);
        c*=1.-.69*bandpass(abs(far.x)-.61,.008);
        float age=.46*smoothstep(62.,69.,score.x)+.54*smoothstep(80.,142.,score.x);
        vec2 behind=vec2(-q.x+.09,q.y+1.01);
        float shape=passenger(behind,age);
        float split=ray(behind.x+.057,.011)*ray(behind.y-.36,.55);
        c+=hot*split*.43;
        if(q.y< -1.)c*=.066+.58*ray(q.y+1.01,.011);
        c=mix(c,shadow*.19,1.-smoothstep(-.009,.021,shape));
        float ice=smoothstep(61.,67.,score.x)*(1.-smoothstep(71.,72.,score.x));
#ifndef INSIDE
        if(ice>0.){
            // The clean part and the glass part each choose a side of the hoarfrost.
            vec2 origin=vec2(.53,.71);
            vec2 frag=q-origin;
            float a=atan(frag.y,frag.x),dist=length(frag);
            float strand=fract(1.91*a+.094*cloud(q*17.)+.073*cloud(q*137.));
            float fork=abs(fract(strand*2.+.39*dist+.091*n(q*34.))-.5);
            float wave=ray(dist-1.1-.71*sin(3.*a+spin),.21)*heat.z;
            float vein=ray(strand-.5,.007)+.71*ray(fork,.011)*wave;
            float tone=sin(a+pi*(tune.x-60.)*.16667);
            float driven=ray(tone,.28)*heat.z;
            float grow=smoothstep(.1,.36,ice*3.1-dist*(.39+.63*abs(cos(7.*a))));
            c*=1.-.85*grow*vein;
            c+=frost*grow*(driven+.081)*ray(strand-.52,.016);
            c+=hot*ray(dist,.087)*heat.z*ice;
        }
#endif
    }
    // Distant frames are drawn first. The hydraulic leaves don't rotate with the flooded lobby.
    float haze=.0;
    if(cue.x==12.){
        // The advancing plates each cover part of the last. Their bosses turn, the iris does not.
        for(int j=0;j<10;j++){
            float z=fract(.1*float(j)+.073*spin);
            float radius=.13+z*z*1.82;
            float bearing=atan(pos.y,pos.x)+z*2.38+.86*spin;
            float rim=length(pos)-radius;
            float phase=fract(bearing*5.72958);
            float catchD=abs(phase-.5);
            float halfwidth=.012+.024*z+.039*bandpass(catchD,.17);
            if(abs(rim)<halfwidth){
                float bolt=length(vec2((phase-.5)*.111,rim));
                c=shadow*.42+frost*(.082+.087*sin(bearing*6.))*bandpass(catchD,.406);
                c+=hot*ray(bolt-.009,.0018)*(.41+strike.x);
                c+=frost*ray(rim+halfwidth-.004,.0023)*(.35+heat.x);
            }
            c+=hot*ray(rim-halfwidth,.008)*.13;
        }
    }
    for(int j=1;j<=8;j++){
        float i=float(j),z=.17+.237*i;
        if(j>4)z=2.46+2.46*(i-5.);
        if(z>=eye.z-.4||(wet&&z>pool.y))break;
        vec2 at=o.xy+(z-o.z)/r.z*r.xy-vec2(0.,3.58);
        float wind=spin*(.37+i*.061)+.069*score.w+.029*score.z;
        if(bath==4)wind=.041*sin(.31*t+i)+.11*score.z+.069*sin(.23*tune.z)*heat.z;
        if(j%2==1)wind=-wind;
        vec2 p=rot(wind)*at;
        float dist=length(p);
        float gate=atan(p.y,p.x);
        float side=abs(p.x);
        if(j<=4){
            float rad=3.04+.151*i;
            float x=fract(gate*3.819718+.5);
            float catchD=abs(x-.5);
            float latch=rad-.291*bandpass(catchD,.087)-.031*score.z;
            if(dist>latch && dist<rad+.139){
                c=hatch(p*3.34/rad,z,i);
                c+=hot*ray(dist-latch,.018)*(.21+.16*strike.x);
                c+=frost*.19*ray(catchD-.094,.009);
                depth=(z-o.z)/r.z;
            }
        }else{
            float edge=max(abs(p.x)*.881,abs(p.y))-.29*max(0.,i-5.);
            if(eye.z-z<1.85||cue.x==2.)continue;
            float sweep=ray(edge-3.89,.038);
            if(edge>3.56&&edge<4.263){
                c=shadow*(.31+.52*n(at*vec2(47.,3.)));
                c+=frost*sweep*(.061+.24*strike.z);
                c+=hot*ray(edge-3.583,.014)*.67;
                c+=frost*bandpass(side-4.29,.094)*bandpass(p.y-1.24,1.13)*(.73+.51*strike.w);
                depth=(z-o.z)/r.z;
            }
            if(side<4.273 && p.y>2.92 && p.y<3.61){
                float angle=abs(fract((p.x+.32)*1.46)-.5);
                if(angle<.034)c*=.17;
                c+=hot*ray(angle-.032,.016)*.052;
            }
            haze+=.026*ray(side-4.26,.36)*ray(p.y-1.24,2.63)*(.31+strike.z);
        }
    }
    // A second witness is on this side of the water. The traveller under the surface leaves early.
#ifndef INSIDE
    if(eye.z>2.6){
        float nearT=(1.43-o.z)/r.z;
        vec2 nearPoint=o.xy+nearT*r.xy;
        float x=.29*sin(t*.43)*(1.-smoothstep(59.,61.,score.x));
        float body=passenger(nearPoint-vec2(x,0.),.08+.87*smoothstep(120.,158.,score.x));
        float actor=1.-smoothstep(-.003,.009,body);
        if(wet && ((score.x>=60. && score.x<72.)||pool.y<1.43))actor=0.;
        c=mix(c,shadow*.113,actor);
        c+=hot*actor*ray(nearPoint.y-1.639,.003)*.19;
        c+=frost*ray(body,.004)*(.056+.09*max(0.,nearPoint.x))*actor;
        if(actor>.8)depth=nearT;
    }
#endif
    if(score.x>=72. && score.x<154.){
        // Tensioned wires, anchored high. Let a pluck run down each one into the pool.
        float age=smoothstep(72.,93.,score.x);
        for(int j=0;j<7;j++){
            float i=float(j);
            float v=(float(j%2)*2.-1.);
            vec2 cord=o.xy+((2.+i*.19)-o.z)/r.z*r.xy;
            float voice=j%2==0?strike.z:strike.w;
            float run=sin(cord.y*5.-11.*t+i);
            float bend=age*(.048*voice+.029*heat.y)*run;
            float offset=cord.x-v*(.57+.46*i+.071*cord.y)+bend-.091*sin(.61*spin+i);
            float shut=smoothstep(72.+i*.7,74.+i*.7,score.x)*(1.-smoothstep(145.,154.,score.x));
            c=mix(c,shadow*.14,shut*bandpass(offset,.021));
            c+=shut*ray(offset,.006)*mix(frost,hot,.5+.5*v)*(.061+.59*voice+.66*heat.y*max(.0,run));
        }
    }
    float fog=cloud(q*.51+vec2(-.072*t,.024*t));
    float extinction=exp(-depth*(.021+.017*fog));
    c=mix(shadow*.27,c,extinction);
    c+=frost*(.012+.021*heat.z)*ray(d-throat,.61)*(.21+fog);
    float flake=0.;
    for(int j=0;j<3;j++){
        float k=float(j);
        vec2 cell=q*(5.+k*3.1)+vec2(1.11*t+k*78.,t*(1.3+k)+spin*2.7);
        float seed=n(floor(cell)+.5);
        vec2 dust=fract(cell)-.5+.31*sin(vec2(seed,seed+.57)*18.+t);
        flake+=smoothstep(.948,1.,seed)*ray(length(dust*vec2(1.,.67)),.014+.01*k);
    }
    c+=mix(hot,frost,.51)*flake*(.32+heat.z+heat.x);
    c+=frost*haze*(.29+.63*fog);
    float scatter=ray(sin(atan(q.y,q.x)*6.+.76*spin),.11);
    c+=frost*scatter*fog*.061*heat.y;
    if(wet)c=c*(.46+.19*ripple)+frost*.012*abs(ripple);
    color=vec4(c,depth);
}
