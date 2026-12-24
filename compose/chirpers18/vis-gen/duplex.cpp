// The Glassblower recut for Second tap, Inside Lane v12. A city at the end of a trunk.
// Footprint filters and bloom from The Silvering.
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
 extern Image opening;
 float atCut=b+s(4.907,0,b)/11.25f;
 float lightin=s(0,4.907f,atCut);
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
      C d{float(cv(c.r)),float(cv(c.g)),float(cv(c.b))};
      if(lightin<1){
         P v=spin({(x-640)*1.f,(y-360)*1.f},.036f*atCut);
         float u=1.f/(1+.083f*atCut);
         d=mix(opening.get(640+u*v.x,360+u*v.y),d,lightin);
         if(!lightin)d=opening.at(i);
      }
      out[3*i]=d.r;out[3*i+1]=d.g;out[3*i+2]=d.b;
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


enum Part{Wrist,Light,Intake,Bloom,Iris,Long,Thread,Valve,Under,Step,Knuckle,Paper,Sand,Thumb,Heel};
Image workshop,clouds,opening;
Mip face,ear,tusk,engine,key,cog[2],leg,shoe,cuff[3],horn,tail,platform,medal[4],wing[2],bird,boat,whale,swift;
void load(){
 workshop.read(1376,768);clouds.read(1376,768);
 Image a;a.read(1360,765,4);
 engine.crop(a,37,0,590,546);key.crop(a,644,15,375,293);
 cog[0].crop(a,632,317,178,178);cog[1].crop(a,855,350,134,134);
 a.read(1408,792,4);face.crop(a,41,28,519,542);
 // The tip of the ear dips below the base of the tusk in the atlas.
 Image g=a;
 for(int j=0;j<a.h;j++)for(int i=0;i<a.w;i++){
    float x=i*1024.f/a.w,y=j*1024.f/a.w;
    bool below=y>442+min(47.f,max(0.f,(x-657)*.5f));
    if(x>834&&y>436)below=true;
    (below?a:g).a[(j*a.w+i)*4+3]=0;
 }
 ear.crop(a,562,0,438,490);tusk.crop(g,628,423,323,141);
 a.read(1024,576,4);
 leg.crop(a,74,10,166,309);shoe.crop(a,20,371,270,176);
 cuff[0].crop(a,324,27,166,136);cuff[1].crop(a,516,27,166,136);cuff[2].crop(a,712,27,166,136);
 horn.crop(a,330,217,264,277);tail.crop(a,674,228,291,319);
 a.read(1216,684,4);
 bird.crop(a,30,329,818,227);
 for(int k=0;k<2;k++)wing[k].crop(a,k*506,0,506,315);
 a.read(1216,684,4);platform.crop(a,0,127,1024,236);
 for(int k=0;k<4;k++)medal[k].crop(a,21+256*k,364,194,194);
 boat.init(1536,576);whale.init(1376,768);swift.init(1376,768);
 opening.read(W,H);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
float hit[15],hold[15],walk,warmth,wind,breath,fire,tap,glass,ringing,away,openWing,sway;
P focus,head,body,tip,root,globe,beak,apprentice;
float z,angle,lean,blow,wide,release,reach,draft,thread;
P screen(P p){return P{640,360}+spin(p-focus,angle)*z;}
P skull(float x,float y){return head+spin({(x-295)*.671f,(y-267)*.671f},lean);}
void set(Mip& m,P p,float w,float a=0,C light=white,P pi={.5,.5},float stretch=1,int flip=1,float alpha=1){
 plate(m,screen(p),z*w,a+angle,light,alpha,pi,stretch,flip);
}
void spark(P p,float r,C tint,float power,float halo=1){
 P q=screen(p);disk(q.x,q.y,z*r,tint,power,halo);
}
float wave(float a,float u,float h,float end){return s(a,u,b)*s(end,h,b);}
float point(int part,float u,int note,float def){
 for(auto n:notes)if(n.p==part&&n.pitch==note&&abs(n.onset-u)<.003f)return n.onset;
 return def;
}
float first[2],second[2],third[2],echo[2],lift;
void listen(int k){
 t=k/24.f;b=k/11.25f;
 for(int i=0;i<15;i++){
   hit[i]=drive(i,.066,.227,0);
   hold[i]=drive(i,.139,.56);
 }
 lift=point(Light,32.0225,69,34);
 float flow=point(Valve,31.34,69,lift);
 walk=0;
 for(auto n:notes)if(n.p==Step)walk+=s(n.onset-.278f,n.onset+.8f,b);
 breath=hit[Intake]+.687f*hold[Valve];
 fire=hold[Under]+.728f*hit[Heel];
 wind=hold[Long]*.927f+hold[Bloom]*.351f;
 thread=hold[Thread];
 float nod=0;
 tap=glass=ringing=0;
 for(int j=0;j<2;j++){
   first[j]=point(Thumb,66.30125f+j*16,59,101);
   second[j]=point(Valve,66.67625f+j*16,59,101);
   third[j]=point(Light,j?83.5025f:67.51f,59,101);
   echo[j]=point(Light,j?84.2525f:68.26f,j?64:57,101);
   tap+=wave(first[j]-.1875,first[j]+.09,first[j]+.215f,first[j]+.548f);
   glass+=wave(third[j],third[j]+.108f,third[j]+.317f,third[j]+.63f);
   glass+=wave(echo[j],echo[j]+.208f,echo[j]+.748f,echo[j]+1.21f);
   ringing+=wave(second[j],second[j]+.392f,third[j],third[j]+.817f);
   nod+=wave(first[j]-1.18f,first[j],second[j],third[j]+1.316f);
 }
 warmth=s(flow,lift,b)*s(lift+3,lift+.164,b);
 release=s(lift,lift+7,b);
 away=s(37,44,b);
 openWing=s(37.1,39.41,b);
 wide=s(5.812,13.281,b);
 reach=wave(21,30.4,34,40.84);
 draft=wave(49,56,58.55,64.252);
 float pause=s(61.6,58,b);
 float gait=cosf(pi*walk);
 body={869-76*wide+15*sinf(.499f*t)-21*release+46*draft,
       358+5*gait+4*sinf(b*1.59f)+7*hit[Step]-4*wind};
 sway=.019f*cosf(.79f*t)+.023f*gait*pause;
 lean=.021f+.043f*sinf(t*1.079f)+.037f*hold[Thumb]+.041f*hit[Knuckle]+.217f*nod+.044f*breath-.239f*release+.256f*s(54,62,b);
 head=body+P{-203+17*sinf(t*.69f)-9*draft,-43+23*sinf(.671f*t)-13*wind+27*nod-59*release+58*s(53,63,b)};
 root=skull(108,330);
 tip=root+P{-172+14*cosf(t*1.414f)-27*nod-14*warmth,13+14*sinf(.813f*t)+42*tap+36*nod-31*ringing+31*reach-36*warmth};
 blow=-.04f+.177f*sinf(t*.873f)+.091f*nod-.27f*breath;
 float mouth=109+6*wind+14*warmth;
 globe=tip+spin({0,-mouth*.952f},blow*.517f);
 globe=globe+P{-30*release-97*away,-67*release-91*away};
 beak=globe+P{-48*away,-46*away};
 apprentice=tween(globe,P{576+248*cosf((b-43)*.211f),159+83*sinf((b-43)*.374f)},s(37,43,b));
 apprentice=tween(apprentice,P{639+41*cosf(t),88+18*sinf(4*t)},s(48,54,b));
 apprentice=tween(apprentice,P{-278,-104},s(56,62.4,b));
 P target{605,307};
 target=tween(target,body+P{-44,-8},wave(14.259f,18.29f,19,23));
 target=tween(target,root+P{-37,-39},reach);
 target=tween(target,globe+P{21,13},wave(29.43f,32.4f,36.991f,40.4f));
 target=tween(target,apprentice,wave(36.3f,42,47.33f,54.7f)*.83f);
 target=tween(target,head+P{24,-131},draft);
 float later=s(58.817,64.741,b);
 target=tween(target,P{395+63*cosf(t*.69f),254+39*cosf(t*.936f)},later);
 float home=wave(63,66.17,67.61,71.47)+wave(79.34,81.89,83.6,87.55);
 target=tween(target,P{347,346},home*.917f);
 target=tween(target,P{378,183},wave(68.96,73.72,76.41,80.38)*.83f);
 target=tween(target,P{419,159},s(87.41,95.953,b));
 focus=tween(globe,target,wide);
 z=1.069f+1.12f*wave(14,18.12,19,23)+1.219f*reach+.816f*wave(29.81,32.2,35.9,41.55)+.478f*wave(37,41.491,45.93,51.11)+.958f*draft+.46f*later+.267f*nod;
 z+=.94f*s(88.5,96,b)+.018f*hit[Step];
 z+=6.15f*(1-wide)*s(12.4,0,b);
 angle=.027f*sinf(.7f*t)+.09f*draft-.079f*reach;
}
void shop(){
 float lens=1.074f+(z-1)*.364f;
 P location=tween({640,360},focus,.543f);
 location.x=clamp(location.x,640/lens,1280-640/lens);
 location.y=clamp(location.y,360/lens,720-360/lens);
 float flash=.714f+.121f*fire+.061f*sinf(12*t)+.054f*sinf(39*t);
 float haze=.687f+.139f*hold[Bloom]+.112f*hold[Iris]+.038f*hit[Wrist];
 float morph=wave(6,13,21,30);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    P p=location+spin({(i-640)/lens,(j-360)/lens},-angle*.557f);
    float x=p.x*1.075f,y=p.y*1.0666667f;
    float l=lor((x-1116)/126)*lor((y-388)/209);
    float air=sin((j*.074f+t*11)+.84f*sinf(x*.05f+t))*l;
    C c=workshop.get(x+5*air,y+2*air);
    c=c*(haze+l*flash*.562f)+gold*(l*flash*.301f);
    c=c*(1-.221f*s(574,636,y)*morph);
    pic[j*W+i]=c;
 }
 for(int j=0;j<120;j++){
    float y=fmodf(37*t*(.74f+hash1(j))+hash1(j+54)*632,632.f);
    float x=1116+184*(hash1(j+289)-.5f)+sin(t*1.44f+j)*26;
    P d=spin(P{x/1.075f,(495-y)/1.06667f}-location,angle*.557f)*lens+P{640,360};
    disk(d.x,d.y,1.21f*lens,sun,(1-y/633)*flash*.657,1);
 }
}
void decks(){
 set(platform,{656,565},938,0,warm,{.5,.047});
 for(int i=0;i<12;i++){
   float phase=fmodf(.457f*walk+.513f*i,2*pi);
   if(phase>pi)continue;
   float x=656-427*cosf(phase),q=sinf(phase);
   set(medal[i%4],{x,656},121*q,.132f*walk+i,white,{.5,.5},1);
 }
}
void foot(int j){
 bool back=j<2;
 float phase=walk*pi/2+(j%2?pi:0)+(back?pi*.671f:0);
 float lift=s(60,57,b)*max(0.f,sinf(phase));
 float x=body.x+(j%2?116:-117)+(back?-31:21);
 P hip={x,body.y+49};
 P heel={x+39*cosf(phase)-19,554-lift*39-(back?9:0)};
 float r=atan2f(hip.x-heel.x,heel.y-hip.y);
 C light=back?night*.81f:white;
 set(leg,hip,99,r,light,{.5,.261},hypotf(heel.x-hip.x,heel.y-hip.y)/147);
 set(shoe,heel,127,r*.34f,light,{.5,.925f});
}
void train(){
 float keyangle=.548f*walk+hold[Light]*.312f;
 P pivot=body+spin({98,-151},sway);
 set(key,pivot,154*max(.121f,abs(cosf(keyangle))),sway,white,{.5,.934},1/max(.121f,abs(cosf(keyangle))));
 P base=body+P{171,-11},end=base+P{67+22*sinf(t*2),83+14*cosf(t*2.09f)};
 for(int i=0;i<3;i++){
   P p=base;
   for(int j=1;j<=14;j++){
      float q=j/14.f;
      P a=tween(base,end,q)+P{27*sinf(q*pi)+i*3,0};
      stroke(screen(p),screen(a),3*z,i?gold:abyss,.97f);p=a;
   }
 }
 set(tail,end,69,.22f*cosf(t*1.167f),white,{.5,.231});
 for(int j=0;j<2;j++)foot(j);
 set(engine,body,435,sway,warm*(.811f+.161f*fire),{.499f,.632f});
 for(int j=2;j<4;j++)foot(j);
 for(int j=0;j<2;j++){
   P p=body+spin({j?118.f:-98.f,46},sway);
   set(cog[j],p,104-j*26,walk*(j?.531f:-.418f)+.246f*t,white);
 }
 P oven=body+spin({0,-2},sway);
 spark(oven,33,gold,.168f+.312f*fire+.073f*hit[Step],1.81f);
 spark(oven,8,opal,.613f*hit[Wrist],2.3f);
 P chimney=body+spin({105,-213},sway);
 for(int j=0;j<46;j++){
   float a=fmodf(.441f*t+hash1(j+22),1.f);
   P q=chimney+P{a*(54*sinf(t*1.11f-a*2)+45*(hash1(j)-.5f)),a*(-166-70*hash1(j+3))};
   spark(q,(2+19*a),ice,(1-a)*(.022f+.035f*breath));
 }
}

