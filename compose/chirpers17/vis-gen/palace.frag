#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D engine,coach,trestle,vault,stacks,passenger,stock;
uniform vec4 score,rods,hall,air,band,cam,cut;
uniform sampler2D water;
uniform bool rain;
uniform vec4 humidity; // speed, vibration, development, ascent
const float pi=3.14159265;
vec3 black,shade,paper,hot,oxide;
float aa;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float noise(vec2 p){return textureLod(stock,p/512.,0.).r;}
float glow(float x,float w){float v=x/w;return 1./(1.+v*v);}
float ring(float d,float r,float w){return 1.-smoothstep(w-aa*.5,w+aa*.5,abs(d-r));}
float solid(float d){return 1.-smoothstep(-aa*.5,aa*.5,d);}
float cable(vec2 p,vec2 a,vec2 b,float w){vec2 d=b-a;return solid(length(p-a-d*clamp(dot(p-a,d)/dot(d,d),0.,1.))-w);}
float fume(vec2 p){
    mat2 m=mat2(1.65,1.21,-1.21,1.65);
    return .508*noise(p)+.266*noise(m*p)+.138*noise(m*m*p)+.088*noise(m*m*m*p);
}
vec3 ink(vec4 source){
    return mix(black,paper,source.r)+oxide*source.b*(.49+.62*hall.y)+hot*source.g*(.67+.39*hall.x+.42*rods.w);
}
vec3 lay(vec3 c,sampler2D tex,vec2 v,float density,float light){
    if(v.y<.001||v.y>.999)return c;
    vec4 src=textureLod(tex,v,max(0.,log2(max(.01,aa*density))-.39));
    return mix(c,ink(src)*light,src.a);
}
vec3 witness(vec3 c,vec2 p,float width,float light,bool one){
    p.x+=width*.5;
    vec2 v=p/width;
    if(abs(v.x-.5)>.493||v.y<0.||v.y>1.|| (one&&v.x>.5))return c;
    return lay(c,passenger,v,1024./width,light);
}
// The blank arch centered on point 602. Work in carriage coordinates throughout.
vec3 condensation(vec3 c,vec2 p,vec3 memory){
    p-=vec2(-422.,198.);
    float arch=length(vec2(p.x,max(p.y-97.,0.)))-31.6;
    float bar=max(abs(p.x)-2.2,93.-p.y);
    float border=min(min(-arch,min(p.y-12.,abs(p.y-94.)-2.5)),bar);
    if(border<=0.)return c;
    vec2 st=(p+vec2(32.,0.))/vec2(64.,130.);
    vec2 ds=1./vec2(textureSize(water,0));
    float z=textureLod(water,st,0.).r;
    vec2 slope=vec2(
        textureLod(water,st+ds*vec2(1,0),0.).r-textureLod(water,st-ds*vec2(1,0),0.).r,
        textureLod(water,st+ds*vec2(0,1),0.).r-textureLod(water,st-ds*vec2(0,1),0.).r
    )*2.;
    vec3 n=normalize(vec3(-slope,1.));
    // Air-water refraction; copper wire in the reflected sky.
    vec3 ray=refract(vec3(0.,0.,-1.),n,1./1.333);
    vec3 front=reflect(vec3(0.,0.,-1.),n);
    vec2 behind=p+ray.xy*(5.7+2.3*z)/(-ray.z);
    float fresnel=.0204+.9796*pow(1.-n.z,5.);
    float wet=smoothstep(.012,.16,z);
    float street=glow(front.y+.47*front.x-.24,.082);
    float edge=glow(front.y+.47*front.x+.32,.029);
    float lamp=pow(max(0.,dot(front,normalize(vec3(-.34,.73,.54)))),15.);
    float mist=fume(p*vec2(.58,.36)+vec2(.0,humidity.y*.13));
    float develop=humidity.z;
    // Silhouette can only be printed by fog or by a lens. Clear glass stays empty.
    vec2 guest=behind-vec2(1.8+humidity.y*.74,9.+humidity.w*.97);
    vec2 plate=guest/112.+vec2(190./256.,0.);
    vec4 emulsion=textureLod(passenger,clamp(plate,vec2(.51,.0),vec2(.99,.999)),max(.0,log2(aa*9.14)-.35));
    float ghost=emulsion.a*develop*step(.5,plate.x)*step(0.,plate.y)*step(plate.y,1.);
    float fog=smoothstep(.35,.62,mist)*(.42+.39*develop);
    float contact=max(fog,wet);
    vec3 tint=mix(c,memory,.19*contact);
    vec3 shape=ink(emulsion)+shade*.41;
    tint=mix(tint,shape,ghost*contact);
    vec3 silver=shade*.51+paper*.23*street+hot*(.39*edge+.95*lamp);
    float lens=clamp(.68*(1.-n.z)+fresnel*.63+.48*lamp,0.,1.);
    tint=mix(tint,silver,lens*wet);
    tint+=wet*paper*(.22*lamp+.13*max(0.,-n.y)*n.z);
    return mix(c,tint,smoothstep(0.,1.3,border));
}
vec3 wheel(vec3 c,vec2 p,float t){
    vec2 q=p-vec2(240.,82.);
    if(abs(q.y)>85.||q.x< -82.||q.x>632.)return c;
    float valid=step(q.x,560.);
    q.x=mod(q.x+80.,160.)-80.;
    float d=length(q);
    vec2 z=rot(t)*q;
    vec2 h=vec2(cos(t),-sin(t))*48.;
    float a=atan(z.y,z.x);
    float spoke=solid(abs(sin(7.*a))*d-17.);
    vec3 paint=mix(shade*1.06,black,spoke);
    paint=mix(paint,oxide,solid(-z.x+43.));
    paint=mix(paint,black,solid(d-23.));
    paint+=paper*(ring(d,67.,1.6)*.73+ring(d,78.,1.)+ring(d,16.,1.2)*.49);
    paint=mix(paint,hot,.94*solid(d-6.));
    c=mix(c,paint,solid(d-79.)*valid);
    vec2 A=vec2(240.,82.)+h,B=A+vec2(480.,0.);
    c=mix(c,black,cable(p,A,B,11.));
    c=mix(c,paper*.61,cable(p,A,B,6.));
    c=mix(c,shade,cable(p,A,B,3.));
    vec2 big=vec2(560.,82.)+h;
    vec2 crank=vec2(812.+h.x,101.);
    c=mix(c,black,cable(p,big,crank,11.));
    c=mix(c,oxide,cable(p,big,crank,6.));
    float hub=length(q-h);
    c=mix(c,black,solid(hub-14.)*valid);c=mix(c,hot*.84,ring(hub,9.,1.5)*valid);
    c=mix(c,black,solid(length(p-crank)-12.));
    c+=hot*glow(length(p-crank)-6.,2.)*(.73+rods.z);
    return c;
}
vec3 consist(vec3 c,vec2 p,float travel,bool other){
    float m=score.x;
    float spin=travel/79.;
    vec2 bed=p;
    p.y-=1.5*sin(spin*2.)+1.9*score.z+1.6*score.w;
    if(p.x> -2.&&p.x<1024.){
        c=lay(c,engine,p/vec2(1024.,512.),3.,1.);
        c=wheel(c,bed,spin);
        // Diagonal steam jets running down the mechanism.
        if(p.y<194.){
            float bank=mod(p.x-149.+(p.y-83.)*.58,320.)-160.;
            float mist=glow(bank,11.+.39*abs(p.y-121.))*glow(p.y-85.,55.);
            c+=paper*mist*noise((p+vec2(travel*.31,travel*.87))*.068)*(.09+.39*rods.z+.25*air.y);
        }
        float lamp=length(p-vec2(924.,276.));
        float arc=p.y-276.+.068*(p.x-924.);
        float w=max(1.,p.x-924.);
        float spot=(1.-smoothstep(.48,1.,abs(arc)/(19.+.19*w)))*step(924.,p.x);
        c+=hot*(glow(lamp,21.)*(1.+hall.y)+spot*.32);
    }else if(p.x<0.){
        c=lay(c,coach,p/vec2(1024.,512.),3.,1.);
        if(p.x> -1024.){
            bool alone=m>=62.;
            if(!other&&m<56.){
                c=witness(c,p-vec2(-493.,203.),92.,.96,true);
                c=witness(c,p-vec2(-406.,203.),92.,.87,true);
            }
            if(!other&&m>62.&&m<147.)c=witness(c,p-vec2(-493.,203.),92.,.93,alone);
            if(other)c=witness(c,p-vec2(-405.,203.),92.,.92,true);
        }
    }
    if(p.x>1024.){
        float w=p.x-924.;float arc=p.y-276.+.068*w;
        c+=hot*glow(w,347.)*(.21+.27*hall.y)*(1.-smoothstep(.43,1.,abs(arc)/(19.+.19*w)));
    }
    return c;
}
vec3 city(vec3 c,vec2 p,float light,float alpha){
    vec4 src=textureLod(stacks,p,max(.0,log2(aa*3.)-1.1));
    return mix(c,ink(src)*light,src.a*alpha);
}
vec3 bore(vec2 d,float travel){
    // Reverse shot through the tail window. Advance circular ribs in depth, not in screen space.
    vec2 xy=d/410.;
    xy.y+=.036+.036*score.z;
    float r=max(.002,length(xy));
    float turn=atan(xy.y,xy.x);
    float z=1./max(r,-xy.y*1.61);
    float speed=.0025*travel;
    float along=z+speed;
    float rib=fract(along);
    float row=floor(along);
    float k=fract(turn*6.3662);
    float groove=abs(k-.5);
    float seed=noise(vec2(floor(turn*6.3662),row)+.5);
    float recess=smoothstep(.09,.16,rib)*(1.-smoothstep(.73,.82,rib));
    float flare=glow(rib-.093,.037);
    vec3 c=mix(black,shade,(.36+.57*seed)*recess);
    c+=paper*(.15*glow(groove-.44,.037)+.28*flare+.23*glow(rib-.81,.02));
    c+=oxide*glow(rib-.044,.016)*(.48+.46*rods.z);
    float slit=abs(abs(turn-1.571)-1.089);
    c+=hot*glow(slit,.069)*recess*(.46+1.61*hall.y);
    if(-xy.y*1.61>r){
        float across=abs(xy.x*z);
        float tie=abs(fract(along*4.)-.5);
        c=mix(black,shade,smoothstep(.32,.39,tie));
        c+=paper*.72*glow(across-.374,.017)+oxide*glow(across-.33,.022);
        c+=paper*(.37*glow(tie-.26,.027)+.31*glow(across-.125,.008));
    }else{
        c+=oxide*.79*glow(abs(xy.y*z)-.18,.014);
        c+=hot*glow(abs(xy.y*z)-.081,.061)*pow(recess*seed,2.);
    }
    c=mix(c,black,smoothstep(3.1,11.,z));
    float pupil=.046+.018*hall.x;
    c+=hot*glow(r-pupil,.0038)+oxide*glow(r-.091,.01)*(.41+rods.w);
    c+=paper*glow(r,.024)*(.36+band.z);
    return c;
}
void main(){
    int phase=int(cut.x),bath=int(cut.y);
    black=vec3(.007,.009,.011);shade=vec3(.065,.105,.098);paper=vec3(.92,.823,.607);oxide=vec3(.71,.096,.036);hot=vec3(1.,.56,.091);
    if(bath==1){shade=vec3(.012,.096,.113);paper=vec3(.344,.882,.813);hot=vec3(1.,.487,.121);}
    if(bath==2){shade=vec3(.078,.024,.034);paper=vec3(1.,.531,.351);oxide=vec3(1.,.038,.006);hot=vec3(1.,.217,.028);}
    if(bath==3){shade=vec3(.153,.125,.072);paper=vec3(1.,.884,.592);oxide=vec3(.713,.149,.031);hot=vec3(1.,.75,.254);}
    if(bath==4){shade=vec3(.059,.071,.085);paper=vec3(.725,.761,.79);oxide=vec3(.806,.026,.009);hot=vec3(1.,.094,.027);}
    float t=score.x,travel=score.y;
    vec2 xy=(uv-.5)*vec2(1.777778,1.);
    aa=cam.z/float(textureSize(stock,0).x);
    vec2 d=rot(cam.w)*xy*cam.z;
    vec2 P=cam.xy+d;
    vec2 sky=d+vec2(cam.x*.31,cam.y*.17);
    if(phase==8){color=vec4(bore(d,travel),1.);return;}
    float fog=fume(sky*vec2(.004,.011)+vec2(travel*.00037,t*.061));
    float dusk=.32+.42*clamp(.5-sky.y*.0012,.0,1.);
    vec3 c=mix(shade,paper,dusk*(.57+.69*fog));
    float hole=length(sky-vec2(362.,158.+42.*sin(t*.11)));
    float size=cam.z*(.192+.026*hall.x)+53.;
    float moon=solid(hole-size);
    c+=hot*glow(hole-size,.16*size)*.23;
    c=mix(c,bath==2?oxide:paper*1.14,moon);
    if(t>=84.)c=mix(c,black,solid(length(sky-vec2(375.+26.*sin(t*.31),161.))-size*.89));
    c+=oxide*(ring(hole,size*1.16,1.4)+ring(hole,size*1.194,.71));
    if(phase!=5){
        c=city(c,(sky+vec2(.132*travel,483.))/vec2(2076.,1024.),.68,.43);
        vec2 town=d+vec2(.52*cam.x+travel*.27,cam.y*.54);
        c=city(c,(town+vec2(511.,673.))/vec2(2281.,1140.),.71,.76);
        if(phase==3||phase==2||phase==7)c=city(c,(vec2(-town.x,-town.y)+vec2(118.,914.))/vec2(1779.,891.),.59,.83);
    }
    c=mix(c,paper,.13*fog);
    if(phase==4){
        c*=.078;
        vec2 tile=(P+vec2(travel*.6,0.));
        float lamp=mod(tile.x,330.)-165.;
        float bore=length(vec2(lamp,tile.y-259.));
        c+=hot*(.66*glow(bore,36.)+.41*solid(bore-23.));
        c+=oxide*glow(tile.y-293.,6.)*(.32+.72*rods.z);
        c+=shade*ring(abs(tile.y),85.,3.);
    }
    if(phase==1||phase==6||phase==7){
        c=lay(c,vault,(P+vec2(.84*travel,12.))/vec2(1984.,1364.),1.27,.76);
        c=mix(c,shade,.12);
    }
    // Exit platform and viaduct. Keep the brake van stationary relative to the camera, not the rail bed.
    if(phase==2||phase==5||phase==7){
        vec2 pt=P;
        if(phase==7)pt.y-=113.;
        c=lay(c,trestle,(pt+vec2(150.,827.))/1024.,2.,.73);
        c=witness(c,pt-vec2(488.,15.),phase==7?233.:170.,1.,t>=61.);
        if(phase==2&&t>=61.&&t<63.11){
            vec2 echo=pt-vec2(488.,15.+(t-61.)*(t-61.)*106.);
            if(echo.x>0.)c=witness(c,echo,170.,1.,false);
        }
        float lamp=length(pt-vec2(214.,303.));
        c=mix(c,black,cable(pt,vec2(214.,0.),vec2(214.,350.),4.));
        c=mix(c,oxide,solid(lamp-23.));c+=hot*glow(lamp,19.);
        c=mix(c,black,cable(pt,vec2(161.,347.),vec2(277.,347.),6.));
        if(phase==7){
            vec2 track=P;track.x+=max(0.,(t-144.))*371.+(t-145.)*max(0.,t-145.)*44.;
            if(track.x<1963.)c=consist(c,vec2(939.-track.x,P.y-5.),travel,false);
        }
        if(phase==2){
            vec2 up=vec2(169.-P.x-(t-62.31)*598.,689.-P.y);
            c=lay(c,trestle,(up+vec2(travel,827.))/1024.,2.,.88);
            c=consist(c,up,travel,true);
        }
        if(phase==5){
            vec2 up=vec2(192.-P.x,751.-P.y);
            c=consist(c,up,travel*.05,true);
        }
    }else{
        if(phase==3){
            vec2 up=vec2(-P.x+2200.+(t-32.)*164.,824.-P.y)*1.27;
            up.x=mod(up.x+2560.,3584.)-2560.;
            c=lay(c,trestle,(up+vec2(travel*.4,827.))/1024.,2.,.7);
            c=consist(c,up,travel*.71,true);
            c=mix(c,shade,.16);
        }
        vec2 track=P+vec2(travel,827.);
        c=lay(c,trestle,track/1024.,2.,.89);
        // Exhaust, dark against sky. Fine crosswind on the high register.
        if(P.y>390.&&P.x<940.){
            float u=792.-P.x;
            float width=42.+.19*abs(u);
            float v=P.y-459.-.19*u;
            float cloud=fume(vec2(P.x+travel*.73,P.y-t*66.)*vec2(.008,.022));
            float steam=glow(v,width)*smoothstep(-72.,4.,u)*smoothstep(392.,446.,P.y);
            float veil=steam*smoothstep(.19,.61,cloud);
            c=mix(c,black,veil*(.87+.126*hall.x));
            c+=paper*.17*steam*glow(cloud-.46,.021);
            c+=hot*steam*glow(cloud-.57,.009)*hall.z;
        }
        c=consist(c,P,travel,false);
        if(phase==6){
            // The station is still crossing the glass after the throttle closes.
            vec2 cabin=vec2(mod(P.x,1024.),P.y);
            float mask=step(abs(mod(cabin.x-23.,89.)-44.5),30.)*step(208.,P.y)*step(P.y,292.);
            vec3 memory=city(paper,(vec2(P.x+.044*travel+28.*t,P.y*3.)-vec2(.0,347.))/vec2(712.,623.),.46,1.);
            c=mix(c,memory,.29*mask);
            if(rain)c=condensation(c,P,memory);
        }
        // Tension wires through the top edge; two independent faults, picked out by the arc and shoe tracks.
        float cableX=mod(P.x+travel,1024.);
        float wire=537.-.000217*(cableX-512.)*(cableX-512.)+12.*sin(t*.3);
        float hanger=abs(cableX-512.);
        c=mix(c,black,solid(abs(P.y-wire)-1.5));
        c=mix(c,black,solid(abs(P.y-wire-10.)-.86));
        if(P.y>wire)c=mix(c,black,solid(hanger-2.));
        if(P.y>310.&&P.y<wire&&P.x>541.&&P.x<886.){
            float crack=P.x-775.+(P.y-436.)*.19;
            float gap=crack+19.*(noise(vec2(P.y*.052,floor(t*33.)))-.5)+5.*(noise(vec2(P.y*.34,t*17.))-.5);
            float arc=max(air.z,phase==4?hall.z:.0);
            c+=hot*arc*(glow(gap,2.1)+.32*glow(gap,12.));
        }
        if(phase==1||phase==4){
            vec2 close=P+vec2(1.094*travel,187.);
            float post=abs(mod(close.x,1664.)-832.);
            float timing=glow(post,64.);
            c=mix(c,black,.87*solid(post-22.)+.06*timing);
            c+=oxide*glow(post-29.,2.)*.43;
        }
    }
    // Hot scale thrown tangentially off the wheel. Parallax rain marks run against the engine.
    vec2 grid=vec2(P.x+travel*1.42,P.y+.11*P.x+t*109.);
    vec2 index=floor(grid/vec2(78.,16.));
    float fleck=noise(index+.5);
    vec2 f=fract(grid/vec2(78.,16.))-.5;
    float fire=glow(f.y,.027)*step(abs(f.x),.12+.21*hall.z)*step(.88,fleck);
    c+=hot*fire*(.69+hall.z)*glow(P.y,112.);
    c+=paper*.064*fire;
    // Light passing the observation car. Roll the light through the print in three quarter-note lanes.
    float blade=abs(fract((P.x+.37*P.y+travel*1.113)/836.)-.51);
    float burst=glow(blade,.061)*(.026+.176*rods.y+.056*hall.w);
    c+=paper*burst*smoothstep(0.,.27,dot(c,vec3(.37,.54,.09)))*air.w;
    float rain=fract((xy.x*2.3+xy.y+travel*.0019)*118.);
    if(phase==5||phase==2||phase==7){
        vec2 streaks=vec2(P.x+.19*P.y,P.y+t*224.);
        float drop=glow(fract(streaks.x/14.)-.5,.033)*glow(fract(streaks.y/133.+noise(vec2(floor(streaks.x/14.)+.5,.5)))-.5,.099);
        c+=paper*drop*(.066+.26*air.y+.095*hall.x);
    }
    if(phase==3&&t>84.)c+=oxide*glow(rain-.23,.022)*.13*band.w;
    color=vec4(c,1.);
}
