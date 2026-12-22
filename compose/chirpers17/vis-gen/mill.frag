#version 330
uniform sampler2D steel;
uniform vec3 eye;
uniform vec4 hits, music, bands;
in vec3 P,N,local;
flat in int id;
out vec4 color;
const vec3 hot=vec3(1.,.132,.012), cold=vec3(.4,.79,1.);
const vec3 paint[7]=vec3[](vec3(.043,.049,.052),vec3(.39,.41,.412),vec3(.66,.055,.004),hot,cold,vec3(.87,.83,.69),vec3(.48,.24,.09));
float scale(vec2 p){return texture(steel,p).r;}
float sq(float a){return a*a;}
void main(){
    vec3 n=normalize(N),v=normalize(eye-P);
    if(dot(n,v)<0.) n=-n;
    float r=length(P.xy), phi=atan(local.y,local.x);
    vec2 uv=vec2(phi*.159155,length(local.xy)*.9 + local.z*.34);
    float oil=scale(uv*.12)+.37*scale(uv*.41)+.25*scale(uv*2.1);
    float scratch=scale(uv*vec2(.15,2.8))-.5;
    float dirt=smoothstep(.52,1.16,oil);
    vec3 tangent=normalize(vec3(-P.y,P.x,.001));
    n=normalize(n+.18*scratch*cross(tangent,n)+.039*(oil-.7)*tangent);
    vec3 R=reflect(-v,n);
    float pull=music.x*.57+hits.z*1.1;
    float shaft=pow(abs(dot(tangent,vec3(sin(pull),cos(pull),0))),6.);
    float top=smoothstep(-.3,.86,n.y+.31*n.z);
    float rim=pow(1.-max(0.,dot(v,n)),4.);
    float edge=smoothstep(.3,.85,n.z)*(1.-smoothstep(.85,.998,n.z));
    float wear=clamp(dirt*.55+edge*.65,0.,1.);
    vec3 base=mix(paint[id],paint[1],wear*(id==2?.42:.18))*(.42+.48*oil+scratch*.63);
    vec3 q=normalize(vec3(-2.9,4.3,5.)-P);
    float leak=.018+.013*bands.x+.07*hits.y;
    float visibility=clamp(.69+P.z*.37,.13,1.);
    float facing=max(0.,dot(q,n));
    vec3 lit=base*(vec3(.028,.033,.046)+cold*(top*.67+.37*facing));
    // The mill is lit by long slits in the roof and two gas torches below the axis.
    vec3 env=normalize(R+.071*P);
    float slit=exp(-sq((env.y-.57)*14.))+.5*exp(-sq((env.y-.66)*38.));
    float window=pow(max(0.,dot(R,q)),mix(92.,18.,dirt));
    float arc=exp(-sq((env.x+.62)*17.))*(.25+.75*max(0.,env.y));
    float fire=exp(-sq((env.y+.47)*9.))+exp(-sq((env.x-.77)*21.));
    float spec=(.25+rim+edge*.65)*(.36+.93*dirt+.27*scratch)*(id==0?.5:1.);
    lit+=spec*(cold*(slit*1.75+arc*2.8+window*5.8)+hot*fire*(.84+hits.x));
    float red=1./(1.+sq(6.*(r-2.28)))+.83/(1.+sq(7.*(r-.65)));
    lit+=hot*(base+.13)*(leak+red*(.25+hits.x))*max(.3,-n.z+dot(n,-normalize(P)));
    lit+=hot*base*max(0.,dot(n,normalize(vec3(3.,-4.,1.)-P)))*.84;
    lit+=cold*(rim*.13+.009)*(.74+hits.y);
    lit*=visibility;
    lit*=.3+.65*shaft+.23*hits.y;
    if(id==3) lit=hot*(.15+5.9*hits.x*hits.x+.27*bands.x)*(.45+oil)*(.68+.65*shaft);
    if(id==4) lit=mix(cold,vec3(.8,1.,1.),.28)*(.42+3.*hits.z+2.*music.w+hits.y);
    float fog=1.-exp(-.029*length(eye-P));
    vec3 steam=mix(vec3(.006,.009,.014),vec3(.09,.19,.25),smoothstep(-1.,6.,P.y));
    lit=mix(lit,steam,fog);
    color=vec4(lit,length(eye-P));
}
