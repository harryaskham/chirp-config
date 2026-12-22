#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate,history,chart;
uniform bool reset;
uniform mat3 basis;
uniform vec3 eye;
uniform vec4 clock,hits,load,call,band,answer,delay,cue;
float n(vec2 p){return textureLod(chart,p/512.,0.).r;}
float ray(float d,float w){return 1./(1.+d*d/(w*w));}
void main(){
    vec2 xy=(uv-.5)*vec2(1.7777778,1.);
    float vignette=dot(xy,xy);
    vec2 q=.5+(uv-.5)*(.966+.086*vignette);
    vec3 dir=normalize(transpose(basis)*vec3(xy*2.,-cue.x));
    vec3 target=basis*(vec3(0.,0.,-16.)-eye);
    vec2 sun=.5+cue.x*target.xy*vec2(.28125,.5)/max(.1,-target.z);
    vec3 fire=vec3(.291,1.,.092),ice=vec3(.23,.48,.87);
    if(cue.y==1.)fire=vec3(1.,.174,.034);
    if(cue.y==2.){fire=vec3(1.,.81,.36);ice=vec3(.124,.579,.51);}
    if(cue.y==3.)fire=vec3(.166,1.,.836);
    if(cue.y==4.)fire=vec3(1.,.19,.039);
    vec4 image=textureLod(plate,q,0.);
    float d=image.w>0.?image.w:103.;
    vec2 flow=dir.xy*vec2(9.,21.)-vec2(.116*clock.y,.11*clock.x);
    float smoke=.51*n(flow)+.28*n(flow*2.13)+.14*n(flow*4.91)+.07*n(flow*8.71);
    vec3 distant=mix(ice*.12,fire*.37,smoke)*smoke;
    float dust=ray(dir.y,.09);
    float falloff=ray(length((q-sun)*vec2(1.77,1.)),.163);
    vec3 sky=distant+fire*(.09+.46*smoke)*dust+fire*falloff*(1.83+load.w*2.1);
    vec3 c=image.a==0.?sky:image.rgb;
    float ao=.0;
    vec3 streak=vec3(0.),shaft=vec3(0.);
    float grain=n(gl_FragCoord.xy)-.5;
    float phase=grain*6.28;
    vec2 delta=vec2(cos(phase),sin(phase));
    for(int j=0;j<8;j++){
        float i=float(j)+.5;
        float env=textureLod(plate,q+delta*vec2(.00113,.002)*i,0.).w;
        float stepD=d-env;
        ao+=step(.077,stepD)*ray(stepD,1.41)*step(.001,env);
        delta=mat2(-.737,.675,-.675,-.737)*delta;
        vec2 a=vec2(i*i*.002,.0);
        streak+=(textureLod(plate,q-a,2.61).rgb+textureLod(plate,q+a,2.61).rgb)*(.035/i);
        vec4 fog=textureLod(plate,mix(q,sun,(i+grain)*.054),2.11);
        shaft+=mix(fog.rgb,sky,1.-step(.001,fog.w))*.125;
    }
    c*=1.-.081*ao;
    float aureole=ray(length((q-sun)*vec2(1.78,1.))-.13,.021);
    c+=shaft*(.064+.34*load.w+.19*call.x)*smoke;
    c+=fire*falloff*(.074+.14*hits.z+.081*band.w)*smoke*dust;
    c+=ice*ray(q.y-sun.y,.004)*falloff*(.009+.27*call.y+.17*load.w);
    c+=fire*aureole*.19*load.w*smoke;
    c+=fire*(.014+.036*band.x)*smoke*dust*(1.-exp(-.051*d));
    vec3 close=textureLod(plate,q,2.56).rgb;
    c=mix(c,close,.61*(1.-smoothstep(.7,2.2,d)));
    c+=.071*close+textureLod(plate,q,4.64).rgb*.077+streak*(.29+.31*hits.w+.24*call.w);
    c=max(vec3(.0),c-.004);
    c*=1.29-.71*vignette;
    c=pow(c/(.37+c),vec3(.717));
    c+=grain*.014;
    c*=1.-smoothstep(.385,.388,abs(xy.y));
    c*=1.-smoothstep(131.41,131.999,clock.x);
    if(reset){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);vec3 diff=c-old.rgb;
    float peak=max(max(abs(diff.r),abs(diff.g)),abs(diff.b));
    float w=min(.912,mix(.47,.152,smoothstep(.63,2.09,old.a))/max(.001,peak));
    color=vec4(old.rgb+diff*w,old.a*.917+peak*w);
}
