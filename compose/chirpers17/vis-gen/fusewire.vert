#version 330
// pose
out vec4 signalWire;
void main(){
    int i=gl_InstanceID%15;
    float side=gl_InstanceID<15?-1.:1.;
    float id=float(i),u=float(gl_VertexID/2)/319.;
    float edge=gl_VertexID%2==0?-1.:1.;
    vec4 w=music[1],e=music[4];
    float t=music[0].x;
    float charge=side<0.?w.x:w.y;
    float f=side<0.?e.x:e.y;
    float g=side<0.?e.z*2.:e.z*2.-1.;
    float strand=floor((id-3.)/4.);
    float hot=clamp(g*3.-strand,0.,1.);
    // Three four-ply leads peel off in the order of the two descents.
    // The three fine leads through the head remain after the flash.
    float peel=i<3?0.:hot*hot;
    float root=i<3?.294+.022*id:-.11-.062*strand;
    float x=i<3?.081:.012;
    float start=x+peel*(1.86+.57*strand);
    float vol=sin(3.14159265*u);
    float bow=.47-.4*w.w+.034*w.z;
    float dy= i<3?(.24+.14*id)*vol+(.76-.049*id)*u:
      (-.17-.19*strand)*u-bow*vol-.096*vol*sin(u*4.6+strand);
    float wave=20.*u+t*1.4;
    dy+=.066*sin(wave+side)*vol*(charge+f);
    dy+=peel*(1.-u)*(.19*cos(t*3.+id)+.45*sin(9.*u+id));
    float lay=2.*3.141593*(u*14.+.25*id);
    vec3 p=vec3(side*mix(start,4.6,u),root+dy,.038);
    if(i>=3)p.yz+=.007*vec2(cos(lay),sin(lay));
    p.y+=edge*(i<3?.0031:.00247);
    float leading=exp(-pow(abs((u-charge*.34)/.061),2.));
    float light=.068+1.3*leading*charge+.8*f+.19*music[3].w;
    signalWire=vec4(.124,.041,light*(i<3?.69:.57),.1);
    gl_Position=plate(p);
}
