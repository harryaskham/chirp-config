// The Ballroom. Marionettes, broken strings and the brass washer.
// Original film for Loose Change. Mip chain and glare from The Four Locks.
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
      float shade=1.067f-.134f*(sq((x-512)/516.f)+sq((y-288)/294.f));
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
Image hall;
Mip chandelier,bone,black,ring,hands[2],wings;
struct Rig{
 Mip head,body,sleeve,glove,thigh,shin,boot,skirt;
 void load(){
    Image a;a.read(1376,774,4);
    head.crop(a,0,0,466,281);
    body.crop(a,515,12,352,349);
    sleeve.crop(a,856,21,90,157);
    glove.crop(a,857,183,91,173);
    thigh.crop(a,574,368,94,174);
    shin.crop(a,690,368,86,174);
    boot.crop(a,848,394,164,143);
    skirt.crop(a,0,290,484,259);
 }
}rig[2];
void line(P a,P b,float r,C c,float alpha){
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
float wool,brass,knot,fall,sky,leftHand,rail,shade,ground,pad,snap,chip,wire,node,hair,air;
float open,freedom,ringIn,closed,curtain,stepUp,stepDown,phase,handoff,follow,low,high,leap,back,fade;
float zoom,cx,cy,base,lead,tock,gliss,solo,holdSky;
int pairNo;
P fingertip[2],sconce;
P cam(P q){return {512+(q.x-cx)*zoom,288+(q.y-cy)*zoom};}
float arc(float a,float b,float t){return sinf(pi*sat((t-a)/(b-a)));}
float segment(float a,float b,float c,float d,float t){return s(a,b,t)*s(d,c,t);}
void conduct(int f){
 b=f/20.f;t=f/32.f;
 wool=drive(0,.096,.54);brass=drive(1,.033,.462);knot=drive(2,.067,.351);
 fall=drive(3,.076,.591);sky=drive(4,.042,.33);leftHand=drive(5,.13,.661);
 rail=drive(6,.251,1.217);shade=drive(7,.287,.934);ground=drive(8,.13,.571);
 pad=drive(9,.059,.278,.246);snap=drive(10,.043,.216);chip=drive(11,.046,.281);
 wire=drive(12,.117,.672);node=drive(13,.041,.526);hair=drive(14,.234,.641);air=drive(15,.157,.619);
 float d[]={505,2041,3577,5137,6649,8161,9721};
 pairNo=clamp(int(b/16),0,6);
 float onset=d[pairNo]/96;
 float length=.25f;
 for(auto n:notes)if(n.p==4&&(n.pitch==74||n.pitch==62)&&abs(n.onset-onset)<.5f){
    onset=n.onset;length=n.hold;
 }
 phase=b-onset;
 // The upper piano is allowed to hold the dancer motionless. The organ
 // only catches after the key comes up: 12 ticks, then 24.
 bool descending=pairNo==3||pairNo==5;
 float off=length;
 handoff=segment(-.162f,0,off,off+.271f,phase);
 holdSky=phase<=0?phase:max(0.f,phase-off);
 follow=segment(off,off+.211f,off+.721f,off+1.17f,phase);
 leap=segment(-1.226f,0,off,off+1.91f,phase);
 back=descending?1:0;
 high=segment(-3.744f,-.216f,off+.317f,off+3.1f,phase);
 low=segment(-5,-1.811f,off+.34f,off+3.653f,phase);
 open=s(0,4.072f,b);
 freedom=s(6649/96.f,75,b);ringIn=s(92,102,b);
 closed=s(103,110,b);curtain=s(106,112,b);
 stepUp=segment(1,5,42,47,b);stepDown=segment(46,51,86,94,b);
 lead=cosf(pi*(s(9,16,b)+s(25,32,b)+s(41,49,b)+s(58,64,b)+s(73,80,b)+s(88,95,b)));
 tock=.814f*b+.131f*pad+.17f*wool;
 zoom=1.105f-.196f*open+.261f*arc(6,15,b)+.346f*arc(26,39,b)+.237f*arc(48,57,b)
      +.44f*arc(63,71,b)-.177f*arc(73,89,b)+.171f*arc(89,99,b)-.14f*closed;
 cx=512+86*sinf(t*.671f)*(zoom-.691f)+122*arc(64,73,b);
 cy=141+141*open+31*arc(7,18,b)+67*arc(26,40,b)+33*arc(61,74,b)-14*closed;
 base=479+6*ground-3*pad-125*closed;
 fade=1-.54f*curtain;
 // Keep the footlights in the frame for the first handover. Then
 // follow the matching leap from the balcony, close to the masks.
 float shoes=segment(12,16,18,20,b);
 float fly=segment(32,35.5f,38,41,b);
 float mag=segment(58,64,69.56f,74,b);
 solo=fly+shoes+mag;
 gliss=segment(79,83,86,90,b);
 zoom+=.827f*shoes+.39f*fly+.187f*mag+.483f*gliss;
 cy+=156*shoes-104*fly-74*mag-41*gliss;
 cx+=188*shoes-33*fly-11*mag+35*gliss;
 zoom+=.272f*closed;
}
float keyY(float x){
 float r=sat(1-abs(x-512)/584);
 float v=(x-512)/514;
 float k=(stepUp-stepDown)*v;
 float undulate=sin(.011f*x+1.317f*t)*(.08f+.43f*shade+.41f*air);
 return base-49*r*(stepUp+stepDown)-48*k-28*undulate-19*high*r+4*sin(.707f*t)+arc(73,93,b)*(7*(x-512)/67+13*sinf(t*2+(x-512)*.33f/67));
}
void room(){
 float mag=.731f+.196f*zoom+.046f*closed;
 float power=(.667f+.081f*rail+.083f*wool+.127f*snap)*fade;
 for(int j=0;j<H;j++){
    float y=385+(j-288)/mag+(cy-288)*.473f;
    float floor=s(452,577,j);
    for(int i=0;i<W;i++){
       float x=688+(i-512)/mag+(cx-512)*.391f;
       C bg=hall.get(x,y);
       float gild=s(141,217,bg.r)*s(87,191,bg.g);
       float shaft=lor((x-689)/(118+.42f*y));
       C o=bg*power+opal*((.29f+.36f*chip)*gild)+ice*((.03f+.041f*rail+.053f*hair)*shaft);
       float beam=lor((i-231-.426f*j-35*sinf(.466f*t))/(51+.166f*j));
       float spindle=lor((i-791+.332f*j+41*sinf(.491f*t))/(35+.38f*j));
       pic[j*W+i]=o*(.794f-.17f*floor)+sun*(beam*(.057f+.078f*wire))+ice*(spindle*(.043f+.068f*air));
    }
 }
 float swing=.095f*sin(.767f*t)+.059f*wire-.073f*brass;
 sconce=cam({512,-91-93*open+35*arc(23,34,b)+64*closed});
 float w=(661-174*open+124*arc(80,92,b))*zoom;
 auto lamp=[&](P p,float width,float a){
    plate(chandelier,p,width,a,white*(.94f+.166f*node+.211f*brass),1,{.5,0});
    for(int j=0;j<12;j++){
       float theta=2*pi*j/12+.119f;
       P q=p+spin({.3196f*cosf(theta),.207f},a)*width;
       disk(q.x,q.y,width*.0091f,sun,.73f+.41f*chip,2.3f);
    }
 };
 lamp(sconce,w,swing);
 for(float side:{-1.f,1.f})lamp(cam({512+464*side,-77-74*open}),w*.607f,-swing*.581f);
 for(int k=0;k<386;k++){
    float u=hash1(k+1.113f),v=hash1(k+.444f);
    float w=hash1(k+.873f);
    float x=1141*u-53+31*sinf(t*.96f+7*v);
    float y=fmodf(v*672+t*(15+13*w),672)-81;
    disk(x,y,.43f+1.26f*w,ice,(.056f+.32f*node+.14f*brass)*(.62f+.311f*sinf(t*3+k)),1.381f);
 }
}
void staircase(){
 for(int k=-11;k<=11;k++){
    float x=512+k*67.f;
    float h=keyY(x);
    float lift=arc(73,93,b);
    int idx=(k+14)%7;
    float dep=0;
    for(auto n:notes)if(n.p==0||n.p==4||n.p==5||n.p==15){
       float age=b-n.onset;
       if(age<0||age>n.hold+1.3f)continue;
       int diatonic[]={0,0,1,1,2,3,3,4,4,5,5,6};
       float pos=(n.pitch/12-5)*7+diatonic[n.pitch%12]-1;
       if(pos==k)dep+=s(0,.092f,age)*s(n.hold+.543f,n.hold,age)*n.vel;
    }
    float y=h+14*dep;
    float dark=s(110,104,b);
    float size=68*zoom;
    if(idx!=1&&idx!=4){
       P p=cam({x+33,y-28-13*air});
       plate(black,p,size*.71f,0,white*(.741f+.19f*knot),dark,{.5,.057f},1.77f);
    }
    P p=cam({x,y});
    plate(bone,p,size,0,white*((.742f+.233f*dep+.141f*fall)*fade),dark,{.5,.05f},1.641f);
    disk(p.x,p.y+8,zoom*14,sun,dep*.54f*dark,2.771f);
    if(lift>0){
       for(int n=0;n<4;n++){
          float u=fmodf(t*1.782f+n*.25f,1);
          disk(p.x+u*size*.39f,p.y-183*u,1.713f,opal,lift*(1-u)*(.13f+.54f*dep),1.342f);
       }
    }
    line({p.x-size*.423f,p.y+1},{p.x+size*.423f,p.y+1},zoom*.887f,opal,(.513f+.211f*sky)*dark);
 }
}

void controls(){
 for(int player=0;player<2;player++){
    float sign=player?-1:1;
    float x=512-sign*(277-78*high+31*sinf(.63f*t)+226*freedom+43*solo);
    float y=93+51*(1-open)+17*sinf(t*1.71f+player*2)+24*(player?sky:wool)-313*freedom;
    fingertip[player]=cam({x,y});
    float w=(578-57*open)*zoom;
    plate(hands[player],fingertip[player],w,-sign*(.073f+.136f*follow+.077f*node),white,1,player?P{.077f,.769f}:P{.916f,.248f},1);
    disk(fingertip[player].x,fingertip[player].y,6.61f,sun,.203f+.548f*wire+.621f*handoff,2.414f);
 }
}
float dist(P p){return hypotf(p.x,p.y);}
P joint(P a,P d,float reach,float bend){
 P delta=d-a;
 float len=max(.001f,dist(delta));
 float r=sqrtf(max(0.f,sq(reach)-sq(len*.5f)));
 return tween(a,d,.5f)+P{-delta.y,delta.x}*(bend*r/len);
}
float az(P p){return atan2f(-p.x,p.y);}
void cable(P from,P to,float tension,float light){
 P last=from;
 for(int i=1;i<=22;i++){
    float u=i/22.f;
    P p=tween(from,to,u);
    p.x+=sin(pi*u)*(3.1f*sin(t*4.69f)+tension*8);
    line(last,p,.46f,opal,light);
    last=p;
 }
}
P focus[2];
void dancer(int id){
 Rig& r=rig[id];
 int sign=id?-1:1;
 float dir=lead*sign;
 bool active=(pairNo%2==id);
 float crossing=1-abs(lead);
 float inFront=sin(pi*(s(9,16,b)+s(25,32,b)+s(41,49,b)+s(58,64,b)+s(73,80,b)+s(88,95,b)));
 float depth=sign*inFront;
 int facing=(dir>=0?1:-1);
 float shrink=1-.521f*closed;
 float width=(.471f+.078f*depth+.056f*arc(66,73,b))*(.65f+.35f*open)*shrink;
 float step=tock*pi+id*pi;
 float pulse=active?(back?follow:leap):(!back?follow:leap);
 float lifted=52*high*(active?.713f:.29f)+47*pulse+16*sky;
 float rattle=5*abs(sin(step))*(1-closed)+4*pad;
 float x=512-dir*(241+35*sinf(.82f*t)-77*low-48*handoff)+21*sinf(t*1.831f+id*pi);
 x=x*(1-closed)+(512-sign*(53+5*sinf(1.661f*t)))*closed;
 // On the way around each other the rear rank of keys sits higher.
 float y=keyY(x)-35*max(-depth,0.f)-163*(1-open)-lifted*shrink-41*closed;
 float bow=arc(9,13,b)+arc(57,61,b)+arc(105,110,b);
 float bend=.057f*sinf(t*2.11f+id)+.107f*hair+.41f*bow;
 float lean=facing*(bend-.137f*leap+.09f*knot);
 P waist={x,y-257*width-rattle+19*bow};
 float compress=.187f+.813f*s(.0f,.522f,abs(dir));
 auto tr=[&](float a,float d){return waist+spin({facing*a*compress,d},lean)*width;};
 auto view=[&](float a,float d){return cam(tr(a,d));};
 float extent=width*zoom;
 C tone=white*(.953f+.086f*depth+.117f*handoff+.132f*sky+.051f*wire);
 P neck=tr(0,-143);
 float nod=lean+facing*(.157f*bow+.124f*fall-.181f*pulse+.049f*cosf(t*4));
 auto onto=[&](Mip& m,P at,float w,float angle,P pivot,float scale=1,float tint=1){
    plate(m,cam(at),w*extent,angle,tone*tint,1,pivot,scale,facing);
 };
 auto pivot=[&](Mip& m,P start,P end,float w,float height,P pin,float tint){
    float ratio=dist(end-start)/(height*width);
    onto(m,start,w,az(end-start),pin,ratio,tint);
 };
 P feet[2],gloves[2];
 for(int j=0;j<2;j++){
    int foot=j?1:-1;
    float v=step+j*pi;
    P hip=tr(foot*24,8);
    float kick=max(0.f,sinf(v));
    float ankleX=x+width*facing*(foot*48+43*cosf(v)+foot*69*pulse);
    float top=keyY(512+67*roundf((ankleX-512)/67));
    float ankleY=y-width*(58+39*kick+21*abs(pulse))+keyY(ankleX)-keyY(x);
    ankleY+=(top-keyY(ankleX))*(1-kick)*.52f;
    P ankle={ankleX,ankleY};
    P knee=joint(hip,ankle,106*width,-facing);
    feet[j]=cam(ankle+P{0,64*width});
    pivot(r.thigh,hip,knee,94,108,{46/94.f,35/174.f},j?.963f:.723f);
    pivot(r.shin,knee,ankle+P{0,11*width},86,108,{41/86.f,35/174.f},j?1:.816f);
    onto(r.boot,ankle,164,facing*(.344f*kick+.311f*pulse),{43/164.f,52/143.f});
    disk(feet[j].x,feet[j].y,extent*14,opal,(1-kick)*(.131f+.836f*pad+.51f*snap),2.74f);
 }
 auto arm=[&](int j){
    int side=j?1:-1;
    P shoulder=tr(49*side,-112);
    float reach=side>0?1:-1;
    float rise=side>0?leap*146+71*air+32*sin(t*2.417f):123*follow+59*hair+36*sin(t*2.17f);
    P hand=tr(side*(164+26*high-5*bow),-19-rise-31*fall);
    if(side>0){
       float touch=segment(4,5,6,7,b)+segment(20,21,22,24,b)+segment(36,37,38,40,b)+segment(52,53,54,56,b)+segment(68,69,70,72,b)+segment(84,85,86,88,b)+segment(100,101,103,105,b);
       hand=tween(hand,{512-18.f*facing,246-62*leap},touch*.757f);
    }
    P elbow=joint(shoulder,hand,89*width,reach*facing);
    float shade=j?1:.807f;
    pivot(r.sleeve,shoulder,elbow,90,88,{43/90.f,45/157.f},shade);
    pivot(r.glove,elbow,hand,91,91,{42/91.f,26/173.f},shade);
    gloves[j]=cam(hand+(hand-elbow)*.299f);
 };
 arm(0);
 onto(r.body,waist,352*compress,lean,{185/352.f,192/349.f},1/compress);
 if(id)plate(r.skirt,cam(waist),484*extent*(1+.24f*crossing),lean*.44f+.077f*sin(t*2.843f),tone,1,{250/484.f,27/259.f},1-.317f*crossing-.211f*pulse,facing,.064f*sin(3.249f*t));
 arm(1);
 onto(r.head,neck,466*.837f*compress,nod,{251/466.f,247/281.f},1/compress);
 P eye=cam(neck+spin({facing*20*compress,-64},nod)*width);
 disk(eye.x,eye.y,extent*5.161f,opal,.274f+.631f*chip,2.178f);
 P pin=view(0,-313);
 if(freedom>0&&freedom<1){
    float escape=s(0,.74f,freedom);
    for(int j=0;j<51;j++){
       float g=j/50.f;
       P p=tween(pin,fingertip[id],g);
       p.x+=sign*(57+37*sin(g*33+4.84f*t))*escape;
       p.y-=escape*(201*hash1(j+6.13f));
       disk(p.x,p.y,1.127f+hash1(j+1.57f)*1.611f,sun,(1-escape)*.769f,2);
    }
 }
 if(freedom<1){
    P hook=fingertip[id];
    float light=.57f*(1-freedom)*(.841f+.494f*wire);
    cable(hook,pin,0,light);
    for(int j=0;j<2;j++)cable(hook,tween(gloves[j],hook,freedom),j?1:-1,light*.741f);
    disk(pin.x,pin.y,3.137f,ice,light*(.74f+node),1.67f);
 }
 focus[id]=gloves[1];
}
void exchange(){
 float f=s(-1.247f,1.247f,holdSky);
 if(pairNo%2)f=1-f;
 float amt=segment(-4,-1.141f,.916f,4.516f,phase);
 C tint=back?ice:opal;
 for(int i=0;i<86;i++){
    float g=sat(f-i*.008f*(pairNo%2?-1:1));
    P here=tween(focus[0],focus[1],g);
    here.y-=sin(pi*g)*(81+44*handoff+13*node)*zoom;
    here.x+=sin(pi*g)*12*cosf(g*4*pi+3*t);
    float v=1-i/86.f;
    disk(here.x,here.y,1.83f+v*v*3.717f,tint,amt*v*.181f,1.631f);
    if(i==0)disk(here.x,here.y,(9+5*handoff)*zoom,tint,amt*.714f,2.811f);
 }
}
void medal(bool front){
 P hub=cam({512+11*sinf(2*t),301-62*closed+22*hair});
 float width=zoom*(96+488*ringIn-207*closed);
 float edge=cosf(pi*s(93,101.51f,b));
 if(!front&&ringIn>0){
    float span=s(9745/96.f,106.88f,b);
    if(span>.01f){
       float wingbeat=cosf(3.114f*t)*.196f+.137f*brass;
       for(int side:{-1,1}){
          P root=hub+P{width*.329f*side,-.166f*width};
          plate(wings,root,width*.961f*span,side*(.857f*(1-span)-.534f*span+wingbeat),white*(.87f+.174f*chip),span,{.042f,.261f},.83f,side,.114f*sin(3*t));
       }
    }
    plate(ring,hub,width*max(.13f,abs(edge)),.126f*sinf(.742f*t),white*(1+.246f*brass),ringIn,{.5,.5},1/max(.13f,abs(edge)));
 }
 if(front){
    if(closed>0){
       for(int i=0;i<64;i++){
          float u=i*2*pi/64;
          P k=hub+spin({.421f*width,0},u+.1f*t);
          disk(k.x,k.y,width*.006f,sun,closed*(.26f+.551f*brass+.61f*chip),1.86f);
       }
    }
    if(phase<0&&pairNo==6)return;
    for(auto n:notes)if(n.p==1||n.p==13){
       float age=b-n.onset;
       if(age<0||age>3.773f)continue;
       for(int i=0;i<36;i++){
          float ang=(i+1.134f*t)*pi/18;
          float radius=age*104+6;
          P where=hub+spin({radius,0},ang);
          disk(where.x,where.y,1.373f,n.p==1?sun:ice,s(3.623f,0,age)*.721f,2.73f);
       }
    }
 }
}
int main(int argc,char**argv){
 hall.read(1376,768);for(auto& p:rig)p.load();
 chandelier.init(1152,648);
 Image piano,doll;piano.read(1024,576,4);doll.read(1152,648,4);
 bone.crop(piano,33,157,196,392);black.crop(piano,271,157,196,392);ring.crop(piano,537,62,448,448);
 hands[0].crop(doll,0,234,492,317);hands[1].crop(doll,535,61,489,247);
 Image gilded;gilded.read(1376,768,4);wings.crop(gilded,567,141,451,244);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int j=1;j<argc;j++){
    conduct(atoi(argv[j]));room();medal(false);staircase();controls();
    int first=(b<16||(b>32&&b<49)||(b>64&&b<80))?1:0;
    dancer(first);dancer(1-first);exchange();medal(true);finish();
 }
}
