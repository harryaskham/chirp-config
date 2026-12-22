#version 330
uniform vec4 cue[10];
uniform sampler2D grain;
uniform mat3 basis;
uniform vec3 eye;
uniform float lens;
in vec2 uv;
out vec4 color;
float sq(float x){return x*x;}
float fog(vec2 p){
    return .49*textureLod(grain,p*.0031,0.).x+.27*textureLod(grain,p*.0061,0.).r+.157*textureLod(grain,p*.013,0.).r+.083*textureLod(grain,p*.027,0.).r;
}
void main(){
    float t=cue[0].x;
    vec3 V=transpose(basis)*vec3((uv-.5)*vec2(1.777778,1.)/lens,-1.);
    vec2 xy=eye.xy-V.xy*(eye.z+7.)/min(-.04,V.z);
    vec2 deep=eye.xy-V.xy*(eye.z+20.)/min(-.04,V.z);
    float a=fog(xy*.91+vec2(t*.22,t*.63));
    float b=fog(deep*.21+vec2(-.23*t,.12*t)+2.*a);
    float c=smoothstep(.23,.91,.62*b+.38*a);
    float halo=exp(-dot(xy,xy)*.039);
    float glow=exp(-dot(deep,deep)*.081);
    float pillar=exp(-sq(xy.x*1.8));
    vec3 light=mix(vec3(.004,.013,.016),vec3(.038,.128,.159),halo);
    light+=vec3(.43,.77,1.)*halo*(.026+.67*c);
    light+=vec3(1.,.71,.342)*(glow*.83+pillar*.34)*(.42+cue[1].y+.61*cue[2].x);
    // Corona seen in forced perspective down six receding gates.
    float ring=length(deep);
    float edge=1.77+.32*cue[1].x-.36*cue[2].x+.58*cue[9].x;
    float aura=exp(-sq((ring-edge)*3.71));
    float eclipse=1.-smoothstep(edge-.17,edge+.11,ring);
    float ray=pow(abs(sin(atan(deep.y,deep.x)*29.+t*.17+.4*a)),6.);
    vec3 corona=mix(vec3(1.,.36,.11),vec3(.097,.732,1.),cue[1].z);
    light*=.27+1.43*c;
    light*=1.-eclipse*(.81-.45*cue[0].w);
    light+=corona*(.53+cue[2].w)*aura;
    light+=vec3(.15,.31,.36)*ray*halo*.41;
    light*=.34+.48*smoothstep(.06,.81,c);
    color=vec4(light,35.);
}
