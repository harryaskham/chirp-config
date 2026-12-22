#version 330
in vec2 st,wing;
in vec3 position,local;
uniform sampler2D atlas;
uniform vec4 music[8];
uniform float negative;
out vec4 density;
float sq(float a){return a*a;}
float bell(float a,float w){return exp(-sq(a/w));}
void main(){
    vec4 clock=music[0],wind=music[1],burr=music[2],cut=music[3],burn=music[4];
    float u=st.x,v=st.y,h=wing.y,left=step(wing.x,0.);
    float co=mix(wind.y,wind.x,left),saw=mix(cut.y,cut.x,left),arc=mix(burn.y,burn.x,left);
    vec4 lace=texture(atlas,st);
    vec3 n=cross(dFdx(position),dFdy(position));
    float face=abs(n.z)*inversesqrt(max(1.e-22,dot(n,n)));
    // Lamellae overlap like fish scales. Stop resolving them as soon as
    // the film grain becomes coarser than the ridges.
    vec2 sheet=st*vec2(86.,61.)+vec2(3.*sin(v*5.+u*4.),1.91*sin(u*7.));
    vec2 pitch=fwidth(sheet);
    sheet.x+=.5*mod(floor(sheet.y),2.);
    vec2 z=fract(sheet)-.5;
    float tooth=bell(z.x+.21-.47*z.y*z.y,.118)+.26*bell(z.y,.084);
    float ridges=(1.-smoothstep(.39,1.06,max(pitch.x,pitch.y)))*tooth;
    float bands=u+.014*sin(88.*v)+.03*sin(7.*v+3.*h)+.013*cos(22.*v);
    float edge=bell(bands-.845,.053)+.65*bell(bands-.933,.013)+bell(bands-.778,.011);
    float channel=bell(bands-.241-.11*sin(v*6.2),.197);
    float enamel=.18+.14*cos(34.*bands+3.*sin(23.*v))+.24*edge+.28*channel;
    vec2 p=(vec2(abs(local.x),local.y)-mix(vec2(.948,.362),vec2(.586,-.388),h))*mix(vec2(1.,1.26),vec2(1.19,1.07),h);
    float r=length(p),a=atan(p.y,p.x+.000001);
    // The notch is cut through the forewing only. On the smaller ocellus
    // leave a mirrored crescent around a black, off-centre pupil.
    float notch=smoothstep(.022,.053,abs(p.y-.24*p.x))+.91*step(p.x,0.);
    float pupil=1.-smoothstep(.104,.229,r);
    float ink=bell(r-.217,.029)+.88*bell(r-.088,.023);
    float pearl=bell(length(p-vec2(.032,.025)),.018)+.59*bell(r-.041,.005);
    float little=bell(fract(10.*v+.5)-.5,.148)*bell(u-.882,.029);
    float corona=bell(r-.135,.017)+.71*bell(r-.186,.006)+.31*bell(r-.198,.003);
    corona+=bell(r-.154,.037)*(.3+.21*cos(57.*a+11.*r));
    float lunule=bell(r-.098,.011)*smoothstep(-.11,.032,p.y+.37*p.x);
    corona*=mix(min(1.,notch),.51+.38*cos(a-1.45),h);
    corona+=pearl+little*.64;
    float rim=bell(v,.017)+bell(v-1.,.013)+bell(u-1.,.018);
    float bars=bell(fract(15.*v+.44*sin(8.*u))-.5,.231);
    float band=smoothstep(.0,.04,bands-.69)*(1.-smoothstep(.882,.915,bands));
    float island=smoothstep(.43,.88,bars+.31*band)*smoothstep(.14,.39,u);
    float pattern=(.051+.59*enamel+.32*ridges+.41*lace.w+.35*lace.z)*smoothstep(.01,.37,u)*(1.-.94*pupil);
    pattern*=.254+.89*island+.36*band;
    pattern*=.98-.89*ink;
    float angle=1.21+.36*cos(.61+3.*face+u*6.8+v*2.);
    float glint=bell(face-.81,.071)*(.47+.53*sin(12.*u+.71*clock.x));
    float light=co*(.29+1.9*bell(u-1.+co,.15))+saw*.83;
    float spark=arc*(.43+1.48*bell(u-.72+.19*burn.w,.18));
    float front=smoothstep(.0,.16,u);
    float molt=burn.z*(1.-negative)*smoothstep(.18,.93,bands);
    float silver=(pattern*.29+lace.x*.59+lace.y*.62+lace.z*.41+.47*rim)*front;
    silver+=(.19+.26*island)*bell(bands-.641,.013)+.27*little;
    silver*=1.-.893*pupil;
    silver*=mix(.83,1.31,1.-face)*(1.-molt*.82);
    float heat=front*(.017+lace.y+lace.x*.36+.56*lace.z+lace.w*.52+rim*.64);
    float ruby=(corona+.6*lunule)*(.19+.94*music[5].w+.66*burr.x+.91*co);
    density=vec4(silver+.41*corona+.64*lunule,
         (.76*pattern*angle+.21*glint+.24*edge+.16*rim+.26*band*bars)*(1.-molt),
         heat*(light+.17*burr.y+spark*1.81)+ruby+arc*corona*2.5,
         (.167+pattern+lace.x+.3*rim+.34*pupil)*(1.-.57*molt));
}
