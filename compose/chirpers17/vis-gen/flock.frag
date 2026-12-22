#version 330
in vec3 P,N,mark,atlas;
in float flare;
flat in int serial;
out vec4 color;
uniform vec4 clock,gates,choir,teeth,band,cue;
uniform sampler2D shadow;
uniform mat3 sun;
uniform vec3 eye;
uniform bool depthOnly;
float line(float x,float w){return exp(-abs(x)/w);}
void main(){
    if(depthOnly){color=vec4(0.);return;}
    float vis=.0;
    for(int i=0;i<4;i++){
        vec2 offset=vec2(i%2,i/2)-.5;
        vis+=.25*step(atlas.z-.00148,texture(shadow,atlas.xy+offset*.0014).r);
    }
    vec3 v=normalize(eye-P);
    vec3 n=normalize(N);if(dot(v,n)<.0)n=-n;
    vec3 l=transpose(sun)*vec3(0.,0.,1.);
    vec3 r=reflect(-v,n);
    float rim=pow(1.-abs(dot(n,v)),3.);
    float a=fract(serial*.61803399);
    float white=step(.929,a);
    float x=mark.x,y=mark.y;
    float g=sin(137.*y+19.*x+sin(117.*x)*.27);
    float light=max(0.,dot(n,l))*(.12+.88*vis);
    float slit=line(r.y-.26*sin(r.x*4.1+clock.y*.36),.047);
    float glint=pow(max(.0,dot(r,l)),27.);
    vec3 china=vec3(.791,.893,1.), oxide=vec3(.47,.008,.001),sky=vec3(.311,.394,.51);
    if(cue.y==1.){sky=vec3(.078,.681,.826);oxide=vec3(.21,.016,.036);}
    if(cue.y==2.){sky=vec3(1.,.13,.16);oxide=vec3(.56,.16,.031);}
    if(cue.y==3.){china=vec3(.611,.927,1.);oxide=vec3(.099,.153,.167);}
    if(cue.y==4.){sky=vec3(.256,.43,1.);oxide=vec3(.032,.061,.149);white=.61;}
    vec3 tint=mix(oxide,china,white);
    vec3 c=tint*(.057+.64*light)*(.43+.57*a);
    float iridescence=cos(19.*dot(n,v)+3.*a+1.82*y);
    c+=vec3(.014,.021,.038)*rim*(1.+iridescence);
    c+=sky*(.19*rim+.018*max(.0,-r.z))*(.52+.48*vis);
    c+=china*(vis*.87+.13)*(slit*.52+glint*2.46)*(1.+gates.w+choir.x);
    if(mark.z>.5){
        c=vec3(.009,.005,.005)+china*(.016+.062*light+.71*glint+.29*slit);
        c+=sky*rim*.34;
        c+=oxide*line(length(mark.xy)-.974,.011)*.42;
    }else{
        float hamon=line(abs(x)-.72-.046*g,.068);
        float spine=line(x,.034);
        float shoulder=line(y-.317,.017);
        c+=china*(hamon*.143+spine*.174+shoulder*.241)*(.171+light+.31*flare);
        c+=sky*line(y-fract(.33*clock.y+.081*serial),.03)*(.051+choir.y*.33);
        c*=.92+.08*g;
    }
    c+=tint*(.19*flare+.11*band.x+.19*teeth.x)*(.23+rim);
    if(serial==0&&flare>2.)c+=vec3(.81,.107,.004)*(.27+rim);
    color=vec4(max(vec3(0.),c),length(P-eye));
}
