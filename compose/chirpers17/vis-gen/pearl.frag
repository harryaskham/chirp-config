#version 330
uniform sampler2D depths,wood;
uniform mat3 sun;
uniform vec4 music[18];
uniform bool shadow;
uniform vec3 eye;
in vec3 N,world,rest;
flat in vec4 slot;
in float charge;
out vec4 result;
const vec3 brass=vec3(.94,.441,.142),pearl=vec3(.83,.794,.66),sky=vec3(.07,.524,.85);
const vec3 wine=vec3(.24,.009,.019),fire=vec3(1.,.094,.016);
float streak(float x,float w){return 1.-smoothstep(w,w+max(.0001,fwidth(x)),abs(fract(x)-.5));}
float grain(vec2 x){return texture(wood,x).r;}
float shade(vec3 p){
    vec3 q=sun*p;vec2 u=q.xy/vec2(14.,10.5)+.5;
    if(any(greaterThan(abs(u-.5),vec2(.493)))||abs(q.z)>11.)return .52;
    float s=.5-q.z/24.-.00097;
    vec2 e=vec2(.00053,.00024);
    vec4 d=vec4(texture(depths,u+e).r,texture(depths,u-e).r,texture(depths,u+vec2(e.y,-e.x)).r,texture(depths,u+vec2(-e.y,e.x)).r);
    return dot(vec4(.25),smoothstep(vec4(s-.00072),vec4(s+.00047),d));
}
void main(){
    if(shadow){result=vec4(0);return;}
    vec3 v=normalize(eye-world),n=normalize(N+1e-7);
    if(dot(n,v)<0.)n=-n;
    float m=slot.x,t=music[16].x,late=music[16].z,stop=music[16].w;
    float bell=music[14].y+.42*music[14].w;
    float stepno=slot.w;
    vec2 p=rest.xy+vec2(.71*rest.z,stepno*.931);
    float pearling=grain(.019*p),fine=grain(.38*p),dust=grain(.197*p),crackle=grain(.075*p);
    vec2 fibre=vec2(.091*p.x,.0051*p.y);
    float haze=grain(fibre);
    float etch=streak(93.*p.x+1.14*sin(p.y*3.+stepno)+1.31*haze,.092);
    n=normalize(n+vec3(dust-.5,fine-.5,crackle-.5)*.039);
    vec3 r=reflect(-v,n),l=vec3(sun[0].z,sun[1].z,sun[2].z);
    float vis=shade(world+n*.0055);
    float fres=pow(max(0.,1.-dot(v,n)),3.);
    float diffuse=max(0.,dot(n,l));
    float key=vis*diffuse;
    float s=pow(max(0.,dot(l,r)),128.)*vis;
    float toplight=pow(max(0.,r.z),12.);
    float box=pow(max(0.,1.-abs(r.y-.471)),21.);
    float slash=pow(max(0.,1.-abs(r.x+.21)),31.);
    float window=pow(max(0.,1.-abs(r.z-.17)),38.);
    float bands=cos(25.*r.x+38.*r.y+3.14*stepno);
    float ambient=.052+.099*max(0.,n.z);
    float veil=clamp(1.-max(stepno-12.,0.)/1100.,.1,1.);
    vec3 cold=mix(vec3(.17,.31,.48),sky,late);
    vec3 accent=stepno<4.5?fire:sky;
    float newhit=stepno>=0.&&stepno<10.?music[clamp(int(stepno),0,9)].w:0.;
    vec3 env=vec3(1.12,.842,.62)*(s*1.89+.38*toplight+.49*box+.067*diffuse);
    env+=cold*(slash+.146*max(0.,bands)+1.07*fres)*(.46+late*.54);
    env+=fire*(window*1.31+.11*max(0.,-r.z))*(.65+.44*music[14].x);
    vec3 c=vec3(.01);
    if(m==1.){
        // Layered nacre, with a dark tortoiseshell line at the distal edge.
        float veins=.42*sin(p.x*44.+3.*sin(p.y*2.1)+7.*haze)+.35*fine;
        vec3 iridescence=.5+.5*cos(vec3(.1,1.83,3.85)+dot(n,v)*13.+6.4*pearling+veins);
        c=pearl*(.64+.15*haze+.082*veins+.073*crackle)*(ambient*.92+.73*key)*(.86+.26*iridescence);
        c+=.25*env+iridescence*fres*.32;
        if(slot.y==40.){
            float x=abs(rest.x),y=rest.y;
            float edge=smoothstep(.06,.31,x);
            c*=.974-.53*edge*edge;
            c*=.852-.125*etch;
            c+=.018*iridescence;
            float notch=abs(length(vec2(x,y+.292))-.277);
            float curl=abs(x-.123-.092*cos(y*10.)-.019*cos(21.*y));
            float ribbon=(1.-smoothstep(.003,.011,curl))*smoothstep(-.264,.19,y);
            float crest=1.-smoothstep(.004,.014,notch);
            c=mix(c,wine*.28+brass*.12,max(ribbon,crest));
            c+=accent*newhit*.91*(edge*edge+.083);
        }else c=mix(c,c*brass,.29);
    }else if(m==2.||m==3.||m==10.){
        vec3 metal=m==3.?vec3(.404,.553,.647):brass;
        c=metal*(ambient+.26*key+env*1.4)*(.48+.53*crackle+.28*fine);
        c+=.54*env*(.132+.74*fres);
    }else if(m==4.){
        c=vec3(.007,.005,.011)+.21*env*vec3(.67,.73,.91)+brass*.114*key;
    }else if(m==5.){
        c=wine*(.09+.46*key+.071*charge)+.311*env+fire*.173*charge;
    }else if(m==6.){
        c=vec3(.012,.012,.017)+.089*env;
        c+=brass*.29*charge;
        if(slot.y==40.) c+=newhit*(accent*4.79+vec3(.8,.584,.18))+.115*key*brass;
        else c+=accent*(.112+1.42*charge);
    }else if(m==8.){
        c=accent*(.036+.74*charge)+.093*env;
    }else{
        c=wine*(.49+.41*grain(p*.031))+env*.851;
        c+=fire*(.067+.119*charge+.12*bell);
        c+=brass*.83*smoothstep(.68,1.,abs(slot.z));
    }
    if(slot.y==42.)c+=accent*newhit*(.22+.28*rest.y);
    if(slot.y==40.&&m==1.&&slot.w>=0.&&slot.w<10.){
        float tongue=smoothstep(.792,.85,rest.y)*(1.-smoothstep(.163,.174,abs(rest.x)-.02*sin(rest.y*6.)));
        float flower=length(vec2(rest.x,rest.y+.27));
        float a=atan(rest.y+.27,rest.x+.0001);
        float filigree=streak(flower*17.+.83*sin(a*9.),.139)*(1.-smoothstep(.21,.273,flower));
        c=mix(c,c*.09+.23*env,tongue);
        c=mix(c,wine*.11+brass*.36+.04*env,filigree);
    }
    if(slot.y==40.&&m==1.)c*=1.-.59*late;
    if(slot.y==40.&&m==4.)c*=.389;
    if(slot.y==40.&&m==6.)c=mix(c,c*.183,1.-smoothstep(.19,.58,newhit));
    if(slot.y<40.)c*=.654+.22*key;
    if(slot.y==42.&&m==9.)c*=vec3(.61,.137,.133);
    if(slot.y==41.)c+=.211*fire*music[15].x;
    c*=.62+.27*smoothstep(-.25,.22,world.z);
    if(stepno>14.||stepno< -3.){
        float pulse=fract(stepno*.0125-.073*music[17].x);
        float trail=exp(-11.*pulse);
        c*=.15+.78*trail+.093*music[15].w;
        float pin=pow(abs(sin(5.1*rest.x+2.27*rest.y)),6.);
        float grate=.14+.86*pin;
        c+=trail*(brass*.92+fire*.39)*(.22+.84*music[14].x)*grate;
    }
    if(slot.y==40.&&m==6.)c+=newhit*(accent*1.89+vec3(1.));
    float shimmer=music[15].w*.44+music[15].x*.18+music[13].y*.23;
    c*=.923+.151*music[14].x+.223*shimmer;
    if(slot.w>11.||slot.w< -1.) c+=.081*fire*charge;
    if(slot.y>=45.){
        c=vec3(.009,.004,.013)+.049*env+.298*brass*fres;
        float hem=streak(rest.y*13.+.097*sin(59.*rest.x),.073);
        c+=brass*hem*.149*(1.-smoothstep(-.211,-.148,rest.y));
        if(slot.y==46.)c=fire*(.61+.236*key+.33*fres)+.124*env;
        if(m==4.||m==6.)c=brass*(1.31+.52*env);
        c*=1.-.31*stop;
    }
    if(slot.y==40.&&m==4.&&stepno>18.){
        float glint=streak(1.3*rest.y+.083*cos(17.*rest.x),.025);
        c+=brass*.045*(glint+streak(rest.x*2.16,.016));
    }
    float d=length(world-eye);
    c*=1.-.67*stop;
    float fog=smoothstep(10.,99.,d);
    c=mix(c*veil,vec3(.018,.005,.014),fog*.979);
    result=vec4(c,clamp(d*.007,0.,.998));
}
