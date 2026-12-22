#version 330
uniform vec4 act[13],hands,wire;
uniform sampler2D stock,stencil;
uniform bool shadow;
in vec3 world,cell;
flat in int seat;
flat in int kind;
out vec4 color;
const vec3 cream=vec3(.967,.841,.642),ink=vec3(.018,.027,.073),blue=vec3(.016,.185,.385),red=vec3(.76,.034,.026),gold=vec3(1.,.574,.126);
float line(float d,float w){float r=max(.0002,fwidth(d)*.66);return 1.-smoothstep(w-r,w+r,abs(d));}
float ridge(float u){return abs(fract(u+.5)-.5);}
float grain(vec2 p){return texture(stock,p).r-.5;}
void main(){
    vec4 drive=act[2+seat],reply=act[7+seat];
    float x=cell.x,y=cell.y,f=float(seat),t=act[0].x;
    vec2 q=cell.xy;
    float D=length((q-vec2(.0,.644))*vec2(.321,1.));
    float fan=atan(y-.644,x*.321);
    float slot=length(vec2(.22*(abs(x)-.632),y-.26));
    float shaft=abs(y-.16-.023*sin(7.*x));
    // Paper perforations reveal both the under-leaf and the light on the ground.
    if(kind==0){
        if((D<.068 && abs(x)>.043)||slot<.039)discard;
        if(abs(x)>.23&&abs(x)<.91&&shaft<.009)discard;
        if(abs(x)>.11&&abs(x)<.96&&ridge(x*11.)<.17&&abs(y-.853)<.019)discard;
        if(abs(x)>.12&&abs(x)<.89&&abs(y-.5+.073*abs(x))<.015&&ridge(x*13.)<.2)discard;
    }
    if(shadow){color=vec4(0.);return;}
    vec3 N=normalize(cross(dFdx(world),dFdy(world)));
    vec3 key=normalize(vec3(-.81,.61,1.31));
    float glint=max(0.,dot(reflect(-key,N),normalize(vec3(.082*sin(t),.16,1.))));
    float thread=grain(q*vec2(.11,1.281)+f),fluff=grain(q*vec2(.512,.031)-f);
    float dust=grain(q*1.8);
    float sheen=.19+.54*max(.0,dot(N,key))+.32*pow(glint,6.);
    float gleam=pow(glint,27.)+.179*pow(glint,7.);
    vec2 loc=.5+(world.xy+vec2(.386,-.427)*(world.z+.32))/vec2(4.24,2.65);
    float darken=step(.590-.325*world.z-.007,texture(stencil,loc).r);
    vec3 foil=mix(gold,cream,.44+.33*sin(13.*N.x+f+1.47*t));
    vec3 body;
    if(kind>=9){
        bool hero=act[0].w>0.;
        vec3 enamel=hero?vec3(.036,.538,.743):red;
        body=kind==9?ink:(kind==10?enamel:(kind==11?cream:(kind==12?gold:(kind==13?red:cream))));
        body*=.53+.67*sheen;
        body+=foil*gleam*.37;
        float along=length(vec2(x-.33,y+.22*x));
        float etch=line(ridge(37.*along+.68*sin(7.*y)+.27*thread),.077);
        float pin=line(ridge(24.*along-.45*sin(6.1*y)),.114);
        vec3 pearl=.5+.5*cos(vec3(0.,2.09,4.18)+31.*along+N.y*4.3);
        if(hero){
            if(abs(cell.z)>=2.){
                body=mix(body,foil,etch*.47);
                body+=.23*pearl*pin+.25*foil*gleam;
            }
            body*=1.+.22*thread+.17*fluff;
        }else body=mix(body,kind==9?red:cream,.28);
    }else if(kind==0){
        float reverse=smoothstep(.37,.59,drive.y);
        vec3 p=mix(f==2.?red:ink,cream,reverse);
        vec3 edge=mix(cream,f==2.?ink:red,reverse);
        float pane=smoothstep(.12,.87,y);
        p=mix(p,blue,.36*pane*(1.-reverse));
        // Woven scales, a pierced eye and an engine-turned rosette. All
        // rulings are in the unbent stock coordinates, not screen space.
        vec2 uv=vec2(x*(3.+y*1.3),y*14.);
        vec2 tile=fract(uv+vec2(.5*floor(uv.y),.0))-.5;
        float scallop=length(tile*vec2(1.,.71)+vec2(0.,.34));
        float net=line(ridge(scallop*6.),.056)*(1.-smoothstep(.36,.61,scallop));
        p=mix(p,edge,.57*net);
        float rad=sin(22.*fan+.34*sin(64.*D));
        float petals=D+.019*rad;
        float pattern=line(petals-.128,.014)+line(petals-.166,.0028)+line(D-.079,.008);
        float leaf=line(ridge(12.*fan/6.28318+.87*sin(28.*D)),.129)*step(D,.125);
        float border=line(y-.917,.004)+line(y-.068,.004)+line(abs(x)-.95,.008)+line(slot-.049,.002);
        float rings=line(ridge(y*29.+.75*x*x),.081)*step(.78,y);
        float hatched=line(ridge((y+.161*abs(x))*47.),.081);
        p=mix(p,edge,.4*leaf+.24*rings+.115*hatched);
        p=mix(p,red,step(.056,abs(D-.13))*step(.946,y)*.83);
        float gilding=clamp(pattern+border+.43*leaf,0.,1.);
        // Reverse has an entirely different block. Red plumes radiate from
        // the hole, cut into contiguous black shafts with hooked tips.
        float spine=length(vec2(.43*x,y-.639));
        float vane=atan(y-.639,.43*x);
        float hook=18.*vane+24.*spine-.84*sin(vane*3.);
        float plume=line(sin(hook),.31)*smoothstep(.063,.114,spine)*(1.-smoothstep(.138,.271,spine));
        p=mix(p,red,.74*plume*reverse);
        gilding*=1.-.71*reverse;
        p=mix(p,ink,reverse*.37*pattern);
        p=mix(p,foil,gilding);
        body=p*sheen*(.93+thread*.29+fluff*.31+.24*dust);
        body+=foil*(gleam*.67+.094*drive.z)*gilding;
        float swipe=exp(-76.*pow(abs(y-.25-.53*drive.z),2.));
        body+=mix(gold,red,reverse)*swipe*drive.z*.76;
        body+=foil*reply.y*(.27+.64*gilding);
        // A bead of enamel pressed up by the note. The opening around
        // the pin catches light on the exact attack, before the hinge moves.
        float gem=length(vec2(x*.32,y-.26));
        body=mix(body,red,.86*line(gem-.069,.01));
        body+=cream*drive.z*(.48+.73*gilding)*exp(-62.*(gem-.08)*(gem-.08));
        body+=cream*reply.y*exp(-120.*(D-.11)*(D-.11));
        body+=mix(vec3(.16,.54,1.),red,reverse)*drive.z*.52*line(y-.938,.028);
    }else if(kind==1||kind==2){
        body=(kind==1?gold:mix(ink,red,.54))*sheen+foil*(gleam+.32*drive.z+.72*reply.y);
    }else if(kind==3){
        body=mix(ink,cream,.17+.41*sheen+.18*fluff+.21*step(.77,abs(x)));
        body+=foil*gleam+vec3(.28,.72,1.)*line(x-.57,.043);
    }else if(kind==4||kind==5){
        float spoke=cos(24.*y+3.7*t),groove=ridge(17.*x);
        body=mix(ink,kind==5?red:gold,.56+.33*spoke)*(.46+.58*sheen);
        body+=cream*(.34*line(groove,.081)+.36*gleam+.16*drive.z+.18*hands.y);
        float hub=act[2].z+act[3].z+act[4].z+act[5].z+act[6].z;
        body+=vec3(1.,.76,.37)*hub*.52;
    }else{
        body=kind==7?cream:red;body+=gold*reply.y;
    }
    color=vec4(body*(.61+.39*darken),1.);
}
