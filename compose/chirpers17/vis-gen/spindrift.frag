#version 330
in vec2 uv;
uniform sampler2D negative;
uniform vec4 clockwork[4];
out vec4 color;
void main(){
    vec4 drive=clockwork[0],tool=clockwork[3];
    float t=drive.x,m=drive.y,hit=drive.z;
    vec2 p=uv-.5;
    float f=length(p*vec2(1.77,1.));
    float focus=mix(1.06,.06,tool.w)+m*1.15;
    vec2 q=.5+p*(.924+.049*cos(t*1.13));
    vec3 raw=textureLod(negative,q,focus).rgb;
    vec3 soft=textureLod(negative,q,4.).rgb;
    vec3 layer=raw*raw*.78+.27*soft*soft;
    layer+=vec3(1.,.016,.003)*pow(max(0.,raw.r-raw.b),1.32)*(1.-m)*2.46;
    float dusk=.59+.63*tool.w;
    layer*=mix(vec3(.81,.94,1.),vec3(.61,.37,.181),m)*dusk;
    float dist=abs(p.y+.046*sin(p.x*3.+t*.31));
    vec3 fog=mix(vec3(.018,.074,.109),vec3(.183,.041,.012),m);
    layer+=fog*(.029+.35*exp(-dist*11.)+.136*tool.w)*(1.-.57*f);
    layer+=mix(vec3(.034,.29,.43),vec3(.9,.161,.013),m)*exp(-13.*f)*(.074+hit*1.41+clockwork[2].y*.17);
    color=vec4(layer,1.);
}
