#version 330
uniform sampler2D stock,stencil;
uniform vec4 act[13],hands,wire;
in vec2 uv;
out vec4 color;
const vec3 cream=vec3(.978,.887,.684),ink=vec3(.024,.037,.107),red=vec3(.92,.048,.02),gold=vec3(.97,.594,.175);
float grain(vec2 p){return texture(stock,p).r-.5;}
float shadow(vec2 p){
    vec2 at=.5+p/vec2(4.24,2.65);
    float a=0.;
    for(int j=0;j<6;j++){
        float n=float(j)*2.399963;
        a+=step(texture(stencil,at+vec2(cos(n),sin(n))*(.0009+.00044*float(j))).r,.692);
    }
    return a/6.;
}
float line(float x,float w){float r=max(.00058,fwidth(x)*.61);return 1.-smoothstep(w-r,w+r,abs(x));}
float cut(float x){float r=max(.00058,fwidth(x)*.63);return 1.-smoothstep(-r,r,x);}
void main(){
    vec2 p=(uv-.5)*vec2(3.555556,2.);
    float t=act[0].x,u=act[0].y,b=act[0].z,a=act[0].w;
    float fibre=grain(p*vec2(.066,1.032)),rag=grain(p*vec2(.714,.058)),grit=grain(p*.211);
    vec2 q=p+vec2(.003*rag,.002*fibre);
    vec2 sun=q-vec2(.71-.78*u-.37*b+.26*a,.17+.13*cos(.84*t)-.27*a);
    float r=length(sun),A=atan(sun.y,sun.x);
    float radius=.421+.231*u+.061*act[1].w+.033*wire.z;
    float eclipse=cut(r-radius);
    float spokes=line(sin(A*66.-.32*t),.088)*smoothstep(.73,1.13,r);
    float rays=line(r-radius-.042,.004)+line(r-radius-.063,.0014)+line(r-radius-.147,.002);
    float intaglio=sin(121.*r+.77*sin(18.*A)+2.7*rag+fibre);
    vec3 page=mix(cream,ink,b*(1.-a));
    vec3 moon=mix(red,gold,b*(1.-a))*(.84+.094*intaglio+.16*rag);
    vec3 field=mix(page,moon,eclipse);
    field+=gold*(rays*.54+spokes*.31);
    // Incised waves left behind by a block; the second strike prints them in negative.
    float x=q.x+.09*t,level=q.y+.45-.14*sin(x*2.-.51*t);
    for(int i=0;i<4;i++){
        float j=float(i);
        vec2 v=vec2(x+.17*j,level+.12*j+.027*wire.x);
        v.x=mod(v.x+.2,.4)-.2;
        float d=length(v);
        float rim=sin(131.*d-.52*t+.11*rag);
        float wave=step(0.,v.y)*cut(d-.211);
        field=mix(field,mix(ink,cream,b)*(.49+.39*line(rim,.19))+gold*.51*line(rim,.116),wave*(.69+.27*step(.5,j)));
    }
    // Water on the back of the sheet is not obliged to reproduce the front.
    field*=1.+.19*fibre+.18*rag+.117*grit;
    float shade=shadow(p);
    vec3 recess=mix(ink,red,.18+.48*act[1].x);
    field=mix(field,recess*.52,shade*.83);
    field*=1.-.11*dot(p*vec2(.61,1.),p*vec2(.61,1.));
    color=vec4(field,0.);
}
