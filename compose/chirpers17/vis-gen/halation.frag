#version 330
uniform vec4 clockwork[4];
uniform sampler2D light,memory;
uniform bool fresh;
in vec2 uv;
out vec4 color;
void main(){
    vec2 p=uv-.5;
    float machine=clockwork[0].y;
    float f=length(p*vec2(1.77778,1.));
    vec2 k=.5+p*(.968+.053*f*f);
    vec3 raw=textureLod(light,k,.0).rgb;
    // Resolve isolated bright wire edges along the lower contrast axis.
    vec2 texel=1./vec2(textureSize(light,0));
    vec3 l=textureLod(light,k-vec2(texel.x,0.),.0).rgb;
    vec3 r=textureLod(light,k+vec2(texel.x,0.),.0).rgb;
    vec3 b=textureLod(light,k-vec2(0.,texel.y),.0).rgb;
    vec3 a=textureLod(light,k+vec2(0.,texel.y),.0).rgb;
    float dx=length(l-r),dy=length(a-b);
    vec3 aa=mix(.5*(l+r),.5*(a+b),smoothstep(-.05,.05,dx-dy));
    raw=mix(raw,aa,.31*smoothstep(.09,.46,max(dx,dy)));
    vec3 soft=textureLod(light,k,3.1).rgb;
    vec3 cloud=textureLod(light,k,5.3).rgb;
    vec3 halide=.069*soft+.131*cloud;
    for(int j=1;j<=5;j++){
        vec2 d=vec2(.0053*float(j*j),.0);
        vec3 beam=textureLod(light,k-d,2.33).rgb+textureLod(light,k+d,2.33).rgb;
        halide+=max(vec3(0.),beam-.91)*.074/float(j);
    }
    vec3 c=raw+halide;
    vec2 offset=p*(.00151+.00216*clockwork[0].z);
    c.r+=.44*(textureLod(light,k+offset,.0).r-raw.r);
    c.b+=.44*(textureLod(light,k-offset,.0).b-raw.b);
    c*=1.-smoothstep(.161,1.091,f)*.74;
    c*=mix(vec3(.9,.97,1.),vec3(.963,.76,.74),machine);
    c*=.83;
    c=max(c-.007,vec3(0.));
    c=sqrt(clamp((c*(1.92*c+.064))/(c*(1.87*c+.86)+.22),0.,1.));
    c+=.018*(fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))+clockwork[0].x))-.5);
    float matte=mix(.405,.484,machine);
    c*=1.-smoothstep(matte,matte+.0023,abs(p.y));
    if(fresh){color=vec4(c,0.);return;}
    vec4 old=texture(memory,uv);
    vec3 delta=c-old.rgb;
    float peak=max(abs(delta.r),max(abs(delta.g),abs(delta.b)));
    float shutter=min(.94,mix(.47,.19,smoothstep(.79,2.07,old.a))/max(.001,peak));
    color=vec4(old.rgb+delta*shutter,.86*old.a+peak*shutter);
}
