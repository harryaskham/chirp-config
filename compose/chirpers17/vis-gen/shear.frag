#version 330
in vec2 uv;
uniform sampler2D picture,grainMap,river;
uniform vec4 flight,hands,wire,band,key,cue;
out vec4 color;
const vec3 snow=vec3(.984,.944,.82),blue=vec3(.054,.158,.591),dark=vec3(.011,.016,.067),red=vec3(.986,.068,.083),ice=vec3(.14,.762,.957),pink=vec3(1.,.196,.43);
const vec2 aspect=vec2(1.777778,1.);
float sq(float x){return x*x;}
float grain(vec2 p){return textureLod(grainMap,p/1024.,0.).r;}
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float cut(float d){float w=.00032+fwidth(d)*.68;return 1.-smoothstep(-w,w,d);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec4 fetch(vec2 p){
    vec2 at=1.-abs(mod(.5+p/aspect,2.)-1.);
    if(cue.y==5. && uv.y<.418)return texture(river,at);
    return texture(picture,at);
}
vec3 blade(vec2 p,vec3 c,float w){
    float h=clamp((p.x+.637)*.756,.0,1.);
    float y=.022*w*sin(h*3.1415);
    vec2 u=p-vec2(0.,y);
    float width=w*mix(.114,.047,h)*smoothstep(.0,.064,h)*(1.-smoothstep(.72,1.,h));
    float edge=max(abs(u.y)-width,abs(u.x-.027)-.658);
    float notch=min(abs(u.x+.434),abs(u.x+.383));
    edge=max(edge,min(.019-notch,abs(u.y)-.064*w));
    float hole=length(u-vec2(-.507,.0))-.044*w;
    edge=max(edge,-hole);
    float bevel=1.-smoothstep(.0,.014,abs(abs(u.y)-.76*width));
    float polish=fract(1.84*u.x+.71*u.y-.13*flight.y);
    vec3 reflection=fetch(vec2(u.x*1.12,-u.y*3.+.19*wire.w)).rgb;
    vec3 steel=mix(dark,reflection,.44+.43*step(.0,u.y));
    steel=mix(steel,snow,bevel*.57+.21*step(.81,polish));
    steel+=ice*exp(-sq((polish-.71)*25.))*.68;
    steel+=red*cut(abs(hole-.005)-.002);
    c=mix(c,steel,cut(edge));
    c+=snow*cut(abs(edge)-.00093)*.81;
    return c;
}
float pilgrim(vec2 q,float height){
    q/=height;
    float coat=max(abs(q.x+.037*q.y)-.19+.093*q.y,abs(q.y-.48)-.337);
    float hood=length(q-vec2(.004,.864))-.111;
    float boots=max(abs(abs(q.x)-.067)-.04,abs(q.y-.118)-.118);
    float staff=max(abs(q.x-.147-.12*q.y)-.022,abs(q.y-.49)-.49);
    return cut(min(min(coat,hood),min(boots,staff)));
}
vec3 string(vec2 p,vec3 c){
    float h=flight.x;
    float frac=clamp((h-56.)*.125,.0,1.);
    float pitch=(key.x-64.)*.0042;
    float a=wire.w*.058+sin(17.*h)*.006;
    float y=p.y-.081*cos(p.x*2.7)+.06-pitch;
    float node=sin(15.76*p.x+flight.y*.66);
    float wave=node*a*(1.-smoothstep(.0,.71,abs(p.x)));
    vec3 ink=cue.x==1.?snow:dark;
    float d=abs(y-wave);
    c=mix(c,ink,cut(d-.00146));
    c=mix(c,red,cut(abs(y+.36*wave-.005)-.00071));
    float drop=smoothstep(.35,.74,frac);
    for(int i=0;i<2;i++){
        float s=i==0?1.:-1.;
        vec2 q=vec2(p.x+.26-.52*frac+.043*s,y-wave-s*drop*.36);
        float scale=i==0?.054:.039;
        c=mix(c,ink,pilgrim(rot(drop*s*1.6)*q,scale));
        c=mix(c,red,cut(abs(length(q)-.053-.023*wire.x)-.00083)*.48*wire.x);
    }
    for(int j=0;j<7;j++){
        float x=p.x+.618-.21*float(j);
        float phase=mod(floor(h*4.),7.);
        float t=(1.-step(.1,abs(phase-float(j))))*hands.y;
        float length=.027+.17*t;
        float needle=max(abs(x)-.001,abs(y+.5*length)-.5*length);
        c=mix(c,ink,cut(needle));
        float weight=abs(x)+.43*abs(y+length)-.006-.023*t;
        c=mix(c,red,cut(weight));
    }
    return c;
}
void main(){
    vec2 p=(uv-.5)*aspect;
    float bar=flight.x;
    float drift=flight.y;
    float t=cue.z;
    int frame=int(cue.y);
    vec2 q=p;
    float grit=grain(gl_FragCoord.xy+floor(bar*32.));
    float fleck=grain(p*317.+floor(bar*8.));
    vec2 cutP=rot(.087-.32*sin(.43*bar)-.061*wire.w)*p;
    float seam=cutP.y+.003*(fleck-.5);
    if(frame==1){
        float side=sign(p.x+.24*p.y);
        q.x=abs(p.x+.24*p.y)-.431;
        q.y*=side;
        q.y+=side*.052*wire.w;
    }
    if(frame==2){
        q=rot(.021*wire.x)*p;
        if(abs(p.x)>.342){q.x=(abs(p.x)-.54)*1.63;q.y=-p.y*.94;}
    }
    if(frame==3){
        float page=step(.0,seam)*2.-1.;
        q.x+=page*(.1+.16*hands.z-.11*hands.w);
        q.y+=page*(.037+.028*key.w);
    }
    if(frame==5){
        q.y=abs(p.y+.082)-.214;
        if(p.y<-.082){q.x+=.017*sin(p.y*129.+8.*drift)+.16*hands.y;
            q.y+=.11*wire.w-.053;}
    }
    if(frame==6){
        float slip=hands.y*sign(seam)*.16;
        q=rot(.11*sin(6.28*t))*p+vec2(slip,.0);
    }
    float facet=0.;
    vec3 fracture=vec3(0.);
    vec2 splitLight=vec2(0.);
    if(cue.x==4.){
        // Triangular mirrored ice. Split the image along actual facet boundaries, not pixel blocks.
        vec2 iceUV=vec2(q.x+q.y*.43,q.y)*5.2+vec2(.09*drift,.72*t);
        vec2 cell=floor(iceUV),r=fract(iceUV);
        float upper=step(r.x,r.y);
        vec2 id=cell+vec2(0.,upper*1.7);
        float tilt=hash(id)-.5;
        float line=min(abs(r.x-r.y),min(min(r.x,1.-r.x),min(r.y,1.-r.y)));
        facet=cut(line-.006);
        float ice=smoothstep(.05,.64,length(q))*(.16+.16*key.w+.09*hands.x);
        vec2 normal=vec2(tilt,hash(id+9.)-.5);
        q+=ice*normal;
        // Raking light along only the leading bevel; chip out the silver backing.
        float rake=dot(normal,vec2(.79,.61));
        float graze=exp(-sq(10.*(rake-.21+.41*wire.w)));
        float silver=exp(-line*34.)*(.36+.64*grain(q*277.));
        splitLight=normal*(.0025+.009*wire.x+.012*silver);
        fracture=silver*mix(vec3(.22,.58,.69),snow,graze)*(.26+.64*graze);
        fracture+=snow*graze*(.07+.31*hands.y)*exp(-line*6.);
    }
    vec4 art=fetch(q);
    vec3 c=art.rgb;
    if(cue.x==4.){
        c.r=mix(c.r,fetch(q+splitLight).r,.53);
        c.b=mix(c.b,fetch(q-splitLight).b,.48);
        c+=fracture;
    }
    float mask=art.a;
    // The bird casts a hard shadow onto a lower sheet. Slight red misregistration follows the two hands.
    vec2 offset=vec2(.016+.013*hands.z,.022-.016*hands.w);
    float shadow=fetch(q+offset).a;
    c=mix(c,dark,shadow*.46*(1.-mask));
    c.r=mix(c.r,fetch(q+offset*.24).r,.27*hands.z);
    c.b=mix(c.b,fetch(q-offset*.24).b,.45*hands.w);
    if(frame==1)c=mix(c,snow,cut(abs(p.x+.24*p.y)-.0041));
    if(frame==2){
        c*=1.-.38*step(.342,abs(p.x));
        c=mix(c,dark,cut(abs(abs(p.x)-.342)-.011));
    }
    if(frame==3){
        c=mix(c,red,cut(abs(seam)-.013));
        c=mix(c,snow,cut(abs(seam-.013)-.0029));
    }
    if(frame==4)c=string(p,c);
    if(frame==3 && bar>=40.){
        // Chips of the lost side move up on one side of the seam, down on the other.
        vec2 split=vec2(cutP.x,abs(seam))*vec2(13.,7.)+vec2(.0,-drift*.72);
        float id=hash(floor(split));
        vec2 shard=rot(id*6.28+cue.z*2.)*(fract(split)-.5);
        float chip=cut(max(abs(shard.x)+shard.y*.26-.13,abs(shard.y)-.36));
        c=mix(c,fetch(vec2(-p.x+id*.21,p.y-.16)).rgb,chip*.86*step(.79,id));
    }
    if(frame==5&&p.y<-.082)c=mix(blue*.57,c*vec3(.67,.93,1.),.67);
    if(frame==5)c+=ice*cut(abs(p.y+.082)-.0012);
    if((bar>=48. && bar<54.)){
        vec2 slit=rot(.086)*p;
        vec3 silver=blade(slit,c,.36);
        c=mix(silver,c,art.a*.77);
    }
    if(frame==6||bar<1.){
        vec2 b=bar<1.?rot(.086)*p:cutP;
        c=blade(b,c,bar<1.?.15+.85*smoothstep(.0,.68,t):1.-.3*wire.w);
    }
    c+=ice*facet*.33;
    // A cutting frees a handful of chips. A full broadside only on the low three-note fall.
    if(frame!=4){
        for(int j=0;j<5;j++){
            float k=float(j+1);
            vec2 a=rot(.01*k+.161*sin(.43*k))*p;
            vec2 l=a*vec2(5.+3.*k,11.+7.*k)+vec2((drift*1.38)*k,-drift*.46*k);
            vec2 f=fract(l)-.5;
            float id=hash(floor(l)+k*1.61);
            float distance=abs(f.x)*.23+abs(f.y+.19*f.x);
            float flake=cut(distance-(.016+.119*hands.y+.154*key.z));
            c=mix(c,id>.972?red:snow,flake*step(.963-.16*key.z,id)*.86);
        }
    }
    c=pow(max(c,vec3(.0)),vec3(.93));
    c+=(grit-.5)*.039+(fleck-.5)*.027;
    float scope=frame==0?.375:(frame==2?.486:(frame==4?.342:.43));
    float gate=abs(p.y)-scope;
    if(bar>83.)gate+=.46*smoothstep(83.31,83.98,bar);
    color=vec4(mix(dark*.23,c,cut(gate)),1.);
}
