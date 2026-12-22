#version 330
uniform sampler2D chart,plate,pane,history;
uniform vec4 score[12];
uniform bool reset;
in vec2 uv;
out vec4 result;
vec3 image(vec2 p,float level){
    vec4 q=textureLod(pane,p,level);
    return q.rgb+(1.-q.a)*textureLod(plate,p,level).rgb;
}
float edge(float x,float w){return 1.-smoothstep(w,w+.001,abs(x));}
void main(){
    float t=score[7].x,m=score[7].y;
    vec2 p=uv,px=1./textureSize(history,0);
    vec2 a=abs(uv-.5);
    float grain=texture(chart,uv*vec2(2.5,1.4)+fract(floor(t*60.)*vec2(.251,.573))).r;
    float stain=texture(chart,uv*.117).r;
    float wave=textureLod(plate,p,0.).a;
    float roll=texture(chart,vec2(.087*p.x,p.y)+vec2(.041*t,-.125*t)).r;
    if(m>.5){
        float energy=.0023+.007*score[8].x+.008*score[8].y+.012*score[9].w;
        float pulse=sin(196.*p.y+8.*t+sin(p.x*29.));
        p+=wave*vec2(roll-.5,.5*pulse+roll-.5)*energy;
        p.y+=.0015*score[8].y;
    }else{
        p+=vec2(score[10].x*.012,.0021*score[8].y+.0007*(grain-.5));
    }
    vec3 c=image(p,0.);
    vec3 glow=image(p,3.)*.57+image(p,5.)*.43;
    float dark=dot(c,vec3(.21,.68,.11));
    
    vec3 fog=vec3(.118,.324,.42);
    if(m<.5){
        // Broken edge of a gold separation plate, with two crossed ink screens.
        float screens=sin(782.*p.x+353.*p.y)*sin(489.*p.y-260.*p.x);
        float tooth=texture(chart,p*.69).r;
        float edgeInk=smoothstep(.14,.53,fwidth(dark));
        c=mix(c,vec3(.006,.027,.027),(.41+.13*screens)*edgeInk);
        c+=.064*glow+.069*max(glow-.37,0.);
        c=pow(max(c,0.),vec3(.88))*(.91+.08*tooth+.052*screens+.132*stain);
        c+=vec3(.027,.017,.006)*stain;
        float rule=max(edge(a.x-.485,.00071),edge(a.y-.474,.0011));
        rule+=.63*max(edge(a.x-.479,.00052),edge(a.y-.463,.00051));
        float end=smoothstep(.432,.456,a.y);
        float pairs=edge(fract((p.x-.5)*65.)-.5,.059)*end*step(a.y,.461);
        float fillet=edge(abs(a.x-.458)*1.778+abs(a.y-.426)-.049,.00168);
        float line=min(1.,rule+pairs+fillet);
        c=mix(c,vec3(.011,.047,.041),smoothstep(.476,.477,a.y)+smoothstep(.486,.487,a.x)*(1.-smoothstep(.474,.476,a.y)));
        c=mix(c,vec3(.97,.621,.194),line*.87);
    }else{
        vec3 light=textureLod(plate,p+vec2(0.,.076),5.).rgb;
        float haze=.021+.032*stain+.034*score[10].x;
        c+=light*haze;
        c=c*(1.-.44*wave)+.096*wave*fog*(.58+roll);
        c+=.061*glow+.28*max(glow-.39,0.);
        float beam=sin(63.*p.x+4.1*p.y+.91*t);
        c+=fog*(.019+.078*score[10].y+.053*score[10].z)*(.38+.62*beam*beam);
        float embers=0.;
        for(int j=0;j<3;j++){
            float i=float(j);vec2 grid=p*vec2(105.,53.)/(1.+i*.79)+vec2(t*(.34+i*.11),-t*(1.186+i*.77));
            float seed=texture(chart,(floor(grid)+.5)/512.).r;
            vec2 q=fract(grid)-.5;q.x+=.17*sin(31.*seed+t*2.);
            embers+=smoothstep(.934,.982,seed)*exp(-dot(q,q)*(93.+i*114.));
        }
        c+=vec3(1.1,.56,.217)*embers*(.47+.71*score[8].x+.68*score[8].w);
        c*=.79;
        c*=1.-.73*smoothstep(.35,.51,a.y);
        c*=1.-.46*score[7].w*smoothstep(.14,.24,a.x);
    }
    c*=1.07-.67*dot(a,a);
    c=(c*(2.08*c+.114))/(c*(2.02*c+.61)+.19);
    c=pow(clamp(c,0.,1.),vec3(m<.5?.554:.61));
    if(!reset)c=mix(c,texture(history,p).rgb,.146);
    if(m>.5)c*=1.-smoothstep(.451,.456,a.y)*smoothstep(0.,.86,t);
    c+=(grain-.5)*.046;
    result=vec4(c,1.);
}
