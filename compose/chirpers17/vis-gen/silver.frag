#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate,history,chart;
uniform vec4 score,strike,heat,band,cue;
uniform bool reset;
void main(){
    vec2 p=(uv-.5)*vec2(1.77778,1.);
    float v=dot(p,p);
    vec2 q=.5+(uv-.5)*(.961+.087*v);
#ifdef COLD_LENS
    // Keep the bent corners inside the physical extent of the pane.
    q=.5+(q-.5)*.95;
#endif
    float dirt=textureLod(chart,gl_FragCoord.xy/512.,0.).r;
#ifdef COLD_LENS
    vec4 hit=textureLod(plate,q,.585);
#else
    vec4 hit=textureLod(plate,q,0.);
#endif
    vec3 fog=textureLod(plate,q,4.91).rgb;
    float coc=cue.x==3.?smoothstep(.31,2.3,abs(hit.a-3.67)):0.;
    vec3 c=mix(hit.rgb,textureLod(plate,q,2.3).rgb,coc*.67);
    vec3 nearGlow=textureLod(plate,q,2.6).rgb;
    c+=min(fog,hit.rgb*4.+.012)*.42+nearGlow*.083;
    c=max(vec3(0.),c-.0055);
    vec3 streak=vec3(0.);
    for(int i=1;i<6;i++){
        vec2 d=vec2(float(i*i)*.004,.0);
        streak+=(textureLod(plate,q+d,2.4).rgb+textureLod(plate,q-d,2.4).rgb)/float(i);
    }
    c+=streak*.028*(.49+heat.z+.47*band.z);
    if(cue.x==8.){
        float stain=textureLod(chart,q*vec2(1.63,.067),0.).r;
        c=mix(c,nearGlow,.31*stain);
        c+=vec3(.061,.067,.081)*smoothstep(.71,.98,stain)*fog;
    }
    float dust=textureLod(chart,q*vec2(6.,4.)+score.x*.014,0.).r;
    c*=1.-.49*v;
    c+=.012*dust*fog;
    c*=2.16+.22*heat.x;
    c=pow(clamp(c/(.51+c),.0,1.),vec3(.66));
    c+=.014*(dirt-.5);
    c*=1.-smoothstep(.393,.396,abs(p.y));
    c*=1.-smoothstep(161.44,161.971,score.x);
    if(reset){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);
    vec3 delta=c-old.rgb;
    float movement=max(max(abs(delta.r),abs(delta.g)),abs(delta.b));
    float limit=mix(.38,.142,smoothstep(.45,1.9,old.a));
    float weight=min(.89,limit/max(movement,.001));
    color=vec4(old.rgb+delta*weight,old.a*.91+movement*weight);
}
