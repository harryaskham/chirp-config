#version 330
uniform mat3 basis,sun;
uniform vec3 eye;
uniform float lens,pitch;
uniform vec4 score[12];
uniform int passID;
in vec3 point,normal,tag;
out vec3 world,N,local;
flat out vec4 label;
flat out vec3 stroke;
const float pool=-1.13;
void main(){
    int part=int(tag.y+.5),i=part%5;
    if(part>=20)i=part>=31?part-31:part>=26?part-26:part-20;
    float t=score[7].x,m=score[7].y,k=float(i)-2.,heat=0.,ink=0.;
    vec3 p=point,n=normal;
    if(part<15){
        vec4 act=score[i];
        float jump=act.x-.069*act.z+.016*score[8].y;
        jump+=(1.-m)*(.066*score[9].y-.183*score[9].z)*sin(1.57*k);
        float invert=0.;
        if(passID==2 && (part==7||part==12)){
            float outcast=smoothstep(6.75,7.85,t);
            jump=mix(jump,-1.65,outcast);p.z+=outcast*.52;
            invert=outcast*3.141593;
        }
        if(part>=5){
            // The passenger seeks its reflection as the last car descends.
            float tilt=(.019+.054*m)*sin(2.*t+i*1.)+.113*act.z+invert;
            float c=cos(tilt),s=sin(tilt);mat2 r=mat2(c,s,-s,c);
            float pull=smoothstep(.082,.276,abs(p.x))*smoothstep(-.08,.19,p.y);
            p.y+=pull*(.034*sin(t*3.15+2.*float(i))-.104*act.z);
            p.xy=r*p.xy;n.xy=r*n.xy;
            if(part>=10){
                float u=clamp(abs(p.x)/.29,0.,1.);
                p.y+=u*(.031*sin(u*12.+t*10.+i*1.)+.052*act.y+.07*score[9].w-.061);
                p.z+=.036*sin(u*9.+t*4.)*u;
            }
        }
        p.xy+=vec2(k*pitch,jump);heat=act.y;ink=act.w;
    }else if(part<20){
        p.x+=k*pitch;
        heat=score[i].y;
    }else if(part<26){
        float impulse=score[5+i/4][i%4];
        p.x+=(k-.5)*pitch;
        p.y+=.099*impulse;
        heat=impulse;
    }else if(part<36){
        p.x+=k*pitch;
        if(part<31)p.y+=score[i].x-.148*sign(p.y)*score[8].z;
        else p.y+=score[i].x*1.47+score[9].w*.146;
        heat=score[i].y;
    }else if(tag.x==11.)heat=score[8].x;
    local=point;world=p;N=n;
    label=vec4(tag.x,float(part),tag.z,k);
    stroke=vec3(heat,ink,float(passID));
    if(passID==2)p.y=2.*pool-p.y;
    vec3 q=basis*(p-eye);
    if(passID==0){q=sun*p;gl_Position=vec4(q.xy/vec2(4.52,3.42),-q.z/12.,1);}
    else gl_Position=vec4(q.xy*vec2(1.125,2.)*lens,-1.003*q.z-.12,-q.z);
}
