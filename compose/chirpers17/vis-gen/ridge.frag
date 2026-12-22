#version 330
in vec2 uv;
uniform vec4 flight,hands,wire,band,key,cue;
uniform sampler2D grainMap;
out vec4 color;
const vec3 snow=vec3(.984,.944,.82),blue=vec3(.054,.158,.591),dark=vec3(.011,.016,.067),red=vec3(.986,.068,.083),ice=vec3(.14,.762,.957),pink=vec3(1.,.196,.43);
float sq(float x){return x*x;}
float grain(vec2 p){return textureLod(grainMap,p/1024.,.0).r;}
float hash(float x){vec3 v=fract(x*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float fbm(vec2 p){float a=0.,w=.51;for(int i=0;i<6;i++){a+=grain(p)*w;p=mat2(1.57,-1.29,1.29,1.57)*p+27.;w*=.507;}return a;}
float cut(float d){float w=.0003+fwidth(d)*.56;return 1.-smoothstep(-w,w,d);}
float rock(float x,float layer,out float slope){
    float v=.0,w=.206,freq=1.;
    slope=0.;
    for(int i=0;i<7;i++){
        float k=floor(x),f=fract(x);
        float left=hash(k+layer),right=hash(k+1.+layer);
        v+=mix(left,right,f)*w;
        // Carve the broad faces in mountain space. Don't differentiate a
        // subpixel peak on the screen: the hatching would crawl as we pan.
        if(i<4)slope+=(right-left)*freq*w*(1.-.19*float(i));
        w*=.57;freq*=2.31;x=x*2.31-17.503;
    }
    return v;
}
vec3 peaks(vec2 p,vec3 base,vec3 pigment,vec3 glare,float layer,float walk){
    float x=(p.x+walk*(.37+.19*layer))*3.86+layer*9.;
    float slope;
    float r=rock(x,layer*31.,slope);
    slope=clamp(slope*4.7,-1.,1.);
    float height=p.y+.125+.096*layer-r;
    float zig=p.x+.71*p.y+walk*.21;
    float stone=grain(vec2(zig*133.,9.*p.y));
    float stripe=grain(vec2(zig*19.,p.y*4.1+layer));
    float crease=smoothstep(.24,.47,stone+.61*slope);
    vec3 shade=mix(pigment,glare,(.041+.24*stripe)*crease);
    float snowline=height+.061-.056*abs(slope)-.083*stripe;
    shade=mix(shade,glare,(.16+.49*crease)*smoothstep(.06,.19,snowline));
    float hatch=(x+.72*p.y+.056*stripe)*12.+.27*stone;
    float stroke=cut(abs(fract(hatch)-.5)-.074)*(1.-smoothstep(.24,.5,fwidth(hatch)));
    shade=mix(shade,glare,stroke*.146*crease);
    shade=mix(shade,glare,.53*cut(abs(height)-.0027));
    return mix(base,shade,cut(height));
}
vec3 treeLine(vec2 p,vec3 base,float walk,vec3 ink){
    float x=(p.x+walk*.81)*93.;
    float id=floor(x);
    float y=p.y+.471-.039*cos(id*.051)-.013*hash(id);
    float size=.038+.154*pow(hash(id+.74),3.7);
    float h=y/size;
    float d=abs(fract(x)-.5)-.55*(1.-h)*(.63+.37*fract(h*8.));
    return mix(base,ink,max(cut(y),cut(d)));
}
void main(){
    float bar=flight.x;
    float travel=flight.y*.67;
    float age=cue.z;
    int stock=int(cue.x);
    vec2 p=(uv-.5)*vec2(1.77778,1.);
    float displace=.12*sin(.63*bar)+.36*(age-.5);
    bool drop=bar>=48.&&bar<56.;
    if(cue.y==4.)displace*=.14;
    float dir=mod(cue.w,2.)==0.?1.:-1.;
    float tilt=dir*(.08+.091*sin(.73*bar));
    vec2 q=mat2(cos(tilt),sin(tilt),-sin(tilt),cos(tilt))*p;
    q.y+=displace;
    if(drop){
        q.y=fract(q.y*.74+travel*.39)-.5;
        q.x+=.19*sin(travel*.4);
    }
    float deck=grain(q*131.);
    float fibres=fbm(p*vec2(3.,181.)+cue.w);
    float plume=fbm(vec2(q.x*2.3+.11*travel,13.*q.y+.017*travel));
    vec3 zenith=red,horizon=snow,sun=snow,pigment=dark;
    if(stock==1){zenith=dark;horizon=blue;sun=red;}
    if(stock==2){zenith=vec3(.58,.833,.86);horizon=snow;sun=red;}
    if(stock==3){zenith=blue*.67;horizon=pink;sun=snow;}
    if(stock==4){zenith=dark;horizon=ice;sun=snow;}
    if(cue.y==4.){zenith=stock==1?dark:snow;horizon=zenith;}
    vec3 c=mix(horizon,zenith,smoothstep(-.22,.61,q.y+.41*(plume-.5)));
    vec2 lunar=q-vec2(dir*.331+.18*sin(.21*bar),.154+.078*sin(.53*bar));
    float radius=.194+.044*wire.z+.022*hands.x;
    if(cue.y==4.){radius=.074;lunar.y+=.022*wire.w;}
    float d=length(lunar)-radius;
    vec3 halo=mix(ice,sun,.6);
    c+=halo*exp(-abs(d)*13.)*.26;
    c=mix(c,sun*1.23,cut(d+.002*(deck-.5)));
    c=mix(c,sun,cut(abs(d-.026)-.0016)*.76);
    if(stock==1||stock==4)c=mix(c,dark,cut(length(lunar-vec2(.107*sin(.17*bar),.056))-.168)*.95);
    if(stock==3){
        float a=atan(lunar.y,lunar.x);
        float h=.06*pow(max(.0,sin(33.*a)),5.);
        c=mix(c,snow,.34*cut(abs(d-.092)-h));
    }
    // Long pulled fibres where a second colour was dragged through wet ink.
    float torn=smoothstep(.593,.657,plume+.147*(fibres-.5)+.073*sin(q.x*6.+travel*.08));
    c=mix(c,snow,torn*.44);
    if(cue.y==4.){
        c=mix(c,horizon,.39);
    }else if((bar>=4. && bar<8.)||(bar>=16. && bar<23.)||(bar>=40. && bar<44.)||(bar>=76. && bar<80.)){
        // Vertical ink. Bamboo and a bank of red leaves pass at four different speeds.
        c=mix(c,cue.x==1.?dark:vec3(.92,.803,.667),.19);
        for(int k=0;k<4;k++){
            float j=float(k);
            vec2 b=q+vec2(.11*q.y*(j-2.),0.);
            float x=b.x*(4.45-j*.64)+travel*(.23+.077*j);
            float id=floor(x)+57.*j;
            float g=hash(id);
            float a=fract(x)-.31-.27*g;
            float stem=.014+.047*hash(id+103.);
            float y=b.y*(4.7-j*.29)+g*3.;
            float node=abs(fract(y)-.5);
            vec3 black=mix(dark,c,.78-.18*j);
            float bevel=step(stem*.53,a);
            float trunk=cut(abs(a)-stem-.011*exp(-sq(node/.039)));
            c=mix(c,black*(.81+bevel)+snow*.076*cut(node-.008),trunk);
            float side=hash(floor(y)+id)>.5?1.:-1.;
            for(int n=0;n<4;n++){
                float s=float(n);
                vec2 leaf=mat2(.8,-.6,.6,.8)*vec2(a*side,fract(y)-.5);
                float along=leaf.x-.044*s;
                float edge=abs(leaf.y+.14*sin(5.1*along)-along*(.47-.23*s))-.029*sin(9.*along);
                float leaves=cut(max(edge,abs(along-.169)-.169));
                c=mix(c,g>.77?red:black,leaves);
            }
        }
    }else if((bar>=24.&&bar<31.)||(bar>=64.&&bar<70.)||(bar>=72.&&bar<76.)){
        // The horizon falls below the frame. Stack long, glassy curls under the flock.
        vec2 a=q;
        if(bar>=64.)a.y=-a.y;
        for(int i=0;i<5;i++){
            float j=float(i);
            float x=a.x*(1.31+j*.45)+travel*(.18+.032*j);
            float y=a.y+.069+.073*j+.39*(age-.5);
            float phase=floor(x);
            float dx=fract(x)-.5;
            float k=hash(phase+14.*j);
            float wave=.066*cos(dx*6.283)+.097*sin(dx*3.14159)*dx;
            float crest=y-wave-.012*deck-.082*k;
            vec3 foam=mix(snow,pink,.11+.21*j);
            vec3 trough=mix(blue,dark,.235*j);
            vec3 pigment=mix(trough,foam,.63*exp(-abs(crest)*32.));
            pigment+=ice*cut(abs(crest+.016)-.0023)*.71;
            pigment+=snow*cut(abs(crest+.022)-.0012)*.49;
            c=mix(c,pigment,cut(crest));
        }
    }else if(bar>=48.&&bar<56.){
        // Two pieces of the same world. The distant tree line runs up the opposite side.
        vec2 above=vec2(-q.x,-q.y+.027);
        c=peaks(q,c,blue,snow,2.8,travel*.13);
        c=peaks(above,c,dark,ice,3.1,-travel*.165);
        float scatter=hash(dot(floor(q*vec2(36.,42.)+travel),vec2(19.,1.)));
        c+=ice*step(.993,scatter)*.19;
    }else{
        c=peaks(q,c,mix(horizon,blue,.47),snow,1.,travel*.088);
        c=peaks(q,c,mix(blue,dark,.41),ice,2.,travel*.137);
        c=peaks(q,c,mix(pigment,blue,.31),snow,3.,travel*.211);
        c=peaks(q,c,dark,mix(ice,red,float(stock==0)),4.,travel*.281);
        c=treeLine(q,c,travel*.169,dark*.41);
    }
    // A small, distant flock. The closer one has a different gravity.
    if(cue.y!=4. && !drop && !(bar>=16.&&bar<24.)){
        for(int i=0;i<13;i++){
            float j=float(i);
            float distance=hash(j+4.);
            vec2 w=vec2(mod(q.x-travel*.19-.11*j+1.,2.)-1.,q.y-.19+.029*j-.11*distance);
            float slope=.24+.71*sin(flight.z*.86+j*2.74);
            w.y+=.094*sin(.61*travel+j*.34)-slope*abs(w.x);
            float mark=cut(max(abs(w.y)-.0012,abs(w.x)-.011-.013*distance));
            c=mix(c,stock==1?ice:dark,.51*mark);
        }
    }
    if(drop)c*=smoothstep(.0,.047,.5-abs(q.y))*.81+.19;
    color=vec4(c*(.86+.15*fibres+.069*deck),0.);
}
