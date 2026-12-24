// The Silvering. Music by chirpers. A window changes sides as the bow
// takes the notes out of the glass. Mip chain and optics from The Ballroom.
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

Image distanceView,dawn;
Mip cat[2],ledge,flowers,rail,post,fly,wing[2],room[6];
vector<Note>glass,bow;
float amber,neon,pane,touch,rim,stay,thumb,window,thread,weight,lift,shoe,zip,sand;
float lens,pan,tilt,part,turn,vanish,roof,lock,shiver,reach,open,mirror,scaleL,scaleR;
constexpr float floorY=489;
const C silver{179,215,255},peach{255,137,78};
float wave(float a,float q,float r,float d){return s(a,q,b)*s(d,r,b);}
float blast(float tick,float seconds){
 float age=(b-tick)*60/118;
 return age<0?0:s(0,.081f,age)*expf(-age/seconds);
}
P view(P p){return {512+(p.x-pan)*lens,288+(p.y-tilt)*lens};}
float seam(float y){return 512+mirror*(y-274)*.042f;}
void play(int f){
 t=f*2/59.f;b=f/15.f;
 amber=drive(0,.11,.587);pane=drive(1,.086,.386);neon=drive(2,.061,.287);
 touch=drive(3,.111,.591);rim=drive(4,.089,.367);stay=drive(5,.083,.427);
 thumb=drive(6,.121,.231);window=drive(7,.48,1.354);thread=drive(8,.131,.821);
 weight=drive(9,.171,.484);lift=drive(10,.151,.941);
 shoe=drive(11,.081,.341,.28);zip=drive(12,.063,.328,.36);sand=drive(13,.041,.223);
 turn=0;shiver=0;reach=0;
 for(int i=0;i<18;i++){
    float mid=i<14?bow[i].onset:glass[i].onset;
    if(bow[i].vel==0||glass[i].vel==0)continue;
    if(i>=14)turn+=.25f*s(mid,mid+.98f,b);
    shiver+=blast(mid,.51f);reach+=s(mid-1.42f,mid,b)*s(mid+2.031f,mid+.41f,b);
 }
 open=s(0,5,b);lock=s(4.8025f,8,b);vanish=s(82.0825f,93.14f,b);
 part=wave(14,19,27,32);roof=wave(32,36,46,50);
 float close=wave(47,52,61,67);
 mirror=sinf(.51f*t);
 lens=1.017f+2.57f*(1-open)+.081f*sinf(t*.683f)+.642f*part+.24f*roof+1.072f*close
      +.261f*wave(67,69,76,82)-.159f*vanish+.043f*amber;
 pan=512-126*(1-open)+49*sinf(t*.519f)-29*part+21*close-42*vanish;
 tilt=293-7*(1-open)-54*part-119*close-26*roof-49*vanish+13*cosf(.62f*t)-6*lift;
 scaleL=.497f+.142f*turn+.031f*reach;
 scaleR=.497f+.142f*(lock-turn)+.031f*reach;
}
void horizon(){
 float city=wave(9,18,79,93);
 for(int y=0;y<H;y++){
    float v=(y-288)/lens+tilt;
    float ground=s(441,497,v);
    float row=317+(y-288)/(.979f+.118f*lens)+(tilt-288)*.317f+89*city;
    float r=sin(.09f*y+2.341f*t);
    for(int x=0;x<W;x++){
       float u=(x-512)/lens+pan;
       float z=u-seam(v),axis=abs(z);
       float depth=s(-1,1,z);
       float dusk=mix(C{turn,0,0},C{1-turn,0,0},depth).r;
       float cross=lor((axis-33-143*shiver)/15);
       float col=792+(x-512)/(.788f+.229f*lens)+(pan-512)*.589f+134*sinf(.167f*t);
       float c=col+(8*r+12*mirror)*ground+depth*(67+14*shiver);
       float h=row-81*depth*(1-2*turn)+cross*shiver*7;
       C back=distanceView.get(c,h);
       C inv=distanceView.get(1581-c,673-h);
       C o=mix(back,inv,(.09f+.36f*roof)*dusk);
       float w=s(112,194,o.r)*s(51,88,o.g);
       float streak=lor((u-186-.364f*v-41*sinf(t*.34f))/37);
       float beam=lor((u-871+.442f*v-81*cosf(t*.38f))/81);
       o=o*(.806f+.187f*amber+.173f*window)*mix(C{.78f,1,1.193f},C{1.047f,.932f,.859f},dusk);
       o=o+sun*(w*(.227f+.398f*zip))+ice*(.024f*streak+.048f*beam+.081f*shiver*cross);
       pic[y*W+x]=o;
    }
 }
 for(int i=0;i<418;i++){
    float seed=i+.613f;
    float r=hash1(seed);
    P p=view({1491*hash1(i+.089f)-233+24*sinf(t*.319f+i),fmodf(hash1(i+.347f)*817+t*(11+r*19),817)-128});
    float tw=.77f+.228f*sinf(4*t+i*.218f);
    disk(p.x,p.y,(.53f+.876f*r)*lens,silver,(.131f+.23f*sand+.11f*amber)*tw,1.348f);
 }
}
float roomWidth(int j){
 return 164-62*hash1(j+.284f);
}
void windows(){
 for(int i=0;i<6;i++){

    float v=wave(8+2*i,16+2*i,60+1.6f*i,78+1.7f*i);
    float q=(i%2?1:-1);
    P p=view({512+q*(363-84*sinf(t*.39f+i*1.36f)+32*(i/2)),665-705*v+153*(i/2)+61*cosf(t*.66f+i*1.137f)-33*lift});
    float w=roomWidth(i)*lens;
    plate(room[i],p,w,.048f*sinf(.847f*t+i),cool*(.648f+.179f*window+.22f*amber),.78f);
    if(v>.13f){
       P tether=p+P{0,-.38f*w};
       stroke(tether,{tether.x-14,-10},.45f,sun,.271f);
       disk(p.x,p.y,w*.114f,sun,.084f+.141f*window,2.38f);
    }
 }
 for(int i:{-1,1}){
    P q=view({512.f+523*i,244});
    plate(rail,q,lens*216,0,warm,1,{.5,.5},2.07f);
 }
 P p=view({512,286});
 plate(post,p,lens*(97-66*open+11*vanish),-.042f*mirror,warm*(.73f+.267f*stay+.331f*shiver),1,{.5,.5},(1007/(97-66*open+11*vanish))*.351f);
 for(int i=-1;i<=1;i++){
    P v=view({512.f+1024*i,floorY-15});
    plate(ledge,v,1025*lens,0,white*(.71f+.127f*weight+.104f*shoe),1,{.5,112/576.f});
 }
}
struct Pet{
 float dir,x,y,k,nod,inhale,sway,blink,ear,tail;
 P nose,eye;
 void place(int side){
    dir=side?-1:1;
    k=side?scaleR:scaleL;
    float m=side?lock-turn:turn;
    float distance=71+33*sinf(.628f*t+side*.718f)-35*reach-18*part+37*vanish;
    x=512-dir*(distance+301*k);y=floorY-6-2*shoe;
    nod=(.059f*sinf(t*1.532f+side*.738f)-.094f*reach+.089f*thumb-.129f*touch+.12f*rim+.114f*vanish)*(1-1.34f*m);
    inhale=6*sinf(t*2.41f+side*.626f)+8*amber+5*weight;
    sway=18*sinf(.821f*t+side*.513f)+14*stay+26*reach;
    blink=wave(9.18f+side*.366f,9.33f+side*.366f,9.51f+side*.366f,9.75f+side*.366f)+wave(31,31.21f,31.32f,31.61f)+wave(66,66.23f,66.52f,66.77f)+wave(79,79.273f,79.37f,79.67f)+wave(92,92.24f,92.42f,93);
    ear=.117f*zip+.139f*sand+.051f*sinf(t*4.351f+side);
    tail=-34+32*sinf(t*1.876f+side)+9*shoe-21*thread;
    nose=point(1146,207+53*m);
    P shadow=view({x-93*k*dir,floorY+2});
    int r=int(377*k*lens);
    for(int j=max(0,int(shadow.y-17*lens));j<min(H,int(shadow.y+17*lens));j++)
    for(int i=max(0,int(shadow.x-r));i<min(W,int(shadow.x+r));i++){
       float d=sq((i-shadow.x)/r)+sq((j-shadow.y)/(16*lens));
       pic[j*W+i]=pic[j*W+i]*(1-.84f*s(1,.27f,d));
    }
    eye=point(1091,174+8*m);
 }
 P point(float u,float v)const{
    P h=spin({u-929,v-256},nod);
    return view({x+dir*k*(h.x+87+sway),y+k*(h.y-469-inhale)});
 }
 void draw(int side,int type){
    auto& atlas=cat[type].level(1376*k*lens);
    float gamma=atlas.w/1376.f,pitch=1/(k*lens);
    P base=view({x,y});
    C tint=(side?C{.869f,.936f,1.05f}:C{.944f,.892f,.905f})*(type?.943f:1.172f);
    float eyeX=type?1086:1091,eyeY=type?184:175;
    float dark=(side?1-turn:turn);
    float face=side?lock-turn:turn;
    float re=sinf(nod),im=cosf(nod);
    float pass=(b<65&&side?lock:turn);
    if((face==0&&type)||(face==1&&!type))return;
    for(int j=max(0,int(base.y-814/pitch));j<min(H,int(base.y+43/pitch));j++){
       float v=(j-base.y)*pitch+725;
       for(int i=max(0,int(base.x-(side?449:848)/pitch));i<min(W,int(base.x+(side?848:449)/pitch));i++){
          float u=842+dir*(i-base.x)*pitch;
          float q=s(535,923,u)*s(529,238,v);
          float r=s(457,198,u);
          float breath=s(723,244,v);
          float yy=v+breath*inhale-r*tail;
          float xx=u-q*sway-r*27*sinf(t+1.413f);
          float dx=xx-929,dy=yy-256;
          float X=xx+q*(dx*(im-1)+dy*re);
          float Y=yy+q*(-dx*re+dy*(im-1));
          X+=ear*(139-Y)*s(144,68,Y)*s(905,968,X);
          float d=lor((X-eyeX)/17)*lor((Y-eyeY)/15);
          Y+=(Y-eyeY)*d*blink*12;
          X+=d*3.6f*neon;
          float key=(725-v)/792+.068f*sinf(u*.021f+v*.013f+t*.8f);
          if(b>=65)key=1-key;
          float copy=s(key-.081f,key+.077f,pass*1.34f-.17f);
          float coverage=(side&&b>=65?1-copy:copy);
          if(!type)coverage=1-coverage;
          if(coverage<.001f||X<0||Y<0||X>=1375||Y>=767)continue;
          float a;C col=atlas.get(X*gamma,Y*gamma,&a);
          if(a<.002f)continue;
          float glint=d*(1-blink);
          float strong=lor((key-pass*1.34f+.17f)/.043f)*s(0,.09f,pass)*s(1,.89f,pass);
          float moving=lor((X-1156+29*neon)/44)*(.39f+.37f*neon);
          float shell=s(100,42,col.g);
          C skyline=distanceView.get(1742-X*1.31f+t*6,434+Y*.316f);
          float lights=s(115,204,skyline.r);
          C o=col*tint*(1+.075f*amber)+ice*(moving*(.116f+.147f*pane)*breath+strong*.85f);
          o=o+skyline*(shell*(.032f+.727f*lights)*(.17f+face+.12f*window))+
            opal*(glint*(.031f+.126f*neon)+.07f*dark*moving);
          auto& px=pic[j*W+i];
          px=mix(px,o,coverage*a);
       }
    }
 }
}pet[2];

