#version 330
in vec3 P,N,local;
flat in vec3 tag,scale;
uniform sampler2D chart,shadow;
in vec3 tap;
uniform mat3 sun;
uniform bool depthOnly;
uniform vec4 wire;
uniform vec3 eye;
uniform vec4 clock,hits,load,call,band,answer,delay,cue;
out vec4 color;
float noise(vec2 p){return textureLod(chart,p/512.,0.).r;}
float peak(float x,float w){return 1./(1.+x*x/(w*w));}
void main(){
    if(depthOnly){color=vec4(0.);return;}
    vec3 v=eye-P;float d=length(v);v/=max(.0001,d);
    vec3 n=dot(v,N)<0.?-N:N;
    vec3 r=reflect(-v,n);
    int m=int(tag.x);
    float side=step(.0,P.y);
    float energy=mix(answer.w,hits.z,side);
    float flare=mix(delay.y,call.x,side);
    float power=max(.01,tag.y);
    float id=tag.z;
    vec3 u=abs(local)/scale;
    vec2 st=u.z>max(u.x,u.y)?local.xy:u.x>u.y?local.zy:local.xz;
    vec2 p=st+vec2(.27,.439)*id;
    float patina=noise(p*vec2(7.,1.67));
    float fine=noise(p*vec2(56.,286.));
    float rim=pow(max(.0,1.-abs(dot(v,n))),3.);
    vec3 ice=vec3(.27,.61,1.);
    vec3 fire=vec3(.291,1.,.092);
    if(cue.y==1.){fire=vec3(1.,.174,.034);ice=vec3(.541,.691,.862);}
    if(cue.y==2.){fire=vec3(1.,.81,.36);ice=vec3(.124,.579,.51);}
    if(cue.y==3.){fire=vec3(.166,1.,.836);ice=vec3(.16,.24,.71);}
    if(cue.y==4.){fire=vec3(1.,.19,.039);ice=vec3(.211,.49,1.);}
    float glint=peak(r.y-.13*sin(r.x*3.+clock.y*.19),.087);
    float key=pow(max(.0,dot(r,normalize(vec3(.38,side-.5,.68)))),24.);
    float slot=peak(abs(r.x)-.47,.024);
    float cut=peak(fract(st.y*4.)-.51,.047);
    vec3 c=vec3(.007,.011,.021)*(.27+.61*patina);
    c+=ice*(.027*glint+.033*rim+.019*slot+.064*key);
    c+=fire*(.038*glint+.091*key+.016*rim)*(.39+power);
    if(m==0){
        vec2 cell=p*vec2(2.643,3.3);
        vec2 part=abs(fract(cell)-.5);
        float mask=step(part.x,.317)*step(part.y,.159);
        float lit=noise(floor(cell)+.5);
        float windows=mask*smoothstep(.69,.71,lit);
        float beam=peak(P.y-7.*sin(.27*clock.y+.1*P.z),.31);
        c+=mix(ice,fire,lit)*windows*(.059+.19*power+beam*.61+.21*energy);
        c*=.61+.41*step(.02,part.x);
    }else if(m==1||m==2||m==3){
        float screw=length(abs(local.xy)-scale.xy+min(.089,scale.x*.21));
        c+=ice*peak(screw-.038,.004)*.31;
        c*=.7+.4*patina+.19*fine;
        c+=ice*(.061+.59*key+.18*glint+.15*slot+.17*rim)*(m==2?1.:.38);
        c+=fire*glint*(.078+.33*power)*(.43+.71*fine);
        c*=.71+.29*step(.036,fract(st.x*6.+st.y*.051));
        if(m==3){
            float trace=peak(abs(u.x)-.791,.018)+peak(abs(u.y)-.79,.021);
            c+=fire*(.051+.43*trace+.079*cut)*(.16+power+load.w);
            c*=.41+.59*step(abs(u.x),.92);
        }
    }else if(m==4){
        float ridges=step(.83,fract((local.x+local.y+local.z)*13.3));
        float facade=1.-smoothstep(.034,.119,min(scale.x,min(scale.y,scale.z)));
        float floorlight=.19+.81*facade;
        c=fire*(.032+power*power*.76+energy*.18+flare*.57)*floorlight;
        c+=vec3(.56,.74,1.)*pow(min(power,1.),5.)*.93*floorlight;
        c*=.73+.27*ridges;
        if(facade<.5)c+=fire*(.31+.77*power)*peak(abs(u.y)-.74,.039);
    }else if(m==6){
        // White core in oil-blue glass. Alternate metal-wound strands.
        vec3 jacket=mix(ice,fire,.3+.28*id);
        float copper=.19+.69*smoothstep(.31,.63,fract(13.*P.x+.22*u.y));
        c=mix(jacket,vec3(1.,.91,.78),min(.88,power*.71))*
            (.23+2.16*power*power)*(.51+copper);
        c+=ice*peak(u.y-.73,.13)*.51;
    }else c=vec3(.001,.002,.003)+fire*rim*.054;
    c*=.67+.44*fine;
    c*=.58+.42*abs(dot(n,normalize(vec3(.3,.67,.83))));
    float exposed=.0;
    for(int j=0;j<4;j++){
        vec2 delta=(vec2(j%2,j/2)-.5)/1180.;
        exposed+=.25*step(tap.z-.00065,textureLod(shadow,tap.xy+delta,0.).r);
    }
    if(m!=4){
        vec3 lamp=transpose(sun)*vec3(0.,0.,1.);
        float grazed=pow(max(.0,dot(r,lamp)),12.);
        float bounce=peak(abs(P.x)-4.,1.1)*peak(P.y,.81);
        c*=.49+.51*exposed;
        c+=fire*exposed*(.097*max(0.,dot(n,lamp))+.36*rim+.39*grazed);
        c+=fire*bounce*(.019+.067*band.y);
        if(m==5)c*=.29;
    }
    if(abs(P.y)<.041&&abs(P.x)<.88&&m==1){
        float road=peak(r.x+patina*.14-.07,.047);
        c+=fire*(.04+.41*power)*(.4+.6*patina)*road;
        c+=ice*glint*.07;
    }
    if(wire.x>0. && m<4){
        // The live filament throws its own moving pool onto the machine.
        bool end=clock.x>=124.;
        float h=end?1.92:(clock.x>=118.?1.85:-1.93);
        float gap=end?5.78:4.67;
        float y=h-(1.-wire.x)*8.2+
            (end?1.47*wire.y-1.4:2.92*wire.y-1.37)*cos(1.570796*clamp(P.x/gap,-1.,1.));
        vec3 to=vec3(clamp(P.x,-gap,gap),y,end?-11.82:-10.65)-P;
        float d2=dot(to,to);
        vec3 light=to*inversesqrt(max(.00001,d2));
        float fresnel=.17+.55*rim+.81*pow(max(.0,dot(r,light)),6.);
        c+=ice*fresnel*wire.x*(.11+.51*wire.z+.32*wire.w)*
            (.19+.81*max(.0,dot(n,light)))/(1.+.086*d2);
    }
    #ifdef CLERESTORY
    if(clock.x>=96.&&clock.x<104.)
        c=pressLight(c,m,P,n,v,r,local,scale,tag,exposed,fine);
    #endif
    #ifdef PLASMA
    if(clock.x>=16.&&clock.x<20.)
        c=arcLight(c,m,P,n,v,r,local,tag,fine,exposed);
    #endif
    float fog=1.-exp(-.012*d);
    c=mix(c,ice*.051+fire*.012,fog*fog);
    color=vec4(c,d);
}
