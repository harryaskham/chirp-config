#version 330
uniform sampler2D chart,plate;
uniform vec4 score[12];
in vec3 world,N,local;
flat in vec4 label;
flat in vec3 stroke;
out vec4 result;
void main(){
    bool mirror=stroke.z>1.5;
    vec2 uv=gl_FragCoord.xy/textureSize(plate,0);
    if(score[7].y>.5&&world.y< -1.13)discard;
    if(texture(plate,uv).a<.5&&mirror)discard;
    float h=stroke.x,t=score[7].x,m=score[7].y;
    vec3 n=normalize(N);
    float s=abs(n.x),b=s*s*s;
    vec2 a=local.xy*vec2(2.8,1.);
    float rain=texture(chart,a*.23+.051*label.w).r;
    vec2 dust=fract(a*vec2(39.,16.)+vec2(.5,.32*t+label.w*.71));
    float drop=smoothstep(.7,.84,texture(chart,(floor(a*vec2(39.,16.)+vec2(.5,.32*t+label.w*.71))+.5)/512.).r)*(1.-smoothstep(.046,.134,length(dust-.5)));
    float delta=n.x*(b*.012+.0014)+.00074*(rain-.5)+.0018*drop;
    vec2 off=vec2(delta,.0004*sin(a.y*25.)+.00062*drop);
    vec3 c=vec3(textureLod(plate,uv-off*1.08,.25).r,textureLod(plate,uv-off,.25).g,textureLod(plate,uv-off*.88,.25).b);
    float d=abs(n.x-.59+.051*label.w+.053*sin(t*2.1));
    float bar=.31*exp(-36.*d)+.13*exp(-145.*abs(d-.096))+.26*exp(-39.*abs(n.x+.831));
    vec3 sky=mix(vec3(1.,.72,.23),vec3(.33,.64,1.),m);
    c+=sky*(bar+.043*b+.37*drop)*(.65+rain)*(1.-.55*m);
    float bead=abs(local.y+.474+abs(n.x)*.074);
    if(m<.5)c+=sky*(.6*(1.-smoothstep(.001,.006,bead))+.16*b);
    c+=mix(vec3(1.,.141,.017),vec3(.06,.71,1.),stroke.y)*h*(.052+.7*b+.31*bar);
    if(m>.5&&score[10].w>label.z){
        float phase=label.z*1.618;
        vec2 v=local.xy-vec2(.155*sin(phase*7.),.216*cos(phase*4.));
        float r=length(v);float theta=atan(v.y,v.x);
        float spoke=sin(7.*theta+phase+1.42*sin(3.*theta+r*11.)+.28*sin(37.*r+.19*theta));
        float crack=abs(spoke*r);
        float fine=abs(fract(r*16.+.13*sin(theta*11.+phase))-.5);
        float branch=(1.-smoothstep(.013,.043,fine))*(1.-smoothstep(.043,.17,r));
        float snap=(1.-smoothstep(.001,.012,crack))*(1.-smoothstep(.048,.63,r));
        float chips=snap+branch+.65*exp(-58.*r);
        c+=vec3(.27,.71,1.)*chips*(.47+1.41*h);
        c*=1.-.23*(1.-smoothstep(.016,.046,abs(crack-.031)));
    }
    result=vec4(c,1.);
}
