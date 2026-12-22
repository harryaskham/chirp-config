#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D src;
uniform vec4 clock,kit,band,calls,cut;
uniform vec3 level;
uniform float lens, pursuit;
uniform mat3 camera;
uniform vec3 eye;
uniform vec4 rings[4]; // XZ of the contact in the moving set, seconds, attack
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float sq(float v){return v*v;}
float luma(vec3 v){return dot(v,vec3(.29,.57,.14));}
const vec3 vermilion=vec3(1.,.074,.018),bone=vec3(1.,.88,.67);
// In the low two-shot the four youngest contacts are actual prints of
// reflected paws. Capillary wave packets refract in camera space. Far
// gradients are too thin to resolve, so taper them before the horizon.
vec3 wake(vec2 st){
    vec3 ray=transpose(camera)*vec3((st-.5)*vec2(3.555556,2.),-lens);
    if(ray.y>=-.016)return vec3(0.);
    float dist=-eye.y/ray.y;
    if(dist>9.)return vec3(0.);
    vec2 at=eye.xz+ray.xz*dist;
    vec3 v=vec3(0.);
    for(int i=0;i<4;i++){
        vec4 ring=rings[i];
        if(ring.w<=0.)continue;
        vec2 delta=(at-ring.xy)*vec2(.83,1.);
        float r=length(delta);
        float x=r-(.026+ring.z*3.44);
        float amplitude=ring.w*exp(-ring.z*6.4-sq(x*4.9));
        vec2 radial=delta/max(.001,r);
        float slope=sin(24.*x-7.*ring.z);
        vec3 offset=camera*vec3(radial.x,0.,radial.y);
        v.xy+=amplitude*slope*vec2(offset.x*.62,radial.y);
        v.z+=amplitude*exp(-sq(22.*x));
    }
    return v*pursuit*(1.-smoothstep(4.,8.,dist));
}
void main(){
    vec2 f=uv-.5;
    vec2 px=1./vec2(textureSize(src,0));
    float t=clock.y;
    float grain=hash(gl_FragCoord.xy+floor(clock.x*80.));
    vec2 st=.5+f*(.957+.107*dot(f,f));
    float h=dot(vec3(f*vec2(1.7778,1.)*2.,-lens),level);
    float shake=hash(vec2(floor(st.y*151.),floor(clock.x*48.)))-.5;
    float old=texture(src,st).a;
    float under=old>75.?1.:0.;
    if(under>.0)st.x+=shake*clamp(-.018*h,.002,.011)*(.53+clock.w+calls.z);
    vec3 swell=vec3(0.);
    if(pursuit>0. && old>45.){
        swell=wake(st);
        vec2 refracted=st+swell.xy*vec2(.014,.028);
        if(textureLod(src,refracted,0.).a>45.)st=refracted;
    }
    vec4 s=texture(src,st);
    vec3 c=s.rgb+vec3(.76,.94,1.)*swell.z*.42;
    float depth=s.a;
    vec3 halo=vec3(0.);
    float ao=0.,edge=0.;
    vec2 dir=vec2(.99,.062)*(.8+band.z);
    for(int i=1;i<=6;i++){
        float a=float(i);
        vec3 fog=textureLod(src,st,a).rgb;
        halo+=.088*max(vec3(.0),fog-.51);
        vec2 off=dir*a*.002;
        vec3 streak=textureLod(src,st+off*2.1,a*.45).rgb;
        halo+=.044*max(vec3(.0),streak-.71);
        vec2 pair=vec2(cos(2.4*a),sin(2.4*a));
        float delta=depth-texture(src,st+pair*px*(2.1*a)).a;
        ao+=smoothstep(.022,.17,delta)*(1.-smoothstep(.39,1.5,delta));
        edge=max(edge,abs(depth-texture(src,st+pair*px*1.33).a));
    }
    c*=1.-ao*.115;
    c+=halo;
    float bevel=smoothstep(.044,.31,edge);
    float blood=smoothstep(.24,.49,c.r-c.g);
    float body=1.-smoothstep(26.,49.,depth);
    c*=.95+.44*body;
    c=pow((c*2.18+.013)*c/(c*(2.24*c+.69)+.112),vec3(.51));
    float l=luma(c);
    float hatch=sin((f.x*1.78+f.y*.83)*743.+.82*grain);
    if(cut.x==1.){
        float paper=smoothstep(.25,.39,l+.055*hatch+.055*grain-.16*bevel);
        c=mix(vec3(.014,.009,.018),bone*(.83+.16*grain),paper);
        c=mix(c,vermilion,blood);
    }else if(cut.x==2.){
        vec3 negative=vec3(.045,.057,.077)+vec3(.72,.83,.81)*(.28*l+.77*bevel*body+.21*step(.68,l));
        c=mix(negative,vermilion,blood);
        c+=vec3(.93,.92,.81)*smoothstep(.81,.89,l);
    }else if(cut.x==3.){
        float ink=smoothstep(.064,.2,l-.14*bevel+.046*hatch);
        c=mix(vec3(.01,.01,.015),mix(vermilion,bone,l*.47),ink);
        c=mix(c,bone,blood*body);
    }else if(cut.x==4.){
        c=mix(vec3(.005,.009,.014),vec3(.68,.83,.91),smoothstep(.09,.78,l));
        c=mix(c,vermilion,blood*body);
        c+=bone*bevel*.086;
    }
    // A copperplate triptych during the parallel hunt, three exposures of the same course.
    if((clock.x>=56.&&clock.x<58.) || (clock.x>=94.&&clock.x<96.)){
        float rail=abs(f.x);
        float margin=step(.246,rail);
        vec2 witness=vec2(.5+(rail-.35)*1.64+.036*calls.y,st.y);
        vec3 ghost=textureLod(src,witness,.3).rgb;
        float ghostLight=smoothstep(.036,.49,luma(ghost));
        vec3 negative=mix(vec3(.01,.008,.016),bone,1.-ghostLight);
        negative=mix(negative,vermilion,smoothstep(.22,.51,ghost.r-ghost.g));
        c=mix(c,negative,margin);
        c*=smoothstep(.002,.009,abs(rail-.246));
    }
    // Windblown cinders and long lenses panning through out-of-focus reeds.
    for(int j=1;j<=3;j++){
        float i=float(j);
        vec2 q=vec2(f.x+.087*f.y,f.y)*vec2(12.,25.)+vec2(t*1.56,clock.x*.23);
        q=q*i+vec2(15.61*i,-18.34*i);
        float seed=hash(floor(q));
        vec2 d=fract(q)-.5;
        float ash=exp(-sq(d.x*(4.+5.*(1.-clock.z)))-sq((d.y+.21*d.x)*22.));
        c+=mix(vermilion,bone,seed)*ash*step(.902,seed)*(.32+.56*kit.y+.45*band.w);
    }
    float reed=fract(uv.x*.77+f.y*.07+clock.y*.74);
    c*=1.-.63*exp(-sq((reed-.52)*34.))*clock.z*step(.5,mod(cut.z,3.));
    // Occluding bars slide up at release, then hang like teeth when the pack stops.
    if(clock.x<2. || (clock.x>=80. && clock.x<84.)){
        float gateTime=clock.x<2.?clock.x:clock.x-80.;
        float rise=clock.x<2.?smoothstep(.12,1.66,gateTime):1.-smoothstep(.12,3.65,gateTime);
        float section=floor(uv.x*13.);
        float point=fract(uv.x*13.)-.5;
        float end=uv.y+(.02+.11*hash(vec2(section,0.)))-rise*1.21+.042*kit.x;
        float rod=1.-smoothstep(.082,.14,abs(point));
        rod*=smoothstep(.0,.032,end-.39*abs(point));
        float flare=exp(-sq((point+.09)*32.));
        c=mix(c,vec3(.012,.008,.011)+vermilion*flare*(.36+.53*kit.x),rod);
    }
    float gate=1.-smoothstep(139.61,139.98,clock.x);
    float matte=mix(.405,.488,step(1.5,cut.x));
    c*=clamp(1.04-.88*dot(f,f),.28,1.);
    c+=(grain-.5)*.054;
    c*=1.-smoothstep(matte,matte+.003,abs(f.y));
    color=vec4(c*gate,1.);
}
