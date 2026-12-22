#version 330
in vec2 uv;
uniform sampler2D src,grainMap;
uniform vec4 beat,kit,peal,trade,audio,cue;
uniform vec3 eye;
uniform mat3 camera;
uniform float lens;
out vec4 color;
float sq(float x){return x*x;}
float grain(vec2 p){return textureLod(grainMap,p/1024.,.0).r;}
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float luminance(vec3 c){return dot(c,vec3(.26,.64,.10));}
vec3 stock(vec3 v){return clamp((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0.,1.);}
const vec3 gold=vec3(1.,.57,.146),ember=vec3(1.,.106,.009),mint=vec3(.216,.68,.794),bone=vec3(.981,.896,.692);
void main(){
    vec2 px=1./vec2(textureSize(src,0));
    float salt=hash(gl_FragCoord.xy+floor(beat.x*120.));
    vec2 f=uv-.5;
    vec2 st=.5+f*(.951+.151*dot(f,f));
    float boil=grain(st*vec2(48.,26.)-vec2(.0,beat.x*18.))-.5;
    st.x+=.006*boil*max(.0,.56-uv.y)*(1.+kit.x);
    vec4 s=texture(src,st);
    float z=s.a;
    float focus=cue.w;
    float aperture=cue.x==3.?.048:.023;
    float blur=clamp(abs(1./max(.17,z)-1./focus)*aperture/px.y,0.,12.);
    vec3 c=s.rgb;
    vec3 glow=vec3(0.);
    float occ=0.,weight=1.;
    float contour=0.;
    // Aperture samples reject near silhouettes leaking over distant points.
    for(int i=0;i<12;i++){
        float j=float(i)+.5;
        float angle=j*2.39996+salt*.36;
        vec2 ray=vec2(cos(angle),sin(angle));
        vec4 v=textureLod(src,st+px*ray*blur*sqrt(j/12.),max(.0,log2(blur+.001)-1.85));
        float w=1.-smoothstep(.05*z,.29*z,z-v.a);
        c+=v.rgb*w;weight+=w;
        float dz=z-textureLod(src,st+px*ray*(j*2.2),1.).a;
        occ+=smoothstep(.009,.128,dz)*(1.-smoothstep(.31,1.28,dz));
        if(i<6){
            contour=max(contour,abs(z-textureLod(src,st+px*ray*2.,0.).a));
            float lod=float(i)+1.;
            glow+=max(vec3(.0),textureLod(src,st,lod).rgb-.25)*.075;
            vec2 spread=vec2(exp2(lod)*.0022,0.);
            glow+=max(vec3(.0),textureLod(src,st+spread,.6*lod).rgb+textureLod(src,st-spread,.6*lod).rgb-1.)*.014;
        }
    }
    c/=weight;
    c*=max(.18,1.-.063*occ);
    // Project the rotating high wheel onto the smoke. Integrate only to the first surface.
    vec3 d=transpose(camera)*normalize(vec3((st-.5)*vec2(3.55556,2.),-lens));
    float haze=0.,shaft=0.;
    float span=min(z,16.);
    for(int i=0;i<14;i++){
        float u=(float(i)+salt)/14.;
        vec3 q=eye+d*u*span;
        vec2 proj=q.xz+vec2(-.47,-.43)*(7.7-q.y);
        float a=atan(proj.y,proj.x)-beat.y*.38;
        float grille=smoothstep(-.16,.49,cos(a*12.));
        float vapour=grain(q.xz*1.3+vec2(.37*beat.y,.66*q.y-.9*beat.x));
        float density=exp(-.084*dot(proj,proj))*(.16+.84*grille)*(.11+vapour);
        haze+=density*span*.0045;
        shaft+=(.36+vapour)*exp(-.32*sq(q.y+2.84)-.093*dot(q.xz,q.xz))*span*.0048;
    }
    c+=mint*haze*(.46+peal.z)+gold*shaft*(.46+.47*kit.x)+glow*.73;
    // Out of focus spatter expands in the lens as it approaches.
    for(int i=1;i<5;i++){
        float j=float(i);
        vec2 p=f*vec2(12.,7.)*j-vec2(.33*sin(beat.x)+beat.y*j*.23,beat.x*(1.34+.47*j));
        float id=hash(floor(p)+j*24.);
        vec2 x=fract(p)-.5;
        float dotSize=.009+.18/sq(j);
        x.x+=.27*x.y;
        x.y/=1.+2.*trade.x;
        float speck=exp(-dot(x,x)/sq(dotSize));
        c+=step(.977,id)*gold*speck*(.36+j*.64)*(.17+kit.y+.59*audio.w+trade.x);
    }
    // Hot metal cools toward malachite and then cracks out of the mould in leaf.
    c*=(.77-1.11*dot(f,f))*(cue.x==1.?.84:1.);
    c=pow(stock(max(c-.006,.0)),vec3(.53));
    float l=luminance(c);
    float edge=smoothstep(.017,.18,contour);
    float heat=smoothstep(.196,.59,c.r-c.b);
    if(cue.y==1.){
        vec3 cyan=mix(vec3(.008,.023,.035),vec3(.6,.92,.93),pow(l,1.26));
        c=mix(cyan,c,heat*.93);
    }else if(cue.y==2.){
        c=mix(c,vec3(.026,.066,.074)+bone*l*.93,.36);
        c+=glow*.061;
    }else if(cue.y==3.){
        float tooth=grain(f*vec2(330.,521.));
        float paint=smoothstep(.32,.48,l+.19*tooth-.22*edge);
        vec3 glaze=mix(vec3(.032,.069,.086),vec3(.198,.673,.604),paint);
        glaze=mix(glaze,bone,smoothstep(.59,.69,l));
        c=mix(glaze,gold*(.41+.56*l),heat*.91);
    }else if(cue.y==4.){
        float grooves=.07*cos(1298.*f.y+11.*boil);
        float etch=smoothstep(.37,.51,l+grooves+.26*edge);
        c=mix(vec3(.027,.013,.018),bone*(.61+.46*salt),etch);
        c=mix(c,ember+gold*.27,heat*.79);
    }
    c+=(salt-.5)*.033;
    if(beat.x>99.){
        // The remains take the shape of the next cut as the last tone bends away.
        float close=smoothstep(99.19,99.88,beat.x);
        float slit=abs(f.y+.086*f.x);
        float fall=1.-close;
        c*=1.-smoothstep(.68*fall,.68*fall+.021,slit);
        c+=bone*close*exp(-sq(slit/.0031))*exp(-sq(f.x/.218));
    }
    c*=1.-smoothstep(99.83,99.99,beat.x);
    color=vec4(c,1.);
}
