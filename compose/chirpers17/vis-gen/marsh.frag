#version 330
in vec2 uv;
uniform vec4 clock,kit,band,calls,cut;
uniform vec3 eye;
uniform mat3 camera;
uniform float lens;
uniform sampler2D scaleMap;
uniform sampler2DShadow depthMap;
uniform vec2 centres[3];
out vec4 color;
const vec3 rust=vec3(.98,.057,.018),milk=vec3(1.,.824,.591),ice=vec3(.32,.54,.72);
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float sq(float v){return v*v;}
float grain(vec2 p){return textureLod(scaleMap,p/1024.,0.).r;}
float mist(vec2 p){float a=0.,w=.56;for(int j=0;j<5;j++){a+=grain(p)*w;p=mat2(1.63,1.28,-1.28,1.63)*p;w*=.5;}return a;}
float pine(vec2 p,float seed,float layer){
    float i=floor(p.x);
    float r=hash(vec2(i,seed));
    float x=fract(p.x)-(.2+.6*r)+.027*p.y*(r-.45)+.008*sin(p.y*3.+r*25.);
    float taper=.05/(1.+.06*abs(p.y));
    float stem=abs(x)-taper*(.26+1.62*r);
    float h=p.y-1.4-r*5.;
    float bark=grain(p*vec2(69.,2.5));
    float left=abs(h-abs(x)*(.6+r*2.1)+.018*sin(x*32.))-.026;
    float right=abs(h-.81-abs(x)*1.82)-.012;
    stem=min(stem,max(min(left,right),abs(x)-.43));
    return (1.-smoothstep(-.003,.008+.004*layer,stem))*(.77+.22*bark);
}
float pilgrim(vec2 p,float stride){
    float head=length(p-vec2(.033,.926))-.082;
    float coat=max(abs(p.y-.59)-.266,abs(p.x)-.116+.075*(p.y-.39));
    float legs=max(abs(p.y-.21)-.22,abs(abs(p.x)-.047-.028*stride)-.027);
    return min(head,min(coat,legs));
}
float span(vec2 p,float thickness){
    float arch=length(vec2(p.x,max(p.y,0.)));
    return 1.-smoothstep(.0,.006,abs(arch-.33)-thickness);
}
vec3 beyond(vec2 p,float travel){
    float h=p.y;
    float s=p.x;
    float quiet=step(3.5,cut.x);
    vec2 moon=vec2(.19*cos(cut.z*1.53),.218+.043*band.x);
    float d=length(p-moon);
    float radius=.163+.021*clock.w+.012*calls.x;
    float rain=mist(vec2(s*7.+travel*.058,h*13.-clock.x*.59));
    float cloud=mist(vec2(s*3.+travel*.034,h*21.));
    float shaft=exp(-sq((s-.48*h-moon.x)*3.91));
    float sun=1.-smoothstep(radius-.002,radius+.002,d);
    vec3 fog=mix(vec3(.24,.047,.025),milk,.38+rain*.46);
    vec3 sky=fog*(.06+.61*rain+.44*cloud)*(.62+.63*shaft);
    sky+=rust*(.92*sun+.28*exp(-5.*d));
    sky=mix(sky,rust*(1.61+cloud*.62),sun);
    if(quiet>.5)sky=mix(ice*.35,milk,cloud*.62+sun*.47)*(.53+rain);
    // The notched key occludes the disc, sometimes only in the reflection.
    if(cut.x==3. || quiet>.5){
        vec2 k=p-moon+vec2(.044*sin(clock.x*1.51),.19-.36*cut.y);
        float key=max(abs(k.x)-.036-k.y*.075,abs(k.y)-.118);
        key=max(key,.016-length(k-vec2(0.,.073)));
        key=max(key,-max(abs(k.x-.037)-.016,abs(abs(k.y+.02)-.023)-.007));
        sky=mix(sky,vec3(.019,.016,.023),1.-smoothstep(-.002,.002,key));
    }
    float bar=clock.x;
    bool tunnel=bar>=64.&&bar<84.;
    bool bridge=(bar>=28.&&bar<48.)||(bar>=116.&&bar<132.);
    bool chase=bar>=84.&&bar<116.;
    if(tunnel){
        sky=vec3(.012,.024,.045)+ice*.27*rain;
        for(int i=0;i<7;i++){
            float z=fract(float(i)/7.+.04*bar+.03*calls.z);
            float scale=3.4-3.21*z;
            vec2 q=(p-vec2(0,.04))*scale;
            float arch=span(q,.012);
            sky+=arch*mix(milk,ice,z)*(.22+.74*calls.z)*(.36+.61*rain);
            sky+=span(q,.031)*vec3(.1,.18,.24);
        }
        float opening=exp(-sq(s*7.)-sq((h-.15)*5.));
        sky+=milk*opening*(.22+band.x*.76);
    }
    if(bridge){
        float lift=step(116.,bar);
        vec2 q=p*vec2(1.,1.-2.*lift)+vec2(.043*travel,.61*lift);
        q.x=fract(q.x+.5)-.5;
        float line=.34+.041*cos(6.283*q.x);
        
        float arch=length(vec2(q.x,max(.0,q.y-.064)));
        float wall=smoothstep(.286,.291,arch)*(1.-smoothstep(line,line+.004,q.y));
        float rim=1.-smoothstep(.0,.005,abs(arch-.301));
        float rail=1.-smoothstep(.0,.004,abs(q.y-line-.015));
        sky=mix(sky,vec3(.023,.017,.023)*(.65+.58*rain),wall);
        sky+=vec3(1.,.49,.18)*(.41*rim*wall+rail*(.11+.42*kit.x));
        if(abs(q.x)>.4 && q.y>.27 && q.y<.5) sky*=.15;
    }
    for(int j=4;j>=0;j--){
        if(tunnel || (bridge&&j>0))continue;
        float l=float(j);
        vec2 at=vec2(s*2.9+travel*.107,h*2.35)*(1.+.51*l);
        at.x-=travel*.073*l;
        at.x+=15.932*l+47.;
        float tree=pine(at,12.+l,l);
        if(chase){
            // The forest is being milled into a wall of high-rise blocks.
            float cell=floor(at.x*1.96);
            float rise=hash(vec2(cell,22.+l));
            float wall=(1.-smoothstep(rise,rise+.014,h*1.8))*(1.-step(.81,fract(at.x*1.96)));
            vec2 windows=vec2(at.x*18.,h*76.);
            float glass=step(.77,hash(floor(windows)))*step(.57,fract(windows.x))*step(.46,fract(windows.y));
            tree=mix(tree,wall*(1.-glass*.54),smoothstep(84.,91.,bar));
        }
        float hill=mist(vec2(s*4.+l*13.+travel*.04,12.+l));
        float ground=1.-smoothstep(.0,.019,h-.085*hill-.012*l);
        vec3 far=mix(vec3(.006,.008,.012),fog,.011+l*l*.018);
        sky=mix(sky,far,max(ground,tree*(1.-quiet*.6)));
        sky+=fog*exp(-sq(h*10.-.31*l))*(.038+.045*cloud);
    }
    sky+=milk*.22*shaft*rain*(.52+kit.x);
    if((bar>6.&&bar<8.)||(bar>=72.&&bar<76.)||bar>=138.){
        float f=fract(bar*.25);
        vec2 ledge=p-vec2(bar<8.?-.4:.39-.036*f,.059);
        sky+=milk*.28*exp(-19.*abs(ledge.x)-31.*abs(ledge.y-.058));
        float d=pilgrim(ledge/.116,sin(bar*7.));
        if(bar<138.)d=min(d,pilgrim((ledge+vec2(.049,0))/.085,cos(bar*7.)));
        sky=mix(sky,vec3(.006,.009,.011),1.-smoothstep(-.015,.024,d));
    }
    return sky;
}
void main(){
    vec2 f=(uv-.5)*vec2(1.777778,1.);
    vec3 dir=transpose(camera)*normalize(vec3(f*2.,-lens));
    float travel=clock.y*4.68;
    vec3 level=camera*vec3(0,1,0);
    vec2 axis=normalize(level.xy+vec2(.0,.0001));
    vec2 st=vec2(dot(f,vec2(axis.y,-axis.x)),dir.y*.68);
    float floorDist=dir.y<0.?-eye.y/dir.y:600.;
    vec3 col=beyond(vec2(st.x,abs(st.y)),travel);
    if(floorDist<150.){
        vec3 p=eye+dir*floorDist;
        vec2 loc=p.xz+vec2(travel,0.);
        float print=grain(loc*vec2(4.,47.));
        float m=mist(loc*vec2(.37,2.9));
        vec2 pos=loc*vec2(.73,11.);
        float wake=grain(pos*1.8)-.5;
        float dark=1.;
        float scratch=0.;
        for(int i=0;i<3;i++){
            vec2 d=p.xz-centres[i]+vec2(.68,0.);
            dark*=1.-.94*exp(-sq(d.x*.59)-sq(d.y*1.63));
            float u=d.x+2.;
            float radius=length(vec2(mod(u+travel,1.52)-.76,d.y));
            scratch+=exp(-sq((radius-.62*fract(clock.y*2.+.5*float(i)))*28.))*step(u,1.42);
        }
        float light=pow(max(.0,1.-abs(st.x-.19*cos(cut.z*1.53))),6.);
        vec2 shadowUV=(p.xz+1.)/13.+.5;
        if(max(abs(shadowUV.x-.5),abs(shadowUV.y-.5))<.5){
            float vis=0.;
            for(int j=0;j<9;j++){
                float a=float(j)*2.4;
                vis+=texture(depthMap,vec3(shadowUV+.003*vec2(cos(a),sin(a)),.496));
            }
            dark*=.35+.65*vis/9.;
        }
        float wet=smoothstep(.32,.86,.46*m+.35*print+.24*wake+.17);
        vec3 reflected=col*(.08+.47*wet);
        reflected+=milk*wet*(.16+.64*light)+rust*.14*scratch*(.48+clock.w);
        col=mix((reflected+vec3(.008,.011,.015))*dark,col,smoothstep(9.,57.,floorDist));
    }
    color=vec4(col,55.);
}
