#version 330
uniform vec4 act[13],hands,wire;
uniform sampler2D stock,printSheet,history;
uniform bool reset;
in vec2 uv;
out vec4 color;
const vec3 cream=vec3(.995,.919,.781),ink=vec3(.021,.035,.092),red=vec3(.96,.039,.013);
float cut(float d){float w=max(.00068,fwidth(d)*.76);return 1.-smoothstep(-w,w,d);}
float pilgrim(vec2 p){
    p.x+=.062*p.y;
    float head=length(p-vec2(.0,.832))-.127;
    float coat=max(abs(p.x)-.22+.127*p.y,abs(p.y-.486)-.278);
    float knees=max(abs(abs(p.x)-.077)-.041,abs(p.y-.147)-.147);
    float luggage=max(abs(p.x+.279)-.136,abs(p.y-.32)-.083);
    return cut(min(min(coat,knees),min(luggage,head)));
}
vec4 sheet(vec2 q){return textureLod(printSheet,.5+q/vec2(3.555556,2.),1.);}
void main(){
    float t=act[0].x,fan=act[0].y,b=act[0].z,a=act[0].w;
    vec2 p=(uv-.5)*vec2(3.555556,2.);
    float grain=textureLod(stock,gl_FragCoord.xy/1024.+floor(t*8.)*.081,0.).r-.5;
    float jitter=textureLod(stock,vec2(p.y*.93,t*.063),0.).r-.5;
    vec2 q=p;
    float horizon=-.658+.068*a;
    if(p.y<horizon){
        q.y=2.*horizon-q.y;
        q.x+=.013*sin(127.*p.y+t*8.)+.067*hands.y+.021*jitter;
    }
    // Crack crosses the return in five strokes. Let the actual page shear
    // first, not a superimposed streak. The water keeps its own print.
    float split=0.,lip=0.;
    vec4 last=act[12];
    for(int i=0;i<5;i++){
        float f=float(i);
        float close=smoothstep(0.,.93,last.w*5.-f);
        float y=p.y-.52+.262*f+p.x*(.083+.09*f);
        float side=step(.0,y);
        split+=(side-.5)*close*(i%2==0?1.:-1.);
        lip+=cut(abs(y)-.004-.009*last.z)*close;
    }
    float air=step(horizon,p.y);
    q.x+=air*split*(.084+.138*last.z);
    q.y+=air*split*.028;
    vec4 base=sheet(q);
    vec3 c=base.rgb;
    c.r=mix(c.r,sheet(q+vec2(.012*hands.z,.008*wire.w)).r,.42);
    c.b=mix(c.b,sheet(q-vec2(.017*hands.w,.004*wire.x)).b,.63);
    if(p.y<horizon)c=mix(ink,c*vec3(.83,.89,1.),.61);
    // A small witness walks under the leaf. When it flips the figure in
    // the lower register walks back, then goes on without the original.
    c=mix(c,red,min(1.,lip*air));
    float h=.159;
    float x=-1.54+.15*t;
    float reflection=step(p.y,horizon);
    vec2 feet=vec2(mix(x,x-b*.223*max(0.,t-4.68),reflection),horizon);
    float ghost=pilgrim((q-feet)/h);
    float shown=1.-a*(1.-reflection);
    c=mix(c,ink,pilgrim((q-feet-vec2(.012,.002))/h)*shown);
    c=mix(c,red,ghost*shown);
    c=mix(c,cream,pilgrim((q-feet+vec2(.009,.0))/h)*shown*.86);
    c=mix(c,red,cut(abs(p.y-horizon)-.002));
    float edge=mix(.799,.915,fan)-.101*b+.083*a;
    edge+=.002*grain;
    c+=grain*.051;
    vec3 target=clamp(mix(ink*.21,c,cut(abs(p.y)-edge)),0.,1.);
    if(reset){color=vec4(target,0.);return;}
    // With the press fixed, give the tiny birds a short exposure. A long
    // trailing shutter obliterates the cutouts against a second moving sheet.
    vec4 prev=texture(history,uv);
    vec3 diff=target-prev.rgb;
    float travel=max(abs(diff.r),max(abs(diff.g),abs(diff.b)));
    float weight=mix(.86,.59,smoothstep(.15,1.3,travel+prev.a));
    color=vec4(prev.rgb+weight*diff,prev.a*.69+travel*.37);
}
