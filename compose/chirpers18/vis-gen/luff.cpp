// The Kite String. Night Bus Window v10, beats 230..320.
// Filters and atlas from The Early Shadow.
#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int W=1280,H=720,N=W*H;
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
};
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
   float a=s(1.2,.61,z)+halo*s(20,6,z)/(1+3*z);
   pic[j*W+i]=pic[j*W+i]+color*(a*light);
 }
}


constexpr float pi=3.14159265;
const C sun{255,201,102},ice{176,248,255},abyss{2,17,26};





struct P{
 float x,y;
 P operator+(P q)const{return {x+q.x,y+q.y};}
 P operator-(P q)const{return {x-q.x,y-q.y};}
 P operator*(float a)const{return {x*a,y*a};}
};
P tween(P a,P b,float u){return a+(b-a)*u;}
P spin(P a,float w){return {a.x*cosf(w)-a.y*sinf(w),a.x*sinf(w)+a.y*cosf(w)};}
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
      float shade=1.067f-.134f*(sq((x-640)/645.f)+sq((y-360)/368.f));
      C c=(pic[i]+a*(.22f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}




struct Mip {
 Image arr[6];
 void init(int w,int h){
    arr[0].read(w,h,4);levels();
 }
 void crop(Image& tex,int x,int y,int w,int h){
    int left=x*tex.w/1024,top=y*tex.w/1024;
    auto& a=arr[0];a.w=(x+w)*tex.w/1024-left;a.h=(y+h)*tex.w/1024-top;a.c=4;
    for(int j=0;j<a.h;j++){
       auto p=tex.a.begin()+4*((top+j)*tex.w+left);
       a.a.insert(a.a.end(),p,p+4*a.w);
    }
    levels();
 }
 void levels(){
    for(int k=1;k<6;k++){
       Image& a=arr[k-1];Image& d=arr[k];d.w=a.w/2;d.h=a.h/2;d.c=4;
       d.a.resize(d.w*d.h*4);
       for(int j=0;j<d.h;j++)for(int i=0;i<d.w;i++){
          int x=(j*d.w+i)*4;
          int r=0,g=0,b=0,n=0;
          for(int l:{0,1,a.w,a.w+1}){
             int y=(j*2*a.w+2*i+l)*4;
             int m=a.a[y+3];
             r+=a.a[y]*m;g+=a.a[y+1]*m;b+=a.a[y+2]*m;n+=m;
          }
          if(n){d.a[x]=r/n;d.a[x+1]=g/n;d.a[x+2]=b/n;}
          d.a[x+3]=(n+2)/4;
       }
    }
 }
 Image& level(float w){int k=0;while(k<5&&arr[k].w>1.77f*w)k++;return arr[k];}
};
void plate(Mip& mip,P at,float w,float a,C light,float opacity=1,
           P pivot={.5,.5},float stretch=1,int flip=1,float twist=0){
 if(w<1||opacity<.002||abs(stretch)<.009)return;
 auto& tex=mip.level(w*min(1.f,sqrtf(abs(stretch))));
 float h=w*tex.h/tex.w;
 P u=spin({w*flip,0},a),v=spin({0,h*stretch},a);
 P mid=at+u*(.5f-pivot.x)+v*(.5f-pivot.y);
 float ex=.5f*(abs(u.x)+abs(v.x))+1,ey=.5f*(abs(u.y)+abs(v.y))+1;
 P p=u*(tex.w/sq(w)),q=v*(tex.h/sq(h*stretch));
 for(int j=max(0,int(mid.y-ey));j<min(H,int(mid.y+ey+1));j++)
 for(int i=max(0,int(mid.x-ex));i<min(W,int(mid.x+ex+1));i++){
    P d={i-at.x,j-at.y};
    float x=p.x*d.x+p.y*d.y+tex.w*pivot.x;
    if(x<0||x>=tex.w-1)continue;
    float y=q.x*d.x+q.y*d.y+tex.h*pivot.y;
    if(twist)y+=twist*tex.h*sq(x/tex.w-pivot.x);
    if(y<0||y>=tex.h-1)continue;
    float m;C c=tex.get(x,y,&m);
    auto& o=pic[j*W+i];o=mix(o,c*light,m*opacity);
 }
}

const C white{1,1,1},warm{1,.841,.69},cool{.669,.887,1};
void stroke(P a,P b,float r,C c,float alpha){
 P d=b-a;
 float den=sq(d.x)+sq(d.y)+1e-6f;
 for(int j=max(0,int(min(a.y,b.y)-r-2));j<min(H,int(max(a.y,b.y)+r+2));j++){
    float denom=abs(d.y)>.01f?d.y:.01f;
    float x=a.x+d.x*sat((j-a.y)/denom);
    float e=(r+1)*(1+abs(d.x/denom));
    for(int i=max({0,int(min(a.x,b.x)-r-2),int(x-e-1)});i<min({W,int(max(a.x,b.x)+r+2),int(x+e+2)});i++){
       float g=sat(((i-a.x)*d.x+(j-a.y)*d.y)/den);
       float l=hypotf(i-a.x-d.x*g,j-a.y-d.y*g);
       C& o=pic[j*W+i];o=mix(o,c,s(r+.621f,r-.528f,l)*alpha);
    }
 }
}



enum Part{Lamp,Streak,Rail,Upper,Axle,Wheel,Wiper,Drops,Cord,Velour,Breath,Pane,Hush,Vapour};
Image coast,opening;
Mip kite,pier,reel,carriage,bow,floatlamp,window,bus;
void load(){
 opening.read(W,H);coast.read(1376,768);
 kite.init(1616,909);pier.init(1344,756);
 Image a;a.read(1280,720,4);
 reel.crop(a,23,30,516,516);carriage.crop(a,541,8,467,263);
 bow.crop(a,573,342,214,159);floatlamp.crop(a,813,304,182,208);
 window.init(1216,684);bus.init(704,396);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr C red{212,35,28},lemon{255,242,184},pearl{255,217,147},plum{73,15,37},water{53,176,201};
float note[14],pulse[14],rise[4],endrise[4],low[4],high[4],release[4];
float move(float a,float c){return s(a,c,b);}
float span(float a,float c,float d,float e){return move(a,c)*(1-move(d,e));}
float z,bank,sz,wave,twist,flex,tower,turn,gloss,run,heave,drop,horizon,day;
P focus,ray,anchor,spool,lens,center;
P screen(P p){return P{640,360}+spin(p-focus,bank)*z;}
P from(P p){return focus+spin(p-P{640,360},-bank)*(1/z);}
void sparkle(P p,float r,C c,float l,float h=.6){
 P q=screen(p);disk(q.x,q.y,z*r,c,l,h);
}
P town(float x,float y){return center+P{x-512,y-517}*tower;}
P tie(float u){
 P p=tween(spool,anchor,u);
 float belly=sin(pi*u);
 return p+P{-11*sinf(3*u+t*1.852f),36+12*sinf(7*u-t*1.559f)+drop*99+17*note[Cord]}*belly;
}
float air(float u){
 float x=abs(u)*2;
 float wavefront=cosf(3.963f*t-4.33f*x);
 return x*x*(.12f*wavefront+.071f*note[Breath]+.105f*flex-.023f+.046f*sinf(t*2.17f+u*3));
}
P wing(float x,float y){
 float u=x/1024-.5f;
 return ray+spin({u*sz,(y/1024-.19336f+air(u))*sz},twist);
}
void listen(int f){
 t=f/25.f;b=f/15.f;
 for(int i=0;i<14;i++){note[i]=drive(i,.073,.371);pulse[i]=drive(i,.042,.247,0);}
 // Each phrase is its own relay. The third has no Breath, and turns down.
 flex=0;drop=0;
 for(int j=0;j<4;j++){
    low[j]=high[j]=release[j]=rise[j]=endrise[j]=111;
    for(auto n:notes){
       if(n.onset<23+j*10||n.onset>29+j*10)continue;
       if(n.p==Vapour){high[j]=n.onset;release[j]=n.onset+n.hold;}
       if(n.p==Breath&&n.pitch==55)rise[j]=n.onset;
       if((n.p==Rail&&(n.pitch==55||n.pitch==67))||(j==1&&n.p==Streak&&n.pitch==55))endrise[j]=n.onset;
       if(n.pitch==55&&(n.p==Pane||n.p==Breath||n.p==Lamp))low[j]=min(low[j],n.onset);
    }
    if(high[j]<100){
       float a=span(high[j],release[j],release[j]+.41,release[j]+2.37);
       flex+=a*(j==2?1:-1);
       if(j==2)drop=a;
    }
 }
 float takeoff=move(12.19,21.182);
 float free=move(65.545,74.661);
 float gust=note[Breath]+.451f*note[Upper];
 day=move(3.7,13.8)-.88f*move(56.23,80.74);
 heave=5.633f*sinf(t*1.37f)+2*note[Axle];
 tower=.781f+.037f*sinf(t*.219f);
 horizon=586+heave;
 center={302+61*cosf(t*.339f),horizon-9};
 spool=town(512,287);lens=town(512,99);
 run=0;
 for(auto n:notes)if(n.p==Wheel)run+=move(n.onset,n.onset+n.hold+.41)*n.vel;
 turn=.627f*b+run*.873f;
 float down=move(73.22,79.53);
 for(auto n:notes)if(n.p==Wiper&&n.onset>72)turn-=5.3f*move(n.onset,n.onset+n.hold);
 sz=(565+44*cosf(.737f*t)+73*note[Velour]+34*gust+81*free-337*down)*takeoff;
 ray={896+78*sinf(.511f*t)-153*free-118*down,640-408*takeoff+38*sinf(1.013f*t)+28*flex+47*drop+81*down-32*free-13*gust};
 twist=.177f*sinf(t*1.407f)-.073f+.082f*note[Streak]-.223f*free+.426f*down;
 anchor=wing(512,435);
 gloss=.057f+.171f*note[Velour];
 wave=note[Axle]+.462f*pulse[Wheel];
 float draw=span(59.8,65.6,70.76,74.86);
 P p={640,361};z=1;
 auto aim=[&](float start,float stop,P q,float scale){
    float u=move(start,stop);p=tween(p,q,u);z=z*(1-u)+scale*u;
 };
 // Ride the light from the pilot glass to the reel. Let the kite breach
 // before seeing the full length of the line.
 aim(5.673,10.58,lens,2.897);
 aim(10.731,13.591,spool,3.091);
 aim(13.812,18.432,{678,359},.941);
 aim(18.641,22.716,ray+P{-5,44},1.477);
 aim(22.756,24.544,spool+P{44,0},3.811);
 aim(24.8175,27.612,anchor+P{0,-113},1.715);
 aim(28.11,31.11,{681,331},.896);
 aim(32.58,35.551,tie(.374),1.94);
 aim(35.09,37.936,ray+P{-22,7},1.44);
 aim(39.447,42.732,{673,334},.915);
 aim(43.051,45.915,tie(.68)+P{5,73},1.874);
 aim(46.0525,48.273,tie(.57)+P{0,84},2.472);
 aim(49.11,52.613,{673,355},.956);
 aim(53.12,55.6,ray+P{0,14},3.514);
 aim(56.66,60.13,{674,321},.909);
 aim(60.3,64.565,tie(.599)+P{0,68},2.656);
 aim(65.54,69.29,ray+P{0,15},1.233);
 aim(70.61,74.816,{633,328},.881);
 aim(75.545,76.991,spool,4.177);
 aim(77.035,78.545,tie(.56)+P{0,55},2.633);
 aim(78.581,81.732,{603,388},1.169);
 aim(82.417,86.756,lens,3.494);
 aim(86.883,89.979,lens,7.091);
 focus=p+P{5*sinf(.826f*t),heave*.511f+note[Cord]};
 bank=.052f*sinf(t*.66f)+.036f*pulse[Wheel]+.121f*draw-.17f*drop;
 z+=.022f*note[Rail];
}
C sea(C c,float h,float x){
 float w=s(14,122,h);
 float a=sinf(.311f*h+sin(.131f*h)*4+.017f*x+1.92f*t);
 return c*C{.78,.881,.989}+ice*((.027f+.03f*w+.041f*pulse[Drops])*s(.81,1,a));
}
void weather(){
 P d=spin({1/z,0},-bank);
 C sky=mix(C{.391,.493,.736},white,day);
 for(int j=0;j<H;j++){
   P q=from({0.f,float(j)});
   for(int i=0;i<W;i++,q=q+d){
      float x=688+(q.x-640)*.896f+31*sinf(t*.177f);
      float h=q.y-horizon;
      float y=575+h*.952f;
      x=abs(x);if(x>1374)x=2748-x;
      if(y<0)y=1.f-1/(1-y);
      if(y>766)y=766-(y-766)*.336f;
      if(h>1)y+=min(4.f,h*.047f)*sin(.183f*h+.013f*x+t*1.271f);
      C c=coast.get(x,y);
      if(h>0)c=sea(c,h,x);
      pic[j*W+i]=c*sky+pearl*(.114f*note[Upper]*lor((x-734)/284)*lor((y-507)/123));
   }
 }
 for(int i=0;i<133;i++){
    float u=hash1(i+181);
    P p={-121+1541*hash1(i+3),u*427-33};
    sparkle(p,.51f+hash1(i+334),lemon,(1-day*.831f)*(.37f+.24f*sin(t*(1.3f+u)+i)+.372f*pulse[Drops]));
 }
}

void lightship(){
 // Sweep of the beacon in the mist
 P f=screen(lens);
 float az=cosf(t*1.36f+.43f*note[Lamp]);
 float br=.39f+.425f*note[Lamp]+.25f*pulse[Wiper];
 if(abs(az)>.012)for(int i=0;i<W;i++){
    float x=(i-f.x)/az/z;
    if(x<0||x>1792)continue;
    float slope=bank+.037f+.057f*note[Upper];
    float y=f.y+(i-f.x)*slope;
    float half=z*(17+x*.125f);
    for(int j=max(0,int(y-half));j<min(H,int(y+half+1));j++)
       pic[j*W+i]=pic[j*W+i]+lemon*(br*s(half,half*.59,abs(j-y))*lor(x/275));
 }
 plate(pier,screen(center),1024*tower*z,bank,mix(cool,white,.52f+.37f*day),1,{.5,517/576.f});
 for(int j=0;j<8;j++)sparkle(town(24+125*j,346),9,pearl,.274f+.533f*note[Lamp],1.41);
 for(int j=0;j<3;j++)sparkle(town(512,182+59*j),7,sun,.355f+.784f*pulse[Rail]);
 sparkle(lens,16,lemon,br*.826f,1.16);
 sparkle(lens,57,gold,br*.36f);
 float w=move(84.516,89.638);
 if(w>0){
    // The nocturnal bus asleep in the lamp.
    copy(pic,pic+N,blur);
    plate(bus,screen(lens+P{0,-1}),z*59*w,bank-.081f+.037f*sin(t*2),warm,w);
    sparkle(lens+P{21,3},2.3f,sun,w*1.029,1.652);
    P f=screen(lens);
    for(int j=max(0,int(f.y-36*z));j<min(H,int(f.y+36*z));j++)
    for(int i=max(0,int(f.x-42*z));i<min(W,int(f.x+42*z));i++){
       P p=(from({float(i),float(j)})-lens)*(1/tower);
       float a=max(lor((p.y-13)/1.83f),lor((p.y-26)/1.83f));
       float shaft=lor((abs(p.x)-18.85f)/2.5f);
       float stripe=lor((p.x+16*sinf(t*3)+.231f*p.y)/2.17f);
       auto& col=pic[j*W+i];
       col=mix(col,blur[j*W+i],max(a,shaft*.743f))+ice*(stripe*.16f*w);
    }
 }
}
void silk(){
 if(sz<1)return;
 P q=screen(ray);float w=z*sz;
 auto& im=kite.level(w);
 P dp=spin({1/w,0},-twist-bank);
 for(int j=max(0,int(q.y-.776f*w));j<min(H,int(q.y+.776f*w+1));j++){
    int a=max(0,int(q.x-.752f*w));P p=spin(P{float(a),float(j)}-q,-twist-bank)*(1/w);
    for(int i=a;i<min(W,int(q.x+.752f*w+1));i++,p=p+dp){
       if(abs(p.x)>.49)continue;
       float u=p.x+.5f;
       float v=(p.y+.19336f-air(p.x))*(1024/576.f);
       if(v<=0||v>=1)continue;
       // Stretch the mouth on breath, flicks of reflected light in the fabric.
       float g=sq(p.x/.092f)+sq((v-.354f)/.035f);
       if(g<5)v-=(v-.354f)*.62f*note[Breath]*lor(g);
       float blink=span(55.266,55.429,55.513,55.771)+span(21.059,21.229,21.267,21.436);
       float eye=sq((abs(p.x)-.091f)/.031f)+sq((v-.289f)/.049f);
       if(eye<1)v+=(v-.289f)*blink*2.261f*(1-eye);
       float alpha;
       C c=im.get(u*im.w,v*im.h,&alpha);
       float shine=lor((p.x-.422f*sinf(t*1.213f)+v*.173f)/.067f);
       c=c*(.873f+gloss+.238f*shine)+lemon*(shine*(.144f+.235f*pulse[Rail]));
       auto& col=pic[j*W+i];col=mix(col,c,alpha);
    }
 }
 for(int h:{-1,1}){
   sparkle(wing(512+69*h,54),.009f*sz,pearl,.521f+.419f*note[Upper],1.37);
   for(int j=0;j<5;j++){
     float u=.282f+j*.129f;
     float top=134+49*sinf(pi*u)-82*u*u*u-22*sinf(2*pi*u);
     float bot=461-325*powf(u,.503f)+42*sinf(pi*u)-84*powf(u,6);
     P pos=wing(512+h*488*u,.5f*(top+bot));
     float n=0;
     for(int k=0;k<4;k++)n+=span(high[k]+j*.11,high[k]+j*.11+.281,release[k]+j*.11,release[k]+j*.11+.991);
     sparkle(pos,sz*(.017f-.00241f*j),lemon,n*.934f+.21f*pulse[Drops],1.41f);
   }
   // The two streaming tails.
   P prev=wing(512+488*h,52);
   for(int j=1;j<=62;j++){
     float u=j/62.f;
     P p=wing(512+488*h,52)+P{(h*.027f+.066f*sinf(t*2.571f-u*9+h))*u,.291f*u}*sz;
     stroke(screen(prev),screen(p),(.0041f-.0038f*u)*z*sz,h==1?red:water,.942);
     prev=p;
     if(j%6==0)sparkle(p,sz*.00221f,sun,.294f+.711f*pulse[Streak]);
   }
 }
}
void signal(P at,float a){
 for(int i=0;i<22;i++){
    float k=hash1(i+724);
    float h=fmodf(t*1.173f+k,1.f);
    P p=at+P{h*121*(hash1(i+134)-.5f),h*65};
    sparkle(p,1.291f+1.471f*k,i%2?lemon:ice,(1-h)*a);
 }
}
void ferry(){
 float ready=move(12.256,15.565);
 P prev=spool;
 float level[4]={.137f,.347f,.572f,.812f};
 float rollin=0,rollout=0;
 for(auto n:notes){
   if(n.p==Rail&&n.pitch==60&&n.onset>75)rollin=move(n.onset,n.onset+n.hold+.55);
   if(n.p==Wiper&&n.pitch==59&&n.onset>77&&n.onset<80)rollout=move(n.onset,n.onset+n.hold+2.472);
 }
 // Two taut cords catch the counterweight and one red strand drives it.
 for(int i=1;i<=108&&ready>0;i++){
    float u=ready*i/108;P now=tie(u);
    for(int k:{-1,0,1}){
       P h={0.f,k*6*sinf(pi*u)};
       stroke(screen(prev+h),screen(now+h),z*(k?1.288f:3.611f),k?abyss:plum,.937f);
    }
    stroke(screen(prev),screen(now),z*1.967f,red,1);
    stroke(screen(prev+P{0,-1}),screen(now+P{0,-1}),z*.477f,pearl,.811);
    prev=now;
 }
 for(int k=0;k<4;k++){
    float a=move(low[k],high[k]);
    float h=move(high[k],release[k]+.275f);
    if(a==0)continue;
    float u=a+(level[k]-1)*h;
    u*=1-.136f*rollin-.833f*rollout;
    P p=tie(u);
    float size=move(low[k],low[k]+.164f)*(1-rollout);
    float power=span(low[k],low[k]+.092,high[k],release[k]+.293);
    float swing=.369f*sinf(3.116f*t-k*2.947f)+.311f*note[Streak];
    if(k==2)swing+=drop*.58f;
    P pend=p+spin({0,(34+7*sinf(t*3.14f+k))*h+4},swing);
    stroke(screen(p),screen(pend),z*1.071f,gold,size);
    plate(bow,screen(p),51*z*size,bank+swing*.473f,white,1-move(high[3]+.771f*k,high[3]+.771f*k+.79f));
    float w=(19+17*h)*size;
    plate(floatlamp,screen(pend),w*z,bank+swing,k==2?cool:warm,size,{.5,.164});
    sparkle(pend+spin({0,w*.456f},swing),.229f*w,k==2?ice:sun,.498f+.325f*note[Lamp],1.127f);
    sparkle(p,w*1.214f,lemon,.277f*power);
    signal(p,power);
    if(k!=2){
       if(rise[k]<100)signal(tie(.23f),span(rise[k],rise[k]+.135f,endrise[k],endrise[k]+.372f));
    }
    signal(tie(.731f),span(endrise[k],endrise[k]+.072f,high[k],high[k]+.461f));
 }
 float lift=move(45.946,46.386);
 if(lift>0){
   float u=.65f-.279f*drop-.393f*move(48.042,53.391)+.426f*move(55,63.4)+.135f*move(65.11,72.412)-.256f*rollin-.511f*rollout;
   float swing=-.057f+.099f*sinf(t*1.939f)+.063f*note[Axle];
   float scale=lift*(1-.821f*rollout)*(1-move(81.23,84.45));
   P p=tie(u),c=p+P{4,scale*(81+52*drop+13*sinf(t*3.117f))};
   if(scale>.01){
      for(int i:{-1,1}){
         P q=c+spin({i*35.f,-28},swing)*scale;
         stroke(screen(p),screen(q),2.1*z,abyss,1);
         stroke(screen(p),screen(q),.821*z,gold,.958);
         sparkle(q,3*scale,sun,.734);
      }
      plate(carriage,screen(c),146*scale*z,bank+swing,white);
      for(int i:{-1,1})sparkle(c+spin({i*65.f,15},swing)*scale,3.72f*scale,lemon,.313f+.772f*pulse[Drops],1.531f);
      sparkle(c,36*scale,sun,.042f+.134f*note[Pane]);
   }
 }
 plate(reel,screen(spool),154*tower*z,bank+turn,white);
 sparkle(spool,14,sun,.171f+.246f*note[Cord]);
 auto crank=spool+spin({44.47f*tower,0},turn);
 sparkle(crank,5,ice,.43f+.713f*note[Wiper]);
}

void flock(){
 // Wind catches the bows at the last G. Four ribbons leave the line and
 // acquire forked tails before sweeping up over the pier.
 for(int k=0;k<4;k++){
    float a=move(high[3]+.771f*k,high[3]+.771f*k+10.67f);
    if(a<=0||a>=1)continue;
    P origin=tie(.137f+.224f*k);
    P p=tween(origin,lens,a)+P{151*sinf(2*pi*a),-242*sinf(pi*a)+34*sinf(11*a+k)};
    float w=7+56*sinf(a*pi);
    float theta=-.16f+.366f*cosf(6*a+k),flap=sinf(14*t+k*4.37f);
    float alpha=sin(pi*a);
    for(int j:{-1,1}){
       P last=p;
       for(int i=1;i<=13;i++){
          float u=i/13.f;
          P q=p+spin({u*w*j,(.406f*flap*u-.226f*sinf(pi*u))*w},theta);
          stroke(screen(last),screen(q),(.089f+.028f*sinf(pi*u))*(1-.94f*u)*w*z,abyss,alpha);
          last=q;
       }
       stroke(screen(p),screen(p+spin({j*.121f*w,.427f*w},theta)),z*w*.031f,plum,alpha);
    }
    sparkle(p,w*.061f,lemon,alpha);
 }
}
void mirror(){
 P dp=spin({1.f/z,0},-bank);
 for(int y=0;y<H;y++){
   P q=from({0.f,float(y)});
   for(int x=0;x<W;x++,q=q+dp){
     float h=q.y-horizon;
     if(h<0)continue;
     float shimmer=sinf(.421f*h+.043f*q.x+t*2.72f)+cosf(h*1.7f-t*2.19f);
     P src=screen({q.x+(1+.044f*h)*shimmer,horizon-h+2.17f*shimmer});
     int i=y*W+x;
     if(src.x>=0&&src.x<W&&src.y>=0&&src.y<H&&h>2.1f){
        C color=pic[int(src.x)+W*int(src.y)];
        pic[i]=mix(pic[i],color*cool,.682f-.153f*shimmer);
     }
     if(h<2.21)pic[i]=pic[i]+ice*(.17f+.177f*note[Hush]);
   }
 }
 for(int i=0;i<298;i++){
    float u=hash1(i+473);
    float life=fmodf(t*(.179f+.544f*u)+hash1(i+91),1.f);
    float x=hash1(i+171)*1341+51*life;
    float r=.6f+1.82f*hash1(i+34);
    float a=span(12.34,14.027,17.145,19.34)*lor((x-ray.x)/236);
    a+=.243f*span(47.354,48.154,49.347,50.564)*lor((x-tie(.37f).x)/93);
    P at={x,horizon+7+24*hash1(i+418)-(23*u+338*a)*sinf(pi*life)};
    sparkle(at,r,ice,sinf(pi*life)*(.21f+.233f*wave+.347f*note[Hush]+a));
 }
}
void rings(){
 float a=span(47.341,48.181,49.437,51.661);
 if(a<.001)return;
 for(int i=0;i<4;i++){
    float u=s(47.328+i*.322,50.21+i*.322,b);
    P p=tie(.37f);p.y=horizon+14;
    P prev=p+P{211*u,0};
    for(int k=1;k<=144;k++){
       float h=2*pi*k/144;
       P q=p+P{211*cosf(h),26*sinf(h)+sin(7*h)*3}*u;
       stroke(screen(prev),screen(q),z*(1.93f-u),ice,a*(1-u)*.829f);
       prev=q;
    }
 }
}
void pilothouse(){
 if(b>13.9f)return;
 float cut=move(0,4.77);
 float size=1+.366f*move(2,6.111)+5.323f*move(6.111,13.88);
 P at={640,360+3.411f*note[Wheel]};
 // The train pushes through the surface. Salt water sheets off the glass.
 float surface=-180+1130*cut;
 if(b<5)for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float surge=.87f*cut+.131f*min(1.f,b)*(1-cut);
    float x=640+(i-640)/(1+surge);
    float y=322+(j-322)/(1+surge);
    float h=j-surface-39*sinf(.009f*i+4.371f*t)-17*sinf(.026f*i-t*3.66f);
    C c=opening.get(x+move(0,1)*4*sinf(t*7+.084f*y),y+move(0,1)*6*sinf(.034f*x+4*t));
    auto& dst=pic[j*W+i];
    dst=mix(dst,c,s(-36,13,h))+ice*(lor(h/9)*.761f);
 }
 plate(window,at,W*size,.006*sinf(t*3),white,move(0,1.232));
 float sweep=0;
 for(auto n:notes)if(n.p==Wiper&&n.onset<14){
    sweep+=span(n.onset,n.onset+n.hold*.6,n.onset+n.hold,n.onset+n.hold+1.126);
 }
 float angle=1.334f-2.696f*sweep;
 P hub=at+P{0,-312}*size;
 P arm=hub+spin({0,417*size},angle);
 float a=span(.32,1.237,6.11,10.19);
 stroke(hub,arm,6.451*size,abyss,a);
 stroke(hub,arm,2.411*size,sun,a);
 stroke(tween(hub,arm,.43),arm,10*size,abyss,a);
 disk(hub.x,hub.y,12*size,gold,a);
 for(int i=0;i<188;i++){
    float h=hash1(i+459);
    float u=fmodf(h+t*(.045f+.18f*hash1(i+13)),1.f);
    P p=at+P{(hash1(i+3)-.5f)*1191,761*u-398}*size;
    float r=(1+9*h*h)*size;
    float v=a*(1-s(.29,.76,sweep))*(.324f+.413f*pulse[Drops]);
    disk(p.x,p.y,r,blue,v*.39,0);
    disk(p.x+.36f*r,p.y+.451f*r,r*.25f,ice,v,.214);
 }
}
void render(int f){
 if(!f){if(fwrite(opening.a.data(),1,N*3,stdout)!=N*3)abort();return;}
 listen(f);weather();lightship();ferry();silk();flock();mirror();rings();pilothouse();
 
 finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
