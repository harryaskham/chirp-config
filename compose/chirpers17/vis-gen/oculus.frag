#version 330
// One falling pivot. Work in the same local units as quill.py. A flat-faced
// enamel ring, the deep side of the drill and a film of oil across the exit.
in vec2 uv;
out vec4 color;
uniform sampler2D plate,chart;
uniform vec4 cues;
uniform float phase;
const float PI=3.14159265;
mat2 rotation(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float grain(vec2 v){return textureLod(chart,v/512.,0.).r;}
float ridge(float a,float b){float t=a/b;return 1./(1.+t*t);}
float ten(vec2 v){float a=atan(v.y,v.x);return length(v)*cos((floor(a*5./PI)+.5)*PI/5.-a)/.951057;}
float pilgrim(vec2 v){
    float coat=max(abs(v.x)-.17+.09*v.y,abs(v.y-.52)-.29);
    float hat=max(abs(v.x)-.126,abs(v.y-.936)-.014);
    float rim=length(v-vec2(.0,.897))-.104;
    float legs=max(abs(abs(v.x)-.062)-.033,abs(v.y-.15)-.156);
    float bag=max(abs(v.x-.182)-.086,abs(v.y-.35)-.074);
    return min(min(coat,rim),min(min(legs,bag),hat));
}
vec3 foil(vec2 q,float r,vec3 ray){
    float a=atan(q.y,q.x),side=(floor(a*5./PI)+.5)*PI/5.;
    vec2 normal=vec2(cos(side),sin(side));
    float tip=smoothstep(.093,.103,r)-smoothstep(.109,.121,r);
    float lip=1.-smoothstep(.0435,.048,r);
    float facet=grain(normal*83.);
    vec2 st=vec2(31.*a,510.*r);
    float brine=grain(q*200.)*.63+grain(q*894.)*.24+grain(q*2311.)*.13;
    // Band-limit the lathe marks to the local projected footprint.
    float groove=.11*sin(1250.*r+1.1*brine)*(1.-smoothstep(1.4,3.1,1250.*fwidth(r)))+.041*grain(st*vec2(.56,4.));
    float split=abs(sin(5.*a+.061*sin(485.*r+2.5*facet)));
    float line=ridge(split,.021)*smoothstep(.058,.089,r);
    float oxide=smoothstep(.4,.85,brine+.12*facet);
    vec3 n=normalize(vec3(normal*(tip*.89-lip*.87)+normalize(q)*groove,1.));
    vec3 v=reflect(ray,n);
    vec3 nacre=vec3(.65,.73,.76),gun=vec3(.078,.092,.102),filth=vec3(.169,.047,.018);
    vec3 body=mix(gun,nacre,.29*facet+.19*tip);
    body=mix(body,filth,oxide*.74);
    float strip=ridge(v.x+.51*v.y+.29,.041+.041*brine);
    float cut=ridge(r-.084,.00063)+ridge(r-.087,.00032)+ridge(r-.063,.00034);
    float highlight=pow(max(0.,dot(v,normalize(vec3(.68,-.21,.82)))),14.);
    vec3 c=body*(.53+groove)+nacre*(.41*strip+.39*highlight+.28*tip+.36*lip+.139*cut);
    float divisions=abs(fract(a*60./PI)-.5);
    float fine=ridge(divisions,.088)*smoothstep(.065,.067,r)*(1.-smoothstep(.073,.076,r));
    c+=vec3(.59,.34,.191)*fine*(.61+.26*sin(a*17.));
    c+=vec3(.58,.142,.053)*ridge(v.y-.53,.15)*(.27+oxide);
    c*=1.-.81*line;
    return c;
}
// Still attached to the hollow-ground blade; its seam continues offscreen.
vec3 shank(vec2 f,float aa,float tilt,vec3 sky){
    float y=-f.x;
    float u=clamp((y-.091)/.229,0.,1.);
    float width=mix(.067,.133,u);
    float x=(f.y-.017*u)/width;
    float p=abs(x),d=ten(f);
    float lathe=sin(1371.*f.x+1.4*sin(f.y*549.)+grain(f*962.)*2.)*(1.-smoothstep(1.4,3.1,1371.*fwidth(f.x)));
    float edge=.72+.046*sin(137.*y+19.*x+sin(117.*x)*.27);
    float facet=smoothstep(.69,.76,p);
    float facing=sin(x*1.1+tilt*3.6+phase*2.1+facet*.57);
    float mottled=grain(f*427.)*.33+grain(f*86.)*.46+grain(f*1513.)*.21;
    vec3 steel=vec3(.32,.381,.49)*(.16+.48*mottled+.49*facet+.041*lathe);
    steel+=vec3(.54,.67,.81)*(.34*ridge(p-edge,.025)+.23*ridge(x,.047)+.52*ridge(facing,.12));
    steel+=vec3(.81,.254,.098)*(.23*ridge(p-.948,.017)+.119*ridge(facing-.28,.15)+.17*ridge(y-.139,.0012));
    steel+=vec3(.79,.81,.906)*ridge(p-.986,.009);
    steel*=.31+.69*smoothstep(.105,.167,d);
    float alpha=smoothstep(.082,.094,y)*(1.-smoothstep(width-aa,width+aa,abs(f.y-.017*u)));
    return mix(sky,steel,alpha);
}
void main(){
    vec2 xy=(uv-.5)*vec2(1.77778,1.);
    vec3 base=texture(plate,uv).rgb;
    if(abs(xy.y)>.426){color=vec4(base,1.);return;}
    float reach=smoothstep(0.,.44,phase),flee=cues.z;
    float lift=cues.x,pulse=cues.y,shake=cues.w;
    float size=.225+.094*reach-.139*flee;
    vec2 center=vec2(-.455+.191*phase+.032*pulse-.97*flee,.164-.37*phase+.138*lift+.029*shake+.49*flee);
    float roll=-.62+1.39*phase+flee*.39;
    vec2 loc=rotation(roll)*(xy-center);
    float tilt=.204*sin(phase*7.)+.191*lift+.058*pulse+.141*shake;
    // Intersect the front and far mouths separately. The side wall hides the
    // far face when viewed obliquely. Diffraction is only on the inner edge.
    vec3 ray=normalize(vec3(loc*.22,-1.));ray.yz=rotation(tilt)*ray.yz;
    vec2 front=loc*(.102/size);front.y/=cos(tilt);
    vec2 back=front+ray.xy*(.115/(-ray.z));
    float r=ten(front),end=ten(back),drill=.04352;
    float bevel=smoothstep(.103,.115,r);
    float edge=min(r,ten(mix(front,back,.38))*.89);
    float aa=clamp(fwidth(r),.00028,.003);
    float alpha=1.-smoothstep(.11584-aa,.11584+aa,edge);
    base=shank(front,aa,tilt,base);
    vec3 c=foil(front,r,ray);
    if(r>.102)c=mix(c,vec3(.034,.025,.032)+vec3(.211,.237,.296)*ridge(edge-.115,.0011),bevel);
    if(r<drill){
        float path=clamp((drill-r)/max(.0001,end-r),0.,1.);
        vec2 wall=mix(front,back,path);
        float az=atan(wall.y,wall.x);
        float band=sin(79.*path+az*2.);
        c=vec3(.089,.12,.162)*(.62+.14*band+.29*cos(az*10.));
        c+=vec3(.84,.304,.137)*ridge(sin(az+2.7*phase),.27)*(.19+.32*path);
        c+=vec3(.62,.78,.97)*ridge(end-drill,.00071)*.81;
        if(end<drill){
            vec2 optic=back/drill;
            vec2 field=rotation(-roll)*optic;
            float radius=length(optic);
            vec2 lookup=field*(.148+.032*radius*radius)*vec2(-.5625,1.)+vec2(.53,.5);
            vec3 ghosts=texture(plate,lookup).rgb;
            vec3 milk=vec3(.718,.809,.847);
            vec3 glass=mix(milk,ghosts,.218+.34*radius*radius);
            float horizon=field.y+.24;
            float fall=1.-smoothstep(.06,.72,phase);
            float walk=pilgrim((field-vec2(-.159,-.24-fall*.71))/.53);
            float twin=pilgrim((field-vec2(.176,-.24))/.416);
            glass*=1.-.49*ridge(horizon,.012);
            glass=mix(glass,vec3(.021,.016,.025),1.-smoothstep(-.016,.016,min(walk,twin)));
            glass+=vec3(.97,.33,.217)*ridge(radius-.879,.031)*.55;
            glass+=vec3(.172,.197,.23)*ridge(field.y-.34*field.x-.45-lift*.23,.082);
            c=mix(c,glass,1.-smoothstep(drill-aa,drill,end));
        }
        c+=vec3(.251,.324,.398)*ridge(r-drill,.00076);
    }
    c+=.021*(grain(gl_FragCoord.xy)-.5);
    alpha*=1.-smoothstep(.413,.426,abs(xy.y));
    color=vec4(mix(base,c,alpha),1.);
}
