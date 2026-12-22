// Shared optics, sampling and noise for every specimen.
const float PI=3.14159265359, TAU=6.28318530718;
uint seed_;
uint pcg(uint v){uint s=v*747796405u+2891336453u;uint w=((s>>((s>>28u)+4u))^s)*277803737u;return (w>>22u)^w;}
void rng(uvec2 p,uint k){seed_=pcg(p.x+pcg(p.y+pcg(k)));}
float rnd(){seed_=pcg(seed_);return float(seed_>>8)*(1./16777216.);}
vec2 rnd2(){return vec2(rnd(),rnd());}
float hash1(uint n){return float(pcg(n)>>8)*(1./16777216.);}
float hash(vec2 p){uvec2 q=floatBitsToUint(p+vec2(.0));return hash1(q.x^pcg(q.y));}
float hash(vec3 p){uvec3 q=floatBitsToUint(p+vec3(.0));return hash1(q.x^pcg(q.y^pcg(q.z)));}
vec3 hash3(vec3 p){uint h=uint(hash(p)*16777215.);return vec3(hash1(h),hash1(h+7919u),hash1(h+104729u));}
float sq(float x){return x*x;}
float sat(float x){return clamp(x,0.,1.);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float luma(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}

float vnoise(vec3 p){
    vec3 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);
    return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
               mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);
}
float fbm(vec3 p,int oct){float a=0.,w=.5;for(int i=0;i<oct;i++){a+=w*vnoise(p);p=p.yzx*2.03+17.1;w*=.5;}return a;}

mat3 basis(vec3 n){float s=n.z>=0.?1.:-1.,a=-1./(s+n.z),b=n.x*n.y*a;return mat3(vec3(1.+s*n.x*n.x*a,s*b,-s*n.x),vec3(b,s+n.y*n.y*a,-n.y),n);}
vec2 disk(vec2 u){float r=sqrt(u.x),a=TAU*u.y;return r*vec2(cos(a),sin(a));}
vec3 cosine(vec3 n,vec2 u){vec2 d=disk(u);return normalize(basis(n)*vec3(d,sqrt(max(0.,1.-u.x))));}
// Visible-normal GGX sampling (Heitz 2018).
vec3 ggx(vec3 v,vec3 n,float a,vec2 u){
    mat3 b=basis(n);vec3 w=v*b;vec3 h=normalize(vec3(a*w.xy,w.z));
    float l=dot(h.xy,h.xy);vec3 t=l>0.?vec3(-h.y,h.x,0)/sqrt(l):vec3(1,0,0),s=cross(h,t);
    vec2 d=disk(u);float k=.5*(1.+h.z);d.y=mix(sqrt(max(0.,1.-d.x*d.x)),d.y,k);
    vec3 m=d.x*t+d.y*s+sqrt(max(0.,1.-dot(d,d)))*h;
    return b*normalize(vec3(a*m.xy,max(0.,m.z)));
}
float schlick(float c,float f0){return f0+(1.-f0)*pow(1.-sat(c),5.);}
float fresnel(float c,float eta){ // unpolarised dielectric; eta = n_in/n_out
    float s2=eta*eta*(1.-c*c);if(s2>1.)return 1.;float t=sqrt(1.-s2);
    float a=(eta*c-t)/(eta*c+t),b=(c-eta*t)/(c+eta*t);return .5*(a*a+b*b);}
// CIE 1931 multi-lobe fit (Wyman et al. 2013), to linear sRGB.
vec3 cie(float l){
    #define G(m,a,b) exp(-.5*sq((l-m)*(l<m?a:b)))
    float x=.362*G(442.,.0624,.0374)+1.056*G(599.8,.0264,.0323)-.065*G(501.1,.0490,.0382);
    float y=.821*G(568.8,.0213,.0247)+.286*G(530.9,.0613,.0322);
    float z=1.217*G(437.,.0845,.0278)+.681*G(459.,.0385,.0725);
    #undef G
    return vec3(3.2406*x-1.5372*y-.4986*z,-.9689*x+1.8758*y+.0415*z,.0557*x-.2040*y+1.0570*z);
}
// Uniform 400-700 nm sample; average over many is white.
vec3 spectral(float u,out float nm){nm=mix(400.,700.,u);return cie(nm)*2.803*vec3(.8297,1.0545,1.1008);}
vec3 blackbody(float k){ // chromaticity only, luminance normalised
    float l[3]=float[](610.,549.,465.);vec3 c;
    for(int i=0;i<3;i++)c[i]=1./(pow(l[i]/549.,5.)*(exp(14387769./(l[i]*max(k,300.)))-1.));
    return c/max(luma(c),1e-12);
}
// Interference colour of a film (thickness nm, index n) over a dark substrate.
vec3 film(float d,float n,float c){
    float ct=sqrt(1.-(1.-c*c)/(n*n));vec3 p=TAU*2.*n*d*ct/vec3(612.,549.,464.);
    return .5-.5*cos(p);
}
