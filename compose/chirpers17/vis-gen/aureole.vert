#version 330
uniform vec4 cue[10];
uniform mat3 basis,sun;
uniform vec3 eye;
uniform float lens;
uniform bool depthOnly;
in vec3 at,normal,tag;
out vec3 world,n,stock;
out float heat,cold;
flat out int kind,part;
const float pi=3.141592654;
mat2 spin(float x){float c=cos(x),s=sin(x);return mat2(c,s,-s,c);}
void main(){
    vec4 clock=cue[0],tone=cue[1],drum=cue[2],gate=cue[3],drop=cue[9];
    float t=clock.x,turn=drop.w;
    stock=at;
    vec3 p=at;n=normal;
    kind=int(tag.x);part=int(tag.y);
    heat=0.;cold=0.;
    float a=atan(p.y,p.x);
    if(part==1){
        float yaw=-turn*.39-.044*drum.z;
        p.xy=spin(yaw)*p.xy;n.xy=spin(yaw)*n.xy;
        heat=.08+.35*drum.z+.63*drop.y;
    }else if(part==2){
        // Two counter-waves on the continuous pick. The sleeve remains
        // physical, even when the output gate blanks its incandescence.
        float r=length(p.xy);
        float warp=(.026+.29*tone.x+.054*tone.y)*sin(6.*a-7.*t);
        float ripple=.075*sin(12.*a+5.*t+.4*sin(turn))+.029*sin(28.*a-19.*t);
        p.xy*=1.+(warp+ripple+.37*drop.x-.14*drum.x)/r;
        p.z+=.51*warp+.314*cos(4.*a+3.12*t)+.096*drum.y;
        p.xy=spin(.45*turn)*p.xy;
        n.xy=spin(.45*turn)*n.xy;
        heat=(.29+tone.y*(1.-.6*gate.z)+.56*drum.x)*(1.-.98*max(gate.x,gate.y));
        cold=tone.z;
    }else if(part==3){
        float yaw=turn*.76+.12*tone.x+.24*drop.z;
        p.xy=spin(yaw)*p.xy;n.xy=spin(yaw)*n.xy;
        heat=.076+drum.w*.61+drop.y;
        cold=.83;
    }else if(part>=10){
        int j=part%10;
        vec4 tap=cue[4+(j%5)];
        float side=j<5?1.:-1.;
        float angle=(float(j)-2.)*.62831853+1.5707963-.086+.092*turn+.36*drop.z;
        if(part<30){
            float tilt=.16*side*(.4+tap.y)+.52*tap.z;
            p.x-=2.34;
            p.xy=spin(tilt)*p.xy;
            n.xy=spin(tilt)*n.xy;
            p.x+=2.41-.78*tap.y-.21*drum.x+.34*drop.z;
            p.z+=.113*side*gate.w+.08*tap.y;
            heat=.017+1.51*tap.x+.38*tap.z+drop.y*.91+tap.w*.06;
        }else{
            p.x+=.13*tap.y+.097*drum.x;
            heat=.112+.59*tap.x+.31*drum.y+.76*drop.y;
        }
        p.xy=spin(angle)*p.xy;n.xy=spin(angle)*n.xy;
        cold=clamp(.23-.21*side+.6*tap.z+.52*tone.z,0.,1.);
    }else if(part==5||part==6){
        float height=-.83+.74*clock.y+.27*clock.z-.42*drop.x;
        float wind=sin(4.07*t-7.*at.y)+.21*sin(14.*t-23.*at.y);
        if(part==5)p.x+=.037*wind*smoothstep(.17,.56,.19-at.y);
        else{
            p.y+=at.x*(.146*sin(4.*t-6.*at.x)+.071*cos(14.*t-12.*at.x)+.12*drum.y);
            p.z+=at.x*(.146*cos(3.*t-4.*at.x));
        }
        p.xy=spin(.086*cos(2.4*t)+.067*drum.y-1.986*clock.w)*p.xy;
        p+=vec3(.067*sin(3.1*t),height+.027*sin(4.5*t)+.12*clock.w,.81+.1*cos(2.3*t));
        heat=.71+drum.x;
    }else{
        heat=.044+.066*drum.z+.15*drum.y;
        cold=.94;
    }
    world=p;
    vec3 q=basis*(p-eye);
    if(depthOnly){
        q=sun*p;
        gl_Position=vec4(q.xy/6.,-q.z/12.,1.);
    }else gl_Position=vec4(q.xy*vec2(1.125,2.)*lens,-1.002*q.z-.086,-q.z);
}
