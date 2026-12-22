#version 330
#include night
in vec2 uv;
out vec4 color;
uniform sampler2D stageImage,history;
uniform bool reset;
vec3 printCurve(vec3 c){
    c=max(vec3(0.),c-.009);
    return sqrt(clamp((c*(2.29*c+.068))/(c*(2.21*c+.78)+.18),0.,1.));
}
void main(){
    vec2 pos=(uv-.5)*vec2(1.777778,1.);
    int lens=int(cue.y);
    vec2 k=uv;
    float gate=1.,v=length(pos);
    float clip=1.;
    if(lens==1){
        // Three exposures from the same negative; outer panels dolly the other way.
        if(abs(pos.x)>.417){
            k.x=.5+(abs(pos.x)-.656)*.432*sign(pos.x);
            k.y=.5+(uv.y-.5)*.751+.07*score.z;
            gate*=.6;
        }
        clip*=smoothstep(.002,.009,abs(abs(pos.x)-.417));
    }else if(lens==3){
        vec2 box=floor(pos*vec2(4.,59.));
        float shift=(noise(box+.5)-.5)*solo.w;
        k.x+=shift*.087;
        k.x+=.014*score.w*step(.087,abs(pos.y));
    }else if(lens==5){
        float a=atan(pos.y,pos.x);
        float phase=score.y*.33;
        float r=.397+.025*cos(phase);
        float t=abs(fract((a+phase)*4./pi)-.5)*pi*.25;
        if(v>r){
            k=.5+vec2(cos(t+phase)*.5625,sin(t+phase))*(v-r+.161);
            gate*=.72;
        }
        clip*=smoothstep(.002,.006,abs(v-r));
    }
    if(lens==0 || lens==3)clip*=1.-smoothstep(.462,.465,abs(pos.y));
    if(lens==2)clip*=1.-smoothstep(.386,.39,abs(pos.y));
    k=.5+(k-.5)*(.965+.089*v*v);
    float aberration=.00083+.0016*band.z+.0084*solo.y;
    vec3 raw=textureLod(stageImage,k,0.).rgb;
    vec3 base=textureLod(stageImage,k,3.0).rgb;
    vec3 cloud=textureLod(stageImage,k,5.31).rgb;
    vec3 light=max(cloud-.19,vec3(0.));
    vec3 c=raw+.096*base+.16*light;
    c.r+=.61*(textureLod(stageImage,k+pos*aberration,0.).r-raw.r);
    c.b+=.54*(textureLod(stageImage,k-pos*aberration,0.).b-raw.b);
    vec3 flare=vec3(0.);
    for(int i=1;i<5;i++){
        vec2 d=vec2(.0086*float(i*i),.0);
        vec3 streak=textureLod(stageImage,k+d,2.18).rgb+textureLod(stageImage,k-d,2.18).rgb;
        flare+=max(vec3(0.),streak-.97)/float(i);
    }
    c+=flare*(.054+.069*club.y);
    if(lens==2){
        vec2 dir=normalize(pos+.0001)*vec2(.5625,1.);
        vec3 smeared=vec3(0.);
        for(int i=1;i<=7;i++){
            vec2 d=dir*float(i)*(.005+.013*kit.y+.008*club.y);
            vec3 h=textureLod(stageImage,k-d,1.).rgb;
            smeared+=max(h-vec3(.25),vec3(0.))*.089;
        }
        c+=mix(ink(),milk,.46)*smeared;
    }
    if(lens==3)c*=.82+.18*sin(uv.y*1250.);
    c*=gate*(1.-.58*smoothstep(.19,.94,v));
    c=printCurve(c*(cue.x==3.?1.29:.97));
    // Retain the silver through the first run; print only the shoulders of the negative on the second.
    float grey=dot(c,vec3(.33,.55,.12));
    if(score.x>=40.&&score.x<46.){
        vec3 silver=mix(vec3(.017,.012,.024),milk,smoothstep(.251,.941,grey));
        c=mix(c,silver,.79)+.077*ink()*ray(grey-.72,.041);
    }
    if(score.x>=88.&&score.x<96.){
        float cuts=smoothstep(.68,.94,grey);
        vec3 solar=mix(vec3(.032,.005,.012),vec3(.98,.083,.024),smoothstep(.199,.79,grey));
        solar=mix(solar,vec3(.94,.891,.81),ray(grey-.73,.034));
        solar*=1.-cuts*.89;
        float bleach=cue.x==3.?.26:.83;
        #ifdef MIRRORS
        if(cue.y==4.&&cue.x==5.)bleach=.49;
        #endif
        c=mix(c,solar,bleach);
    }
    c+=vec3(.003,.005,.01)+.021*(noise(gl_FragCoord.xy+floor(score.x*52.)*17.)-.5);
    c*=clip*(1.-smoothstep(111.77,111.996,score.x));
    if(reset){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);
    vec3 diff=c-old.rgb;
    float movement=max(max(abs(diff.r),abs(diff.g)),abs(diff.b));
    float limit=mix(.36,.124,smoothstep(.51,1.91,old.a));
    float amount=min(.91,limit/max(movement,.001));
    color=vec4(old.rgb+diff*amount,old.a*.91+movement*amount);
}
