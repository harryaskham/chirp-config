// Inside Lane to One Stop Short. 28 exposures/s. The cut is at 420.
#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int W=1024,H=576,N=W*H;
struct C{
 float r,g,b;
 C operator+(C v)const{return {r+v.r,g+v.g,b+v.b};}
 C operator*(C v)const{return {r*v.r,g*v.g,b*v.b};}
 C operator*(float a)const{return {r*a,g*a,b*a};}
};
constexpr C gold{255,159,61},opal{255,221,133},blue{42,93,139},night{.45,.613,.891};
C pic[N],blur[N];
inline C mix(C x,C y,float a){return x*(1-a)+y*a;}
inline float sat(float t){return max(0.f,min(1.f,t));}
inline float s(float a,float b,float t){float u=sat((t-a)/(b-a));return u*u*(3-2*u);}
inline float sq(float v){return v*v;}
inline float lor(float v){return 1/(1+v*v);}
inline float hash1(float seed){float x=sinf(seed*23.19f)*7931.83f;return x-floorf(x);}
struct Image{
 int w,h,c; vector<unsigned char> a;
 void read(int x,int y,int n=3){
   w=x;h=y;c=n;a.resize(w*h*c);
   if(fread(a.data(),1,a.size(),stdin)!=a.size())abort();
 }
 C at(int i)const{auto p=&a[i*c];return {float(p[0]),float(p[1]),float(p[2])};}
 C get(float x,float y,float* alpha=nullptr)const{
    x=clamp(x,0.f,w-1.001f);y=clamp(y,0.f,h-1.001f);
    int i=int(y)*w+int(x); x-=int(x);y-=int(y);
    if(alpha)*alpha=((a[4*i+3]*(1-x)+a[4*i+7]*x)*(1-y)+(a[4*(i+w)+3]*(1-x)+a[4*(i+w)+7]*x)*y)/255;
    return mix(mix(at(i),at(i+1),x),mix(at(i+w),at(i+w+1),x),y);
 }
}cup,seat,box,cap,bus,road;
enum Part{WRIST,LIGHT,INTAKE,BLOOM,IRIS,LONG,VALVE,UNDER,SAND,FELT,LEFT,CURRENT,AIR,BREATH,KEY};
struct Note{int p;float onset,hold,vel;int pitch;};
vector<Note> notes;
float t,b;
float drive(int k,float rise,float fade,float keep=1){
 float amt=0;
 for(auto n:notes)if(n.p==k){
   float dt=b-n.onset;
   if(dt>0&&dt<n.hold+fade*7)amt+=n.vel*s(0,rise,dt)*expf(-max(0.f,dt-keep*n.hold)/fade);
 }
 return amt;
}
void disk(float x,float y,float r,C color,float light,float halo=0){
 if(r<.11||light<.003)return;
 float rad=(halo?4.5:1.4)*r;
 for(int j=max(int(y-rad),0);j<min(H,int(y+rad+1));j++)
 for(int i=max(int(x-rad),0);i<min(W,int(x+rad+1));i++){
   float z=(sq(i-x)+sq(j-y))/(r*r);
   float a=s(1.2,.61,z)+halo/(1+3*z);
   pic[j*W+i]=pic[j*W+i]+color*(a*light);
 }
}

