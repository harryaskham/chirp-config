#version 330
uniform vec4 cue[10];
uniform mat3 basis;
uniform vec3 eye;
uniform float lens;
out vec2 st;
out vec3 flux;
float seed(float x){return fract(937.342*fract(x*.32814)*fract(x*.89168));}
void main(){
    float j=float(gl_InstanceID)+1.;
    float t=cue[0].x;
    vec2 q=vec2((gl_VertexID&1)*2-1,(gl_VertexID>>1)*2-1);
    st=q;
    float age=fract(seed(j*15.)+t*(.21+.63*seed(j+5.)));
    float a=6.283185*seed(j+81.)+.28*age;
    float r=2.1+age*(1.+2.11*seed(j+14.));
    vec3 p=vec3(r*cos(a),r*sin(a)-2.71*age*age,.34+age*(seed(j+2.)*6.-2.7));
    vec3 dir=vec3(cos(a),sin(a)-2.2*age,.27);
    vec3 v=basis*(p-eye);
    vec2 tail=normalize((basis*dir).xy);
    float s=.004+.006*seed(j*23.);
    v.xy+=s*(q.x*vec2(tail.y,-tail.x)+q.y*tail*(1.+8.*age+4.*cue[2].x));
    flux=mix(vec3(1.,.31,.027),vec3(.13,.64,1.),step(.91,seed(j+2.)));
    flux*=max(0.,sin(3.14159*age))*(.12+cue[2].y+cue[9].y+cue[1].w+.26*cue[2].z);
    gl_Position=vec4(v.xy*vec2(1.125,2.)*lens,-1.002*v.z-.086,-v.z);
}
