#version 330
uniform sampler2D screen,past,wood;
uniform bool reset;
uniform vec4 music[18];
in vec2 uv;
out vec4 result;
void main(){
    vec2 u=uv-.5;float t=music[16].x;float s=music[16].y;
    vec2 pixel=1./vec2(textureSize(screen,0));float d=dot(u,u);
    vec2 p=uv+.0038*d*u;
    float grit=texture(wood,p*vec2(1.67,.93)+fract(floor(t*60.)*vec2(.4187,.2827))).r;
    vec4 c=textureLod(screen,p,0.);
    float defocus=s==1.?smoothstep(.006,.031,abs(c.a-.042))*1.72:.29*smoothstep(.03,.21,c.a);
    vec3 x=textureLod(screen,p,defocus).rgb;
    float impact=music[14].x*.67+music[13].z+music[14].w;
    vec2 prism=(.46+.48*impact)*u*pixel;
    x.r=textureLod(screen,p+prism,defocus).r;
    x.b=textureLod(screen,p-prism,defocus).b;
    vec3 bloom=textureLod(screen,p,3.).rgb*.41+textureLod(screen,p,5.).rgb*.52;
    vec3 streak=vec3(0);
    for(int j=-3;j<=3;j++)streak+=max(vec3(0.),textureLod(screen,p+vec2(19.*float(j)*pixel.x,0),3.).rgb-.38);
    x+=.161*bloom+.061*streak;
    x*=1.08-1.46*d;
    x=max(x-.009,vec3(0.));
    x=clamp((x*(2.09*x+.114))/(x*(2.33*x+.72)+.164),0.,1.);
    x=pow(x,vec3(.507));
    if(!reset)x=mix(x,texture(past,uv).rgb,.134+.033*impact);
    x+=(grit-.5)*.034;
    float mask=1.-smoothstep(.449,.451,abs(u.y));
    result=vec4(x*mask,1.);
}
