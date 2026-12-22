#version 330
// Scratch plates. Local strokes come from four named parts. Air eats through the ink;
// bass drives continuous feed through the press. Each chapter gets a different die.
in vec2 uv;
out vec4 color;
uniform sampler2D words;
uniform vec4 clock,cut,band,sound;
#define beat clock.y
#define bar clock.z
#define pos clock.w
#define pace cut.w
#define pick band.x
#define call band.y
#define foot band.z
#define back band.w
#define top sound.z
const float pi=3.14159265;
mat2 turn(float t){float c=cos(t),s=sin(t);return mat2(c,s,-s,c);}
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973)); v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float line(float x,float w){float e=max(.0016,.69*fwidth(x));return 1.-smoothstep(w-e,w+e,abs(x));}
float plusmark(vec2 p){return max(line(p.x,.003)*line(p.y,.027),line(p.y,.003)*line(p.x,.027));}
float wave(float x){return abs(fract(x)-.5)*2.;}
float disc(float x){return 1.-smoothstep(-.003,.003,x);}
vec3 stock[10]=vec3[](vec3(1,.21,.035),vec3(1,.78,.025),vec3(.98,.04,.08),vec3(1,.42,.045),vec3(.24,.8,1),vec3(1,.07,.5),vec3(.92,.81,.53),vec3(.035,.88,.78),vec3(1,.085,.028),vec3(.67,1,.062));
void main(){
    vec2 frame=(uv-.5)*vec2(1.777778,1.);
    int song=int(clock.x);
    vec3 ink=stock[song-1];
    vec3 bone=vec3(.97,.925,.793);
    float grit=hash(gl_FragCoord.xy+floor(beat*16.));
    float seed=hash(vec2(clock.x,cut.x));
    float shot=mod(floor(bar*.5)+cut.x,4.);
    vec2 p=frame;
    float push=1.-.19*foot-.09*sound.x;
    float shake=(hash(vec2(floor(beat*20.),0.))-.5)*back;
    p.x+=.072*shake;
    p.y+=.024*pick;
    p*=push;
    float angle=.16*sin(pace*.55)+.2*(seed-.5);
    if(shot==1.){p=turn(.28)*p*.68;p.x+=.23;}
    if(shot==2.){p=turn(-.23)*p*.57;p.y-=.19;}
    if(shot==3.){p.x=abs(p.x)-.28; p*=.79;}
    if(mod(cut.x,3.)==2.) p=turn(pi*.5)*p;
    p=turn(angle)*p;
    float r=length(p),a=atan(p.y,p.x),x=p.x,y=p.y;
    float body=0.,etch=0.,foil=0.;
    float field=0.;
    if(song==1){
        float c=a/pi*6.5+pace;
        float k=wave(c+.6*r);
        float rim=.33+.046*call;
        body=line(r-rim,.086)*step(k,.75);
        etch=line(r-.18,.006)+line(r-rim-.08,.005)+line(r-.107,.036)*step(.35,wave(3.*c));
        foil=line(k-.13,.045)*line(r-.26,.17)+line(r-.08-pick*.06,.022);
        field=line(wave(a*18.)-.2,.05)*step(.45,r);
    } else if(song==2){
        float z=abs(x)-(.073+.15*(1.-pick));
        float q=abs(y)-.116;
        body=disc(max(-z,q+.55*max(.12-z,0.)))*step(wave(x*12.+pace),.89);
        etch=line(q,.005)*step(.12,z)+line(z-.095,.018)*line(y,.193);
        float current=.08*sin(25.*x+pace*4.)*call+.033*sound.y*sin(224.*x)+.03*sin(73.*x-beat*7.);
        foil=line(y-current,.003+.017*call)+line(z,.029)*line(y,.042);
        field=step(.85,wave(x*29.))*line(y,.43)*step(0.,q);
    } else if(song==3){
        vec2 q=vec2(abs(x),y);
        float u=q.x-.166, j=q.y-.03;
        float fur=wave((u+.51*j)*24.+pace*.54);
        float skull=max(abs(j)-.28,max(.78*u+.042*fur-j*.42-.068,j-u-.21));
        body=disc(skull)*step(-.26,j-u*.54);
        float eye=j-.38*u-.044;
        etch=line(eye,.013+.026*call)*line(u,.084)+line(q.x-.05+j*.26,.016)*line(j+.129,.066);
        foil=line(q.x-.12+abs(j+.17)*.28,.017)*line(j+.24+.095*pick,.091)+line(eye,.004)*line(u,.17);
        field=step(.59,fur)*disc(.32-abs(x))*disc(q.x-.66+.5*j);
    } else if(song==4){
        float bell=abs(x)-.11-.21*pow(clamp(.51-y*1.52,0.,1.),2.);
        body=line(bell,.052)*line(y,.272)*step(.16,wave(y*31.-pace));
        etch=line(bell-.086,.006)*line(y,.29)+line(y+.255,.018)*line(x,.37);
        foil=disc(length(p-vec2(.21*sin(beat*pi)*call,-.18))-.052)+line(bell-.15*call,.012);
        field=line(wave(bell*7.-pace)-.28,.034)*step(.03,bell);
    } else if(song==5){
        vec2 q=turn(.53+.55*call)*p;
        float f=abs(q.y)-.041-pick*.104;
        float t=q.x*sign(q.y);
        float blade=max(f-.088+t*.24,max(-f,abs(t)-.46));
        body=disc(blade);etch=line(blade,.004)+line(f-.015,.006)*line(t,.44);
        foil=line(f-.004,.013)*line(t,.3)+line(r-.064,.011);
        field=step(.75,wave(f*26.+pace))*line(f-.28,.07);
    } else if(song==6){
        vec2 q=turn(.33*pace)*p;
        float u=atan(q.y,q.x)/pi;
        float beam=wave(u*8.+.6*call);
        float mirror=hash(floor(vec2(u*24.,r*28.)));
        body=step(beam,.32+.31*call)*step(.25,r)*(.68+.32*sin(64.*r+beat));
        etch=disc(r-.22)*step(.55,mirror)*step(.09,wave(u*24.))*step(.13,wave(r*28.));
        foil=line(r-.24,.01)+step(.85,mirror)*disc(r-.22)+line(beam,.044)*step(.27,r);
        field=line(wave(11.*r-pace)-.23,.04);
    } else if(song==7){
        float z=.13/(abs(y)+.008);
        float lane=abs(x)*z;
        float sleepers=wave(z*5.-pace);
        body=line(lane-.117,.021)+line(lane-.25,.063)*step(.23,sleepers);
        etch=line(lane-.084,.006)+line(sleepers-.17,.06)*step(lane,.15);
        foil=disc(length(vec2(abs(x)-.064,.9*y))-.034-.027*call)+line(lane-.188,.005);
        field=step(.6,wave(9.*x))*step(.28,lane);
    } else if(song==8){
        float u=a/pi*3.-.41*pace;
        float t=r+.22*wave(u+r*1.3);
        body=line(t-.41,.056)*step(wave(u),.88);
        etch=line(t-.31,.007)+line(t-.53,.01)*step(.3,wave(3.*u));
        foil=line(r-.073-.064*call,.012)+line(t-.4,.024)*step(.46,wave(u));
        field=line(wave(12.*t-pace),.08);
    } else if(song==9){
        float tooth=wave(9.*x+sign(y)*pace*.62);
        float j=abs(y)-.16+.11*pick-.19*tooth-.061*sin(x*6.+beat);
        body=disc(-j)*line(y,.41);
        etch=line(j+.031,.005)+line(j-.01,.004)+line(y,.004);
        foil=line(j-.05,.016)*step(.65,tooth)+line(j+.084,.006)*call;
        field=line(x,.53)*step(.52,wave(x*44.-pace));
    } else {
        vec2 q=vec2(abs(x),abs(y));
        float trench=q.x-.055*floor(q.y*17.)-.08;
        float bits=hash(floor(vec2(q.x*34.,q.y*17.)+vec2(floor(beat*2.),0.)));
        body=step(.34,bits)*step(.0,trench)*step(.08,wave(q.y*17.));
        etch=line(trench,.008)+line(q.x-.026,.009)*line(y,.34);
        foil=line(trench-.013,.007)+step(.96,bits)*step(.06,trench)+line(q.y-.036*call,.005);
        field=line(wave((q.x-q.y)*27.),.08);
    }
    float hatch=wave(uv.y*102.+.7*uv.x+shake);
    vec3 bg=vec3(.022,.024,.027)+ink*(.044+.16*field+.062*top)*(1.-length(frame));
    vec3 c=mix(bg,ink*(.58+.29*pick+.17*sound.y+.08*hatch),clamp(body,0.,1.));
    c=mix(c,bone*(.67+.29*call),clamp(etch,0.,1.));
    c+=foil*mix(ink,bone,.59+.28*back)*(.6+.35*sound.w);
    if(mod(cut.x,4.)==1.)c=mix(c,c.bgr,.78);
    if(mod(cut.x,4.)==3.)c=mix(c,mix(vec3(.015),bone,smoothstep(.23,.4,max(c.g,c.r)+.081*hatch)),.84);
    float reg=plusmark(abs(frame)-vec2(.75,.395));
    c+=reg*ink*(.29+.46*top);
    if(cut.z>0.){
        vec2 t=frame/vec2(1.32,.174)+.5;
        float label=texture(words,t).r*step(abs(t.x-.5),.5)*step(abs(t.y-.5),.5);
        c=mix(c,c*.24+bone*label,cut.z);
    }
    c*=1.-.62*dot(frame,frame);
    c+=(grit-.5)*(.078+.062*top);
    color=vec4(c,1.);
}
