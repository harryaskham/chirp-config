#version 330
uniform vec4 music[9];
uniform sampler2D chart,wood;
in vec2 uv;
out vec4 result;
float ink(vec2 p){return texture(chart,p).r;}
void main(){
    float t=music[0].x,section=music[7].w;
    vec2 p=(uv-.5)*vec2(1.778,1.);
    float m=music[4].z,h=music[2].w;
    float cloud=.49*ink(.021*p+vec2(.003*t,.01))+.34*ink(.076*p)+.17*ink(.31*p);

    vec2 centre=section<.5?vec2(-.39,.131):section<1.5?vec2(.43,.074):vec2(.0,.141);
    float r=length(p-centre+vec2(.002*cloud))-.329-.042*m;
    float disc=1.-smoothstep(-.003,.0025,r+.012*cloud);
    float grain=ink(p*vec2(.035,1.4));
    vec3 red=vec3(.88,.031,.006),black=vec3(.003,.002,.004),ash=vec3(.18,.287,.296);
    vec3 haze=section<.5?vec3(.041,.006,.006):section<1.5?ash*.529:vec3(.126,.012,.004);
    vec3 c=haze*(.043+1.54*cloud*cloud);
    c+=red*(.81+.133*m+.171*h)*disc*(.4+.62*cloud+.21*grain);
    c+=vec3(.56,.219,.059)*(1.-smoothstep(.001,.004,abs(r-.017+.005*cloud)));
    vec2 woods=p+vec2(t*.009,0.);
    float bark=fract(woods.x*31.+.17*sin(13.*p.y+.16*t)+.052*cloud);
    float cut=1.-smoothstep(.055,.217,abs(bark-.5));
    float grass=1.-smoothstep(-.29,-.15,p.y+.13*sin(7.*p.x)+.13*cloud);
    c=mix(c,black,clamp(.37*cut*(1.-.83*disc)+.91*grass,0.,1.));
    float cold=1.-abs(section-1.);
    if(cold>.5)c=mix(vec3(.19,.231,.254)*(.44+.84*cloud),vec3(1.26,1.074,.61),disc);
    vec2 frame=vec2(uv.x,1.-uv.y);
    float slide=.093*sin(.76*t+.62*section)+.018*music[3].y;
    float back=texture(wood,frame+vec2(.32*slide,.015*sin(t*.49))).r;
    float grove=texture(wood,frame+vec2(.57*slide,-.017+.017*sin(t*.76))).g;
    float brush=texture(wood,frame+vec2(1.36*slide,.041*music[3].x)).b;
    c=mix(c,black,.71*back);
    c=mix(c,black,.906*grove);
    c=mix(c,vec3(.001,.002,.003),brush);
    c+=.006*ash*(1.+m)*sin(p.x*3.+t*.574);
    c=max(vec3(.0001),c)*(.76+.48*grain);
    result=vec4(c,1.);
}
