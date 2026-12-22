#version 330
uniform sampler2D chart,depths;
uniform mat3 sun;
uniform vec3 eye;
uniform bool shadow;
uniform vec4 music[9];
in vec3 world,N,rest;
flat in vec3 label;
out vec4 result;
float hash(vec2 p){return texture(chart,p).r;}
float line(float a,float b){return 1.-smoothstep(b,b+fwidth(a)+.00015,abs(a));}
float rune(float v,float w){return 1.-smoothstep(w,w+.0001+fwidth(v),abs(fract(v)-.5));}
float visibility(vec3 p){
    vec3 q=sun*p;
    vec2 xy=.5+q.xy/4.88;
    float d=.5-q.z/14.-.00069;
    vec2 e=vec2(.00053,.00028);
    vec4 z=vec4(texture(depths,xy+e).r,texture(depths,xy-e).r,texture(depths,xy+vec2(e.y,-e.x)).r,texture(depths,xy+vec2(-e.y,e.x)).r);
    return dot(vec4(.25),smoothstep(vec4(d-.00071),vec4(d+.00018),z));
}
vec3 glassEye(float side,vec3 n,vec3 v){
    vec2 q=vec2(side*rest.x-.506,rest.y-.228);
    q.y-=.37*q.x;
    float t=music[0].x,finale=music[7].z;
    float spark=music[2].w+.91*music[0].w+.64*music[5].y;
    vec2 p=(q-vec2(.023*sin(t*1.41)*side+.017*music[1].w,.009*sin(t*4.))*(1.-music[6].w))/.093;
    float r=length(p),a=atan(p.y,p.x+.00001);
    float warp=texture(chart,vec2(a*.061,.0071*r)).r;
    float fibre=sin(a*67.+sin(r*12.+a*8.)*2.7+warp*1.3)+.6*sin(a*117.+r*8.);
    float spoke=sin(a*171.+sin(r*8.+a*71.)*2.+warp*8.);
    float weave=texture(chart,vec2(a*.14,r*.046)).r;
    float ring=.095*sin(86.*r+fibre*3.)+.079*sin(163.*r+a);
    float ink=texture(chart,p*.042).r;
    float coin=1.-smoothstep(.875,.965,r);
    float pupil=length(p*vec2(1.44+.39*music[1].x,.88));
    float open=.398+.131*music[1].x-.061*spark+.29*finale;
    vec3 hot=mix(vec3(1.,.065,.009),vec3(1.,.57,.093),.5+.37*fibre+.13*ink);
    vec3 c=hot*(.72+ring+.45*ink+spark*1.34)*coin;
    c*=.41+.74*weave+.245*fibre+.12*spoke;
    c+=vec3(.44,.05,.001)*smoothstep(.73,1.,spoke)*coin;
    c+=vec3(.85,.34,.07)*(line(r-.786,.021)+line(r-.957,.009)+.84*line(pupil-open,.022));
    c*=.016+.984*smoothstep(open-.043,open+.018,pupil);
    c+=vec3(1.,.035,.003)*.285*(1.-coin);
    // A negative exposed behind the iris. A tiny solitary figure, not a decal on the lid.
    vec2 z=p+vec2(.016,.093-.119*finale);
    float moon=1.-smoothstep(.293,.31,length(z-vec2(0,.048)));
    float body=1.-smoothstep(.0,.009,max(abs(z.x)-.029-.02*smoothstep(.0,.14,-z.y),max(z.y-.027,-z.y-.169)));
    float head=1.-smoothstep(.024,.029,length(z-vec2(.0,.043)));
    float legs=line(abs(z.x)-.023-.008*sin(47.*z.y),.009)*step(-.247,z.y)*step(z.y,-.127);
    float lead=line(z.y-.024+.047*sin(29.*z.x-3.2*t),.009-.029*z.x)*step(.0,z.x)*step(z.x,.203);
    float cane=line(z.x+.045+.221*(z.y+.088),.006)*step(-.223,z.y)*step(z.y,-.019);
    float path=smoothstep(.201,.21,-z.y+.04*z.x+.036*texture(chart,z*.18).r*smoothstep(.046,.084,abs(z.x)));
    float rail=line(abs(z.x-.149)-.034,.004)*step(-.221,z.y)*step(z.y,-.046);
    rail=max(rail,line(z.y+.039-.033*pow(abs((z.x-.149)*17.),2.),.007)*step(abs(z.x-.149),.065));
    float far=max(path,max(rail*.81,max(cane,max(legs,max(head,body)))));
    vec3 ghost=vec3(1.8,.087,.014)*moon*(1.-far)*(.72+.32*texture(chart,z*.215).r)+vec3(2.4,.31,.028)*lead;
    c=mix(c,ghost,.986*music[6].w*(1.-smoothstep(.298,.42,length(z))));
    c+=vec3(2.2,1.61,.74)*(1.-smoothstep(.04,.093,length(p-vec2(-.31,.329))))*(1.-.78*music[6].w);
    c+=vec3(.68,.19,.026)*line(r-.78-.105*warp,.004)*coin;
    float slit=line(p.x-.36+.109*p.y-.32*p.y*p.y,.036)*smoothstep(-.11,.6,p.y);
    c+=vec3(.52,.499,.38)*slit;
    c+=vec3(.33,.28,.19)*pow(max(dot(n,v),0.),17.)*.36;
    return c;
}
void main(){
    if(shadow){result=vec4(0);return;}
    vec3 n=normalize(N+vec3(1e-7)),v=normalize(eye-world);
    if(dot(n,v)<0.)n=-n;
    float m=label.x,id=label.y,t=music[0].x;
    float light=music[4].z+.45*music[4].w;
    vec3 l=vec3(sun[0].z,sun[1].z,sun[2].z);
    float lit=visibility(world+.003*n);
    vec2 uv=vec2(abs(rest.x)+.397*rest.z,rest.y+.17*rest.z);
    float paper=hash(uv*.237),stain=hash(uv*.014);
    float grain=hash(uv*.874);
    float etch=rune(46.*uv.y+4.*sin(6.*uv.x+rest.z*2.)+.31*stain,.077);
    float crosshatch=rune(dot(uv,vec2(61.,36.))+.25*stain,.063);
    float ink=hash(uv*vec2(.142,.081));
    n=normalize(n+.084*vec3(grain-.5,paper-.5,ink-.5));
    float diffuse=dot(n,l);
    float rim=pow(max(0.,1.-dot(v,n)),3.);
    vec3 r=reflect(-v,n);
    float sheen=pow(max(0.,dot(r,l)),44.)*lit;
    float bounce=pow(max(0.,dot(r,normalize(vec3(.9,-.12,.22)))),24.);
    float stripe=pow(max(0.,1.-abs(r.y-.56)),23.);
    float pitch=.5+.5*music[1].w;
    vec3 coal=vec3(.0024,.002,.0031),sumi=vec3(.011,.009,.012),bone=vec3(.93,.76,.54),gold=vec3(1.,.415,.053),red=vec3(1.,.029,.003);
    vec3 cold=vec3(.28,.525,.59);
    float tone=.46+.38*diffuse+.064*paper+.077*stain;
    float shade=(.18*step(.09,tone)+.21*step(.45,tone)+.29*step(.67,tone)+.36*step(.88,tone));
    float nick=smoothstep(.22,.28,ink)*(.76+.27*grain);
    vec3 c=coal;
    if(m==1.||m==9.){
        // Cross-laminated horn. Broad ink cuts survive reduction to film.
        float e=1.-.47*etch-.19*crosshatch*(1.-shade);
        c=bone*(.044+(.082+.68*lit)*shade)*e*(.66+.43*paper+.14*grain);
        if(m==9.)c+=bone*(.14+.28*sheen+.14*music[3].z);
        if(id==4.)c*=.24+.93*label.z;
        c+=.22*bone*sheen+.19*cold*rim;
    }else if(m==2.||m==4.||m==8.){
        c=(m==4.?cold*.41:gold)*(.024+.27*lit*max(0.,diffuse)+.54*rim+1.31*sheen+.57*stripe)*(.31+.69*nick);
        c+=red*bounce;
        if(m==8.)c=red*(.172+1.74*music[2].w+1.33*music[3].x+music[1].z*.53)+gold*stripe;
        if(id==5.||id==6.)c+=gold*(.057+music[2][int(id)-5]+.51*light)*(rim+.38);
    }else if(m==5.){
        c=sumi*(.58+3.01*shade*lit)+(.38*rim+stripe*.21)*cold*(.34+label.z);
        c+=red*(.13+.63*music[5].y)*pow(max(0.,-n.z),2.);
    }else if(m==10.){
        c=(.047*shade+rim*.27+sheen*.31+stripe*.23)*mix(cold,gold,.36)*(.44+paper*.55);
        c*=.43+.54*lit;
        c+=.064*red*rune(rest.y*18.+rest.z*7.,.041);
    }else if(m==3.){
        vec2 muzzle=vec2(abs(rest.x)-.131,rest.y-.064);
        float nostril=length(vec2(muzzle.x,muzzle.y*1.66-.81*muzzle.x+.012*sin(51.*muzzle.x)));
        c=sumi+(.113+.63*grain)*(.4*rim+1.79*sheen+.31*stripe+.029)*bone;
        c+=.064*bone*line(nostril-.081,.004)*step(1.636,rest.z);
        c*=1.-.84*step(1.637,rest.z)*(1.-smoothstep(.056,.082,nostril));
    }else if(m==7.)c=red*(.012+.137*stripe+.099*music[1].x)*(.23+.5*paper+.31*rune(47.*rest.z+.8*sin(23.*rest.x),.127))+.07*cold*sheen;
    c+=red*(.043+.19*rim+.18*max(0.,n.y))*(.43+music[3].x+music[4].x);
    c+=cold*bounce*.184+gold*sheen*.107;
    c*=.61+.081*light+.22*music[6].y+.133*pitch;
    if(m==1.&&id==0.){
        vec3 q=vec3(abs(rest.x),rest.y,rest.z);
        float wave=abs(q.y-.026-.196*sin(3.28*q.z+.22)+.073*cos(q.x*16.));
        float curl=q.y+.163-.184*cos(3.31*q.z+q.x*11.);
        float wash=1.-smoothstep(.011,.071,wave+.011*paper);
        float stripe=1.-smoothstep(.018,.031,abs(curl));
        float lacquer=smoothstep(.28,.74,q.z)*(1.-smoothstep(1.12,1.47,q.z));
        c=mix(c,red*(.35+.22*shade+.16*paper),.91*lacquer*max(stripe,wash));
        float fault=abs(stain-.5+.148*sin(14.*uv.x-3.*uv.y));
        c*=1.-.78*line(fault,.013)*smoothstep(.48,.7,paper+.15*stain);
        c+=gold*.149*line(curl-.043,.0041)*lacquer;
    }
    if(m==6.)c=glassEye(label.z,n,v);
    if(id==7.)c*=.19+.81*smoothstep(-1.73,-.58,rest.y);
    if(m==7.||m==3.)c*=.45;
    c=max(c,vec3(.0));
    result=vec4(c,clamp(length(world-eye)*.072,.001,.91));
}