void expression(){
 // The far ear stays mostly behind the head.
 float lift=.29f*hold[Intake]+.148f*hit[Wrist]+.21f*sinf(t*1.4f);
 P hinge=skull(361,238);
 set(ear,skull(226,219),246,lean-.47f-lift,night,{.137f,.485f},.896);
 set(tusk,skull(154,365),166,lean+.352f,cool,{.858f,.502f});
 set(face,head,519*.671f,lean,white,{254.f/519,239.f/542});
 set(ear,hinge,244,lean-.081f-lift,white,{.137f,.485f},.819f+.093f*hold[Iris]);
 P eye=skull(231,245);
 float lid=0;
 for(auto n:notes)if(n.p==Knuckle||n.p==Paper){
    float dt=b-n.onset;
    lid=max(lid,s(-.124,.087,dt)*s(.58,.12,dt));
 }
 for(int k=-1;k<=1;k+=2){
    P p=eye;
    for(int j=-25;j<=25;j++){
       float r=j/25.f;
       P h=eye+spin({float(j),k*(1-lid)*22*sqrtf(max(0.f,1-r*r))+3*r*r-1},lean);
       if(j>-25)stroke(screen(p),screen(h),2*z,abyss,.892);
       if(lid>0){
          P q=eye+spin({float(j),k*24*sqrtf(max(0.f,1-r*r))+3*r*r-1},lean);
          stroke(screen(h),screen(q),1.06f*z,k==1?C{176,135,87}:C{215,198,163},1);
       }
       p=h;
    }
 }
 spark(eye+P{-8,-10},2.41f,ice,(1-lid)*(.62f+hit[Light]));
 spark(skull(295,501),7,sun,.521f*hold[Thumb],2.163f);
 set(tusk,skull(191,390),183,lean+.291f,warm,{.858f,.502f});
}
P trunk(float u){
 P a=root+P{-51+16*cosf(t*1.61f),123-27*lean};
 P h=tip+spin({0,197-28*hold[Valve]+21*tap},blow);
 float v=1-u;
 return root*(v*v*v)+a*(3*v*v*u)+h*(3*v*u*u)+tip*(u*u*u);
}
void hose(){
 const int n=13;
 for(int i=0;i<n;i++)stroke(screen(trunk(i/float(n))),screen(trunk((i+1)/float(n))),z*(23-11.f*i/n),abyss,1);
 for(int i=0;i<n;i++){
   float u=i/float(n);
   P a=trunk(u),h=trunk((i+1.f)/n);
   float w=69-31*u+3*hold[Valve];
   float length=hypotf(a.x-h.x,a.y-h.y)+17;
   float rot=atan2f(a.x-h.x,h.y-a.y);
   set(cuff[i%3],tween(a,h,.5),w,rot,warm*(.963f+.12f*cosf(13*u-t*3)),{.5,.5},length/(w*.656f));
   spark(tween(a,h,.5),2,opal,1.2f*lor((b-66.26f-.66f*u)*14)+1.2f*lor((b-82.26f-.66f*u)*14));
 }
 set(horn,tip,85,blow,warm,{.5,.082});
 spark(tip,19,sun,.174f+warmth*.904f+glass*.91f+hit[Knuckle]*.482f,1.44f);
 for(int j=0;j<16;j++){
   P a=trunk(j/16.f);
   spark(a,4,j%2?sun:ice,hit[Paper]*.873f*sq(cosf(j+t*5)));
 }
}
void waterglass(P q,float rad,float shine,float city,float op){
 if(rad*z<.65||op<=0)return;
 P at=screen(q);
 float r=rad*z;
 float hot=warmth*.226f+shine*.16f;
 auto& tex=city>0?clouds:workshop;
 float horizon=.266f+.041f*sinf(t*1.62f);
 for(int j=max(0,int(at.y-r-2));j<min(H,int(at.y+r+3));j++)
 for(int i=max(0,int(at.x-r-2));i<min(W,int(at.x+r+3));i++){
    P v=spin({(i-at.x)/r,(j-at.y)/r},-angle);
    float a=v.x,d=v.y;
    float p=a*a+d*d;if(p>1.004f)continue;
    float nx=sqrtf(max(0.f,1-p)),f=1-nx;
    P warp=spin(v*(.748f+.223f*nx),.041f*sinf(t*2));
    C bg=tex.get(688+warp.x*652+61*cosf(t*.57f),384+warp.y*381);
    C reflected=workshop.get(688-658*warp.x,384-378*warp.y);
    float m=s(.59,.99,p);
    C c=mix(bg,reflected,m*.687f);
    if(city>0){
       float blend=s(1.275,6.612f,b);
       float u=(i-640)*.94f+.06f*(i-640)*cosf(.62f*t);
       float w=(j-360)*.99f+.01f*(j-360)*cosf(1.73f*t);
       P h=spin({u,w},.036f*b)*(1/(1+.083f*b));
       c=mix(opening.get(640+h.x,360+h.y),c*.786f,blend);
    }else{
       float y=horizon+.023f*sinf(a*19+t*4)+.009f*sinf(a*39-t*5);
       float dr=s(-.052,.043,d-y);
       C water=mix(C{13,84,118},C{2,24,41},d);
       c=mix(c*(.541f+nx*.31f)+C{21,42,55},water,dr*.813f);
       c=c+ice*((.32f+.154f*hit[Sand])*lor((d-y)*98));
    }
    float sheet=lor((a+.389f-.19f*d)*64)*s(.39f,-.09f,d);
    float flare=lor((p-.739f)*61)*s(.562f,.789f,-.623f*a-.78f*d);
    float rainbow=lor((p-.948f)*81);
    float row=lor((p-.888f)*111);
    float side=s(.288f,.84f,a-d);
    float cap=lor(63*(sq(a+.471f)+sq(d+.573f)));
    C jewel=mix(ice,gold,side);
    c=c*(1-.233f*f)+jewel*(rainbow*.91f+.316f*row+f*.34f)+sun*((.231f+.28f*hit[Wrist])*sheet+hot*(.32f+f));
    c=c+ice*(flare*.734f+cap*.723f+.286f*lor((a+.41f-.08f*d)*77)*s(-.111f,-.377f,d));
    c=c+gold*(s(.6,1,p)*lor((d-.841f)*14)*.822f);
    C& o=pic[j*W+i];
    o=mix(o,c,op*s(1,.993,p));
 }
 spark(q+P{-.484f*rad,-.596f*rad},.047f*rad,ice,op*(.717f+hit[Light]*.612f),1.7f);
 spark(q+P{.731f*rad,.57f*rad},.024f*rad,sun,op*(.724f+hit[Wrist]),1.534f);
}
void fledgling(){
 float r=109+6*wind+14*warmth+12*release;
 float op=s(40.61,37.104,b);
 if(b<41){
   waterglass(globe,r,hold[Light],1,op);
   float flight=s(4.3,14.6,b)*s(33.09,29.68,b);
   P p=globe+P{42*cosf(.978f*t),19*sinf(t*2.37f)}*(1-s(28,32,b));
   set(swift,p,98+34*wind,.163f*cosf(t*1.584f),white,{.5,.5},.8f+.17f*sinf(t*9),-1,flight);
 }
 if(b<29.47)return;
 float alive=wave(29.47,34.665,62.271,63);
 float far=wave(40,44.382,46.8,53.67);
 float size=(138+315*far+114*openWing+65*draft)*alive;
 float yaw=.191f*sinf(3*t)+.161f*cosf(.8f*t)-.217f*far;
 float s1=cosf(t*10.93f+.617f*hit[Wrist]);
 float arc=.87f*openWing;
 float v=arc*(-.38f+.867f*s1)+.24f;
 v=v*(1-.84f*draft)+.52f*draft;
 P hub=apprentice+P{0,11*s1*openWing};
 set(wing[0],hub,size*.59f,yaw+v-.17f,night,{.103,.853},1,1,alive);
 set(bird,hub,size,yaw,white,{.362,.58},1,1,alive);
 set(wing[1],hub,size*.664f,yaw+v+.226f,white,{.11,.853},1,1,alive);
 spark(hub,9.71f*alive,gold,hit[Light]*.626f+.412f,1.7f);
 for(int k=0;k<78;k++){
   float u=hash1(k);float g=fmodf(t*.77f+u,1.f);
   P h=hub+P{g*size*.878f,size*(.041f+g*g*.441f)*(hash1(k+4)-.5f)};
   spark(h,2.158f*(1-g),k%2?ice:sun,(1-g)*alive*(.43f+hit[Sand]));
 }
 for(int k=0;k<96;k++){
   float d=b-37.52f-.74f*hash1(k+11);
   if(d<0||d>6)continue;
   P h=globe+spin({r+d*(16+hash1(k+32)*77),0},k*.738f)+P{0,15*d*d};
   float w=hash1(k+21)*10+3;
   stroke(screen(h),screen(h+spin({0,w},d*4+k)),1.821f*z,k%2?sun:ice,s(5,1,d));
 }
}
P secondWorld(int index,float& radius,float& a){
 float start=first[index],bright=second[index],free=third[index];
 float away=s(free,free+6.104,b);
 float catchup=s(free+6.2f,free+13.1f,b);
 float date=b-free;
 a=wave(start-.263f,start+.164f,free+12.361f,free+16.827f);
 float plump=s(start-.263f,bright+.24f,b);
 radius=(18+plump*45+39*s(free,free+1.416,b)+5*glass+68*catchup)*a;
 if(index==1)radius+=162*s(89.215,96,b);
 P p=tip+P{0,-radius*.964f};
 P close=index?P{414,176}:P{351,187};
 close.x+=39*cosf(date*.989f);
 close.y+=21*sinf(date*.814f);
 p=tween(p,close,away);
 P exit=index?P{423,171}:P{1267,-37};
 return tween(p,exit,catchup);
}
void menagerie(int j){
 float r,a;
 P p=secondWorld(j,r,a);
 if(a<=.002f)return;
 waterglass(p,r,glass,0,a);
 float u=b-third[j];
 // The note now hangs in brass before glass takes it. Inflate a fine
 // spiral of gold along its circumference. Split it on the two attacks.
 float winding=s(second[j],third[j],b);
 float shine=wave(second[j],second[j]+.147f,echo[j]+.74f,echo[j]+1.617f);
 if(shine>.002f){
     float send=s(third[j],echo[j],b);
     float part=s(echo[j],echo[j]+.75f,b);
     float lead=-1.57f+2*pi*winding;
     for(int hand:{-1,1}){
         float turn=lead+hand*pi*(send+.5f*part);
         float end=winding*(1-.79f*part);
         float ray=hand>0?hold[Thumb]:hold[Light];
         auto pos=[&](float x){
             float d=turn-hand*x*pi*end;
             return p+spin({r*(.94f+.113f*send+.124f*x*cosf(4*d+3*t)),0},d);
         };
         P a=pos(0);
         C color=hand>0?sun:ice;
         spark(a,6.5f,color,shine*(.427f+.396f*ray),1.425f);
         for(int i=1;i<=52;i++){
             float x=i/52.f;
             P q=pos(x);
             stroke(screen(a),screen(q),z*(1.32f-x*.8f),color,shine*(1-x));
             if(i%4==0)spark(q,2.5f-x,opal,shine*ray);
             a=q;
         }
     }
 }
 float l=.67f+.33f*s(0,4,u);
 float jump=thread*wave(4.83+16*j+67,75+16*j,78+16*j,80+16*j);
 P mid=p+P{r*.089f*sinf(t*2.54f),r*(.064f+.057f*sinf(3.441f*t)-.25f*jump)};
 if(j==0)set(boat,mid,r*1.733f,.096f*cosf(t*1.981f),white*l,{.5,.5},1,1,a);
 else {
   // Flex only the tail, leaving the roofline still.
   P centre=screen(mid);
   float pitch=.117f*cosf(t*2.129f)-.217f*jump+angle;
   float w=r*1.912f*z;
   if(w>2){
      auto& img=whale.level(w);
      float c=cosf(pitch)/w,d=sinf(pitch)/w;
      for(int y=max(0,int(centre.y-w*.63f));y<min(H,int(centre.y+w*.63f));y++)
      for(int x=max(0,int(centre.x-w*.59f));x<min(W,int(centre.x+w*.59f));x++){
         float h=x-centre.x,v=y-centre.y;
         float u=.5f-h*c-v*d;
         if(u<=0||u>=1)continue;
         float g=.474f+(v*c-h*d)*1.7916f;
         g+=.161f*s(.564,0,u)*sinf(t*3.467f+u*5);
         g+=.04f*s(.671,.831,g)*sinf(t*5.42f);
         if(g<=0||g>=1)continue;
         float opacity;C col=img.get(u*img.w,g*img.h,&opacity);
         C& under=pic[y*W+x];
         under=mix(under,col*l,a*opacity);
      }
   }
 }
 float strength=hold[Thread]+hold[Light]*.32f;
 for(int k=0;k<95;k++){
    float theta=1.931f+.0115f*k+.237f*sinf(t*1.61f);
    spark(p+spin({r*.901f,0},theta),.011f*r,ice,.108f*a*strength);
 }
 for(int k=0;k<31;k++){
   float q=fmodf(t*.571f+hash1(k*3),1.f);
   float x=hash1(k+312)*1.46f-.73f;
   float y=.418f+.461f*(1-q)-.29f*x*x;
   spark(p+P{x*r,y*r},.016f*r*(1-.818f*q),ice,a*(.316f+.392f*hold[Sand]));
 }
 for(int k=0;k<19;k++){
   P d=p+spin({r*.951f,0},k*.574f+t*.947f);
   spark(d,r*.017f,k%2?ice:sun,a*(.083f+glass+hit[Light]));
 }
 if(u<11.33f&&u>0){
   float taut=s(0,2.4f,u)*s(11.33f,9.2f,u);
   P old=tip;
   for(int k=1;k<=56;k++){
      float v=k/56.f;
      P q=tween(tip,p+P{0,r},v)+P{17*sinf(v*12+t*3),45*sinf(pi*v)}*(1-.8f*thread)*sinf(pi*v);
      stroke(screen(old),screen(q),1.11f*z,gold,taut*(.427f+.45f*thread));
      if(k%6==0)spark(q,2.31f,opal,taut*(.384f+thread));
      old=q;
   }
 }
}
void knocker(){
    // Two extra passes on the way round to the second B.
    for(int k=0;k<2;k++){
        float u=point(Thumb,k?81.5025f:80.01f,k?60:59,111);
        float g=point(Light,k?81.8775f:80.76f,k?60:59,111);
        float w=wave(u,u+.104f,g+.221f,g+.662f);
        if(w<.004f)continue;
        P a=skull(269,472),c=tip+P{0,-21};
        float v=s(u,g,b);
        P p=tween(a,c,v)+P{0,-99*sinf(v*pi)};
        spark(p,8,sun,w,1.92f);
        spark(c,13,ice,w*v,1.724f);
        for(int i=1;i<=16;i++){
            float r=sat(v-i*.009f);
            spark(tween(a,c,r)+P{0,-99*sinf(r*pi)},3.43f,opal,(1-i/16.f)*w*.5f);
        }
    }
}
void embers(){
 for(auto n:notes)if(n.p==Knuckle||n.p==Heel||n.p==Paper){
   float age=(b-n.onset)*.46875f;
   if(age<0||age>2)continue;
   int total=n.p==Paper?63:23;
   for(int j=0;j<total;j++){
     float f=hash1(n.onset*j+39);
     P p=tip+P{(f-.5f)*218*age,-age*(158+113*hash1(j+14))+76*age*age};
     spark(p,1.931f,n.p==Knuckle?ice:gold,n.vel*s(1.8,.01,age)*s(0,.051,age));
   }
 }
}
void picture(int k){
 listen(k);
 shop();decks();train();expression();hose();knocker();embers();fledgling();
 menagerie(0);menagerie(1);
 finish();
}
int main(int argc,char**argv){
 load();
 for(int k=1;k<argc;k++)picture(atoi(argv[k]));
}
