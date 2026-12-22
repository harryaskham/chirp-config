#version 330
in vec3 p,n,q;
flat in int metal,group;
uniform vec3 eye;
uniform vec4 beat,kit,peal,trade,audio,cue;
uniform sampler2D grainMap;
uniform sampler2DShadow shadowMap;
float shade(vec3 s){
    vec2 uv=(s.xz+vec2(.603,.551)*s.y)/18.+.5;
    if(max(abs(uv.x-.5),abs(uv.y-.5))>.496) return .63;
    float v=0.;
    for(int i=0;i<9;i++){
        float a=2.4*float(i);
        v+=texture(shadowMap,vec3(uv+vec2(cos(a),sin(a))*(.00021+.000121*float(i)),.5-s.y/32.-.00095));
    }
    return v/9.;
}
out vec4 color;
const float PI=3.14159265;
const vec3 ember=vec3(1.,.169,.012),fire=vec3(1.,.42,.079),jade=vec3(.079,.335,.319),milk=vec3(1.,.866,.62),cold=vec3(.325,.643,.76);
float sq(float x){return x*x;}
float noise(vec2 a){return textureLod(grainMap,a/1024.,.0).r;}
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float turbulence(vec2 a){
    float v=0.,w=.54;
    for(int i=0;i<5;i++){v+=noise(a)*w;a=mat2(1.73,1.2,-1.2,1.73)*a+17.;w*=.51;}
    return v;
}
float line(float x,float w){float aa=max(.0007,.65*fwidth(x));return 1.-smoothstep(w-aa,w+aa,abs(x));}
float ray(float x,float span){return exp(-sq(x/span));}
// The bell's decoration is not a repeating image. Circumferential channels, guilloche,
// barbed leaves, small stars and pointed arches share the same continuous meridian.
vec3 frieze(float angle,float y){
    float s=angle/(2.*PI);
    float z=fract(s*24.+.5)-.5;
    float a=s*24.*2.*PI;
    float fillet=line(y-.84,.006)+line(y-.79,.004)+line(y-1.23,.009)+line(y-1.741,.006)+line(y-2.886,.009);
    float braid=line(y-.697+.056*sin(2.*a),.008)+line(y-.697-.056*sin(2.*a),.008);
    braid+=line(y-1.504+.171*cos(a),.012)+line(y-1.504-.171*cos(a),.012);
    float rivet=length(vec2(z*.51,(y-1.506)));
    float arch=max(abs(z)-.414,abs(z)*.47+y-2.791+.57*z*z);
    float peak=(line(arch,.021)+line(arch+.074,.012))*smoothstep(1.94,2.03,y);
    vec2 rose=vec2(z*.345,y-2.29);
    float petal=length(rose)-.068-.036*sin(atan(rose.y,rose.x)*6.);
    float bud=line(petal,.008)+line(length(rose)-.033,.008);
    float stem=line(z,.026)*line(y-2.109,.115);
    float bird=line(abs(z)*.48+abs(y-2.1)-.094,.014);
    float fringe=line(y-2.844-.024*cos(a*5.),.007);
    return vec3(clamp(fillet+braid+peak+fringe+line(rivet-.037,.012),0.,1.),clamp(bud+stem+bird,0.,1.),1.-smoothstep(.018,.028,rivet));
}
vec3 brassSky(vec3 r,vec3 pos,float rough){
    float gamma=atan(r.z,r.x);
    float slat=.35+.65*smoothstep(.24,.79,cos(17.*gamma+.62*pos.y));
    float upper=ray(r.y-.48,.13+rough*.18)*slat;
    float dark=ray(r.x+.54,.026+.071*rough)*smoothstep(-.23,.36,r.y);
    float white=ray(r.z-.41,.024+.09*rough)*smoothstep(.83,.95,r.x+.61*r.y);
    float bar=ray(r.y+.615+.074*sin(gamma*8.+beat.y),.034+.045*rough);
    float furnace=ray(r.y+.62,.33)*(.2+.8*slat);
    return cold*(upper*1.61+dark*6.52)+milk*(white*5.61+.052)+fire*bar*(3.1+peal.x*3.1)+ember*furnace*(1.31+kit.x);
}
void main(){
    vec3 toEye=eye-p;
    float dist=length(toEye);
    vec3 v=toEye/dist;
    if(cue.x==4. && group==1 && dot(normalize(eye.xz),p.xz)>.43 && q.y>1.13 && q.y<3.)discard;
    vec3 N=normalize(n);
    if(dot(N,v)<0.)N=-N;
    float radius=length(q.xz);
    float az=atan(q.z,q.x);
    vec2 st=vec2(az*1.49,q.y);
    vec2 surface=group==1?st:vec2(q.x-.81*q.z,q.y-.37*q.z);
    float scale=turbulence(surface*vec2(3.61,1.77));
    float dent=noise(surface*46.);
    float file=texture(grainMap,surface*vec2(.057,.64)).r;
    float rough=clamp(.173+.51*scale+.201*file,.0,1.);
    float weather=smoothstep(.52,.81,scale+.19*dent);
    float seam=sin(q.y*246.+2.1*scale+.51*cos(11.*az));
    vec3 filigree=frieze(az,q.y)*float(group==1 && metal==0);
    float gold=max(float(metal==1),filigree.x);
    vec3 plate=mix(vec3(.341,.149,.049),vec3(.032,.092,.081),weather);
    plate=mix(plate,vec3(.89,.54,.162),gold);
    plate=mix(plate,jade,filigree.y);
    if(metal==2||metal==9)plate=vec3(.024,.031,.035);
    if(metal==3)plate=jade;
    if(metal==6)plate=vec3(.097,.115,.111);
    if(metal==7)plate=vec3(.114,.154,.164)*(.43+scale);
    if(metal==8)plate=mix(jade,vec3(.49,.252,.068),weather);
    if(cue.y==2. && metal==0)plate=mix(vec3(.841,.76,.594),vec3(.921,.74,.274),filigree.x);
    // Perturb the local normals along the scratch and the rolled edge of the gilding.
    vec3 t=normalize(vec3(-q.z,.001,q.x));
    float relief=filigree.x+filigree.y;
    vec3 emboss=dFdx(relief)*normalize(dFdx(p)+vec3(.000001))+dFdy(relief)*normalize(dFdy(p)+vec3(.000001));
    N=normalize(N+cross(N,t)*(.044*seam+.12*(file-.5))+.061*t*(dent-.5)-.23*emboss);
    float rim=pow(clamp(1.-dot(v,N),0.,1.),3.8);
    vec3 R=reflect(-v,N);
    float sun=max(.0,dot(N,normalize(vec3(-.47,.78,-.43))));
    float fill=max(.0,dot(N,normalize(vec3(.82,.38,.64))));
    vec3 torch=normalize(vec3(0.,-1.8,.0)-p);
    float foot=max(.0,dot(torch,N));
    float mask=.36+.64*smoothstep(.1,.9,cos(az*9.+p.y*.47+beat.y*.18));
    vec3 lit=plate*(cold*(sun*.86+.074)+milk*fill*.52+fire*foot*(.57+.64*kit.x));
    lit+=brassSky(R,p,rough)*(.031+plate*.43+rim*.37)*(.56+.71*gold+dent*.3);
    float lift=ray(radius-2.51,.52)*ray(q.y-.26,.58);
    lit+=fire*lift*(.062+peal.x*.45)*(.27+plate);
    float shadow=shade(p+N*.008);
    lit*=(.34+.66*mask)*(.41+.72*shadow);
    lit+=cold*pow(max(.0,N.y),3.)*rim*.27;
    float west=ray(length(p-vec3(-2.37,.32,0.)),.68)*kit.z;
    float east=ray(length(p-vec3(2.37,.32,0.)),.68)*kit.w;
    lit+=fire*(west+east)*(.79+1.37*dent);
    if(group==1 && metal==0){
        float heat=cue.x==1.?1.:.082;
        float flowing=turbulence(surface*vec2(8.,3.4)+vec2(0.,beat.x*2.3));
        float crack=ray(flowing-.61+.066*sin(az*6.),.023);
        float band=ray(q.y-(.23+.46*kit.x+.87*peal.x),.48);
        lit+=ember*heat*(.146+.66*band)*(crack*1.47+pow(max(.0,flowing),3.)*2.64);
        lit+=fire*(filigree.z*3.+filigree.y*.63)*(.12+peal.y+peal.z*.5);
        if(cue.x==4.)lit+=ember*exp(-abs(dot(normalize(eye.xz),p.xz)-.24-.13*kit.x)*41.)*5.;
    }
    if(cue.x==5.&&group==1)lit+=ember*ray(q.y-.24,.62)*(.29+peal.y)*(.38+.62*scale);
    if(metal==4 || metal==5)lit=(metal==4?cold:fire)*(.88+peal.z*1.77+peal.w*2.95);
    if(metal==7){
        vec2 windows=vec2((q.x+q.z*.61)*17.,q.y*8.4);
        vec2 w=fract(windows)-.5;
        float gate=max(abs(w.x)-.18,max(abs(w.y)-.29,length(vec2(w.x,max(.0,w.y-.14)))-.18));
        float pane=1.-smoothstep(.0,.062,gate);
        float street=hash(floor(windows)+floor(q.xz*4.));
        float district=az+trade.w*.63;
        float call=peal.y*ray(sin(district),.56)+trade.y*ray(cos(district),.56)+trade.z*ray(sin(district+1.),.72);
        lit+=fire*pane*step(.72-call*.48,street)*(.58+call*5.31+peal.w*1.59);
        lit*=.52+.48*smoothstep(.0,.48,q.y);
    }
    if(metal==12){
        float h=6.11-q.y;
        float az=atan(q.x,q.z);
        float t=.72*h-beat.x*6.;
        float flow=turbulence(vec2(az*133.,t));
        float lump=smoothstep(.18,.77,flow);
        lit=mix(ember*.26,fire*3.47,lump)*(.26+.74*rim)+ember*(.49+.94*trade.x);
        lit+=milk*pow(lump,5.)*(.98+.81*peal.z);
    }
    if(metal==8)lit+=milk*pow(max(0.,cos(az*116.)),22.)*.19;
    if(metal==11){
        float molten=turbulence(q.xz*2.5+vec2(0.,beat.x*1.77));
        lit=fire*(.13+peal.x)*smoothstep(.23,.78,molten)*2.94+ember*ray(molten-.5,.042);
    }
    float mist=1.-exp(-.0022*sq(dist));
    vec3 haze=mix(vec3(.013,.031,.047),vec3(.22,.088,.031),1.-smoothstep(-4.,3.,p.y));
    if(cue.y==2.)haze=mix(cold,milk,.48)*.23;
    if(cue.x==3.)haze*=.24;
    lit=mix(lit,haze,mist*.77);
    if(cue.x==3.){
        float prism=.51+.49*cos(az*7.+trade.w);
        lit+=cold*(.16+.47*peal.x)*rim*(.21+.73*prism);
        lit+=jade*max(.0,-N.y)*.31;
        if(group==9)lit=mix(lit,fire*(.77+kit.y),.14);
        if(group>=12)lit=vec3(.0021,.005,.013)+.17*jade*rim+.004*lit+float(metal==1)*fire*.4;
    }
    if(cue.x==5.){
        float gate=smoothstep(96.,99.8,beat.x);
        if(group==1)lit+=ember*(.061+gate*.71)*ray(q.y-1.35,1.14)*ray(fract(az*3.502+.5)-.5,.031);
        if(group==11)lit+=milk*gate*1.88;
    }
    color=vec4(lit,dist);
}
