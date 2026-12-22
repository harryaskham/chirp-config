#version 330
uniform sampler2D wood;
uniform vec4 music[18];
uniform vec3 eye;
in vec3 world;
in vec2 uv;
out vec4 result;
void main(){
    vec3 n=normalize(cross(dFdx(world),dFdy(world))+1e-8);
    float t=music[16].x;
    float r=abs(uv.y);
    float f=uv.x*(music[16].y>3.5?189.:12.)-.472*music[17].x;
    float teeth=abs(abs(fract(f)-.5)-r*.433);
    float motif=1.-smoothstep(.013,.022+fwidth(f),teeth);
    float centre=abs(fract(f)-.5);
    float jacquard=abs(centre-.076*sin(10.*r+12.*centre)-.232*r);
    float petals=1.-smoothstep(.019,.029+fwidth(f),jacquard);
    float warp=1.-smoothstep(.086,.166+fwidth(f),length(vec2(centre-.24,r*2.)));
    motif=max(motif,.58*petals+warp);
    float selvedge=smoothstep(.88,.93,r)+.63*(1.-smoothstep(.028,.057,abs(r-.72)));
    float glow=music[12].y+.42*music[12].z+.27*music[15].x;
    float fibre=texture(wood,vec2(f*.032,uv.y*.3)).r;
    float shine=pow(abs(dot(n,normalize(eye-world))),4.);
    float wave=sin(3.14*fract(f/13.));
    vec3 red=vec3(.99,.012,.026)*(.074+.25*shine+.38*wave*wave+.242*glow);
    vec3 c=red*(.73+.42*fibre)+vec3(1.,.62,.21)*(.31*motif+selvedge)*(.4+.59*shine+glow);
    c+=vec3(.21,.05,.071)*shine;
    result=vec4(c*(1.-.83*music[16].w),min(.99,length(eye-world)*.007));
}
