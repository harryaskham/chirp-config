#version 330
in vec3 p,q,bary;
flat in int ink,animal;
flat in float barb;
uniform vec3 eye;
uniform vec4 flight,hands,wire,band,key,cue;
uniform sampler2D grainMap;
out vec4 color;
const vec3 snow=vec3(.993,.94,.789),blue=vec3(.026,.066,.194),dark=vec3(.008,.017,.039),red=vec3(1.,.044,.039),ice=vec3(.179,.838,1.);
void main(){
    vec3 n=normalize(cross(dFdx(p),dFdy(p)));
    vec3 v=normalize(eye-p);
    vec3 r=reflect(-v,n);
    vec3 edge=bary/max(fwidth(bary),vec3(.00001));
    float d=min(min(edge.x,edge.y),edge.z);
    float grain=texture(grainMap,vec2(q.z*.91+q.y,q.x*2.4)).r;
    vec3 paper=ink==0?dark:(ink==1?blue:(ink==2?snow:(ink==3?ice:(ink==4?red:snow))));
    float l=.5+.5*dot(n,normalize(vec3(-.4,1.,.73)));
    if(cue.x==1.||cue.x==3.){
        if(ink==0)paper=snow;
        if(ink==1)paper=ink==1&&cue.x==3.?vec3(.83,.261,.612):ice;
        if(ink==2)paper=blue;
        if(ink==3)paper=dark;
    }
    if(cue.x==4.&&ink!=4){
        float g=clamp(.52+.47*r.y+.21*cos(r.x*21.+r.z*5.),.0,1.);
        paper=mix(blue,ice,g);
        paper=mix(paper,snow,smoothstep(.92,.984,sin(17.*r.z+1.4*flight.y)));
    }
    vec3 c=paper*(.59+.61*l)*(.87+.23*grain);
    // Rag fibres and the foil underprinting run in the flat sheet's coordinates.
    // The analytic footprint takes out the fine work before it can alias.
    vec2 paperUV=vec2(q.x+.31*q.y,q.z+.76*q.y);
    float fibre=texture(grainMap,paperUV*vec2(.076,.82)).r-.5;
    float nap=texture(grainMap,paperUV*vec2(.75,.051)).r-.5;
    float radius=length(vec2(q.x-.337,q.y-.094))+.29*abs(q.z);
    float fans=radius*36.+1.45*sin(8.*q.x+4.*q.z)+.21*fibre;
    float footprint=fwidth(fans);
    float engraving=(1.-smoothstep(.23,.53,footprint))*
        (1.-smoothstep(.058,.17+footprint*.38,abs(fract(fans)-.5)));
    float gold=step(.17,radius)*(.24+.76*smoothstep(.46,.96,l+.22*wire.z));
    c*=1.+.19*fibre+.13*nap;
    c+=vec3(1.,.68,.23)*gold*engraving*(.29+.39*wire.z);
    float edgeLight=exp(-.65*d)*smoothstep(.16,.55,grain+.19*nap);
    c+=snow*.21*edgeLight*(.21+.79*l);
    if(ink!=4)c=mix(mix(ice,snow,wire.z),c,smoothstep(.03,.62,d)*.66+.34);
    float spec=pow(max(.0,dot(r,normalize(vec3(.61,.11,.41)))),36.);
    c+=snow*(.17+wire.x*.73)*spec;
    if(ink==5)c+=snow*(.29+.64*hands.x);
    if(ink==4)c=mix(red,snow,.29*hands.w);
    if(animal>0)c=mix(c,dark,.14+float(animal)*.009);
    if(barb>0.){
        vec3 foil=mix(red,vec3(.28,.008,.08),.34+.33*r.y);
        if(ink==5||ink==1)foil=ice;
        if(ink==0||ink==4)foil=snow;
        foil*=.46+.73*l+.16*nap;
        foil+=snow*engraving*.47+ice*edgeLight*.53;
        c=mix(c,foil,barb);
    }
    color=vec4(c,1.);
}
