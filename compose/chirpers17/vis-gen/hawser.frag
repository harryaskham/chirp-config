#version 330
uniform mat3 sun;
uniform vec3 eye;
uniform bool depthOnly;
uniform sampler2D shadow,scratches;
uniform vec4 clockwork[4];
in vec3 P,N,local,lightSpace;
flat in vec3 id;
out vec4 color;
float line(float x,float w){float q=x/w;return 1./(1.+q*q);}
float grain(vec2 p){return texture(scratches,p/512.).r;}
float penumbra(float nl){
    vec3 uv=.5+.5*lightSpace;
    float d=uv.z-.00079-.00077*(1.-nl);
    float s=0.;
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
        s+=smoothstep(-.00044,.00044,texture(shadow,uv.xy+vec2(i,j)*.00082).r-d);
    }
    return s/9.;
}
void main(){
    if(depthOnly){color=vec4(0.);return;}
    vec4 drive=clockwork[0],feed=clockwork[1],strain=clockwork[2],tool=clockwork[3];
    float t=drive.x,m=drive.y,hit=drive.z,ring=drive.w;
    int part=int(id.y),alloy=int(id.x);
    bool rope=part>=6;
    float side=P.x<0.?feed.x:feed.y;
    vec3 amber=mix(vec3(1.,.17,.019),vec3(1.,.37,.039),m);
    vec3 blue=mix(vec3(.13,.69,.95),vec3(.097,.42,.64),m);
    vec3 V=normalize(eye-P),n=normalize(N);
    if(dot(V,n)<0.) n=-n;
    vec3 L=vec3(sun[0].z,sun[1].z,sun[2].z);
    float shade=penumbra(max(0.,dot(n,L)));
    vec2 patchUV=local.xy+local.z*vec2(.53,-.34);
    vec2 marks=rope?vec2(local.x,atan(local.y,local.z)*.091):vec2(length(local.xy),local.z+.32*atan(local.y,local.x));
    float mill=grain(marks*vec2(968.,25.)+id.z*451.);
    float patina=grain(21.*patchUV)+.51*grain(97.*patchUV)+.26*grain(patchUV*312.);
    float oxide=smoothstep(.96,1.26,patina+.19*mill);
    float turning=sin(503.*marks.x+6.*patina)*.5+.5;
    float scratch=smoothstep(.74,.97,mill)*(.4+.6*turning);
    vec3 flatN=normalize(cross(dFdx(P),dFdy(P)));
    if(dot(n,flatN)<0.)flatN=-flatN;
    n=normalize(mix(n,flatN,.049+.13*oxide)+(mill-.5)*vec3(.046,.073,.012));
    vec3 R=reflect(-V,n);
    float fres=.044+.956*pow(max(0.,1.-dot(V,n)),4.);
    float glint=.19+.41*mill+.123*turning;
    vec3 base=vec3(.106,.124,.127);
    if(alloy==1)base=vec3(.47,.417,.267);
    if(alloy==2)base=vec3(.321,.062,.017);
    if(alloy==3)base=vec3(.42,.53,.62);
    if(alloy==4)base=vec3(.79,.702,.47);
    if(alloy==5)base=vec3(.101,.008,.003);
    base=mix(base,vec3(.142,.043,.015),oxide*(alloy==4?.23:.61));
    if(rope)base*=vec3(.97,1.11,1.27);
    float key=max(0.,dot(n,L));
    float lamp=line(R.x+.51-.074*sin(t*2.),.106)*smoothstep(-.45,.99,R.y);
    float strip=line(R.y-.28,.061)+.39*line(R.y-.43,.024);
    float rim=line(R.x-.79,.061)*(.61+.34*sin(R.z*7.));
    float rough=.36*oxide+.3*scratch;
    vec3 studio=blue*(.123+.47*max(0.,R.y)+.28*strip+rim*(3.4+.86*hit));
    studio+=vec3(.82,.97,1.)*(3.1*lamp+1.27*strip*shade);
    studio+=amber*(line(R.x+.869,.047)*2.7+line(R.y+.54,.16)*(.41+1.46*side));
    vec3 body=base*((.048+(.13+key)*shade)*(.46+.54*glint));
    body+=studio*mix(base,vec3(1.),.38+.61*fres)*(.161+.76*glint)*(.32+.68*shade)*(1.-rough);
    body+=blue*fres*(.35+.54*id.z);
    if(alloy==4){
        // Radial glaze over an opaque fired core, dark in the throat.
        float glaze=pow(max(0.,dot(V,reflect(-L,n))),68.);
        float check=abs(sin(11.*marks.y+.77*patina+3.4*marks.x));
        body=mix(body,base*(.087+.91*shade*key),.58)+glaze*2.18;
        body*=.71+.29*smoothstep(.014,.044,check);
        body+=amber*side*.142*(1.-key);
    }
    // Let the shoulders fall black. Blue specular survives on worn edges;
    // at the die the iron turns to bronze but the oil stays nearly black.
    body*=mix(vec3(.47,.61,.71),vec3(.39,.344,.297),m);
    body+=vec3(.17,.43,.71)*pow(fres,2.)*(.27+.51*shade);
    float die=exp(-3.9*dot(P.xy,P.xy));
    float gap=strain.x;
    vec3 heat=mix(amber,vec3(1.,.68,.24),min(1.,hit*.41+strain.y*.21));
    vec3 flash=mix(heat,blue,.5+.5*sign(feed.z)*.81);
    if(rope){
        float head=1.-smoothstep(0.,.69,abs(local.x));
        float band=line(abs(local.x)-.18-.19*sin(feed.w*2.+t),.041);
        float knot=head*(.51*gap+.51*strain.y+hit*2.6);
        float filament=pow(.5+.5*cos(47.*id.z+local.x*3.31-feed.w*6.7),5.);
        body+=amber*(.071+.61*side)*(.07+filament);
        body+=flash*knot*(.52+.84*glint)+heat*band*(.51+strain.y)*(.25+glint);
        body+=m*heat*(.21+strain.y)*(.08+1.09*filament+.11*side);
        float chase=fract(.58*P.x-feed.w*.48+.4);
        body+=m*heat*line(chase-.5,.053)*(.34+strain.y+strain.z);
        body*=.86+.14*sin(201.*marks.x+3.*patina);
        body+=blue*strain.w*head*4.;
    }else{
        vec3 centre=normalize(vec3(.0,0.,.18)-P);
        body+=heat*(.091+hit+.52*strain.y)*max(.0,dot(n,centre))*die*2.17;
        if(part==1||part==2)body+=amber*side*(.56*line(abs(local.y)-.596,.047)+.08*glint);
        if(alloy==5)body+=heat*(.25+side*.91+hit*1.21+strain.z*.46);
        if(part==3||part==4){
            float rev=atan(local.y,local.x);
            float chase=pow(.5+.5*cos(rev*3.+feed.w*.7),12.);
            body+=heat*line(length(local.xy)-1.093,.023)*(chase+.11)*(.91+strain.y+hit);
            body+=heat*(.56*die+.014)*glint*(.91+hit*2.01+strain.z);
        }
    }
    // Three different colours survive briefly in the strands after an impact.
    body+=(tool.x*blue+tool.y*amber+tool.z*vec3(.95,.81,.59))*die*(.23+glint)*.78;
    color=vec4(body,1.);
}
