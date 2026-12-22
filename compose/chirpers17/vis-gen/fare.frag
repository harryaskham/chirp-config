#version 330
// Double print: engraved pasteboard against the fast-moving carriage. All
// perforations, including the missing passenger, expose the original negative.
in vec2 uv;
layout(location=0) out vec4 color;
uniform sampler2D stage,passenger,stock;
uniform vec4 registers,strike,score;
const float pi=3.14159265;
float grain(vec2 p){return textureLod(stock,p/512.,0.).r;}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float solid(float d){float w=max(.0008,fwidth(d)*.64);return 1.-smoothstep(-w,w,d);}
float line(float d,float width){return solid(abs(d)-width);}
float box(vec2 p,vec2 h){vec2 q=abs(p)-h;return min(max(q.x,q.y),0.)+length(max(q,0.));}
float profile(vec2 pos){
    vec2 st=pos/vec2(.294)+vec2(190./256.,.476);
    return textureLod(passenger,clamp(st,vec2(.51,.0),vec2(.99,.999)),.91).a*step(.5,st.x)*step(st.x,1.)*step(.0,st.y)*step(st.y,1.);
}
vec3 ink=vec3(.009,.016,.02), teal=vec3(.012,.146,.169), scarlet=vec3(.86,.059,.008), cream=vec3(.83,.64,.36), foil=vec3(1.,.54,.127);
// Three concentric engraved dies, a ninth-turn rosette and a lathe-cut
// counterfoil. Off-centre ellipses interlace as the stock leaves the iris.
vec3 watermark(vec2 q,vec3 paper,float sun){
    float r=length(q),a=atan(q.y,q.x);
    float fold=cos(9.*a),pitch=.154+.016*fold;
    float corona=pow(abs(sin(41.*a+r*11.)),8.);
    float dent=solid(.167-r)*solid(r-.19)*corona;
    float orbit=line(r-pitch,.0016)+line(r-.144+.013*fold,.0013);
    float rays=.51+.46*cos(21.*a+r*18.);
    vec3 seal=mix(ink,teal,.57+.39*rays);
    seal+=paper*(.22+.58*rays)*smoothstep(.017,.155,r);
    float shadow=length(q-vec2(-.011,.018));
    seal=mix(seal,ink+.007,solid(shadow-.071));
    seal+=foil*(.47*line(abs(shadow-.073),.0015)+.35*line(r-.123,.0014));
    seal+=paper*.21*line(abs(q.y)-.048,.0011);
    // A void in the printing plate; only the last of the dark passengers turns.
    vec2 body=q-vec2(.004,-.008);
    float gold=profile(body*vec2(1.,.81));
    seal=mix(seal,cream*.93+foil*.21,gold);
    seal+=sun*foil*.18*line(r-.16,.009);
    vec3 edge=mix(paper,teal,.57*dent);
    edge=mix(edge,seal,solid(r-.171));
    edge=mix(edge,teal,line(r-.188,.0025));
    edge+=cream*orbit*.49+foil*.63*line(r-.18,.0017);
    return edge;
}
vec3 roller(vec3 c,vec2 p,float theta,float close,float side){
    float r=length(p),a=atan(p.y,p.x)+theta;
    float teeth=cos(32.*a);
    float rim=.241+.012*smoothstep(-.35,.45,teeth);
    float tooth=solid(r-rim);
    float shaft=cos(8.*a);
    vec3 steel=mix(ink,teal,.23+.2*shaft);
    float flash=pow(max(.0,cos(a-theta+.91*side)),12.);
    steel+=foil*(.084+.41*flash)*(.4+.6*grain(vec2(r*381.,a*3.)));
    steel=mix(steel,ink,.86*solid(.47-shaft)*solid(.186-r)*solid(r-.079));
    steel+=cream*(.33*line(r-.204,.003)+.17*line(r-.216,.0012)+.29*line(r-.066,.003));
    steel+=foil*(.16+.61*flash)*solid(.023-rim+r)*tooth;
    steel=mix(steel,scarlet,solid(r-.034));
    steel+=cream*line(r-.026,.002)+foil*close*line(r-.19,.008);
    c=mix(c,ink,.67*solid(r-rim-.008));
    return mix(c,steel,tooth);
}
void main(){
    vec2 xy=(uv-.5)*vec2(1.777778,1.);
    vec3 rail=textureLod(stage,uv,0.).rgb;
    float call=registers.x,shift=registers.z,count=registers.w,part=strike.w;
    float q=score.x-96.;
    float yaw=q<2.?.41-.131*call+.019*registers.y:.029*registers.y;
    float zoom=q<2.?1.37-.057*call:1.09-.117*smoothstep(2.,3.,q)-.071*part;
    vec2 p=turn(yaw)*xy*zoom;
    p.y+=.008*strike.z+.005*score.z;
    float advance=.166*shift;
    // The roll pays out on the whistle; the return stroke ratchets it left.
    vec2 t=p-vec2(.302+.209*(3.-call)-advance,0.);
    vec3 c=rail*.29+ink;
    vec2 sheet=t+vec2(.018,0.);
    float edge=box(sheet,vec2(.883,.238))-.013;
    float serr=length(vec2(mod(sheet.x+.015,.03)-.015,abs(sheet.y)-.253))-.008;
    edge=max(edge,-serr);
    float border=box(sheet,vec2(.837,.211));
    float stripe=sin(34.*t.x+7.*sin(23.*t.y+.9*sin(64.*t.x)));
    float wave=t.y-.038*stripe;
    float lace=line(sin(wave*233.),.17)*line(t.y,.196);
    float pulp=grain(t*vec2(478.,1556.));
    vec3 paper=mix(cream,vec3(.94,.845,.616),.33+.43*pulp);
    paper*=1.-.28*lace;
    paper=mix(paper,teal,.91*(line(border,.004)+line(border+.013,.0013)));
    paper=mix(paper,scarlet,line(abs(t.x+.237)-.047,.008));
    vec2 coin=t+vec2(.502,0.);
    float sun=smoothstep(.0,.98,cos(t.x*18.+t.y*4.+q*3.2));
    float scroll=abs(t.y)-.142;
    float oval=cos(t.x*46.)*.011;
    float braid=line(abs(scroll+.022*stripe)-.01,.0017)+line(scroll-oval,.0015);
    float clip=solid(border+.023)*step(.117,abs(t.y));
    paper=mix(paper,teal,.59*min(1.,braid)*clip);
    paper=watermark(coin,paper,sun);
    float railmark=mod(t.y+.003,.018)-.009;
    paper=mix(paper,teal,line(abs(t.x+.237)-.027,.002));
    paper=mix(paper,ink,line(abs(t.x+.237)-.008,.003)*line(railmark,.0037));
    paper+=foil*.23*line(abs(t.x+.237)-.036,.004);
    // Five arched apertures. Relief opens the fifth from inside as Flyback drops.
    float voids=0.,shade=0.,scraps=0.,shadow=0.;
    for(int i=0;i<5;i++){
        float j=float(i);vec2 b=t-vec2(j*.166,0.);
        float arch=max(-.134-b.y,length(vec2(b.x,max(.0,b.y-.078)))-.058);
        float pressure=smoothstep(.0,1.,count-j);
        float cut=solid(arch);
        float turn=i==4?1.-2.*smoothstep(2.,3.,call):1.;
        float body=profile(vec2(b.x*sign(turn)/max(.033,abs(turn)),b.y+.004));
        float edgeway=line(arch-.008,.0026)+.53*line(arch-.017,.001);
        paper=mix(paper,teal,min(1.,edgeway+.27*cut));
        float strut=line(b.y-.064,.0025)*cut+line(b.x,.0017)*step(.064,b.y)*cut;
        paper=mix(paper,teal,.51*min(1.,strut));
        paper=mix(paper,ink,body*.91*(1.-pressure));
        // Ink stays on the die. The cut paper figures hang in the holes
        // until the next advance draws the stock out from under them.
        // Four fall; the fifth hangs from the upper jaw on the opposed bend.
        float release=smoothstep(.0,.84,shift-j);
        vec2 chip=b+vec2(.016*release,.29*release*release);
        if(i==4)chip=vec2(-b.x,b.y-.053*part);
        float openArea=pressure*cut;
        shadow=max(shadow,openArea*profile(chip-vec2(.008,-.014)));
        scraps=max(scraps,openArea*profile(chip));
        voids=max(voids,openArea);
        shade=max(shade,pressure*solid(arch-.005));
    }
    paper+=foil*sun*.18*line(border+.027,.002);
    float rim=length(vec2(mod(t.x+.015,.03)-.015,abs(t.y)-.25));
    paper*=.94+.097*smoothstep(.0,.024,rim);
    c=mix(c,ink,.63*solid(edge-.023));
    c=mix(c,paper*mix(1.,.38,shade),solid(edge));
    c=mix(c,rail*.67+teal*.46,voids);
    c=mix(c,ink,shadow*.83);
    c=mix(c,cream*(.91+.17*pulp)+foil*.19,scraps);
    float split=.178*part;
    for(int i=0;i<2;i++){
        float side=i==0?1.:-1.;float jaw=i==0?strike.x:strike.y;
        vec2 pin=p-vec2(.302,side*(.484+.066*(3.-call)-.094*jaw+split));
        vec2 foot=pin+vec2(0.,.266*side);
        float shoe=box(foot,vec2(.057,.089));
        c=mix(c,ink,solid(shoe-.006));
        c=mix(c,mix(teal,foil,.39+.34*cos(foot.x*90.)),solid(shoe));
        c+=scarlet*line(shoe+.008,.003)*(.17+.71*jaw);
        float socket=box(foot,vec2(.04,.073));
        c=mix(c,ink,.81*solid(socket));
        vec2 spring=vec2(abs(foot.x)-.023,foot.y);
        float helical=line(mod(spring.y+spring.x*.42,.014)-.007,.0035);
        c+=solid(socket)*helical*line(spring.x,.012)*cream*.63;
        c+=solid(socket)*foil*line(foot.x,.004)*(.25+.4*jaw);
        float cap=box(foot+vec2(0.,.064*side),vec2(.071,.017));
        c=mix(c,ink,solid(cap-.003));
        c=mix(c,teal*1.3,solid(cap));
        c+=foil*(.64+.58*jaw)*line(cap+.006,.002);
        c=roller(c,pin,side*(call*.3927+.19635*shift+.021*strike.z),jaw,side);
    }
    color=vec4(c,1.);
}