void insect(P p,float w,float angle,float brightness,float offset){
 float flap=sinf(t*25.31f+offset)+.19f*zip;
 for(int sign:{1,-1}){
    for(int j:{1,0}){
       P q=p+spin({w*.044f*sign,w*.022f*(j*2-1)},angle);
       float tilt=angle+sign*((j?.474f:-.137f)+flap*.299f);
       plate(wing[j],q,w*(.756f+.227f*flap),tilt,white*(.944f+.477f*neon),.886f*brightness,{.033f,.679f},.81f,sign);
    }
 }
 plate(fly,p,w*.456f,angle,white*(1+.14f*amber),brightness,{.459f,.448f});
 P star=p+spin({0,w*.332f},angle);
 disk(star.x,star.y,w*.067f,ice,.44f*brightness,2.04f);
}
void refraction(P at,float r,float power,int id){
 // Each bowed note opens a little convex mirror through to a furnished room.
 if(r<2)return;
 auto& a=room[id%6].level(2*r);
 int left=max(0,int(at.x-r-3)),right=min(W,int(at.x+r+4));
 for(int j=max(0,int(at.y-r-3));j<min(H,int(at.y+r+4));j++)
 for(int i=left;i<right;i++){
    float x=(i-at.x)/r,y=(j-at.y)/r;
    float u=x*x+y*y;
    if(u>1.123f)continue;
    float z=sqrtf(max(.0f,1-u));
    float X=.5f+x*(.421f-.186f*z);
    float Y=.5f+y*(.456f-.151f*z);
    C c=a.get(X*a.w,Y*a.h);
    float sheen=lor((x+y+.854f)/.059f);
    C l=c*(.846f+.41f*window)+silver*(.18f*sheen+.241f*(1-z))+
        opal*(lor((u-.946f)/.036f)*.723f);
    C& d=pic[j*W+i];
    d=mix(d,l,power*s(1.079f,.882f,u));
 }
 disk(at.x-.42f*r,at.y-.617f*r,r*.071f,ice,power*.819f,1.317f);
}
void glassworks(){
 for(int i=0;i<18;i++){
    bool rev=i>=14;
    Note from=rev?bow[i]:glass[i],to=rev?glass[i]:bow[i];
    if(!from.vel||!to.vel)continue;
    float at=to.onset;
    float begin=from.onset;
    float age=b-at;
    if(b<begin-.612f||age>15)continue;
    int dir=rev?1:-1;
    float pitch=to.pitch-62;
    float midY=259-13*pitch+21*mirror;
    P mid=view({seam(midY),midY});
    P launch=pet[rev?1:0].nose;
    P catchpoint=pet[rev?0:1].nose;
    float flyIn=s(begin-.33f,at,b),flyOut=s(at,at+to.hold,b);
    float alpha=s(begin-.54f,begin,b)*s(at+to.hold+.631f,at+to.hold,b);
    P p=tween(tween(launch,mid,flyIn),catchpoint,flyOut);
    p.y-=lens*(sin(pi*flyIn)*22+sin(pi*flyOut)*34);
    float mag=lens*(36+8*neon+8*pane+4*thread);
    for(int k=0;k<54;k++){
       float u=k/53.f;
       float a=s(begin-.33f,at,b-u*.86f),c=s(at,at+to.hold,b-u*.86f);
       P z=tween(tween(launch,mid,a),catchpoint,c);
       z.y-=lens*(sin(pi*a)*22+sin(pi*c)*34);
       disk(z.x,z.y,1.7f*lens,rev?ice:sun,(1-u)*alpha*.312f,1.278f);
    }
    insect(p,mag,-dir*(1.319f-.741f*sin(flyOut*pi)),alpha,i);
    float phase=s(0,1.7f,age);
    if(age>=0&&age<3.1f){
       float rad=(3+age*67)*lens;
       for(int j=0;j<142;j++){
          float a=j*pi/71+t*.434f;
          P q=mid+P{cosf(a)*rad*.681f,sinf(a)*rad};
          disk(q.x,q.y,1.311f*lens,rev?sun:ice,.51f*s(3,0,age),1.769f);
       }
    }
    float drift=age-to.hold;
    if(drift<0)continue;
    float r=s(0,1.373f,drift);
    float leave=s(12,7.641f,drift)*s(83,79,b);
    P spawn=catchpoint;
    float x=512-dir*(132+drift*31+48*sinf(t*1.321f+i*1.73f));
    P dest=view({x,401-13*pitch-31*drift+48*sinf(.931f*t+i)-19*thread});
    P bubble=tween(spawn,dest,r);
    float radius=(47+8*cosf(i*3.713f)+5*rim)*lens*r*leave;
    refraction(bubble,radius,phase*leave,i);
    insect(bubble+P{0,-radius},radius*.443f,.23f*mirror,leave*r,i);
 }
}
void jasmine(){
 for(int side:{1,-1}){
    float a=side*(.037f*sinf(.78f*t)+.054f*thread);
    P p=view({512+side*(671+38*sinf(.324f*t)+35*rim),651+37*thumb});
    plate(flowers,p,658*lens,a,cool*(.818f+.134f*stay),1,{.5,1},1.079f,side);
    plate(flowers,view({512+side*(588.f+54*mirror),-24}),389*lens,a,night,.876f,{.5,1},-.787f,-side);
 }
}
void leaving(){
 for(int j=18;j<22;j++){
    auto n=glass[j];
    float age=b-n.onset;
    if(age<-.54f)continue;
    float a=s(-.47f,0,age)*s(6.8f,3.487f,age);
    float v=s(0,5.712f,age);
    float w=81+88*sinf(v*pi);
    P point=tween(pet[1].nose,view({-200+423.f*(j-18),-173}),v);
    point.x+=lens*157*v*sinf(age*2.277f+j);
    point.y+=lens*111*v*cosf(age*2.217f);
    insect(point,w*lens,1.06f*sinf(t*2.014f+j),a,j);
 }
}

