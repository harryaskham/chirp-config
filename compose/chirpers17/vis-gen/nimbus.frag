#version 330
in vec2 uv;
out vec4 color;
uniform vec4 cue[10];
uniform sampler2D plate,history,grain;
uniform mat3 basis;
uniform vec3 eye;
uniform float lens;
uniform bool fresh;
float sq(float x){return x*x;}
vec3 aa(vec2 p,float m){return textureLod(plate,p,m).rgb;}
void main(){
    vec4 clock=cue[0],drum=cue[2],drop=cue[9];
    vec2 skew=vec2(1.777778,1.);
    vec2 p=(uv-.5)*skew;
    float r=dot(p,p);
    float t=clock.x;
    vec3 bore=basis*(-eye);
    vec2 hub=bore.xy*lens/-bore.z;
    vec2 scr=p*(1.+.031*r);
    float level=-.288-.01*clock.y-.31*clock.w;
    float wave=level-scr.y;
    float a=textureLod(grain,p*vec2(.14,1.3)+vec2(.013*t,.0),0.).r-.5;
    float rand=textureLod(grain,uv*vec2(2.5,1.40625)+floor(t*34.)*.173,0.).r-.5;
    float water=smoothstep(-.002,.003,wave+.0018*a)*(1.-clock.w);
    vec2 ripple=vec2(.012*sin(511.*p.y+t*3.3)+.057*a,.024*a+.017*cos(181.*p.y+2.2*t+.33*p.x));
    vec2 mirror=vec2(scr.x,level+wave*3.91)+ripple*(.42+.79*drum.y);
    vec2 q=.5+mix(scr,mirror,water)/skew;
    float m=.322+1.27*water;
    vec4 base=textureLod(plate,q,m);
    vec3 c=base.rgb;
    c.rb=mix(c.rb,vec2(aa(q+.0024*r*p,m).r,aa(q-.0024*r*p,m).b),.61);
    vec3 glow=.13*aa(q,2.5)+.165*aa(q,4.)+.19*aa(q,5.9)+.07*aa(q,7.);
    vec3 ray=vec3(.0);
    for(int j=0;j<12;j++){
        vec2 loc=mix(scr,hub,(float(j)+rand)*.056);
        ray+=aa(.5+loc/skew,3.1);
    }
    c+=glow*.357+ray*(.002+.004*drum.y);
    // Single scattering around the descending backlight. Integrate the
    // Gaussian lobe to the first surface, leaving the passenger in shadow.
    float lift=-.83+.74*clock.y+.27*clock.z-.42*drop.x+.12*clock.w;
    vec3 behind=basis*(vec3(.067*sin(3.1*t),lift,.81+.1*cos(2.3*t))-eye);
    behind.z-=.73;
    vec3 V=normalize(vec3((q-.5)*skew/lens,-1.));
    float along=dot(behind,V);
    vec3 off=behind-V*along;
    float spread=.91+.23*drum.w+.18*cue[1].x;
    float plume=exp(-dot(off,off)/sq(spread));
    float block=smoothstep(along-.63,along+.64,base.a);
    float mist=textureLod(grain,off.xy*.009+vec2(.013,-.022)*t,0.).r;
    mist+=.45*textureLod(grain,off.xy*.032-vec2(.021,.086)*t,0.).r;
    c+=vec3(.38,.72,.94)*plume*block*(.28+.29*mist+.33*drum.y);
    c+=vec3(.076,.168,.24)*(.039+.31*max(0.,r-.11))*(.38+.31*mist);
    c+=vec3(.086,.323,.488)*exp(-sq((scr.y-level)*29.))*(.081+.19*a+.13*drum.y);
    c*=mix(vec3(1.),vec3(.251,.37,.423)*(.83+.41*a),water);
    c=max(c-.0057,vec3(0.))*(.623-.283*r);
    c*=mix(vec3(.89,1.,1.071),vec3(1.13,.93,.71),smoothstep(.107,.661,c.r));
    c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);
    c=pow(c,vec3(.573));
    c+=.043*rand;
    float mask=.394+.036*clock.y-.048*clock.z+.102*clock.w;
    c*=1.-smoothstep(mask-.002,mask,abs(p.y));
    if(fresh){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);
    vec3 delta=c-old.rgb;
    float motion=max(max(abs(delta.r),abs(delta.g)),abs(delta.b));
    float blend=mix(.852,.471,smoothstep(.197,1.72,motion+old.a));
    color=vec4(old.rgb+delta*blend,old.a*.74+motion*.47);
}
