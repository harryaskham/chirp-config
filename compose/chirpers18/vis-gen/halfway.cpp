// The Early Shadow, One Stop Short v11. The piano hands off its reflection.
// Filters, strokes and plate atlas from The Glassblower.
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



enum Part{Felt,Left,Chord,Octave,Current,Air,Intake,Ring,Step,Wood,Hush,Fine,Key,After,Draught,Film,Stub,Carbon,Ride,Held};
Image street;
Mip person,shelter,marker,motor,tyre,canopy,grip,leaf[2],doorway[5],ward,pin;
void load(){
 street.read(1376,768);
 Image a;a.read(1408,792,4);
 shelter.crop(a,32,12,811,552);marker.crop(a,837,18,161,550);
 motor.init(1584,891);a.read(1216,684,4);
 tyre.crop(a,52,304,248,248);canopy.crop(a,17,10,714,287);grip.crop(a,778,32,198,512);
 for(int j=0;j<2;j++)leaf[j].crop(a,347+193*j,306,171,206);
 a.read(1216,684,4);
 for(int j=0;j<5;j++)doorway[j].crop(a,15+j*199,29,194,348);
 ward.crop(a,33,387,560,146);pin.crop(a,599,372,396,165);
 person.init(848,1264);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr float kerb=551;
constexpr C moon{116,207,255},rose{255,88,49};
P focus,dx,dy;
float z,turn,flip,wet,storm,gust;
float pulse[20],note[20],on[2][4],stop[2][4],keys[4];
int side;
float span(float a,float u,float h,float end){return s(a,u,b)*s(end,h,b);}
P screen(P p){P v={p.x-focus.x,kerb+(p.y-kerb)*flip-focus.y};return P{640,360}+dx*v.x+dy*v.y;}
void place(Mip& m,P p,float w,float rot=0,C light=white,P pivot={.5,.5},float sy=1,int mirror=1,float a=1){
 plate(m,screen(p),z*w,turn+rot*flip,light,a,pivot,sy*flip,mirror);
}
void glint(P p,float r,C color,float power,float halo=1){
 P v=screen(p);
 disk(v.x,v.y,z*r,color,power,halo);
}
float move(float a,float end){return s(a,end,b);}
float answer(int j,float ramp){return s(on[side][j],on[side][j]+ramp,b);}
float ride(int j){return span(on[side][j],on[side][j]+.169f,stop[side][j],stop[side][j]+.62f);}
void listen(int f){
 t=f/28.f;b=f/15.f;
 for(int k=0;k<20;k++){
    pulse[k]=drive(k,.051,.258,0);
    note[k]=drive(k,.091,.444);
 }
 for(int j=0;j<4;j++){
    on[0][j]=on[1][j]=stop[0][j]=stop[1][j]=99;
    keys[j]=0;
    for(auto n:notes){
       if(n.onset>16*(j+1)&&n.onset<16*(j+1)+3){
          int lane=n.p==Held?1:n.p==Draught?0:-1;
          if(lane>=0){on[lane][j]=n.onset;stop[lane][j]=n.onset+n.hold;}
       }
    }
 }
 int ix=0;
 for(auto n:notes)if(n.p==Key){
    float dt=b-n.onset;
    float k=dt<0?0:(.49f+.83f*expf(-dt*1.87f))*s(10,5,dt);
    keys[(ix++)%4]+=k;
 }
 gust=.61f*note[Air]+.78f*note[Intake]+.419f*pulse[After];
 wet=.338f+.344f*note[Current]+.179f*note[Left];
 storm=.429f+.38f*pulse[Hush]+.31f*pulse[Fine];
}
void camera(){
 // Start with the four unlit lenses, then see who is listening.
 P p{772,319};z=3.427;
 auto moveTo=[&](float a,float h,P end,float lens){
    float k=move(a,h);p=tween(p,end,k);z+=(lens-z)*k;
 };
 moveTo(.15f,4.953,{605,340},1.269);
 moveTo(5.031f,10.315f,{521,319},4.39);
 moveTo(10.31,14.282,{508,524},1.362);
 moveTo(17.661,20.65,{559,568},3.474);
 moveTo(21.903,26.607,{592,759},2.966);
 moveTo(26.85,30.777,{625,551},.897);
 moveTo(34.6,37.43,{684,566},1.08);
 moveTo(37.61,41.216,{647,821},2.371);
 moveTo(41.62,46.74,{694,560},.891);
 moveTo(49.553,53.35,{796,826},2.577);
 moveTo(54.1,57.887,{974,617},1.712);
 moveTo(57.91,61.85,{736,550},1.111);
 moveTo(63,65.191,{786,535},1.327);
 moveTo(65.291,67.693,{812,298},2.199);
 moveTo(67.741,69.913,{724,161},2.679);
 moveTo(69.932,72.63,{440,119},5.6);
 moveTo(74.425,78.961,{592,422},1.165);
 float roll=move(21.45,26.47)-move(51.737,58.43);
 focus=p+P{6*sinf(.911f*t)+2*note[Left],4*cosf(.877f*t)+2*pulse[Step]};
 turn=pi*roll+.029f*sinf(.64f*t)+.019f*pulse[Wood];
 z+=.018f*note[Felt]+.033f*pulse[Ride];
 dx=spin({z,0},turn);
 dy={-dx.y,dx.x};
}
P sky(P p){
 float v=p.y-360;
 // Distant houses fall behind the curb. Allow extra room for the camera roll.
 float compress=1-.18f*abs(sinf(turn));
 float x=688+(p.x-688)*(.819f*compress*min(1.f,z*1.012f));
 float y=518+(p.y-518)*.843f;
 if(y<0)y=-y*.071f;
 return {x,y+.003f*v};
}
C sample(C* src,float x,float y){
 x=clamp(x,0.f,W-1.001f);y=clamp(y,0.f,H-1.001f);
 int i=int(x)+W*int(y);
 x-=int(x);y-=int(y);
 return mix(mix(src[i],src[i+1],x),mix(src[i+W],src[i+W+1],x),y);
}
inline P world(int i,int j){
 return focus+P{(i-640)*dx.x+(j-360)*dx.y,(i-640)*dy.x+(j-360)*dy.y}*(1/(z*z));
}
void town(){
 float amb=.722f+.133f*note[Chord]+.049f*note[Air]+.033f*pulse[Felt];
 float f=span(15.972f,19.61f,54.527f,66);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    P p=world(x,y);
    bool other=p.y>kerb;
    p.y=kerb-abs(p.y-kerb);
    P q=sky(p);
    C col=street.get(q.x,q.y);
    if(other)col=col*C{.873f,.929f,1.017f}+C{3,7,12};
    float g=lor((q.x-688)/123)*lor((q.y-401)/199);
    C c=col*amb+moon*(.131f*g);
    if(other)c=c+gold*(g*f*.3f);
    pic[y*W+x]=c;
 }
}
void stopwork(){
 constexpr float u=.685f;
 auto rail=[](float x,float y){return P{58+.685f*x,541+.685f*(y-548)};};
 place(shelter,rail(32,12),811*u,0,cool,{0,0});
 place(marker,{797,544},161*.677f,0,white,{80.f/161,532.f/550});
 for(int j=0;j<2;j++){
    P q=rail(j?753:119,158);
    glint(q,12,sun,.684f+.219f*note[Chord]+.415f*pulse[Wood],1.84);
    glint(q,39,gold,.039f+.043f*note[Current]);
 }
 for(int j=0;j<4;j++){
    P q={797,544+.677f*(192+j*36-550)};
    glint(q,6,j%2?opal:rose,keys[j],2.139);
    glint(q,2.244f,ice,keys[j]);
 }
 glint({797,239},24,opal,.164f*note[Ring]+.34f*note[After]);
 for(int j=0;j<16;j++){
    float u=hash1(j+31),v=fmodf(t*(.695f+.59f*hash1(j+42))+u,1.f);
    P q=rail(64+int(u*30)*24,199)+P{-15*v,217*v*v};
    glint(q,1.079f,ice,(.156f+pulse[Fine])*(1-v*.757f));
 }
}
struct Player{
 P at;float pitch,scale,stride,heel,look,spread,run,jump,board,tilt,glow;
};
Player actor(){
 float a=answer(0,.688f),u=answer(1,.797f),v=answer(2,.692f),w=answer(3,.9f);
 float stride=sinf(pi*a)+sinf(pi*u)+sinf(pi*v)+sinf(pi*w);
 float run=span(49.04,50.322,54.122,55.276);
 float d=sin((b-49.31)*pi*1.17f)*run;
 float jump=sin(pi*w);
 float x=499+52*a+72*u+51*v+57*move(49.357,54.84)+96*w+side*26*span(32.99,36.433,48.219,56.332);
 float y=540+9*a-6*stride-3*abs(d)-68*w-22*jump;
 float scale=.227f-.073f*w+.009f*note[Air];
 float face=.353f*span(10.661,15.222,18.546,23.813)+.205f*span(46.08,47.663,49.213,50.32)+.066f*note[Intake];
 float tilt=-.019f+.057f*stride+.08f*run-.044f*note[Draught];
 float glow=ride(0)+ride(1)+ride(2)+ride(3);
 return {{x,y},tilt,scale,stride+d,abs(d),face,u,run,jump,w,-.117f+.081f*cosf(t*2),glow};
}
P figure(Player &m,float x,float y){return m.at+spin({(x-441)*m.scale,(y-1219)*m.scale},m.pitch);}
void passenger(Player m,float opacity){
 if(opacity<.003f)return;
 // Warp in costume coordinates: a moving ankle, hems and scarf,
 // then a rotation at the collar. Keep her brooch pinned to the head.
 P origin=screen(m.at);
 float unit=z*m.scale;
 float rot=turn+m.pitch*flip;
 P u=spin({1/unit,0},rot),v={-u.y*flip,u.x*flip};
 Image& img=person.level(848*unit);
 float res=img.w/848.f;
 float blink=0;
 for(float h:{7.168f,12.717f,24.616f,35.661f,40.416f,52.733f,61.413f,68.865f,72.936f}){
   blink=max(blink,span(h,h+.116,h+.189,h+.389));
 }
 float head=m.look+.016f*sinf(t*3.172f)-.046f*note[Ring];
 float lag=.625f*note[Air]+.34f*m.run;
 float hem=.317f*note[Wood]+.26f*sinf(t*2.267f)+m.run;
 float edge=side?.159f:.211f;
 float sunlit=.201f+note[Film]*.192f+.114f*m.glow;
 P centre=figure(m,403,613);
 P mid=screen(centre);
 float ex=unit*(427*abs(cosf(rot))+672*abs(sinf(rot))),ey=unit*(672*abs(cosf(rot))+427*abs(sinf(rot)));
 for(int j=max(0,int(mid.y-ey));j<min(H,int(mid.y+ey+1));j++)
 for(int i=max(0,int(mid.x-ex));i<min(W,int(mid.x+ex+1));i++){
    P p={i-origin.x,j-origin.y};
    float x=441+u.x*p.x+u.y*p.y;
    float y=1219+v.x*p.x+v.y*p.y;
    if(x<1||x>780||y<0||y>1241)continue;
    float coat=s(630,913,y)*s(985,906,y);
    float feet=s(925,1151,y);
    float near=s(395,440,x);
    x+=feet*m.stride*(1-2*near)*44+39*hem*coat;
    y+=feet*(near*max(0.f,-m.stride)+(1-near)*max(0.f,m.stride))*48;
    y+=coat*8*sinf(t*4+x*.037f)*hem;
    float scarf=s(372,125,x)*s(298,361,y)*s(532,432,y);
    y+=scarf*(27*sinf(t*5.126f+x*.02f)+47*lag);
    if(y<306){
       P q=spin({x-446,y-267},-head*s(304,247,y));
       x=446+q.x;y=267+q.y;
    }
    float lid=blink*s(475,484,x)*s(514,501,x)*s(145,166,y)*s(204,184,y);
    float alpha;
    C c=img.get(x*res,(y-20*lid)*res,&alpha);
    if(alpha<.021f)continue;
    c=mix(c,C{44,19,20},lid*lor((y-181+.274f*(x-490))/1.281f));
    float faceLight=s(334,217,y)*s(371,521,x);
    c=c*(.813f+edge+sunlit*faceLight)+gold*(.053f*faceLight);
    if(side)c=c*C{.841f,.948f,1.19f}+C{2,11,18};
    C& color=pic[j*W+i];color=mix(color,c,alpha*opacity);
 }
 P brooch=spin({-42,-135},head)+P{446,267};
 glint(figure(m,brooch.x,brooch.y),1.852f,opal,(.139f+note[Felt]*.42f+m.glow)*opacity);
 glint(figure(m,362,659),2.39f,sun,pulse[Step]*.63f*opacity);
}