void suspended(float iris){
 // Inside the eye the two skylines roll over with the damselfly.
 float u=s(26.62f,52.01f,b);
 float angle=.052f*sinf(.819f*t)+pi*s(34,46,b);
 float bank=cosf(angle),tilt=sinf(angle);
 float px=312+372*u+81*sinf(1.077f*t);
 float py=289+43*sinf(t*.911f)-56*pane+26*lift;
 float orbit=1+.194f*sinf(.726f*t)+.036f*amber;
 float touchX[]={367,618,676,417};
 float touchY[]={278,183,233,344};
 for(int k=0;k<4;k++){
    float q=bow[5+k].onset;
    float aim=wave(q-1.051f,q-.083f,q+.061f,q+.855f);
    px+=(touchX[k]-px)*aim;py+=(touchY[k]-py)*aim;
 }
 P flyPos{px,py};
 static C base[N];
 if(iris<1)copy(pic,pic+N,base);
 auto here=[&](float x,float y){return P{512+bank*x-tilt*y,288+tilt*x+bank*y};};
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float x=((i-512)*bank+(j-288)*tilt)/orbit;
    float y=((j-288)*bank-(i-512)*tilt)/orbit;
    float remap=abs(y)*1.486f+143+27*weight;
    float drift=146*sinf(t*.263f)+12*amber;
    float w=lor((y+71+13*lift)/56),l=lor((y-33-18*shoe)/68);
    C ceiling=dawn.get(792-x*.992f-drift,min(667.f,remap*.866f+31));
    C ground=distanceView.get(792+x+drift,min(666.f,remap*.753f+188));
    float shine=s(109,221,ground.r);
    C c=mix(ceiling*C{.944,.719,.744},ground*(1+.571f*shine*zip),s(-71,40,y));
    pic[j*W+i]=c*(.783f+.143f*window)+peach*(.117f*w+.042f*neon)+ice*(.132f*l+.049f*thread);
 }
 for(int k=-3;k<=9;k++){
    float pos=k*264-71*(b-26);
    if(abs(pos)>817)continue;
    for(int d:{1,-1}){
       float y=d*(273+47*sinf(k*3+t*1.37f)-31*lift+17*shoe);
       P center=here(pos,y);
       stroke(center,here(pos,d*686),1.24f,opal,.711f);
       plate(room[(k+6+(d<0?2:0))%6],center,125+34*amber,angle+(d<0?pi:0),cool*(.938f+.227f*window));
    }
 }
 for(int i=0;i<4;i++){
    auto note=bow[5+i];
    float at=note.onset,age=b-at;
    float strike=blast(at,.86f);
    float sweep=s(at-9,at+9,b);
    P touch={touchX[i],touchY[i]};
    float rel=angle-(.052f*sinf(.819f*at*60/118)+pi*s(34,46,at));
    P spot=P{512,288}+spin(touch-P{512,288},rel)+spin({(0.5f-sweep)*1232,0},angle);
    P last{};
    for(int k=-50;k<=50;k++){
       float drift=21*strike*sinf(36*age+k*.037f)+2.1f*sinf(t*2+k*.071f);
       P knot=spot+spin({drift,k*17.f},angle);
       if(k>-50)stroke(last,knot,1.48f,age<0?ice:opal,.517f+.38f*strike);
       if(k%2==0)disk(knot.x,knot.y,1.44f+2.03f*strike,age<0?ice:sun,.638f,2.124f);
       last=knot;
    }
    float visible=wave(at-6.274f,at-3.842f,at+4.821f,at+6.362f);
    float r=47+12*strike+6*amber;
    refraction(spot,r,visible,i+1);
    for(int m=0;m<73;m++){
       float a=m*pi*2/73;
       P speck=spot+spin({r+5+strike*(1+5*age),0},a);
       disk(speck.x,speck.y,1.21f,age<0?ice:sun,visible*(.518f+.491f*strike),1.411f);
    }
 }
 for(int i=0;i<319;i++){
    float v=hash1(i+.43f),z=hash1(i+.589f);
    P pt=here(811-fmodf(i*137.83f+(t-12)*(213+229*z),1622),v*1409-719);
    disk(pt.x,pt.y,.62f+2*z,ice,.176f+.262f*sand,1.639f);
 }
 for(int d:{-1,1}){
    P p=here(d*531.f+91*sinf(t*1.32f),d*391.f);
    plate(flowers,p,521,angle+(d<0?pi:0),night,.908f);
 }
 float size=184+44*sinf(t*1.225f)+27*neon;
 insect(flyPos,size,.926f+.713f*sinf(t*1.762f)+.31f*rim,1,0);
 for(int k=1;k<5;k++){
    P p=flyPos+spin({-119.f-56*k,71*sinf(t*2+k)},.338f*sinf(t));
    insect(p,size*(.259f-.018f*k),1.028f+.516f*cosf(1.79f*t+k),.92f,k);
 }
 if(iris<1){
    auto pos=tween(pet[1].eye,pet[0].eye,s(32,47,b));
    float r=iris*1021;
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
       auto& c=pic[j*W+i];
       float d=hypotf(i-pos.x,j-pos.y)-r;
       c=mix(c,base[j*W+i],s(-5,5,d))+opal*(lor(d/2.67f)*s(0,.074f,iris));
    }
 }
}