void stage(float x,float y,float span,float incline,float opacity,float drivebus){
 float a=cosf(incline),d=sinf(incline),k=704/span;
 for(int j=max(0,int(y-span));j<min(H,int(y+span*.39f));j++)
 for(int i=max(0,int(x-span));i<min(W,int(x+span));i++){
    float u=352+k*((i-x)*a+(j-y)*d);
    float v=342+k*((j-y)*a-(i-x)*d);
    if(u<2||u>702||v<2||v>394)continue;
    float alpha;
    C red=bus.get(u,v,&alpha);
    float glow=drivebus;
    auto& p=pic[j*W+i];
    p=mix(p,red*(.98f+glow*.41f),alpha*opacity);
 }
 for(int j=0;j<2;j++){
   float u=(.32f+j*.036f)*span,v=(-.029f-.041f*j)*span;
   disk(x+u*a-v*d,y+v*a+u*d,span*.031f,gold,.514f*opacity,1.57f);
 }
}
void steam(float x,float y,float z,float amp){
 for(int j=0;j<4;j++){
   for(int i=0;i<180;i++){
     float u=i/180.f,w=.071f*(3.5f+j)+t*1.417f-u*6.78f;
     float base=x+z*((j-1.5f)*16+sinf(w)*26+38*u+.32f*cosf(24*u));
     float top=y-z*(191*u+31*j);
     float r=z*(1.77f+5.16f*sinf(u*2.427f));
     disk(base,top,r,blue,amp*.013f*(1-u)*s(0,.18,u),1.09);
   }
 }
}
void china(){
 float light=drive(LIGHT,.18,.81),bow=drive(WRIST,.062,.58,.15),under=drive(UNDER,.37,1.56);
 float wash=drive(BLOOM,1.11,2.27),pane=drive(IRIS,.16,.82),mist=drive(LONG,.29,1.17);
 float flick=drive(VALVE,.12,.65),dust=drive(SAND,.049,.53),breath=drive(INTAKE,.172,.7);
 float run=s(-30.6,-4.36,b);
 float still=s(-15.7,-3.01,b);
 float pan=-1.197f+2.421f*run;
 float x=495+276*sinf(pan),y=249+209*cosf(pan);
 float z=1.064f+.347f*s(-32,-23,b)-.318f*still;
 float cx=506+(x-495)*.39f*(1-still)-11*still,cy=288+(y-365)*.351f*(1-still)-15*still;
 // Match the centroid and eccentricity of the two lips, allowing for the bell's height.
 cy=min(576-288/z,max(288/z,cy));
 cx=min(1024-512/z,max(512/z,cx));
 float lens=s(-32,-27,b)*s(-4,-12,b);
 float snap=s(-4.4625,-4.04,b);
 vector<Note> splash;
 for(auto n:notes)if(n.p==WRIST&&n.onset<=b&&n.onset>b-3)splash.push_back(n);
 float last=drive(WRIST,.123,.803);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   float u=cx+(i-512)/z,v=cy+(j-288)/z;
   float dx=(u-495)/249,dy=(v-269)/164;
   float r=sqrtf(dx*dx+dy*dy),shine=0,dv=0;
   C c=cup.get(u,v);
   if(r<1.05f){
      for(auto n:splash){
         float age=b-n.onset,delta=r-age*.591f;
         float w=lor(delta*9.65f)*s(0,.13,age)*s(2.56,.52,age)*n.vel;
         dv+=w*7*sinf(41*delta);shine+=w*cosf(41*delta);
      }
      C m=cup.get(u+dx*dv,v+dy*dv);
      float warp=.843f+.172f*r*r;
      C street=road.get(698+499*dx*warp+71*sinf(.413f*b),384-292*dy*warp+dv*4);
      m=mix(m,street*C{1.14,.832,.84},.841f*lens);
      float q=s(1,.872,r)*s(434,392,v);
      m=m+gold*(shine*.39f)+blue*(pane*.289f)+opal*(.358f*snap*lor(5*r));
      c=mix(c,m,q);
   }
   float streak=lor((u-305+117*cosf(t*.91f)-.4f*v)/53);
   c=c*(.752f+.12f*wash+.075f*light)+gold*(streak*(.084f+.078f*flick));
   pic[j*W+i]=c;
 }
 float px=512+(x-cx)*z,py=288+(y-cy)*z;
 float moving=s(-31,-27,b)*s(-4.71,-8.984,b);
 float size=z*(90+179*s(-28,-18,b)+18*mist);
 float a=atan2f(-.756f*sinf(pan),cosf(pan))-.133f;
 // Foreshorten the near arc, rest the two tyres on the lip rather than
 // the bottom of the texture, and let the front lamp graze the gilding.
 size*=.61f+.39f*cosf(pan);
 px+=sinf(a)*size*.021f;
 py-=cosf(a)*size*.021f;
 float fwd=pan+.371f;
 float hx=512+(495+277*sinf(fwd)-cx)*z,hy=288+(249+209*cosf(fwd)-cy)*z;
 disk(hx,hy,size*.068f,gold,moving*.817f,2.79);
 for(int i=-12;i<=12;i++){
    float theta=pan+.022f*i;
    float u=512+(495+273*sinf(theta)-cx)*z;
    float v=288+(249+207*cosf(theta)-cy)*z;
    float length=7*z;
    for(int ii=max(0,int(u-length));ii<min(W,int(u+length));ii++)
    for(int jj=max(0,int(v-length));jj<min(H,int(v+length));jj++){
       C& k=pic[jj*W+ii];k=k*(1-.26f*moving*s(1,0,(sq(ii-u)+sq(jj-v))/sq(length)));
    }
 }
 stage(px,py-2*bow,size,a,moving*(.854f+.207f*last),light);
 steam(512+(439-cx)*z,288+(264-cy)*z,z,.763f+mist+.649f*breath);
 for(int i=0;i<86;i++){
   float v=hash1(i+169);
   float xx=584+299*sinf(t*.18f+14*v)+15*cosf(i+3*t);
   float yy=H-fmodf(hash1(i+.77)*H+t*(4+37*v),H);
   disk(xx,yy,.71f+v*1.482f,opal,(.216f+.511f*dust+.423f*under)*(.52f+.45f*sinf(i+t)),1.33);
 }
 // A light left behind after the little saloon is gone.
 disk(px,py,7.74f,gold,s(-11,-6,b)*s(-2.98,-4,b)*(.316f+last),3.57);
}
void carriage(){
 float strike=drive(KEY,.054,.243,.34),felt=drive(FELT,.14,.727),air=drive(AIR,.55,1.16);
 float left=drive(LEFT,.274,.735),tug=drive(CURRENT,.364,.399),brush=drive(BREATH,.094,.938);
 float u=s(4.85,23.381,b),roll=s(15.83,23.36,b);
 float z=1.081f-.568f*u;
 float x=512+239*u+5*sinf(t*1.31f)*u,y=262+243*u+3*sinf(1.95f*t)*u;
 float tremble=0,delta=0;
 for(auto n:notes)if(n.p==FELT&&n.onset<=b){
     float dt=b-n.onset;
     tremble+=n.vel*sinf(dt*31.71f)*expf(-2.947f*dt);
     delta+=n.vel*s(0,.059,dt)*s(.441,.076,dt);
 }
 float shift=27*delta+29*strike;
 float zoom=1.082f+.172f*(1-u)+.043f*left;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float p=512+(i-512)/zoom-26*roll,v=288+(j-288)/zoom-13*roll;
    C c=seat.get(p,v);
    float wet=s(95,164,p)*s(892,775,p)*s(243,142,v);
    if(wet>0){
       float wave=(1+air*4)*sinf(.098f*p+v*.177f+t);
       C rain=road.get(1012-1.11f*p+111*sinf(t*.637f)+wave,v+264);
       c=mix(c,rain,wet*(.41f+.17f*air));
    }
    float a=(i-x)/z+768,h=(j-y)/z+452.63f;
    if(a>=2&&h>=2&&a<1534&&h<862){
       float alpha,ma;
       float dx=(a-768)/282,dy=(h-452)/209;
       float r=dx*dx+dy*dy;
       float w=s(1.42,.74,r);
       C l=box.get(a+tremble*w*4.7f,h+w*1.31f*tremble,&alpha);
       if(w>0){
          float bend=.7f+.28f*r;
          C mir=road.get(710+dx*591*bend+77*sinf(t*.623f),351-317*dy*bend);
          float sheen=lor((dx+.351f-.41f*sinf(b*1.544f)+.49f*dy)*19);
          l=l+mir*C{.43,.32,.291}*(w*(.593f+.22f*air)) +opal*(w*sheen*(.097f+.29f*felt));
       }
       C push=cap.get(a,h-shift,&ma);
       l=mix(l,push,ma);
       c=mix(c,l*(.925f+felt*.107f),alpha);
    }
    pic[j*W+i]=c;
 }
 disk(x+34*z,y-216*z+shift*z,11*z,opal,.278f+strike,2.163f);
 disk(326,411,4.21f,gold,roll*(.916f*tug+.666f*brush),4.262f);
 for(int j=0;j<184;j++){
    float v=hash1(j+.421f),d=hash1(j*9.333f);
    float xx=218+611*v+9*sinf(t*1.21f+d*9);
    float yy=fmodf(d*247+t*(.56f+v*4.3f),247.f);
    float fade=s(5,59,yy)*s(222,163,yy);
    disk(xx,yy,.55f+v*1.61f,opal,u*fade*(.431f+.391f*air),1.21);
 }
}
void finish(){
 static unsigned char out[N*3];
 constexpr int k=10;
 for(int y=0;y<H;y++){
   C a={};
   for(int x=-k;x<W;x++){
     auto hot=[](C c){return c*s(135,254,c.r+.15f*c.g);};
     if(x+k<W)a=a+hot(pic[y*W+x+k]);
     if(x>k)a=a+hot(pic[y*W+x-k-1])*-1;
     if(x>=0)blur[y*W+x]=a*(1.f/(2*k+1));
   }
 }
 for(int x=0;x<W;x++){
   C a={};
   for(int y=-k;y<H;y++){
      if(y+k<H)a=a+blur[(y+k)*W+x];
      if(y>k)a=a+blur[(y-k-1)*W+x]*-1;
      if(y<0)continue;
      int i=y*W+x;
      float shade=1.078f-.143f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.41f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}

int main(int argc,char**argv){
 cup.read(W,H);seat.read(W,H);box.read(1536,864,4);cap.read(1536,864,4);bus.read(704,396,4);road.read(1376,768);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){
    int f=atoi(argv[i]);t=f/28.f;b=f<420?(f-420)*8.f/105:(f-420)/15.f;
    if(f<420)china();else carriage();
    finish();
 }
}
