#version 330
in vec2 uv;
uniform sampler2D imageMap,grainMap,previous;
uniform vec4 score[8];
uniform bool reset;
out vec4 color;
vec3 light(vec2 p,float lod){return textureLod(imageMap,p,lod).rgb;}
void main(){
    vec4 clock=score[0],kit=score[3],bow=score[6],endCue=score[7];
    vec2 p=uv-.5;
    float t=clock.x;
    vec2 q=p*vec2(1.777778,1.);
    vec2 f=.5+p*(.975+.023*dot(q,q));
    float centre=textureLod(imageMap,vec2(.5),1.).a;
    float z=textureLod(imageMap,f,1.).a;
    float blur=.319+min(2.84,abs(centre-z)*mix(3.26,1.07,clock.y));
    vec3 c=light(f,blur);
    vec3 bloom=light(f,3.47)*.08+light(f,5.3)*.107+light(f,7.)*.087;
    float flake=textureLod(grainMap,uv*vec2(1.25,.707)+floor(t*61.)*.194,0.).r-.5;
    c+=bloom*(.52+.38*kit.w+.27*bow.x);
    c*=1.-.62*dot(q,q);
    c=max(vec3(.0),c-.0124);
    c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14);
    c=pow(clamp(c,0.,1.),vec3(.546))+.037*flake;
    float ink=.414+.036*clock.z+.048*clock.w-.046*endCue.y;
    c*=1.-smoothstep(ink-.003,ink,abs(p.y)+.029*pow(abs(p.x*2.),8.));
    if(!reset)c=mix(c,texture(previous,uv).rgb,.12+.071*kit.x);
    color=vec4(max(vec3(.0),c),1.);
}