int main(int argc,char** argv){
 distanceView.read(1584,672);dawn.read(1584,672);
 for(auto& p:cat)p.init(1376,768);
 Image m;m.read(1024,576,4);
 rail.crop(m,623,0,292,576);post.crop(m,151,0,188,576);
 ledge.init(1088,612);flowers.init(1024,576);
 Image g;g.read(848,477,4);
 fly.crop(g,55,0,331,575);wing[0].crop(g,399,14,570,225);
 wing[1].crop(g,399,279,517,224);
 Image f;f.read(1248,702,4);
 for(int i=0;i<6;i++)room[i].crop(f,5+341*(i%3),8+287*(i/3),330,272);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5){
    notes.push_back(n);
    if(n.p==1)bow.push_back(n);
    if(n.p==2)glass.push_back(n);
 }
 if(bow.empty()||glass.empty()){
    // Muted-lane diagnostic: missing lead or reply cannot make a pair.
    if(bow.empty())bow.resize(18,Note{1,-70,1,0,62});
    if(glass.empty())glass.resize(22,Note{2,-70,1,0,62});
 }
 for(int z=1;z<argc;z++){
    play(atoi(argv[z]));
    float iris=wave(25.2975f,28.07f,48.0475f,51.0525f);
    if(iris<1){
    horizon();windows();
    for(int i=0;i<2;i++){
       pet[i].place(i);
       pet[i].draw(i,0);pet[i].draw(i,1);
    }
    glassworks();leaving();jasmine();}
    if(iris>0)suspended(iris);
    finish();
 }
}
