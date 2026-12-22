#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate,chart;
uniform vec4 camera,score;
uniform vec2 marks[6];
const float PI=3.14159265;
const vec3 gold=vec3(1.,.53,.18),ice=vec3(.45,.68,1.);
float noise(vec2 p){return textureLod(chart,p/512.,0.).r;}
float ridge(float x,float width){float f=x/width;return 1./(1.+f*f);}
mat2 turn(float t){return mat2(cos(t),sin(t),-sin(t),cos(t));}
// Half-space clipping. Both girdles and the back are cut; the culet is flat.
void plane(vec3 o,vec3 d,vec3 n,float h,inout vec4 nearHit,inout vec4 farHit){
    float b=dot(n,d),a=h-dot(n,o);
    if(abs(b)<.00001){if(a<0.)nearHit.w=100.;return;}
    float k=a/b;
    if(b<0.&&k>nearHit.w)nearHit=vec4(n,k);
    if(b>0.&&k<farHit.w)farHit=vec4(n,k);
}
bool jewel(vec3 o,vec3 d,out vec4 start,out vec4 stop){
    start=vec4(0.,0.,0.,-100.);stop=vec4(0.,0.,0.,100.);
    plane(o,d,vec3(0,0,1),.34,start,stop);
    plane(o,d,vec3(0,0,-1),.39,start,stop);
    for(int i=0;i<12;i++){
        float a=float(i)*PI/6.;vec2 f=vec2(cos(a),sin(a));
        plane(o,d,vec3(f,0.),1.,start,stop);
        plane(o,d,normalize(vec3(f,.92)),.774,start,stop);
        plane(o,d,normalize(vec3(f,-.84)),.813,start,stop);
    }
    return start.w<stop.w&&stop.w>0.;
}
vec3 stripbox(vec3 r){
    float blue=ridge(r.x+.18*r.y-.42,.039);
    float edge=ridge(r.y-.25*r.x+.41,.031);
    float amber=ridge(r.x-.083*r.y+.36,.044);
    float grid=ridge(abs(r.z)-.32,.07);
    float top=pow(max(0.,dot(r,normalize(vec3(.41,.79,.27)))),17.);
    return ice*(.38*blue+.13*grid)+gold*(.23*edge+.57*amber+.17*grid)+vec3(2.*top+.015);
}
vec3 lightbox(vec2 p,float lod,float spread){
    vec2 q=.5+p*vec2(.5625,1.);
    float bound=1.-smoothstep(.4,.51,max(abs(q.x-.5),abs(q.y-.5)));
    vec2 dye=spread*p;
    vec3 rgb=textureLod(plate,q,lod).rgb;
    rgb.r=textureLod(plate,q+dye,lod).r;
    rgb.b=textureLod(plate,q-dye,lod).b;
    return rgb*bound;
}
// The collet and three burnished clamps wear different grind directions.
vec3 brass(vec2 p,vec3 dir){
    float d=length(p),a=atan(p.y,p.x);
    vec2 radial=normalize(p);float u=fract(a*19.09859+.5)-.5;
    float seam=abs(fract(a*3.819719+.5)-.5);
    float tooth=1.-smoothstep(.24,.31,seam);
    float lip=1.27+.13*tooth;
    float side=smoothstep(1.,1.044,d)-smoothstep(1.203,1.26,d);
    float scratch=noise(vec2(a*8.,d*1250.));
    float brushed=noise(p*251.);
    vec3 n=normalize(vec3(radial*(2.*side-1.+.051*(scratch-.5)),.46+.11*brushed));
    vec3 shine=stripbox(reflect(dir,n));
    vec3 c=(gold*.063+shine*gold*.48)*(.46+.68*scratch);
    c*=.59+.41*smoothstep(.021,.053,abs(u));
    c+=gold*(ridge(d-1.034,.007)*.56+ridge(d-1.117,.003)*.21+ridge(d-1.212,.009)*.35);
    c+=ice*ridge(u,.043)*smoothstep(1.13,1.21,d)*.172;
    float pit=length(vec2(seam*.294,d-1.256));
    c*=.17+.83*smoothstep(.031,.041,pit);
    c+=ice*.51*ridge(pit-.038,.004);
    c+=gold*(.052+.16*scratch)*ridge(d-lip,.009);
    vec3 ground=vec3(.002,.003,.006)+lightbox(p*.224,4.3,.0)*.16;
    ground+=gold*ridge(d-1.45,.006)*.12;
    ground+=ice*.043*ridge(fract(d*33.)-.5,.11)*(.3+.7*brushed);
    ground*=.19+.81*smoothstep(lip,lip+.17,d);
    return mix(c,ground,smoothstep(lip-.004,lip+.004,d));
}
vec3 prongs(vec3 c,vec2 p,vec3 dir){
    float a=(floor((atan(p.y,p.x)+PI/3.)/(2.*PI/3.)))*2.*PI/3.;
    vec2 u=turn(-a)*p;
    vec2 q=u-vec2(clamp(u.x,.887,1.159),0.);
    float d=length(q);
    if(d>.144)return c;
    c*=.32+.68*smoothstep(.095,.144,d);
    if(d<.104){
        vec3 n=normalize(vec3(turn(a)*q,sqrt(max(.00001,.01082-dot(q,q)))));
        vec3 f=stripbox(reflect(dir,n));
        float scratch=noise(u*vec2(31.,900.));
        vec3 metal=(f+.075)*gold*(.62+.47*scratch);
        metal+=ice*.24*ridge(d-.084,.005);
        metal*=1.-.69*ridge(abs(q.y)-.023,.006);
        c=mix(c,metal,1.-smoothstep(.098,.104,d));
    }
    return c;
}
vec3 crystal(vec3 o,vec3 d,vec4 hit){
    vec3 p=o+d*hit.w;
    float scar=0.,dislocation=0.,edge=0.;
    vec2 tilt=vec2(0.);
    for(int i=0;i<6;i++){
        if(marks[i].x<=0.)continue;
        vec2 h=turn(-marks[i].y)*p.xy;
        float phase=noise(vec2(h.x*21.,float(i)+.5))-.5;
        float wave=.022*phase+.012*sin(h.x*14.);
        float slit=h.y-wave;
        float from=1.03-marks[i].x*(.46+.067*float(i));
        float gate=smoothstep(from,from+.036,h.x);
        float fork=abs(slit)-max(.0,.854-h.x)*.37;
        float cut=gate*(ridge(slit,.0038)+.34*ridge(fork,.002));
        scar+=cut;
        edge+=gate*(ridge(slit-.004,.003)+.21*ridge(fork+.004,.0015));
        float chip=smoothstep(-.008,.008,slit)*gate*ridge(slit,.073);
        tilt+=turn(marks[i].y)*vec2(.03,.16)*chip;
        dislocation+=chip;
    }
    vec3 normal=normalize(hit.xyz+vec3(tilt,0.));
    vec3 reflection=stripbox(reflect(d,normal));
    float fresnel=.075+.925*pow(clamp(1.+dot(d,normal),0.,1.),5.);
    vec3 ray=refract(d,normal,1./1.763);
    vec4 a,b;
    jewel(p,ray,a,b);
    vec3 exitPoint=p+ray*b.w;
    vec3 outgoing=refract(ray,-b.xyz,1.763);
    float dist=b.w;
    if(dot(outgoing,outgoing)<.01){
        ray=reflect(ray,b.xyz);
        jewel(exitPoint,ray,a,b);
        dist+=b.w;exitPoint+=ray*b.w;
        outgoing=refract(ray,-b.xyz,1.763);
        if(dot(outgoing,outgoing)<.01)outgoing=reflect(ray,b.xyz);
    }
    float face=step(.99,hit.z);
    vec2 image=.276*exitPoint.xy+.43*outgoing.xy;
    vec3 through=lightbox(image,.25+1.43*(1.-face),.014+.022*dislocation);
    if(outgoing.z>0.)through=stripbox(outgoing);
    vec3 ruby=exp(-max(dist,.01)*vec3(.53,3.17,2.47));
    vec3 c=mix(through*ruby,reflection,fresnel);
    float striae=noise(p.xy*vec2(68.,189.));
    c+=vec3(.26,.004,.006)*(.09+.43*(1.-face))*(.44+.71*striae);
    c+=gold*ridge(length(p.xy)-.739,.0045)*.13;
    c*=exp(-2.7*scar);
    c+=ice*edge*(.17+.42*abs(camera.w));
    c+=gold*.036*dislocation;
    return c;
}
void main(){
    float u=camera.y;
    vec2 gate=(uv-.5)*vec2(3.55556,2.);
    if(abs(gate.y)>.885){color=vec4(0.,0.,0.,3.67);return;}
    float span=mix(1.97,1.53,u);
    vec2 push=vec2(mix(-.58,.38,u),.01);
    if(camera.x==2.){span=.896-.188*u;push=vec2(.37+.53*u,-.29+.39*u);}
    if(camera.x==3.){span=1.25+.53*u;push=vec2(-.35+.64*u,.11-.29*u);}
    float pitch=.069*camera.z+.014*score.z;
    float yaw=.024*camera.w-.16+.31*u;
    vec3 o=vec3(push+vec2(pitch,0.),6.);
    vec3 d=normalize(vec3(gate*span,-6.));
    o.xz=turn(yaw)*o.xz;d.xz=turn(yaw)*d.xz;
    o.yz=turn(pitch)*o.yz;d.yz=turn(pitch)*d.yz;
    float a=.031*score.y+.096*camera.z+.04*camera.w;
    o.xy=turn(a)*o.xy;d.xy=turn(a)*d.xy;
    vec2 p=o.xy-d.xy*o.z/d.z;
    vec3 c;
    vec4 hit,back;
    if(dot(p,p)<1.41&&jewel(o,d,hit,back))c=crystal(o,d,hit);
    else c=brass(p,d);
    c=prongs(c,p+d.xy*.341/d.z,d);
    color=vec4(max(c,0.),3.67);
}