void umbrella(Player m){
 float reach=m.spread*(1-s(59.1f,60.64f,b));
 if(reach<.012f)return;
 float wind=.091f*sinf(1.63f*t)+.104f*gust+.044f*m.run;
 float arc=span(46.511f,48.466f,52.25f,55.2f);
 P shoulder=figure(m,418,461);
 P crown=shoulder+spin({-11,-reach*(183+13*arc+6*m.glow)},wind);
 float leave=s(54.11f,60.614f,b);
 crown=tween(crown,P{370+6*cosf(t*1.92f),294+14*sinf(t*1.933f)},leave);
 crown.y-=139*sin(pi*leave);
 float w=284*reach;
 auto screenTo=[&](float x,float y){return crown+spin({(x-374)*w/714,(y-83)*w/714},wind);};
 place(grip,crown,76*reach,wind,white,{.192f,.04f},1.339f);
 // Five little windows shake free of the silk in the reflection.
 for(int j=0;j<5;j++){
   float up=side?move(35+j*.519f,36+j*.519f):move(41+j*.393f,42+j*.393f);
   float a=up*reach;
   P f=screenTo(104+135*j,251);
   float length=a*(33+6*sinf(2.376f*t+j));
   P end=f+spin({0,length},wind+.11f*sinf(t*3.26f+j));
   stroke(screen(f),screen(end),.674f*z,sun,.813f*a);
   place(doorway[j],end,22*a,wind+.171f*cosf(t*2.168f+j),warm,{.5,.276f});
   glint(end+P{0,9},7,sun,a*(.147f+pulse[Stub]*.494f));
 }
 place(canopy,crown,w,wind,white,{.5,.254f});
 for(int j=0;j<6;j++){
    P drip=screenTo(36+135*j,282-37*sinf(j*.62f));
    glint(drip,1.161f,opal,.47f+pulse[Fine]+.426f*m.glow);
 }
}
void keyflight(Player m){
 // Stub sends out a brass key. Its two imprints on Carbon are wing strokes.
 for(auto n:notes)if(n.p==Stub){
    float u=b-n.onset-(side?0:.5f);
    if(u<0||u>4.35f)continue;
    float phase=s(0,4.35,u);
    float arc=sinf(phase*pi);
    P source=figure(m,360,661);
    P p=tween(source,{794,285},phase)+P{-47*arc,-149*arc};
    float w=(27+.217f*(n.pitch-57)+24*note[Carbon])*s(0,.41,u)*s(4.35,3.19,u);
    float wing=sin(u*9);
    place(ward,p,w,u*2,white);
    if(n.pitch==62||n.pitch==61)for(int j:{-1,1})
       place(pin,p,w*.713f,j*wing*.63f,white,{.061f,.757f},1,j);
    glint(p,w*.19f,sun,.413f);
 }
 float go=answer(2,.17f);
 if(go>.001f){
   float travel=answer(2,4.991f),size=span(on[side][2],on[side][2]+.381f,55.19,56.19);
   float arc=sinf(travel*pi);
   P p=tween(figure(m,407,124),{887,239},travel)+P{64*arc,-141*arc};
   float theta=.226f+.73f*sinf(t*12);
   for(int j:{-1,1})place(pin,p,69*size,theta*j,white,{.061f,.757f},1,j);
   glint(p,8,sun,size*(.699f+note[Draught]));
   for(int k=0;k<40;k++){
     float q=fmodf(t*1.281f+hash1(k),1.f);
     glint(p+P{-q*75,45*q*q+16*(hash1(k+15)-.5f)},1.841f,k%3?sun:ice,size*(1-q)*.727f);
   }
 }
}
float chassis(){
 float enter=s(51.623f,61.2f,b+(side?.52f:0));
 float leave=s(74.217f,81.011f,b+(side?.5f:0));
 return 1511-1703*enter-1154*leave;
}
P seat(float x,float y){return {chassis()+1.136f*x,550+1.136f*(y-508)+1.616f*note[Ride]+1.751f*sinf(t*6)};}
void road(Player m){
 float x=chassis();
 if(x>1450||x< -1200)return;
 place(motor,seat(0,0),1163.264f,0,C{.954,.948,1.014},{0,0});
 for(int j:{194,737})place(tyre,seat(j,452),143,-x/66.f,white);
 for(int i=0;i<10;i++){
   auto q=seat(96+92*i,128);
   float r=(i%5==0?0:.054f+.092f*note[Chord]);
   glint(q,31,sun,r);
   glint(seat(61+92*i,96),1.221f,opal,.4f+.417f*note[Fine]);
 }
 glint(seat(888,249),14,sun,.584f+.43f*note[Ride],1.831f);
 glint(seat(980,419),13,rose,.471f+note[Wood]);
 glint(seat(52,373),18,opal,.866f+.237f*note[Left],3.114f);
 glint(seat(52,373),63,gold,.196f);
 // Climb the eight steps, then see her in the first empty upper window.
 float board=answer(3,1.628f);
 float top=move(69.471f,70.586f);
 if(board>0){
   P q=tween(seat(898,445),seat(846,222),s(65.53f,69.673f,b));
   m.at=q;m.at.y+=4.336f*sinf(9*b);
   m.scale=.154f;m.pitch=.066f;
   // Pass behind the stair soffit, not through the upper deck.
   copy(pic,pic+N,blur);
   passenger(m,s(.257,1,board)*(1-top));
   P step=seat(857,233);
   for(int j=0;j<H;j++)for(int i=0;i<W;i++){
      P p=world(i,j);
      float h=kerb+flip*(p.y-kerb)-step.y;
      if(h<0)pic[j*W+i]=blur[j*W+i];
   }
   for(int i:{821,975}){
      stroke(screen(seat(i,258)),screen(seat(i,438)),2.21f*z,gold,.89f);
   }
 }
 if(top>0){
    auto &im=person.arr[1];
    // Paint a window full of the same rain seen from the other side.
    P p=seat(556,128);
    auto centre=screen(p);float w=41*z,h=47*z;
    for(int j=max(0,int(centre.y-h*1.6f));j<min(H,int(centre.y+h*1.6f));j++)
    for(int i=max(0,int(centre.x-w*1.61f));i<min(W,int(centre.x+w*1.61f));i++){
       P d=world(i,j);float u=d.x-p.x,v=kerb+flip*(d.y-kerb)-p.y;
       if(abs(u)>40||abs(v)>45)continue;
       float a;
       C c=im.get(211-u*1.611f,101+v*1.611f+sin(t*3.1f)*3,&a);
       C l=mix(C{195,154,92},c,a*.991f);
       l=l+ice*(.261f*lor((u+v*.416f-21)/2.7f));
       if(abs(v+30)<1.577f)l=abyss;
       l=l+ice*(.294f*lor((u+v*.34f+38-12*sinf(t*2.61f))/1.266f));
       C& o=pic[j*W+i];o=mix(o,l,top*.96f);
    }
    glint(p,21,sun,.036f);
    // Drop races in parallel down the last upstairs window.
    for(int i=0;i<22;i++){
       float h=hash1(i+911);
       float v=fmodf(t*(.184f+h*.513f)+hash1(i+312),1.f);
       P at=p+P{(hash1(i+291)-.5f)*76,-39+80*v};
       if(v>.11f)stroke(screen(at),screen(at+P{.253f,-8}),.36f*z,ice,.181f);
       glint(at,.814f,ice,h*.559f);
    }
 }
}
void leaves(){
 for(int j=0;j<21;j++){
   float seed=hash1(j+121);
   float u=fmodf(t*(.056f+.045f*seed)+seed*3,1.f);
   P p={1550-1830*u,508+27*sinf(j*5.3f+u*12)-365*sq(max(0.f,1-u*1.61f))};
   float w=14+33*hash1(84+j);
   place(leaf[j%2],p,w,.381f*j+u*13+.37f*gust,warm,{.5,.5},.74f+.26f*sinf(t*5+j));
 }
}
void streetscape(){
 for(int k=0;k<2;k++){
   side=k;flip=side?-1:1;
   Player m=actor();
   stopwork();
   leaves();
   keyflight(m);
   road(m);
   umbrella(m);
   // Boarding feet follow the step at each pitch.
   float fade=1-s(on[side][3]+.527f,on[side][3]+1.197f,b);
   passenger(m,fade);
 }
}
void pool(){
 // Apply the water after both performances have been drawn.
 copy(pic,pic+N,blur);
 float shimmer=.32f+.12f*note[Air]+.31f*pulse[After];
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   P p=world(i,j);
   float h=p.y-kerb;
   if(h<0)continue;
   float f=s(0,36,h);
   float v=sinf(h*.188f+t*5+p.x*.038f)+.536f*sinf(h*.46f-t*7+p.x*.043f);
   float g=sinf(h*.047f+.256f*v-p.x*.017f+t*2.21f);
   float calm=1-.77f*span(23.31,27,51.4,53.821);
   float u=(v+.739f*g)*f*(.691f+wet*2.464f)*calm;
   P d=dy*u+dx*(g*.914f*f*calm);
   C c=sample(blur,i+d.x,j+d.y);
   C water=street.get(clamp(p.x,1.f,1374.f),558+h*.36f+v);
   float n=.106f+.047f*g+.027f*v;
   C q=mix(c*C{.884f,.959f,1},water,n);
   float sheen=lor(9*(g-.649f))*lor((h-90)/131)*shimmer*max(0.f,v);
   q=q+moon*(.133f*sheen)+opal*(.674f*lor(h*1.3f)*pulse[Octave]);
   pic[j*W+i]=q;
 }
}
void lastLight(){
 // Three notes from the top deck. A winged pin lands on the umbrella.
 float beat[3]={90,90,90};
 int ix=0;
 for(auto n:notes)if(n.p==Draught&&n.onset>74&&ix<3)beat[ix++]=n.onset;
 float a=move(beat[0],beat[1]),h=move(beat[1],beat[2]),l=move(beat[2],80.19);
 if(a<=0)return;
 P p=tween({432,99},{611,236},a);
 p=tween(p,{530,347},h);
 p=tween(p,{-118,473},l);
 p.y-=53*sinf(a*pi)+74*sinf(l*pi);
 for(int j=0;j<2;j++){
   side=j;flip=j?-1:1;
   float turn=.129f*cosf(4.82f*t);
   float size=a*(.51f+.489f*h);
   if(h>.001f){
      place(canopy,p,184*h,turn,white,{.5,.213f});
      place(grip,p,41*h,turn,white,{.17f,.047f},1.262f);
      for(int i=0;i<5;i++){
         P f=p+spin({(i-2)*32*h,(75+9*sinf(5.7f*t+i))*h},turn);
         stroke(screen(p+spin({(i-2)*32*h,38*h},turn)),screen(f),.628f*z,gold,h*.876f);
         place(doorway[i],f,18*h,.131f*sinf(i+t*6));
         glint(f,h*4,sun,.349f);
      }
   }
   for(int k:{-1,1})place(pin,p,86*size,k*(.871f*sinf(t*14)-.336f),white,{.06,.757f},1,k);
   glint(p,6*size,sun,.71f);
   for(int k=0;k<61;k++){
      float q=fmodf(hash1(k)+t*1.373f,1.f);
      glint(p+P{q*(119+164*l),q*81*(hash1(k+39)-.5f)},2.161f*size,k%2?ice:sun,(1-q)*.771f);
   }
 }
}
void lampRain(){
 // Soft blown highlights and a handful of close defocused raindrops.
 for(int i=0;i<64;i++){
    float seed=hash1(i+281);
    float u=fmodf(.154f*t+seed*9,1.f);
    float x=hash1(i+333)*1336-25-53*u;
    float y=850*u-65;
    float edge=s(.65,1.15,sq((x-640)/640)+sq((y-360)/360));
    float life=sin(pi*u);
    disk(x,y,7+26*seed,i%2?gold:ice,life*edge*(.041f+.08f*note[Film]),.78f);
 }
}
void stormfront(){
 // Shallow rings scatter each reflection at impact; drops do not
 // fall a second time inside the wet image.
 side=0;flip=1;
 float tilt=.121f+.104f*gust+.074f*sinf(t*.449f);
 for(int j=0;j<824;j++){
    float v=hash1(j+1);
    float age=fmodf(hash1(j+48)+t*(.813f+v*.793f),1.f);
    float y=age*817-174;
    float x=hash1(j+45)*1734-179-tilt*y;
    if(y<548){
       P p={x,y};
       float h=(9+19*v)*min(1.f,(548-y)/30);
       stroke(screen(p),screen(p+P{-tilt*h,h}),.231f+v*.463f,ice,.27f*storm*(.517f+v));
    }else if(j%4==0){
       float r=(y-548)*.236f;
       P p={x,553+412*hash1(j+812)};
       P old=p+P{r,0};
       for(int k=1;k<=23;k++){
          float a=k*2*pi/23;
          P q=p+P{r*cosf(a),r*.217f*sinf(a)};
          stroke(screen(old),screen(q),.611f,ice,storm*.417f*s(23,0,r));old=q;
       }
    }
 }
 for(int j=0;j<4;j++){
   float elapsed=b-on[1][j];
   if(elapsed<0||elapsed>4)continue;
   P foot={546+81.f*j,556};
   for(int k=0;k<90;k++){
     float a=hash1(j*452+k),v=hash1(k+87);
     float dt=(elapsed-.471f*v)*.5357143f;
     if(dt<0)continue;
     P p=foot+P{(a-.5f)*dt*406,-dt*(136+114*v)+dt*dt*192};
     glint(p,1.081f+v*1.41f,j%2?sun:ice,.407f*s(1,.36,dt));
   }
 }
}
int main(int argc,char **argv){
 load();
 for(int i=1;i<argc;i++){
   listen(atoi(argv[i]));camera();town();streetscape();lastLight();pool();stormfront();lampRain();finish();
 }
}
