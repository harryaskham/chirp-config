// Night Bus Window. A low reed takes the city's breath.
// Feed rgb24 plates, rgba whale, numeric note strip, then the requested frames.
#include <array>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
constexpr int W=1024,H=576, N=W*H;
struct V {
  float r,g,b;
  V operator+(V c)const{return {r+c.r,g+c.g,b+c.b};}
  V operator*(float a)const{return {r*a,g*a,b*a};}
  V operator*(V c)const{return {r*c.r,g*c.g,b*c.b};}
};
constexpr V amber{255,165,61},ice{101,183,235},sun{255,230,167};
inline float clip(float t){return max(0.f,min(t,1.f));}
inline float s(float a,float b,float t){t=clip((t-a)/(b-a));return t*t*(3-2*t);}
inline float sq(float t){return t*t;}
inline V mix(V a,V b,float t){return a*(1-t)+b*t;}
inline float halo(float x){return 1/(1+x*x);}
inline float frac(float x){return x-floorf(x);}
unsigned int seed=1703;
float rnd(){seed=1664525*seed+1013904223;return float(seed>>8)/16777216.f;}
struct Bitmap{
 int w,h,n;
 vector<unsigned char> p;
 void load(int width=W,int height=H,int chan=3){
   w=width;h=height;n=chan;p.resize(w*h*n);
   if(fread(p.data(),1,p.size(),stdin)!=p.size())abort();
 }
 V at(int i)const{auto a=&p[i*n];return {float(a[0]),float(a[1]),float(a[2])};}
 V get(float x,float y,float *alpha=nullptr)const{
   x=clamp(x,0.f,w-1.001f);y=clamp(y,0.f,h-1.001f);
   int i=int(y)*w+int(x);x-=int(x);y-=int(y);
   if(alpha){
     *alpha=((p[i*4+3]*(1-x)+p[(i+1)*4+3]*x)*(1-y)+(p[(i+w)*4+3]*(1-x)+p[(i+w+1)*4+3]*x)*y)/255.f;
   }
   return mix(mix(at(i),at(i+1),x),mix(at(i+w),at(i+w+1),x),y);
 }
}road,smoke,dream,swimmer;
V frame[N],after[N],lightmap[N];
enum Inst{LAMP,STREAK,RAIL,UPPER,AXLE,WHEEL,WIPER,DROPS,CORD,VELOUR};
struct Note{int part;float a,d,v,n;};
Note notes[512];int total;
struct Drop{float x,y,r,f,e,p;};
vector<Drop> beads;
float t,b,lamp,streak,rail,roadbeat,tunnel,enter,hold,spin,bell,drift,zoom,lx,ly,slide,shiver,air,tail,whalex,whaley,whalesize,lane[5];
float env(int part,float rise,float life,float sustain){
 float z=0;for(int j=0;j<total;++j){
  auto [i,a,d,v,n]=notes[j];float dt=b-a;
  if(part==i&&dt>0&&dt<sustain*d+life*6)z+=v*s(0,rise,dt)*expf(-max(0.f,dt-sustain*d)/life);
 }return z;
}
void cues(float time){
 t=time;b=t*100/60;
 lamp=env(LAMP,.19,.58,.55);streak=env(STREAK,.22,.62,.6);
 rail=env(RAIL,.21,.79,.65);roadbeat=env(WHEEL,.055,.45,.0);
 bell=env(DROPS,.018,.26,.12);air=env(UPPER,.39,1.08,.8);
 hold=s(4.7,6.16,t);tunnel=s(11.42,12.76,t);enter=s(12.06,17.94,t);
 spin=.23*env(WIPER,.16,.52,.39);
 drift=58*t-21*max(0.f,t-5.8f);
 shiver=env(CORD,.31,.66,.4);
 tail=t*1.48+.22f*lamp-.21f*streak;
 whalesize=.57+.117*enter+.028*air;
 whalex=316+178*s(11.02,18.52,t);whaley=332-11*s(11.26,17.51,t)+12*sinf(.87*t);
 // The wheel ceases below us. All beads run off except the one in the gate.
 zoom=1+.45*s(0,6,t)+.64*s(6,12,t)+8.3*enter*enter;
 lx=670-163*s(.42,11.55,t)+6*sinf(.62*t);
 ly=169+114*s(.35,9.9,t)+6*sinf(.84*t);
 slide=t*.25+hold*.44;
 for(auto &v:lane)v=0;
 for(int j=0;j<total;++j){
   auto [i,a,d,v,n]=notes[j];float dt=b-a;
   if(dt>0&&dt<6.4&&(i==LAMP||i==STREAK||i==RAIL))
     lane[int(n)%5]+=v*s(0,.12,dt)*expf(-max(0.f,dt-d)/1.63f);
 }
}
// Glare drawn in linear layers; do not clip until lens bloom is added.
void disk(float x,float y,float r,V c,float iris,float strength){
 int rad=int(2.7*r+2);
 for(int j=max(0,int(y)-rad);j<min(H,int(y)+rad+1);j++)
 for(int i=max(0,int(x)-rad);i<min(W,int(x)+rad+1);i++){
   float q=(sq(i-x)+sq(j-y))/(r*r);
   float light=.18f/(1+2.8f*q)+.115f*s(1.19,.87,q)+iris*.106f*halo((q-.89f)*9);
   frame[j*W+i]=frame[j*W+i]+c*(light*strength);
 }
}
void outside(){
 float pan=drift*.48;
 for(int y=0;y<H;y++){
  float py=.812*y+54+4.3*sinf(t*.79)+.88*roadbeat;
  for(int x=0;x<W;x++){
   float px=.888*x+pan;
   V col=smoke.get(1023-fabsf(fmodf(px,2046)-1023),py);
   frame[y*W+x]=mix(col*V{.41,.51,.71}+V{1,4,11},V{1,5,14},tunnel*.94);
  }
 }
 for(int j=0;j<21;++j){
    float x=116+j*147-drift*2;
    float r=43+21*cosf(j*1.73);
    float y=145+72*sinf(j*3.84)+.084*x+10*sinf(.62*t);
    V color=(j%4==1)?ice:amber;
    float w=(.73+.91*lamp+.44*streak)*(.75+.32*cosf(j*1.74))*(1-.82*tunnel);
    disk(x,y,r,color,1,w);
    disk(x,y+233,r*.68,color,0,w*.55);
    disk(x+33-41*streak,y+89,r*.41,ice,1,w*(.12+streak));
 }
}
V world(float x,float y){
 float awave=2.4*sinf(.042*y+t)+1.52*sinf(.029*x-.43*t);
 V bk=dream.get(17+.779*x+14*sinf(.44*t)+awave,149+.708*y+1.76*sinf(.03*x+.97*t));
 float light=.18+.11*sinf(x*.022+t*.6+y*.008)+.041f*streak;
 V ocean=bk*V{.25,.47,.65}+V{2,16,24}+ice*(.093f*light);
 ocean=mix(ocean,bk*V{.95,.91,.94},s(13.2,17.68,t)*.95);
 // Thin shafts are broken by the inverted roof line.
 float h=x-y*.289f+36*sinf(.643f*t);
 float shaft=halo((h-537)/93)+.72f*halo((h-621)/23)+.53f*halo((h-385)/87);
 ocean=ocean+sun*(.168f*shaft*s(592,75,y)*s(251,89,fabsf(y-193)));
 // When the echo overtakes the first note, a little line of swifts has
 // already left the far side of the reflected water.
 if(y<204&&t>12.0){
   for(int k=0;k<7;k++){
     float c=5+48*(t-12.0f)+35*k;
     if(fabsf(c-x)>18)continue;
     float size=12+4*sinf(3.39*k);
     float q=(x-c)/size;
     float sy=111+8*cosf(.82*t+2.16*k)+6*k+17*sinf(7*k+.34*t);
     float z=y-sy-size*(.61f*abs(q)*sinf(8*t+1.51*k)+.28f*q*q+.18f*q);
     float ink=s(1.02f,.73f,abs(q))*s(2.17f,.09f,abs(z)*(1.1f+.45f*abs(q)));
     ocean=mix(ocean,V{12,31,43},ink*.837f*s(12,13,t));
   }
 }
 // Articulated shoulder, undulating tail delayed further along the spine.
 float u=(x-whalex)/whalesize+694;
 float v=(y-whaley)/whalesize+369;
 if(u<1||u>=1374||v<12||v>833||t<10.7)return ocean;
 v+=76*sq(s(644,88,u))*sinf(tail-1.93+.0036*u)+.044f*(u-699)*cosf(t*.833);
 float fin=s(429,624,v)*s(579,728,u)*s(1017,836,u);
 u+=fin*55*sinf(tail-.4);
 v+=fin*34*cosf(tail);
 if(v<4||v>761)return ocean;
 float a;
 V whale=swimmer.get(u,v,&a);
 // The same five lamps that hover on the outside now pick out these windows.
 float glazing=s(207,237,v)*s(287,263,v)*s(615,640,u)*s(986,959,u)*s(119,208,whale.r);
 int k=clamp(int((u-620)/71),0,4);
 whale=whale*V{.87,.967,.97}+ice*.028;
 float caustic=halo((v-352+23*sinf(u*.021-t*1.46)+19*sinf(u*.044+t*.92))/8);
 whale=whale+ice*(caustic*.203*s(275,360,u)*s(1150,910,u)*s(12.54,15,t));
 whale=whale+amber*(glazing*(.06+lane[k]*.87+.24*rail));
 return mix(ocean,whale,a*s(10.95,13.18,t));
}
void bead(float cx,float cy,float radius,float ratio,float phase,float wrinkle,bool hero){
 if(cx+1.4*radius<0||cx-1.4*radius>=W||cy+radius*ratio*1.45<0||cy-radius*ratio*1.45>=H)return;
 float w=radius,h=radius*ratio,ry=1/h;
 float bend=hero?.047f:.118f,warpx=cosf(phase),warpy=sinf(phase);
 float tilt=hero?.13f*sinf(.665*t):.076f*warpx;
 float softness=hero?s(.8,5.3,t):.7+.29*cosf(phase);
 float blend=s(10.36,12.49,t);
 for(int j=max(0,int(cy-h*1.43));j<min(H,int(cy+h*1.43+1));j++){
  float b=(j-cy)*ry;
  float shift=1+b*.107-.104*sq(b)+wrinkle*.04*sinf(phase+b*6+t);
  float ix=1/max(.34f,w*shift);
  for(int i=max(0,int(cx-w*1.41));i<min(W,int(cx+w*1.41+1));i++){
   float u=((i-cx)-tilt*w*b)*ix;
   float v=b+bend*(u*u-.389f)*warpx;
   float z=u*u+v*v;
   if(z>1.31)continue;
   V &out=frame[j*W+i];float outside=clip((1-z)*w*.5f+.61f);
   if(z>=1.015f&&outside<.016f){
     out=out*(1-.47f*s(1.28f,1.f,z));
     continue;
   }
   float depth=sqrtf(max(.0001f,1-z));
   float f=.79f+.291f*z+.14f*z*z;
   float mu=clamp(512+235*(cx/W-.5f)+194*sinf(.42*t)-397*u*f,0.f,1023.f);
   float mv=clamp(340-267*v*f+38*warpy-25*shiver,0.f,575.f);
   V city=road.get(mu,mv);
   city=city*V{.694,.742,.87}+V{1,8,17};
   if(hero){
     // Refract the swimmer with the same cap as the street. The image of
     // the street inverts; the nested room on the swimmer remains upright.
     float a=s(12.36,17.68,t),x=512+u*f*493,y=288+v*f*351;
     float r=sq(1-a);
     V interior=world(i+(x-i)*r,j+(y-j)*r);
     city=mix(city,interior,blend);
   }else city=mix(city,out,.095+.47*(1-softness));
   float glint=halo((z-.846)*22)*clip(.3+.84*v-.41*u);
   float fringe=halo((z-.951f)*57);
   float edge=s(.77,1,z);
   float pin=halo((sq(u+.471-.038f*streak)+sq(v+.674+.046f*streak))*131);
   float rimlight=halo((sq(u-.477)+sq(v-.692))*56);
   V caustic=amber*((.48+.58*lamp)*glint+.211*fringe)+ice*((.24+.5*streak)*fringe+.311*edge);
   V inside=city*(.26+.799*depth-.34*edge)+caustic+sun*(1.24*pin+.56*rimlight+.45*glint*bell);
   inside=inside+out*(.038+.221*edge+.38*pin);
   if(hero)inside=mix(inside,city,s(15.76,17.62,t)*s(1,.37,z));
   out=mix(out,inside,outside);
  }
 }
}
void grain(){
 // luminous dust rises instead of falling in the water inside the bead
 for(int n=0;n<223;n++){
    float a=s(11.8,15.9,t);
    float x=500+538*sinf(n*273.421f)+17*sinf(t+n);
    float y=H*frac(188.228f*n-t*(.032f+.014f*cosf(n*41)));
    float bright=clip(.6+.54*sinf(n+2.27*t))*(.45+.92*rail);
    disk(x,y,1.25f+.83*sinf(n*19.7f),n%4?sun:ice,0,a*bright);
 }
}
void draw(int num){
 cues(float(num)/24);
 outside();
 for(auto d:beads){
   float vel=max(0.f,d.r-6)*.61f;
   float fall=vel*slide*16+.53*shiver;
   float sweep=zoom*.64+.36;
   float x=(d.x+.93f*sinf(d.p+.12*fall))*sweep+lx;
   float y=(d.y+fall+sinf(t+d.p)*.49f)*sweep+ly;
   float r=d.r*sweep*(1+.07*bell*max(0.f,d.f));
   if(sq(x-lx)+sq(y-ly)<sq(24*zoom))continue;
   bead(x,y,r,d.e,d.p,d.f,false);
 }
 float radius=(68+1.67*env(AXLE,.32,.77,.47))*zoom*(1+spin*.17+roadbeat*.014);
 bead(lx,ly,radius,1.167f+.035f*lamp-.08*enter,t*.72,.68f,true);
 grain();
 for(int i=0;i<N;i++){
   auto c=frame[i];lightmap[i]=c*(s(132,258,c.r+.18*c.g)*.5);
 }
 // two-pass, linear lens glow
 constexpr int radius2=11;
 for(int j=0;j<H;j++){
    V sum={};
    for(int i=-radius2;i<W;i++){
       if(i+radius2<W)sum=sum+lightmap[j*W+i+radius2];
       if(i>radius2)sum=sum+lightmap[j*W+i-radius2-1]*-1;
       if(i>=0)after[j*W+i]=sum*(1.f/(2*radius2+1));
    }
 }
 static unsigned char dst[3*N];
 for(int x=0;x<W;++x){
   V sum={};
   for(int y=-radius2;y<H;y++){
    if(y+radius2<H)sum=sum+after[(y+radius2)*W+x];
    if(y>radius2)sum=sum+after[(y-radius2-1)*W+x]*-1;
    if(y<0)continue;
    int i=x+y*W;
    float fall=1.077-.199*(sq((x-512)/517.f)+sq((y-288)/312.f));
    float noise=frac(786.431f*frac((x+.42f)*.06711f+y*.00583715f))-.5;
    V c=(frame[i]+sum*(1.f/32))*fall;
    auto rgb=[&](float a){if(a>181)a=181+74*(1-1.f/(1+(a-181)/74));return (unsigned char)clamp(a+noise*3+.5f,0.f,255.f);};
    dst[3*i]=rgb(c.r);dst[3*i+1]=rgb(c.g);dst[3*i+2]=rgb(c.b);
   }
 }
 if(fwrite(dst,1,3*N,stdout)!=3*N)exit(2);
}
int main(int argc,char**argv){
 road.load();smoke.load();dream.load();swimmer.load(1376,768,4);
 if(scanf("%d",&total)!=1||total<=0||total>512)abort();
 for(int j=0;j<total;++j){
   auto& n=notes[j];if(scanf("%d%f%f%f%f",&n.part,&n.a,&n.d,&n.v,&n.n)!=5)abort();
 }
 for(int i=0;i<1242;i++){
    Drop d={(rnd()-.56f)*1260,(rnd()-.5f)*1180,1.4f+powf(rnd(),7)*17,rnd(),.85f+.6f*rnd(),rnd()*6.28f};
    beads.push_back(d);
 }
 for(int j=1;j<argc;j++)draw(atoi(argv[j]));
}
