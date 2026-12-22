#version 330
// Each bank is one moving chuck, a helical winding, 24 fins, 16
// shouldered cap screws and a very fine parametric meniscus.
in vec2 chart;
uniform int kind;
uniform vec3 age;
uniform vec4 drive[3];
out vec3 P,N;
out vec2 stock;
flat out vec4 heat;
const float tau=6.283185307;
float side,copy,tip,drawIn,magnet,gap,lock;
vec4 hand,relay;
mat2 spin(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 lathe(float x,float r,float theta){return vec3(x,r*cos(theta),r*sin(theta));}
// Hard shoulders separated by short polished chamfers. Duplicated axial
// stations are radial spans, not a height map painted onto a cylinder.
const vec2 cut[32]=vec2[](
    vec2(0.,.001),vec2(0.,.142),vec2(.008,.152),vec2(.023,.152),vec2(.025,.145),vec2(.031,.145),vec2(.033,.153),vec2(.065,.168),
    vec2(.071,.168),vec2(.071,.199),vec2(.078,.206),vec2(.097,.206),vec2(.103,.199),vec2(.103,.159),vec2(.138,.159),vec2(.141,.164),
    vec2(.146,.164),vec2(.15,.159),vec2(.398,.159),vec2(.398,.228),vec2(.404,.237),vec2(.437,.237),vec2(.444,.229),vec2(.444,.214),
    vec2(.463,.214),vec2(.467,.24),vec2(.474,.246),vec2(.498,.246),vec2(.504,.241),vec2(.504,.203),vec2(.523,.191),vec2(1.28,.191));
vec3 shape(float u,float v){
    float a=tau*v;
    if(kind==0){
        // Hexagonal instability in staggered rings. At contact a narrow
        // neck remains at the equator rather than two intersecting ellipsoids.
        float g=u;
        float arc=sin(u*1.5707963);
        float ribs=12.*a+side*.47*hand.z+1.91*relay.z;
        float row=3.*tau*u+hand.z*.61;
        float peaks=.50+.25*cos(ribs)+.25*cos(.5*ribs)*cos(row);
        float fissure=pow(max(.0,peaks),6.);
        float waist=mix(.122,.097,magnet)*cos(1.5707963*u)+.013;
        float bulge=.019*sin(3.14159*u)*(1.+.49*sin(3.*a+.92*hand.z));
        float spike=magnet*(.168+.12*relay.w)*fissure*pow(max(0.,sin(3.14159*u)),.72);
        float radius=waist+bulge+spike;
        // Roll the last ring into one continuous throat when both banks lock.
        radius=mix(radius,.018+(.081+.024*relay.w)*(1.-cos((1.-u)*4.3)),lock*smoothstep(.81,.99,u));
        radius=mix(radius,max(.00007,radius*(1.-smoothstep(.936,1.,u))),1.-lock);
        float x=tip-mix(arc,g,.42+.58*lock)*gap;
        vec3 p=lathe(x,radius,a);
        p.y+=sin(3.14159*u)*(.024*hand.z-.031+.073*relay.z)*(1.-lock*smoothstep(.77,1.,u));
        return p;
    }
    if(kind==1){
        int j=min(30,int(31.*u));vec2 d=mix(cut[j],cut[j+1],31.*u-float(j));
        return lathe(tip+d.x,d.y,a);
    }
    if(kind==2){
        float theta=side*20.*tau*u+.036*hand.z;
        return lathe(tip+.113+.273*u+.0067*sin(a),.179+.0067*cos(a),theta);
    }
    if(kind==3){
        float theta=copy*tau/24.+side*.082*hand.z;
        float height=.042*(.81+.19*cos(3.14159*(u-.5)));
        vec3 rib=vec3(tip+.532+.74*u,.203+height*cos(a),.010*sin(a));
        rib.yz=spin(theta)*rib.yz;return rib;
    }
    float theta=(copy+.5)*tau/16.;
    float radius=.016*min(1.,min(23.*u,18.*(1.-u)))*(u<.32?.74:1.);
    vec3 cap=lathe(tip+.369+.04*u,radius,a);
    cap.yz+=.209*vec2(cos(theta),sin(theta));return cap;
}
vec3 rotate(vec3 p){
    p.x*=side;
    p.xz=spin(.29-.6*age.z)*p.xz;
    p.xy=spin(.115-.21*age.z+.018*(drive[0].x-drive[1].x))*p.xy;
    return p;
}
void main(){
    int i=gl_InstanceID%2;side=float(2*i-1);copy=float(gl_InstanceID/2);
    hand=drive[i];relay=drive[2];
    drawIn=smoothstep(0.,16.,age.x)*smoothstep(1.,15.,age.y);
    float squeeze=clamp(min(drive[0].x,drive[1].x)*1.55+relay.x*1.26,0.,1.);
    magnet=clamp(hand.x*.81+.18*hand.w+relay.x*.82+relay.w*.46,0.,1.);
    lock=smoothstep(.28,.83,squeeze);
    tip=.356-.131*hand.x-.108*relay.x+1.05*(1.-drawIn);
    gap=mix(min(tip-.011,.097+.083*hand.x+.055*relay.x),tip,lock);
    float u=chart.x,v=chart.y;
    vec3 p=shape(u,v);
    vec3 du=shape(min(1.,u+.00016),v)-shape(max(0.,u-.00016),v);
    vec3 dv=shape(u,v+.00016)-shape(u,v-.00016);
    vec3 n=cross(dv,du);
    P=rotate(p);N=rotate(n*inversesqrt(max(dot(n,n),1.e-25)));
    stock=vec2(p.x-tip,v);heat=vec4(hand.y,relay.y,magnet,side);
    float z=2.33-.21*age.z-P.z;
    float lens=1.+.292*smoothstep(45.,110.,age.x)*smoothstep(13.,38.,age.y);
    gl_Position=vec4(P.xy*vec2(2.25,4.)*lens,z*.84-.82,z);
}
