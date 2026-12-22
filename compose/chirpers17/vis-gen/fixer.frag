#version 330
in vec2 uv;
uniform sampler2D hand,history,grain,body,shade;
uniform vec4 music[8];
uniform bool reset;
out vec4 color;
float bell(float x,float w){x/=w;return exp(-x*x);}
float noise(vec2 q){return textureLod(grain,q/512.,0.).r;}
void main(){
    vec4 clock=music[0],wind=music[1],burr=music[2],cut=music[3],strike=music[4],band=music[5],free=music[6],travel=music[7];
    float t=clock.x,shutter=floor(18.*t);
    vec2 p=(uv-.5)*vec2(1.777778,1.);
    float edge=length(p);
    float light=noise(vec2(floor(uv.y*210.),shutter))-.5;
    float scratch=noise(vec2(gl_FragCoord.x,shutter*.13))-.5;
    float grit=noise(gl_FragCoord.xy+shutter*vec2(71.,53.))-.5;
    float beam=bell(p.x+.76-1.52*wind.w,.062)+.61*bell(p.y+.42-.85*strike.z,.031);
    vec2 q=uv;
    q.x+=light*.002*(cut.w+burr.x);
    vec4 x=textureLod(hand,q,0.),xx=textureLod(hand,q,3.7);
    vec4 h=textureLod(body,q,0.),a=textureLod(body,q,3.),b=textureLod(body,q,5.6);
    vec4 m=textureLod(shade,q,0.),n=textureLod(shade,q,4.);
    vec3 salt=vec3(.61,1.,.941), malachite=vec3(.0,.372,.449), spark=vec3(1.,.086,.014);
    vec3 jet=vec3(.002,.019,.028),bone=vec3(.894,.938,.756);
    // Two separate baths: copper chloride for the positive, carmine for
    // the displaced exposure. A silver-rich core halates into both.
    float held=1.-exp(-h.w*1.36);
    float exposed=1.-exp(-m.w*1.81);
    float glass=exp(-.91*h.w-.73*a.w-.48*m.w);
    vec3 bed=malachite*(1.-exp(-.57*x.g))+salt*(1.-exp(-.67*x.r))*.76+spark*(1.-exp(-.9*x.b))*.93;
    bed+=spark*(1.-exp(-.69*x.a))*.45+xx.rgb*.023;
    float line=bell(fract(p.x*28.+.5)-.5,.019)+bell(fract(p.y*28.+.5)-.5,.019);
    vec3 c=jet+bed*(.224+.131*beam+.042*band.z)*glass+malachite*(line*.021+.034*beam+.046*exp(-edge*edge*5.));
    float fading=1.-.42*free.w;
    c+=salt*(1.-exp(-1.21*h.r))*(.68+.31*beam+.061*band.y)*fading;
    c+=malachite*(h.g*.73+.18*b.r+.21*b.g)*fading;
    c+=bone*(.039*a.r+.279*max(0.,h.r-a.r));
    c+=spark*(h.b*.96+a.b*.29+b.b*.37)*(.82+.31*burr.x);
    c+=bone*max(h.b-.86,0.)*.51;
    c+=salt*(.146*beam+.059*band.x)*held;
    float ex=.182+.34*clock.z+.16*travel.z+.45*free.w+.414*free.y;
    c+=spark*ex*(.3*(1.-exp(-m.w*1.3))+.79*m.r+.48*m.b+.15*n.r)*(1.-held*.72);
    c=mix(c,c*.13+spark*(.17*m.b+.43*m.r)+bone*max(0.,m.b-.71),exposed*clock.w);
    c+=salt*free.x*(h.r*.29+h.g*.16);
    c+=spark*.119*free.y*exposed;
    c+=spark*.021*exp(-edge*edge*3.)*(cut.w+cut.x+cut.y);
    // A narrow darkroom reversal, not a full-screen strobe.
    vec3 paper=vec3(.85,.714,.443)*exp(-.68*xx.x-.44*xx.g-.41*x.b-1.05*h.w-2.14*h.r-.17*m.w);
    paper+=spark*(.19*h.b+.14*exposed)+salt*.096*h.r;
    c=mix(c,paper,.96*travel.z);
    c*=1.-.62*smoothstep(.56,1.08,edge);
    c=pow(max(vec3(0.),1.-exp(-1.32*c)),vec3(.85));
    c+=.046*grit+.012*light+.011*scratch+.006*sin(gl_FragCoord.y*3.11);
    float gauge=max(abs(p.x)-.856,abs(p.y)-.46);
    float ticks=bell(fract(uv.x*131.)-.5,.079)*step(.442,abs(p.y))*step(abs(p.y),.452);
    c+=salt*(.26*bell(gauge,.0013)+ticks*.271);
    c*=1.-smoothstep(0.,.003,gauge);
    c=max(c,vec3(0.));
    if(!reset){
        vec3 prev=texture(history,uv).rgb;
        c=mix(c,prev,.206+.12*clock.w);
    }
    color=vec4(c,1.);
}
