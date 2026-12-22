#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D chart;
float blend(float a,float b,float k){
    float u=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,u)-k*u*(1.-u);
}
float egg(vec2 p,vec2 r){return (length(p/r)-1.)*min(r.x,r.y);}
float finger(vec2 p,vec2 a,vec2 b,float w,float curve,out vec2 st){
    vec2 d=b-a;float u=clamp(dot(p-a,d)/dot(d,d),0.,1.);
    vec2 axis=normalize(d),crosswise=vec2(axis.y,-axis.x);
    vec2 q=p-a;
    float x=dot(q,crosswise)+curve*sin(3.14159*u),y=dot(q,axis);
    st=vec2(x,y-length(d));
    w*=1.-.17*u+.049*cos(14.*u)-.055*cos(9.*u)+.018*sin(31.*u);
    return length(vec2(x,y-length(d)*u))-w;
}
float roll(float x,float a){float z=clamp(x/a,-6.,6.);return exp(-z*z);}
// Integrated cortical thickness of a waisted bone, in the ray perpendicular
// to the pane. The joint flares; the marrow doesn't reach the end caps.
float phalanx(vec2 p,vec2 a,vec2 b,float width){
    vec2 d=b-a;
    float t=clamp(dot(p-a,d)/dot(d,d),0.,1.);
    float x=length(p-a-t*d);
    float end=roll(t,.214)+roll(t-1.,.214);
    float r=width*(.59+.37*end);
    float outer=sqrt(max(0.,r*r-x*x));
    float inner=sqrt(max(0.,(r*.69)*(r*.69)-x*x))*(1.-.81*end);
    return (outer-inner*.76)/width;
}
void main(){
    vec2 p=(uv-.5)*vec2(1.66,2.45);
    float n=texture(chart,uv*2.91).r-.5;
    float pores=texture(chart,uv*5.37).r-.5;
    p+=.0031*vec2(n,pores);
    float palm=egg(p-vec2(.004,-.146),vec2(.313,.359));
    palm=blend(palm,egg(p-vec2(-.02,.036),vec2(.31,.15)),.063);
    float base=egg(p-vec2(.176,-.274),vec2(.182,.238));
    palm=blend(palm,base,.041);
    float wrist=abs(p.x-.08+.13*(p.y+.48))-(.188+.082*abs(p.y+.49));
    palm=blend(palm,max(wrist,p.y+.32),.088);
    vec2 a[5]=vec2[5](vec2(-.257,.014),vec2(-.106,.093),vec2(.048,.111),vec2(.213,.054),vec2(.244,-.189));
    vec2 b[5]=vec2[5](vec2(-.41,.392),vec2(-.21,.62),vec2(.07,.725),vec2(.359,.603),vec2(.58,.091));
    float radii[5]=float[5](.061,.074,.077,.075,.094);
    float pad=0.,ribs=0.,creases=0.,which=0.,bone=0.;
    vec2 digit=vec2(0.);
    for(int i=0;i<5;i++){
        vec2 st;
        float f=finger(p,a[i],b[i],radii[i],.008*float(i-2),st);
        palm=blend(palm,f,i==4?.07:.029);
        float j=float(i);
        vec2 v=(b[i]-a[i]);
        vec2 seat=vec2(.037+.063*(j-1.74),-.388+.036*sin(1.2*j));
        float w=.031+.004*sin(j*.82);
        bone+=phalanx(p,seat,a[i]-.09*v,w*1.24);
        if(i==4){
            bone+=phalanx(p,a[i]+.091*v,a[i]+.5*v,w*1.29);
            bone+=phalanx(p,a[i]+.676*v,b[i]-.012*v,w*1.12);
        }else{
            bone+=phalanx(p,a[i]+.064*v,a[i]+.399*v,w*1.13);
            bone+=phalanx(p,a[i]+.54*v,a[i]+.719*v,w*.99);
            bone+=phalanx(p,a[i]+.84*v,b[i]-.009*v,w*.81);
        }
        if(f<.021){which=j+1.;digit=st;}
    }
    {
        float j=which-1.;
        vec2 st=digit;
        vec2 locus=st+vec2(.012*sin(j*3.8),.044+.011*cos(4.*j));
        locus.x+=.08*sin(j+1.)*locus.y+.004*sin(59.*locus.y);
        float d=length(locus*vec2(.88+.11*cos(j),.65+.14*sin(2.*j)));
        if(which>0.){
            float u=(st.y+.17-.09*st.x+1.29*st.x*st.x)/(j==4.?.131:.181);
            float spiral=atan(locus.y,locus.x)*sign(cos(3.*j));
            float loops=d*672.+spiral+1.38*sin(st.x*75.+j)+.56*sin(st.y*33.);
            pad=roll(d,.083)+.63*roll(u+.49,.36);
            creases=roll(abs(fract(u+.5)-.5),.027)+.42*roll(abs(fract(u+.55)-.5),.021);
            ribs=.5+.5*sin(loops+.38*n);
        }
    }
    if(which==0.){
        float y=p.y+.043+.13*p.x-.72*p.x*p.x;
        float d=length((p-vec2(.321,-.328))*vec2(1.,.83));
        pad=.58*roll(d,.221)+.71*roll(length(p-vec2(-.162,-.271)),.13);
        creases=roll(y,.006)+roll(y+.017,.002)+roll(d-.303,.006)+roll(p.y+.18-.38*p.x,.005)+.56*roll(p.y+.478-.09*p.x,.004);
        ribs=.5+.5*sin(493.*d+3.3*sin(p.y*33.)+n);
    }
    float grease=clamp(.17+.71*pad+.31*n-.62*creases+.14*pores,0.,1.);
    for(int i=0;i<8;i++){
        float j=float(i%4);
        vec2 center=vec2(-.049+.082*j+.017*float(i/4),-.447-.068*float(i/4)+.012*sin(4.7*j));
        vec2 s=(p-center)/vec2(.039+.004*cos(j*4.),.034);
        float r=dot(s,s);
        bone+=.41*sqrt(max(0.,1.-r))+.17*roll(r-.71,.24);
    }
    bone+=phalanx(p,vec2(-.013,-.607),vec2(.116,-1.01),.079);
    bone+=phalanx(p,vec2(.183,-.573),vec2(.217,-1.01),.061);
    // The optical pass keeps the finger ID; the second pass stores
    // cortical thickness, skin folds and contact pressure separately.
#ifdef BONE
    color=vec4(bone*(.83+.26*pores),creases,pad,0.);
#else
    color=vec4(palm,grease,ribs,which);
#endif
}
