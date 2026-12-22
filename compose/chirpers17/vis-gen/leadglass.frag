#version 330
in vec3 P,N,T,carve;
flat in vec4 voice;
uniform int kind;
uniform vec3 eye,bow;
uniform vec4 clock;
uniform mat3 basis;
uniform float pin;
uniform sampler2D eclipse;
uniform vec2 pixel;
out vec4 color;
float lobe(float d,float w){return 1./(1.+d*d/(w*w));}
vec3 recover(vec3 s){
    vec3 e=pow(clamp(s,vec3(0.),vec3(.952)),vec3(1./.71));
    return .49*e/(1.-e);
}
float image(vec3 v,vec3 n,float eta,int channel,float length){
    vec3 q=basis*refract(-v,n,1./eta);
    vec2 pos=gl_FragCoord.xy*pixel+vec2(.5625,1.)*q.xy*length/max(.22,-q.z);
    return textureLod(eclipse,pos,0.)[channel];
}
void main(){
    float j=voice.z,side=voice.y,heat=voice.x;
    vec3 v=normalize(eye-P),n=normalize(N),t=normalize(T);
    if(dot(n,v)<0.)n=-n;
    float u=carve.x,x=carve.y;
    // Diamond laps, filtered hairline cuts, then oriented strip lights.
    float cut=327.*u+7.*abs(x)+carve.z;
    float visible=1.-smoothstep(1.7,3.13,fwidth(cut));
    vec3 f=normalize(n+.054*sin(cut)*visible*t);
    vec3 r=reflect(-v,f);
    float fresnel=.061+.939*pow(1.-clamp(dot(n,v),0.,1.),5.);
    float d=length(P-eye);
    float lamp=lobe(r.y-.24*sin(r.x*4.+clock.x*1.32),.055);
    float rake=lobe(r.x-.46*side,.024);
    float slope=lobe(dot(t,normalize(vec3(.11,.83,.39)))+.067*bow.x,.123);
    vec3 tin=vec3(.71,.909,1.),gold=vec3(1.,.424,.109),shadow=vec3(.009,.041,.103);
    vec3 c;
    if(kind>=4){
        vec3 bearing=kind==5?tin:gold;
        float thread=.5+.5*cos(2.*3.14159265*u*32.);
        c=shadow*.36+bearing*(.048+.51*lamp+.34*rake+.29*fresnel+.113*thread);
        if(kind==6)c+=gold*(.31+.81*pin);
    }else if(kind==1||kind==3){
        float strand=.63+.37*sin(15.*u+.22*j+19.*x);
        vec3 wire=kind==1?mix(tin,gold,.21):gold;
        c=wire*(.19+.34*lamp+.41*rake+fresnel*.31+strand*.15+.39*pin);
        c+=wire*(heat*2.57+.14*bow.y)*(1.+.47*slope);
    }else{
        float thickness=kind==2?.085:.177;
        float path=thickness*(1.-.36*abs(x));
        vec3 sky=recover(vec3(image(v,f,1.601,0,path),image(v,f,1.622,1,path),image(v,f,1.657,2,path)));
        vec3 transmit=sky*exp(-vec3(15.6,7.1,3.8)*path);
        vec3 reflection=tin*(.23+.41*slope+.97*lamp)+shadow;
        float etch=lobe(abs(x)-.731-.041*sin(u*21.),max(.023,fwidth(x)*.5));
        float caustic=lobe(x+.167*sin(clock.y*.17+j)-.63*(1.-u),.076);
        float line=lobe(u-(1.-min(1.,heat*1.26)),.039);
        c=mix(transmit,reflection,fresnel)+shadow*(.17+.38*slope);
        // A broken dark leading edge makes the transparent barbs legible in the cloud bank.
        float border=smoothstep(.41,.91,abs(x));
        c*=.89-.66*border;
        float edge=1.-smoothstep(.0,.15+fwidth(x),abs(x+.84));
        c+=tin*(.31*rake+.49*lamp+.146*etch+.047*caustic)*(.47+.59*slope+bow.y);
        c+=vec3(.11,.68,.97)*edge*(.09+.31*bow.y+.36*lamp);
        c+=mix(gold,tin,.16)*heat*(.42+caustic*1.62+line*2.07+.39*fresnel);
        c+=gold*lobe(x,.066)*(.081+.33*pin+.27*heat);
    }
    color=vec4(c,d);
}
