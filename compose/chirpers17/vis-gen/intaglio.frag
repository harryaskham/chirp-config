#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D stage,history,stock;
uniform bool reset;
uniform vec4 cut,score,rods,hall,air,band;
float line(float d,float r){return 1.-smoothstep(r,r+.00161,abs(d));}
void main(){
    vec2 pos=(uv-.5)*vec2(1.7777778,1.);
    vec2 q=uv;
    float mask=1.,gain=1.;
    float tick=floor(score.x*15.);
    float grit=textureLod(stock,(gl_FragCoord.xy+tick*vec2(17.,11.))/512.,0.).x;
    float acid=textureLod(stock,(gl_FragCoord.xy*vec2(.186,.11)+score.y*.002)/512.,0.).r;
    if(cut.z==0.)mask=line(pos.y,.401);
    if(cut.z==1.){
        // Elliptical anamorphic iris, fine registration strokes in the bezel.
        float edge=length(pos*vec2(.72,1.));
        mask=line(edge,.465)+line(edge-.477,.0016)+line(edge-.483,.0004);
        q=.5+(q-.5)*(.961+.14*edge*edge);
    }
    if(cut.z==2.){
        float j=floor(uv.x*3.)-1.;
        q.x+=.083*j;
        q.y=.5+pos.y*(1.06-.121*j)+j*.093;
        mask=(1.-line(abs(uv.x-.5)-.1666667,.006))*line(pos.y,.453);
        gain-=.26*abs(j);
    }
    if(cut.z==3.){
        float j=sign(pos.y);
        q.y=.5+2.*(pos.y-.245*j);
        if(j<0.)q=1.-q;
        mask=(1.-line(pos.y,.002))*line(pos.y,.471);
    }
    q.x+=.0012*score.w*(acid-.5);
    vec3 raw=textureLod(stage,q,0.).rgb;
    vec3 light=textureLod(stage,q,3.8).rgb;
    vec2 dx=vec2(.0016+.0021*rods.y,.0003);
    vec3 offset=textureLod(stage,q+dx,0.).rgb;
    vec3 c=raw;
    c.r+=.33*(offset.r-raw.r);
    c+=.14*max(vec3(0.),light-.38)+.063*light;
    float lum=dot(c,vec3(.28,.61,.11));
    float ridge=length(raw-offset);
    float curl=sin(uv.y*27.+acid*.48);
    float hatch=sin(dot(gl_FragCoord.xy,vec2(1.22,.54))+curl);
    float crosshatch=sin(dot(gl_FragCoord.xy,vec2(-.54,1.04))-.4*curl);
    float etch=smoothstep(.55,.78,hatch)*smoothstep(.0,.23,lum)*(1.-smoothstep(.35,.79,lum));
    etch+=.44*smoothstep(.64,.83,crosshatch)*smoothstep(.04,.19,lum)*(1.-smoothstep(.16,.37,lum));
    c*=1.-.29*etch;
    c-=.17*ridge*min(lum,.5);
    c*=gain*(.93+.09*acid)*(1.-.51*smoothstep(.32,1.1,length(pos)));
    c*=1.+.049*band.x+.069*hall.y;
    c=pow(clamp(c*1.38/(1.+.41*c),0.,1.),vec3(.71));
    c+=.053*(grit-.5)+.018*(acid-.5);
    c*=mask;
    if(score.x>155.5)c*=1.-smoothstep(155.57,155.98,score.x);
    if(reset){color=vec4(c,0.);return;}
    vec4 old=texture(history,uv);
    vec3 diff=c-old.rgb;
    float movement=max(max(abs(diff.r),abs(diff.g)),abs(diff.b));
    // Narrow structures crossing an edge need a shorter shutter than a flat field.
    float edge=smoothstep(.037,.28,length(raw-light));
    float limit=mix(.46,.161,smoothstep(.74,2.31,old.a))+.261*edge;
    float amount=min(.93,limit/max(movement,.001));
    color=vec4(old.rgb+diff*amount,old.a*.901+movement*amount);
}
