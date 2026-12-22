#version 330
// A bronze votive. Carved once in material space, in units of half a face.
in vec2 uv;
layout(location=0) out vec4 die;
layout(location=1) out vec4 leaf;
uniform sampler2D burin,grainMap;
const float pi=3.141592654;
float sq(float a){return a*a;}
float bell(float x,float r){return exp(-sq(x/r));}
float mound(vec2 p,float x,float y,float w,float h){return exp(-sq((p.x-x)/w)-sq((p.y-y)/h));}
float noise(vec2 p){return textureLod(grainMap,p,0.).r-.5;}
float mark(float x,float w){return 1.-smoothstep(.36*w,w,abs(x));}
float relief(vec2 p,out float mask,out float slit,out float seam){
    float x=p.x,y=p.y;
    float side=.546+.019*bell(y,.115)-.108*smoothstep(.17,.69,-y);
    float disk=sq(x/side)+sq((y-.032)/.838);
    float area=1.-smoothstep(.928,1.017,disk);
    mask=area;
    float dome=sqrt(max(0.,1.-disk));
    float z=.054+.243*dome+.054*bell(y-.45,.291);
    // Arches, cheek, buccal hollow and the notch between lip and chin.
    z+=.044*mound(p,.314,-.024,.19,.153)-.034*mound(p,.357,-.268,.121,.209);
    z+=.034*mound(p,.226,.276,.194,.079)+.018*mound(p,.059,.266,.093,.119);
    z+=.064*mound(p,0.,-.631,.199,.135)-.019*mound(p,0.,-.53,.149,.059);
    z+=.028*mound(p,.093,-.36,.164,.177);
    z-=.021*mound(p,.458,.2,.064,.21);
    // Upper lid overlaps the globe. Cut a channel for the eyelashes.
    float u=(x-.229)/.157;
    float arc=max(0.,1.-u*u);
    float edge=.119+.027*u-.024*arc;
    float lid=y-edge;
    float surround=mound(p,.23,.129,.17,.108);
    z-=.084*mound(p,.223,.135,.2,.141);
    z+=.061*surround+.022*bell(lid-.041,.053)*arc;
    z-=.018*bell(lid-.091*arc,.012)*arc;
    z+=.013*bell(lid+.031,.028)*arc;
    slit=mark(lid,.0105)*smoothstep(-.41,.23,1.-u*u);
    z-=.024*slit;
    float brow=y-(.262+.042*arc+.009*u-.04*sq(max(u,0.)));
    z+=.017*bell(brow,.027)*bell(u,.94)-.012*bell(brow+.04,.032)*bell(u,.97);
    // Fine bridge, nose wings, septum, nostrils and the grooves to the mouth.
    z+=.099*mound(p,0.,.018,.082,.268)+.081*mound(p,0.,-.121,.092,.093);
    z+=.057*mound(p,.089,-.154,.053,.049)+.026*mound(p,.0,-.183,.039,.051);
    z-=.032*mound(p,.071,-.183-.21*(.08-x),.03,.012);
    z-=.018*mound(p,.133,-.16,.016,.048);
    z-=.017*mound(p,.04,-.21,.097,.016);
    z+=.014*mound(p,.039,-.276,.021,.063)-.008*mound(p,0.,-.264,.014,.047);
    z-=.009*mound(p,.13-.51*(y+.181),-.277,.021,.121);
    // The seam is not a smile: droop the corners and break the cupid's bow.
    float a=max(0.,1.-sq(x/.211));
    float part=y+.395+.012*bell(x,.048)-.007*bell(x-.073,.05)+.009*sq(x/.21);
    z+=a*(.032*bell(part-.032,.029)+.013*bell(part-.059,.019)*bell(x-.055,.04));
    z+=.041*a*bell(part+.039,.033);
    seam=bell(part,.009)*smoothstep(-.17,.39,1.-sq(x/.208));
    z-=.019*seam+.01*mound(p,.209,-.414,.025,.031);
    return area*z;
}
void main(){
    vec2 xy=(uv-.5)*vec2(5.6,3.5);
    vec2 p=vec2(abs(xy.x+.004*sin(5.*xy.y)),xy.y+.009*xy.x);
    float x=p.x,y=p.y,mask,slit,seam;
    float z=relief(p,mask,slit,seam);
    vec4 tool=textureLod(burin,uv,0.);
    float r=length(p-vec2(0.,.034));
    float a=atan(p.y-.034,p.x);
    // Broad hammered ground with two scalloped collars and a rose-cut sun.
    float filigree=0.,gold=0.,orn=0.;
    float rim=r-.914-.017*cos(32.*a);
    float tr=r-.921;
    orn+=.081*bell(tr,.076)+.021*bell(rim,.013)+.052*bell(r-1.05,.025);
    float bead=length(vec2((fract(a*64./pi+.5)-.5)*.046,r-.979));
    orn+=.029*sqrt(max(0.,1.-sq(bead/.018)));
    gold+=mark(bead,.015)+.8*mark(rim,.006)+mark(r-1.042,.013);
    float wedge=fract(a*48./pi+.5)-.5;
    float ray=abs(wedge)*r;
    float sun=smoothstep(1.05,1.095,r)*(1.-smoothstep(1.23,1.52+.21*cos(a*24.),r));
    orn+=sun*(.037*bell(ray,.267)+.019*mark(ray-.29,.09));
    gold+=sun*(.73*mark(ray,.08)+.51*mark(ray-.32,.056));
    // Feather vanes spread from the temples. Each cut has two faces,
    // a burnished rib, a hooked barb and a satin flute.
    vec2 root=vec2(.393,.008);
    vec2 delta=p-root;
    float radius=length(delta);
    float fan=atan(delta.y,delta.x)-.221*radius-.079*sin(radius*4.82);
    float id=floor(fan*8.+.5);
    float v=fract(fan*8.+.5)-.5;
    float len=1.046+.141*sin(id*5.1)+.371*cos(.31*id);
    float u=radius/len;
    float taper=smoothstep(0.,.14,u)*(1.-smoothstep(.715,1.03,u));
    float feather=(1.-smoothstep(.41*taper,.41*taper+.053,abs(v)))*smoothstep(.134,.25,radius)*(1.-smoothstep(.917,1.,u))*smoothstep(-1.4,-1.16,fan)*(1.-smoothstep(1.04,1.29,fan));
    float quill=mark(v,.071);
    float barb=fract(u*34.-abs(v)*2.58+.32*sin(22.*u)+.29*id)-.5;
    orn=mix(orn,.112+.053*(1.-abs(v)*2.)+.009*bell(barb,.24)+.018*quill,feather);
    gold=mix(gold,.14+.71*quill+.28*mark(barb,.156)+.36*mark(u-.83,.047),feather);
    // Pleat the veil along the cheeks and coil it under the chin.
    float fold=x-.61+.079*sin(4.27*y)+.16*smoothstep(.22,1.03,-y);
    float pleat=fold*83.+1.04*sin(fold*33.+y*5.21);
    float veil=bell(fold,.19)*(1.-smoothstep(.54,.85,y));
    orn+=veil*(.103+.028*cos(pleat)+.013*sin(pleat*2.));
    gold+=veil*mark(sin(pleat*.5),.146);
    float dent=noise(xy*.047)+.41*noise(xy*.116)+.37*noise(xy*.279);
    float oxide=noise(xy*.0037)+.57*noise(xy*.0081)+.27*noise(xy*.0243)+.24*dent;
    float crest=length(vec2(x*1.15,y-.561));
    float diadem=(.67*mark(crest-.114,.009)+mark(crest-.087,.004)+.81*mark(crest-.153,.006)+mark(crest,.041));
    float brow=.269-.484*sq(x-.229)+.019*sin(11.*(x-.1));
    float brows=mark(y-brow,.019)*bell(x-.223,.149);
    float lash=mark(y-(.126+.027*(x-.229)/.157-.024*max(0.,1.-sq((x-.229)/.157))),.0046)*bell(x-.23,.137);
    float chisels=.59*mark(abs(y+.423)-.04,.0026)*bell(x,.089);
    gold=mix(gold,diadem+.61*brows+.21*seam+.61*lash+chisels,mask);
    float band=mark(abs(y)-1.156,.009)+.53*mark(abs(y)-1.219,.041);
    gold+=tool.r+.71*tool.g+.87*band;
    filigree+=.008*tool.r-.009*tool.g+.018*tool.a+.014*band;
    orn*=1.-mask;
    die=vec4(z,orn+.0013*dent+filigree+.011*diadem,mask,clamp(gold,0.,1.));
    leaf=vec4(oxide,slit,seam,tool.b);
}
