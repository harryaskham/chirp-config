#version 330
// Coast. The machine dies away, its bearing is suddenly a long way off.
// Finger opens the inspection lamps. The low shells displace the reflection.
in vec2 uv;
out vec4 color;
uniform vec4 score,kit,audio;
#define phase score.x
#define bars score.y
#define held score.z
#define finger kit.x
#define drum kit.y
#define air audio.z
#define sub audio.x
const vec3 fire=vec3(1.,.221,.045), salt=vec3(.48,.76,.83);
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float noise(vec2 p){vec2 i=floor(p),a=fract(p);a=a*a*(3.-2.*a);return mix(mix(hash(i),hash(i+vec2(1,0)),a.x),mix(hash(i+vec2(0,1)),hash(i+1.),a.x),a.y);}
float fbm(vec2 p){float f=.0,w=.56;for(int i=0;i<5;i++){f+=w*noise(p);p=mat2(1.6,1.2,-1.2,1.6)*p+.5;w*=.5;}return f;}
mat2 turn(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float sq(float x){return x*x;}
float box(vec3 p,vec3 b){vec3 d=abs(p)-b;return min(0.,max(d.x,max(d.y,d.z)))+length(max(d,0.));}
float rounded(vec3 p,vec3 b){return box(p,b)-.035;}
float oval(vec3 p,vec3 b){return (length(p/b)-1.)*min(b.x,min(b.y,b.z));}
float lift, crossing;
vec3 key, sun;

// Two rippling sheets refract the light on the wet stone. Compress the
// caustic where their projected slopes converge, not where the camera is.
float pool(vec2 pos){
    vec2 q=pos*vec2(1.46,3.91);
    float t=bars*1.84;
    float a=sin(q.x+1.16*sin(q.y+t)+t);
    float b=cos(q.y+1.31*cos(q.x*.89-.71*t)-t);
    float j=1.-.63*a-.63*b+.17*a*b;
    return .013/(.013+j*j);
}
float walker(vec3 p, float stride, float size){
    p/=size;
    float walk=sin(stride);
    p.z+=.06*p.y;
    p.x-=.045*p.y;
    float coat=length(p.xz*vec2(.88,1.))-(.18+.067*(1.4-p.y));
    coat=max(coat,abs(p.y-1.06)-.453);
    coat=min(coat,oval(p-vec3(0,1.47,0),vec3(.216,.19,.17)));
    float head=oval(p-vec3(.056,1.715,.018),vec3(.122,.162,.126));
    p.xz=turn(.35)*p.xz;
    float leg=min(length(p.xz-vec2(.085,.32*walk*(.75-p.y))),length(p.xz+vec2(.085,.32*walk*(.75-p.y))))-.054;
    return min(min(head,coat),max(leg,abs(p.y-.35)-.36))*size;
}

vec2 map(vec3 p,bool below){
    vec3 q=vec3(abs(p.x),p.y,p.z);
    // Retaining walls, a landing and a run of stairs climbing into the aperture.
    float side=rounded(q-vec3(7.,-.19,10.),vec3(4.,.46,24.));
    float stair=floor(clamp((p.z-9.)/.78,.0,18.));
    float rise=.178*stair;
    float steps=box(p-vec3(0,rise-.91,23.1),vec3(2.98,1.,14.));
    float d=min(side,steps);
    float m=1.;
    float iz=floor((p.z+2.5)/5.);
    float f=p.z-iz*5.;
    vec3 col=vec3(q.x-6.16,p.y,f);
    float piers=rounded(col,vec3(1.31,15.,.81));
    float cut=rounded(col-vec3(-1.2,4.,0.),vec3(.23,5.,.37));
    piers=max(-cut,piers);
    float cap=rounded(col-vec3(0,.52,0),vec3(1.6,.34,1.04));
    float lamp=box(col-vec3(-1.133,3.6,.0),vec3(.069,2.21,.05));
    piers=min(piers,cap);
    piers=max(piers,p.z-31.);
    if(piers<d){m=2.;d=piers;}
    if(lamp<d && p.z<31.){m=3.;d=lamp;}
    // A two-part counterweight: the light leaks between the two halves.
    vec3 disk=p-vec3(.0,6.1+lift,21.);
    disk.xy=turn(.12*sin(.6*bars))*disk.xy;
    float r=length(disk.xy);
    float gate=max(abs(r-4.54)-1.32,abs(disk.z)-.775)-.064;
    gate=max(gate,.067-abs(disk.x));
    float rim=max(abs(r-3.46)-.055,abs(disk.z+.76)-.066);
    if(gate<d){d=gate;m=4.;}
    if(rim<d){d=rim;m=5.;}
    // The missing key: an immense notched tooth with a drilled eye. Its image falls first.
    vec3 tooth=p-vec3(.15,10.9-8.1*smoothstep(1.0,7.3,bars+(below?1.06:0.)),18.);
    tooth.xy=turn(-.4+.84*phase+.048*drum)*tooth.xy;
    tooth.xz=turn(bars*1.61)*tooth.xz;
    float keyway=box(tooth,vec3(.51+.11*tooth.y,1.46,.24))-.056;
    keyway=max(keyway,.224-length(tooth.xy-vec2(.0,.92)));
    keyway=max(keyway,-box(vec3(tooth.x-.46,abs(tooth.y+.06)-.25,tooth.z),vec3(.18,.109,.46)));
    if(keyway<d){d=keyway;m=8.;}
    // Two travellers, easy to overlook. The smaller follows. Below water the interval shrinks.
    if(q.x>1.9 && p.y<3.7 && p.z<10.){
        float stepper=smoothstep(.04,.89,phase);
        vec3 a=vec3(-3.72,.307,1.1+stepper*4.55);
        vec3 b=vec3(-3.37,.307,-1.14+stepper*4.38);
        b.z+=below?smoothstep(.41,.98,phase)*2.95:0.;
        float first=walker(p-a,stepper*26.,.81);
        float second=walker(p-b,stepper*29.+2.1,.626);
        if(first<d){d=first;m=6.;}
        if(second<d){d=second;m=7.;}
    }
    return vec2(d,m);
}

vec3 normal(vec3 p, bool below,float e){vec2 k=vec2(e,-e);return normalize(k.xyy*map(p+k.xyy,below).x+k.yyx*map(p+k.yyx,below).x+k.yxy*map(p+k.yxy,below).x+k.xxx*map(p+k.xxx,below).x);}
float shadow(vec3 p,vec3 l,bool below){
    float t=.08,s=1.;
    for(int j=0;j<23;j++){
        float d=map(p+l*t,below).x;
        s=min(s,9.*d/t);
        if(t>21.||s<.02)break;
        t+=clamp(d,.08,1.55);
    }
    return clamp(s,0.,1.);
}
float density(vec3 p){
    // Apertures between the overhead sleepers project streaks through the dust.
    float ray=p.z+.64*p.x-.71*p.y+bars*.26;
    float stripe=smoothstep(.57,.92,cos(2.51*ray));
    float off=p.x+p.y*.8-2.1+sin(bars*.7)*.51;
    return stripe*exp(-.124*off*off)+.25*exp(-.061*sq(p.x-.8*p.y));
}
vec3 trace(vec3 ro,vec3 rd,bool below,float limit,float jitter,out float dist){
    float t=.04;
    float light=0.;
    vec2 g=vec2(0.);
    for(int i=0;i<120;i++){
        vec3 p=ro+t*rd;
        g=map(p,below);
        if(g.x<.00063*t+.0007 || t>=limit)break;
        float stepSize=min(g.x*.81,1.02);
        light+=density(p+rd*stepSize*jitter)*stepSize*exp(-.055*t);
        t+=stepSize;
    }
    dist=min(t,limit);
    float alignment=clamp(dot(rd,sun),0.,1.);
    float corona=pow(alignment,95.);
    vec3 fog=mix(vec3(.022,.046,.062),fire*.31,smoothstep(.0,.97,alignment)*.55);
    vec3 sky=mix(salt*.21,vec3(1.,.49,.19),pow(alignment,8.));
    sky+=vec3(1.,.71,.41)*corona*(1.8+held*1.8+kit.w*3.);
    sky*=.46+.74*fbm(rd.xy*vec2(8.,21.)+bars*.4);
    vec3 c=sky;
    if(g.x<.00063*t+.0007 && t<limit){
        vec3 p=ro+rd*t;
        vec3 n=normal(p,below,max(.001,.00052*t));
        vec2 tile=vec2(p.x+p.z,p.y-p.z*.34);
        float stain=fbm(tile*vec2(2.5,.65));
        float pore=noise(tile*51.);
        float scab=.16+.8*stain+.22*pore;
        if(g.y==4.){
            vec2 q=p.xy-vec2(.0,6.1+lift);
            float a=atan(q.y,q.x)+bars*.08;
            scab*=.61+.27*sin(57.*length(q))+.29*smoothstep(.83,.92,cos(a*74.));
        }
        n=normalize(n+vec3(.075*(pore-.5),0.,.08*(stain-.5)));
        vec3 L=normalize(key-p);
        float vis=shadow(p+n*.052,L,below);
        float F=sq(1.-abs(dot(n,rd)));
        float scatter=max(0.,dot(n,L))*vis;
        float sheen=pow(max(0.,dot(reflect(rd,n),L)),23.);
        float ao=clamp(map(p+n*.22,below).x/.22,0.,1.);
        c=salt*(.018+.051*max(0.,n.y)+.035*F)*scab;
        c+=vec3(1.,.5,.21)*(scatter*.52*scab+sheen*vis*.76)*(.68+.42*held);
        float lens=length(vec2(abs(p.x)-4.82,mod(p.z+2.5,5.)-2.5));
        c+=fire*(.27+2.1*finger)*scab/(.3+sq(lens*2.7));
        // Wet tide line, salt steps and reflected lanterns. Leave the travellers black.
        if(g.y<=2. && p.y<4.3){
            float steep=abs(n.y);
            vec2 surface=vec2(p.x+.64*p.z,p.y+.18*p.z);
            float sheen=pool(surface+.16*stain);
            float tide=exp(-abs(p.y-.3)*1.22);
            float waterline=exp(-54.*abs(p.y-.41+.17*stain));
            c+=mix(fire,salt,.68)*tide*sheen*(.21+.41*finger)*(.36+.64*scab);
            c+=salt*waterline*.059*(1.-steep)*pore;
        }
        c*=.21+.79*ao;
        if(g.y==3.) c=fire*(1.42+finger*14.);
        if(g.y==5.) c=vec3(1.,.43,.13)*(.4+held*.86+air*.81);
        if(g.y==8.) c=.009*salt+F*fire*(.4+finger*2.1)+.14*salt*scab*sheen;
        if(g.y==6. || g.y==7.){
            c*=.07;
            c+=F*(g.y==6.?salt:fire)*(.045+.33*finger);
        }
        float thin=1.-exp(-.0024*t*t*(.61+.5*stain));
        c=mix(c,fog,thin*(g.y==8.?.08:.55));
    }
    if(t>=limit && limit<42.) c=vec3(0.);
    c+=vec3(1.,.57,.29)*light*(.014+corona*.042+.013*audio.y);
    if(below) c=mix(c,c.bgr*vec3(.57,1.,1.21),crossing);
    return c;
}
void main(){
    vec2 v=(uv-.5)*vec2(1.777778,1.);
    float grit=hash(gl_FragCoord.xy+floor(phase*778.));
    float glide=smoothstep(.0,1.,phase);
    crossing=smoothstep(3.95,4.13,bars);
    lift=.81*glide+.23*held-.22*drum;
    key=vec3(-2.1+3.8*glide,7.1+lift,27.);
    vec3 ro=vec3(-.67+.92*glide,1.37-.75*glide+.038*drum,-9.+4.6*glide);
    vec3 ahead=normalize(vec3(.36-.12*glide,2.8+.42*glide-6.74*crossing,14.)-ro);
    v=turn(3.14159*smoothstep(3.84,4.31,bars))*v;
    vec3 right=normalize(cross(vec3(0.,1.,0.),ahead));
    vec3 rd=normalize(ahead*(1.04+.13*glide+.03*sub)+v.x*right+v.y*cross(ahead,right));
    sun=normalize(key-ro);
    float dist;
    float water=rd.y<-.001?-ro.y/rd.y:80.;
    vec3 x=trace(ro,rd,false,min(49.,water),grit,dist);
    if(dist>=water && water<42.){
        vec3 p=ro+rd*water;
        vec2 u=p.xz*vec2(3.,31.);
        float ripple=sin(11.*length(p.xz-vec2(.0,6.))-bars*20.);
        float wave=(noise(u+bars*2.)-.5)*.048+(noise(u*.23-bars)-.5)*.027+ripple*(.009+.049*drum);
        #ifdef UNDERTREAD
        vec4 slope=slopeAt(p.xz);
        vec2 swell=slope.xy*.67;
        wave*=1.-.46*smoothstep(.004,.037,length(swell));
        #else
        // Shell changes bank with pitch. An expanding crest breaks the
        // inverted pillars, not the standing figure or the real horizon.
        vec2 impact=p.xz-vec2(sign(kit.z)*1.54,.71);
        float age=max(0.,abs(kit.z)-1.);
        float d=length(impact)-age*8.2;
        float wake=step(.99,abs(kit.z))*exp(-sq(d*2.7)-age*7.5);
        vec2 swell=impact/max(.01,length(impact))*(wake*.17*sin(d*13.));
        #endif
        vec3 n=normalize(vec3(wave*.28+swell.x,1.,wave+swell.y));
        vec3 mirrored=trace(p,reflect(rd,n),true,48.,grit,dist);
        x+=mirrored*(.61-.34*abs(rd.y)+.27*crossing)+.009*salt;
        #ifdef UNDERTREAD
        x+=tarnish(slope,n,rd);
        #else
        x+=salt*wake*(.021+.24*exp(-sq(18.*d)));
        #endif
    }
    // Dust falls across the shaft, catching the little high paired taps.
    for(int i=1;i<=3;i++){
        vec2 f=v*float(12*i)+vec2(.8*bars,float(i)*bars*.71);
        float rand=hash(floor(f));
        float d=length(fract(f)-vec2(.18+.6*rand,.18+.63*hash(floor(f)+1.)));
        x+=vec3(1.,.62,.28)*exp(-d*d*1200.)*step(.88,rand)*(.31+finger*2.);
    }
    x*=1.26-.88*dot(v,v);
    x=max(x-.012,0.);
    x=pow(x/(x+.61),vec3(.495));
    x+=(grit-.5)*.044;
    color=vec4(x,1.);
}
