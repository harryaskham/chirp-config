#version 330
in vec2 uv;
uniform sampler2D src;
uniform vec4 hits, music, bands;
out vec4 color;
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973)); v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
vec3 sampleAt(vec2 p,float level){return textureLod(src,p,level).rgb;}
vec3 film(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){
    float beat=music.x;
    vec2 p=uv-.5;
    vec2 st=.5+p*(.956+.135*dot(p,p));
    float grain=hash(gl_FragCoord.xy+floor(beat*24.));
    float cut=hash(vec2(floor(uv.y*69.),floor(beat*32.)))-.5;
    float wire=smoothstep(19.,19.5,beat)*(1.-smoothstep(27.25,28.,beat));
    st.x+=cut*.018*hits.w*wire;
    vec2 shift=p*(.0016+.008*music.w+.003*hits.y);
    vec4 s=texture(src,st);
    vec3 x=vec3(texture(src,st+shift).r,s.g,texture(src,st-shift).b);
    // Contact darkening from neighbouring front faces.
    float occ=0.;
    for(int i=0;i<8;i++){
        float a=2.4*float(i)+grain;
        vec2 d=vec2(cos(a)*.56,sin(a))*(.002+.002*float(i));
        float dz=s.a-textureLod(src,st+d,1.).a;
        occ+=smoothstep(.025,.21,dz)*(1.-smoothstep(.32,1.5,dz));
    }
    x*=1.-.097*occ;
    vec3 glow=vec3(0);
    for(int i=1;i<=6;i++){
        float f=float(i);
        vec3 g=sampleAt(st,f);
        glow+=max(vec3(0.),g-.18)*.063;
        vec2 slide=vec2(.0018*exp2(f),0.);
        glow+=max(vec3(0.),sampleAt(st+slide,f*.62)+sampleAt(st-slide,f*.62)-.76)*.023;
    }
    x=film((x+glow*.69)*(.715-.87*dot(p,p)));
    x=pow(x,vec3(.51));
    // Expose the same moving metal on blue emulsion for the first high reply.
    float l=dot(x,vec3(.25,.66,.09));
    float engraving=smoothstep(.016,.12,length(vec2(dFdx(l),dFdy(l))));
    vec3 cyan=mix(vec3(.008,.025,.052),vec3(.26,.91,1.),.6*engraving+pow(l,3.)*.67);
    cyan+=vec3(1.,.26,.04)*smoothstep(.25,.59,x.r-x.g);
    x=mix(x,cyan,wire*.94);
    // In Piston the first thirteen teeth lock the mill into a line-printer exposure.
    float relief=smoothstep(39.8,40.,beat)*(1.-smoothstep(47.8,48.,beat));
    float hatch=smoothstep(.2,.8,fract((st.x*1.777+st.y)*146.));
    vec3 paper=mix(vec3(.011,.012,.014),vec3(.88,.8,.63),smoothstep(.27,.37,l+.19*engraving+.11*hatch));
    paper=mix(paper,vec3(.98,.115,.01),smoothstep(.18,.37,x.r-x.g));
    x=mix(x,paper,relief*.97);
    x+=(grain-.5)*(.044+.03*bands.w);
    color=vec4(x,1.);
}
