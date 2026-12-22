#version 330
in vec3 p,q,bary;
flat in int ink,animal;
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
    if(ink!=4)c=mix(mix(ice,snow,wire.z),c,smoothstep(.03,.62,d)*.66+.34);
    float spec=pow(max(.0,dot(r,normalize(vec3(.61,.11,.41)))),36.);
    c+=snow*(.17+wire.x*.73)*spec;
    if(ink==5)c+=snow*(.29+.64*hands.x);
    if(ink==4)c=mix(red,snow,.29*hands.w);
    if(animal>0)c=mix(c,dark,.14+float(animal)*.009);
    color=vec4(c,1.);
}
