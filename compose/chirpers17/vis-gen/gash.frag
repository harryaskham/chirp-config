#version 330
uniform vec4 music[9];
uniform sampler2D image,chart,history;
uniform bool reset;
in vec2 uv;
out vec4 result;
float ink(vec2 p){return texture(chart,p).r;}
vec3 readAt(vec2 p){return textureLod(image,p,0.).rgb;}
void main(){
    float t=music[0].x,section=music[7].w;
    vec2 u=uv-.5;float roll=music[5].x,crack=music[5].y,hold=music[6].w;
    vec2 px=1./vec2(textureSize(history,0));
    vec2 p=uv;float tooth=ink(uv*vec2(1.22,.72)+fract(floor(t*60.)*vec2(.4671,.2734)));
    float fibre=ink(uv*vec2(.032,.97));
    float stamp=music[2].w+music[3].x*.68;
    p.x+=.0024*music[5].z+(.0026*stamp+.00074)*(fibre-.5);
    vec4 cell=textureLod(image,p,0.);
    vec3 c=cell.rgb;
    vec3 glow=textureLod(image,p,3.).rgb*.47+textureLod(image,p,5.).rgb*.53;
    
    float rim=abs(textureLod(image,p+px*1.71,0.).a-cell.a)+abs(textureLod(image,p-px*1.53,0.).a-cell.a);
    float edge=smoothstep(.007,.031,rim);
    float tone=dot(c,vec3(.3,.61,.09));
    float streak=smoothstep(.133,.72,abs(dFdx(tone))+abs(dFdy(tone)));
    c*=1.-.78*max(.51*streak,edge);
    c+=glow*.112+.21*max(glow-.53,0.);
    c*=1.013-.88*dot(u,u);
    if(section==1.){
        float bone=dot(c,vec3(.28,.61,.11));
        float vermilion=smoothstep(.08,.67,c.r-c.g);
        c=mix(bone*vec3(.81,.917,.99),c,vermilion);
    }
    vec3 ember=vec3(1.,.067,.014);
    if(section>=3.&&section<5.){
        // Thirty-eight horizontal iron slats, alternating banks. An echo of
        // the original print is trapped in every blade as it closes.
        float y=u.y*38.;float row=floor(abs(y));
        float slot=(18.-row)*2.+step(0.,y);
        float age=roll-slot;
        float leading=1.-step(.51,abs(music[7].x-1.-slot));
        float blade=smoothstep(.0,.98,age);
        float gap=fract(abs(y));
        float cut=step(.041,gap)*step(gap,.979);
        float tiny=ink(vec2(uv.x*.172,y*.31));
        float shine=(1.-smoothstep(.031,.136,gap))*(.048+.37*crack+.39*exp(-abs(age)));
        vec3 steel=vec3(.004,.004,.007)+readAt(vec2(p.x+.046*sign(y),1.-p.y))*.109*(.5+.65*tiny);
        steel+=ember*(shine+.027*tiny*crack);
        float reach=smoothstep(.0,.05,blade-(u.x*sign(y)+.488)*.93);
        c=mix(c,steel,reach*cut);
        c+=ember*exp(-abs(age-.46)*2.6)*.085;
        // The two ends strike first; their hot edges quench toward the middle.
        c+=vec3(1.,.178,.022)*leading*crack*(.24+1.5*smoothstep(.282,.47,abs(u.x)))*smoothstep(.05,.35,gap)*(1.-smoothstep(.64,.98,gap));
    }
    if(section==5.){
        float pupil=length((uv-vec2(.477,.5))*vec2(1.7778,1.));
        c*=.19+.39*hold;
        c*=1.-.79*smoothstep(.26,.673,pupil);
    }
    c*=.962+.094*tooth+.079*fibre;
    c=(c*(2.23*c+.15))/(c*(2.18*c+.67)+.186);
    c=pow(clamp(c,0.,1.),vec3(.526));
    if(!reset)c=mix(c,texture(history,uv).rgb,.153+.024*music[5].y);
    c+=(tooth-.5)*.057;
    result=vec4(c,1.);
}
