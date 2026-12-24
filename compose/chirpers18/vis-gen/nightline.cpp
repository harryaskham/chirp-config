// The Night Exchange. Inside Lane v12d2 after the second bubble.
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
extern Image opening;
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
      C d{float(cv(c.r)),float(cv(c.g)),float(cv(c.b))};

      if(b<9){
         float u=(b+1/11.25f);
         float w=s(0,9,u);
         float grow=expf(2.23f*s(0,8.854f,u));
         P p=spin({(x-640)/grow,(y-360)/grow},.082f*sinf(pi*w));
         C a=opening.get(max(0.f,640-104*w+p.x),max(0.f,360-81*w+p.y));
         float flicker=s(0,1.28f,u);
         a=a+C{2.23,3.1,4.2}*(sinf(.875f*b+.129f)*flicker);
         float r=hypotf((x-640)/.691f,y-360);
         float reveal=s(64,-68,r-1474*s(5.19,8.29f,u)+107);
         float scatter=s(3.26,6.76,u)*s(8.39,6.31,u);
         C l=opal*(scatter*.67f*lor(r/746));
         d=mix(a,d,reveal)+l;d.r=max(d.r,0.f);d.g=max(d.g,0.f);d.b=max(d.b,0.f);
         d.r=min(d.r,255.f);d.g=min(d.g,255.f);d.b=min(d.b,255.f);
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
 Image& level(float w){int k=0;while(k<5&&min(arr[k+1].w,arr[k+1].h)>1&&arr[k].w>1.77f*w)k++;return arr[k];}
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

Image opening,desk,sky,street;
Mip deskbase,foot[2],tea,stack,pen[2],poles,relay[2],porcelain;
Mip head,eye,brow,coat,upper,lower,feather[3],panel,pin[4],switcher[4],button[4],dial,needle;
Mip cabin,door,gear[2],trolley,earphone,bird,wings[2],toy,bus,tyre,bay,stop,passenger;
void load(){
    opening.read(W,H);
    desk.read(1376,768);sky.read(1584,672);
    Image a;
    a.read(1472,828,4);
    head.crop(a,14,0,684,524);eye.crop(a,735,28,256,256);
    brow.crop(a,719,337,285,151);
    a.read(1408,792,4);
    coat.crop(a,18,29,486,526);
    upper.crop(a,514,17,465,201);
    lower.crop(a,514,239,465,200);
    for(int i=0;i<3;i++)feather[i].crop(a,532+i*116,450,109,115);
    panel.init(1536,864);
    a.read(1344,756,4);
    for(int j=0;j<4;j++){
       pin[j].crop(a,54+122*j,11,60,237);
       button[j].crop(a,36+122*j,261,96,96);
       switcher[j].crop(a,51+122*j,389,66,158);
    }
    dial.crop(a,526,32,466,466);
    needle.crop(a,723,501,232,61);
    a.read(1464,823,4);
    cabin.crop(a,11,5,366,561);
    door.crop(a,377,101,270,407);
    for(int j=0;j<2;j++)gear[j].crop(a,654+j*178,17,177,176);
    trolley.crop(a,664,191,322,163);
    earphone.crop(a,651,373,351,166);
    a.read(1216,684,4);bird.crop(a,30,329,818,227);
    for(int j=0;j<2;j++)wings[j].crop(a,506*j,0,506,315);
    toy.init(704,396);bus.init(1584,891);
    a.read(1216,684,4);
    tyre.crop(a,52,304,248,248);
    a.read(1408,792,4);
    bay.crop(a,32,12,811,552);stop.crop(a,837,18,161,550);
    street.read(1376,768);passenger.init(848,1264);
    a.read(1376,774,4);
    deskbase.crop(a,0,0,1024,176);
    for(int i=0;i<2;i++){
        foot[i].crop(a,30+i*230,178,184,185);
        pen[i].crop(a,522,444+47*i,470,54);
    }
    tea.crop(a,510,206,408,211);stack.crop(a,18,430,465,124);
    a.read(1280,720,4);
    poles.crop(a,8,0,446,576);
    for(int i=0;i<2;i++)relay[i].crop(a,474+273*i,18,268,274);
    porcelain.crop(a,499,293,176,277);
    Note n;
    while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
const C red{251,56,26},teal{37,228,214},ink{18,13,24},glass{91,172,251};
float note[15],hit[15],z,pan,swing,flutter,ring,coil,air,power;
P view;
float move(float a,float d){return s(a,d,b);}
float zone(float a,float q,float c,float d){return move(a,q)*(1-move(c,d));}
P screen(P p){return P{640,360}+spin(p-view,pan)*z;}
P at(P p,float w,float x,float y){return p+spin({x,y},w);}
void halo(P p,float r,C c,float a,float h=.88f){
    P q=screen(p);disk(q.x,q.y,r*z,c,a,h);
}
void put(Mip& m,P p,float w,float a=0,C c=white,P pt={.5,.5},float opacity=1,int flip=1,float h=1){
    plate(m,screen(p),w*z,a+pan,c,opacity,pt,h,flip);
}
void line(P a,P d,float w,C c,float m=1){stroke(screen(a),screen(d),w*z,c,m);}
float mark(int voice,int pitch,float near){
    for(auto n:notes)if(n.p==voice&&n.pitch==pitch&&abs(n.onset-near)<.001)return n.onset;
    return 301;
}
void listen(int f){
    t=f/24.f;b=f/11.25f;
    for(int k=0;k<15;k++){note[k]=drive(k,.087,.48);hit[k]=drive(k,.057,.283,0);}
    swing=0;coil=0;
    for(auto n:notes)if(b>=n.onset){
        float a=b-n.onset;
        if(n.p==Wrist)swing+=.021f*(n.pitch-67)*s(0,.344f,a)*s(3.7,.21,a);
        if(n.p==Step||n.p==Thumb)coil+=n.vel*s(0,.418,a);
    }
    air=note[Intake]+.461f*note[Valve];
    flutter=.493f*hit[Paper]+.43f*hit[Sand];
    ring=.7f*hit[Knuckle]+.637f*hit[Heel]+.484f*hit[Step];
    power=note[Under]*.25f+note[Long]*.556f+note[Bloom]*.17f;
}
void table(){
    float scale=1.09f+.34f*(z-1);
    C tone=C{.811,.84,.971}+C{.194,.141,.071}*power;
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
        float x=687+(i-640)/scale+(view.x-640)*.043f;
        float y=380+(j-360)/scale+(view.y-360)*.119f;
        pic[j*W+i]=desk.get(x,y)*tone;
    }
}
P socket(int col,int row){return P{501,163}+P{162.f+98*col,152.f+83*row}*.71875f;}
P outlet(int col){return socket(col,3)+P{0,54};}
float height(float t){return 27*sin(pi*t);}
P arcwire(P a,P e,float u,float bow,float phase){
   float g=sin(pi*u);
   return tween(a,e,u)+P{19*g*sinf(6*u+t+phase),bow*g*(1+.081f*sinf(9*u+t+phase))};
}
void flex(P a,P e,C c,float sag,float phase,float rush,float light,float r=4){
   P p=a;
   for(int k=1;k<=84;k++){
      float u=k/84.f;
      P q=arcwire(a,e,u,sag,phase);
      line(p,q,r+1.14f,ink);
      line(p,q,r,c,.91);
      line(p-P{0,r*.421f},q-P{0,r*.421f},.628f,k%3?gold:ice,.669f);
      if(k%5==0)halo(q,1.61f,opal,.521f*light);
      p=q;
   }
   if(light>.001)halo(arcwire(a,e,rush,sag,phase),r*1.18f,ice,light,2.4);
}
struct Owl{P pos,face;float look,scale;};
Owl call(){
    float nod=note[Thumb]*12+8*ring+11*note[Light];
    float lift=zone(46.181,49,56,61);
    float bent=sinf(.624f*t)*.041f+.135f*zone(16,21,24,29)-.201f*zone(39,43,46,47)+.262f*lift+.71f*swing;
    float hop=zone(63,69,83,86);
    P p={282+24*cosf(t*.36f)+101*hop,448+9*cosf(1.651f*t)};
    return {p,p+P{27+21*sinf(t*.61f)+28*air,-211+nod-38*lift+21*hit[Step]},bent,.657f};
}
void owl(Owl m){
    put(deskbase,{m.pos.x,653},472,0,white);
    for(int i:{0,1})put(foot[i],{m.pos.x+(i-.5f)*146,599+5*hit[i?Heel:Step]},92);
    put(coat,m.pos-P{0,39},333,.02f*sin(t),white);
    float eyelid=1-.883f*powf(.5+.5*cosf(1.861f*t+.572f+.41f*sinf(1.082f*t)),71);
    float size=m.scale;
    P h=m.face;
    put(head,h,684*size,m.look,white,{.5,259.f/524});
    float curiosity=.58f*move(11,14)+.34f*note[Wrist]-.67f*zone(31,34,39,43);
    for(int k:{-1,1}){
        P root=at(h,m.look,113*k*size,0);
        P p=root+spin({(11*curiosity+6*sinf(.98f*t))*size,(6+5*note[Light]-7*air)*size},m.look);
        float r=(143+15*note[Iris]+5*hit[Knuckle])*size;
        put(eye,p,r,m.look+.11f*sin(t),white,{.5,.5},1,1,eyelid);
        put(brow,root,202*size,m.look-k*(.09f+.312f*hit[Wrist]),white,{.5f,.881f},1,1,.22f+.797f*eyelid);
        halo(p+P{9,18},4.69f,teal,eyelid*note[Light],2.39f);
        halo(at(h,m.look,279*k*size,6),4.16f,ice,note[Intake]+note[Valve],1.351f);
    }
    halo(at(h,m.look,119*size,165*size),7.31f,sun,note[Thumb]*.74f+ring,1.677f);
}
void arm(P start,P end,int sign,float grip){
    P v=end-start;float d=hypotf(v.x,v.y);
    P bend=spin(v*(1/max(d,1.f)),pi*.5f*sign);
    P mid=tween(start,end,.5f)+bend*(44+144*s(602,119,d));
    auto limb=[&](P a,P e,Mip& m){
        float w=hypotf(e.x-a.x,e.y-a.y)*465/311;
        float r=atan2f(e.y-a.y,e.x-a.x);
        put(m,a,w,r,white,{82.f/465,.482f},1,1,121/max(w,1.f)*1.57f);
    };
    limb(start,mid,upper);limb(mid,end,lower);
    for(int i=-1;i<2;i++){
        float a=-.741f+i*(.526f-.272f*grip);
        put(feather[i+1],end,48,a,white,{.22f,.133f});
    }
}
void board(){
    put(panel,{501,163},736,0,white,{0,0});
    for(int i=0;i<8;i++){
       for(int j=0;j<4;j++){
           P p=socket(i,j);
           int part=(i+4*j)%15;
           float u=note[part];
           halo(p+P{0,-23.74f},4.44f,j%2?teal:sun,u*1.63f,1.761f);
           halo(p,9.93f,j%2?gold:ice,u*.336f);
       }
       P p=outlet(i);
       put(switcher[i%4],p,22,.21f*sin(i+t)+.63f*hit[(i+6)%15],white,{.5,.154});
    }
    for(int k=0;k<4;k++){
        P p=P{501,163}+P{325.f+125*k,52}*.71875f;
        halo(p,14,opal,hit[k==0?Knuckle:k==1?Paper:k==2?Step:Heel]*.85f);
    }
}
struct Transfer{int from,to,pitch;float date;};
vector<Transfer> calls;
void registerCalls(){
    for(auto n:notes)for(auto m:notes)if(n.p!=m.p&&n.pitch==m.pitch&&abs(n.onset+n.hold-m.onset)<.000046f)
        calls.push_back({n.p,m.p,m.pitch,m.onset});
}
int channel(int k){
    switch(k){case Intake:return 0; case Wrist:return 1;case Thumb:return 2;case Light:return 3;
    case Valve:return 4;case Iris:return 5;case Knuckle:return 6;default:return 7;}
}
int level(int k){return k==59||k==71?1:k==60||k==72?0:k==64||k==76?2:3;}
P jack(int part,int n){return socket(channel(part),level(n));}
void boardwork(Owl m){
    // Light remains in the jack for the length of the note.
    for(auto v:calls){
        float u=b-v.date;
        if(u<-.921f||u>2.78f)continue;
        P a=jack(v.from,v.pitch),d=jack(v.to,v.pitch);
        C c=v.pitch==59||v.pitch==71?teal:v.pitch==64||v.pitch==76?red:opal;
        float w=s(-.766f,-.25f,u)*(1-s(.37,2.74,u));
        float at=s(-.49f,.266f,u);
        for(int i=0;i<12;i++){
            float q=sat(at-i*.023f);
            halo(tween(a,d,q)+P{0,-32*sinf(pi*q)},4.86f-i*.314f,c,w*.764f);
        }
        halo(a,7,c,(1-at)*w,2);
        halo(d,9,c,w*at,1.636f);
    }
    for(int j:{7,5,3,1}){
        P target=socket(7-(j+1)%5,j%3);
        P old=outlet(j);
        flex(old,target,j%4==3?C{149,57,24}:C{16,77,79},77+9*j,j,fmodf(t*.713f+j*.42f,1.f),note[j],3);
        put(button[j%4],target,32);
    }
    float act=zone(12,16,85,91);
    P handA=m.pos+P{110,54};
    P end=socket(0,0);
    float grip=0;
    for(auto n:notes)if(n.p==Intake||n.p==Thumb){
        float u=b-n.onset;
        if(u< -1.14f||u>2.67f)continue;
        float k=s(-1.11f,-.069f,u)*s(2.23f,.577f,u);
        end=tween(end,jack(n.p,n.pitch),k);grip=max(grip,k);
    }
    end=tween(P{517,358},end,act);
    P touch=end+P{-43*(1-grip),39+20*(1-grip)};
    P p=outlet(0);
    flex(p,touch+P{-3,41},C{178,44,21},107,.1f,fmodf(t,1.f),.791f*note[Thumb]+.41f*note[Intake],5);
    arm(handA,touch-P{27,9},1,grip);
    put(pin[0],touch,31,.257f*(1-grip),white,{.5,.38});
    halo(end,5.41f,sun,grip*note[Thumb],2.231);
    P left=m.pos+P{-115,44};
    P hand=m.pos+P{-123+19*cosf(t*.724f),-27-117*zone(17,21,26,31)-42*hit[Step]};
    arm(left,hand,-1,hit[Wrist]);
    put(earphone,hand,173,1.149f+.298f*sinf(t*.786f),white,{.521f,.347f});
    flex(hand+P{-16,77},P{101,739},C{38,31,29},63,2,fmodf(t*.836f,1.f),note[Intake]+.53f*hit[Valve],3);
}
void camera(Owl m){
    float study=zone(-8,-1,16,23),knock=zone(28,33,40,48),thread=zone(47,53,57,62);
    float hand=zone(61,66,72,77),close=zone(75,79,86,91);
    view=tween({622+31*cosf(.41f*t),341+14*sinf(.36f*t)},m.face,study);
    view=tween(view,{611,381},knock);
    view=tween(view,m.face,thread);
    view=tween(view,{836,384},hand);
    view=tween(view,{788,326},close);
    z=1.011f+1.862f*study+.855f*knock+2.11f*thread+1.36f*hand+1.57f*close;
    pan=.031f*sinf(.623f*t)-.011f;
}

void swift(P p,float span,float pitch,float beat,int sign,float light){
    float v=.811f*sinf(beat)+.123f*flutter;
    put(wings[0],p,span*.59f,pitch+sign*(v-.17f),night*light,{.103,.853},1,sign);
    put(bird,p,span,pitch,white*light,{.362,.58},1,sign);
    put(wings[1],p,span*.664f,pitch+sign*(v+.226f),white*light,{.11,.853},1,sign);
}
void sundries(){
    put(stack,{894,649},311,-.023);
    put(pen[0],{917,677},214,-.081f-.047f*ring);
    put(pen[1],{1013,673},246,.041f);
    put(tea,{1124,594},214,-.018f);
    for(int i=0;i<25;i++){
        float f=i/25.f;
        P p={1118+18*sinf(11*f-2*t)+f*23,555-117*f-36*air*f};
        halo(p,6+16*f,ice,.033f*(1-f),.211f);
    }
    for(int i=0;i<32;i++){
        float x=1431*hash1(i+13.6f);
        halo({x+21*sin(.31f*t+i),673-fmodf(43.6f*i+11*t,631.f)},1+1.72f*hash1(i*3),opal,.373f+.63f*flutter,1.43);
    }
}

float crank(){
    float angle=0;
    for(auto n:notes)if(n.p==Knuckle||n.p==Thread||n.p==Valve){
        float u=b-n.onset;
        angle+=(n.p==Knuckle?1.171f:n.p==Thread?.876f:.556f)*(s(0,.79,u)-s(.83,2.1f,u));
    }
    return angle;
}
void rotary(){
    float found=zone(26.193,30,42.161,46.562),rise=move(87.251f,92.061f);
    float u=found+rise;
    if(u<.0007)return;
    P focus={641+69*cosf(.717f*t),371+17*sinf(.781f*t)};
    P p=tween({1228,1037},focus,u);
    float w=581*u+107*note[Thread]*rise+18213*move(97.361,106.863);
    float ang=(crank()-.234f)*(1-move(96.82f,98.211f));
    float take=move(96.433f,102);
    p=tween(p,P{640,360}-spin({137*w/466,0},.87f+ang+4*5.238f/10),take);
    plate(dial,p,w,ang,white);
    // Look through the finger holes into ten different parts of town.
    for(int j=0;j<10;j++){
        float a=.87f+ang+j*5.238f/10;
        P v=p+spin({137*w/466,0},a);
        float r=22.13*w/466;
        if(v.x+r<0||v.x-r>W||v.y+r<0||v.y-r>H)continue;
        for(int y=max(0,int(v.y-r));y<min(H,int(v.y+r)+1);y++)
        for(int x=max(0,int(v.x-r));x<min(W,int(v.x+r)+1);x++){
            float tx=(x-v.x)/r,ty=(y-v.y)/r;
            float m=s(1,.868f,tx*tx+ty*ty);
            if(!m)continue;
            float a=min(1.f,r/423);
            C c=sky.get((130+137*j)*(1-a)+a*(585+21*sinf((b-105.341f)*.754f))+(x-v.x)*(1.67f-a),(y-v.y)*(1.67f-a)+342);
            pic[y*W+x]=mix(pic[y*W+x],c,m);
        }
        disk(v.x,v.y,r*.859f,j%2?ice:opal,.44f*u*hit[(j+5)%15]*(1-take));
    }
    if(w>88&&take<1){
       P root=p+P{w*.3125f,0};
       float psi=ang+.7f*note[Thumb];
       plate(needle,root,w*.437f,psi+pi,white,.81f*(1-take),{.136f,.5f});
       disk(p.x,p.y,w*.059f,ice,.733f*note[Knuckle]*u*(1-take),1.39f);
       plate(toy,p,w*(.206f+.04f*note[Light]),-.107f*sin(t),white,(1-take)*u);
    }
}

void room(){
    Owl m=call();camera(m);table();board();owl(m);boardwork(m);sundries();
    for(auto n:notes)if(n.p==Thread&&n.onset<90){
        float dt=b-n.onset;
        if(dt<-.2f||dt>n.hold+.68f)continue;
        float a=sat(dt/n.hold);
        int sign=n.pitch==81?1:-1;
        P p={640-sign*(a-.5f)*1851,394+137*cosf(5.17f*a+sign)};
        P pos=tween({640,360},p,1/z);
        swift(pos,323/z,-.16f*cosf(dt),5.67f*dt,sign,.941f);
        halo(pos,14/z,gold,note[Thread]*.9f,2.781);
    }
   rotary();
}
float travel(){return move(105,158);}
float wire(float x){
    return 107+36*sinf(.00461f*x+6*travel())+16*sinf(.211f*t)-31*move(145,152);
}
float seatX(){return -392+948*move(105,111)+324*move(114,126)-571*move(129,145)+512*move(148,159);}
void city(){
    float u=travel(),start=move(105.341f,111);
    float k=1.49254f-.401f*start+.27f*zone(112,122,134,142);
    float mid=585+328*u+21*sinf((b-105.341f)*.754f);
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        P p=spin({(x-640)/k,(y-360)/k},.033f*sinf(.55f*t)*start);
        C c=sky.get(mid+p.x,342+p.y);
        float lens=.13f*sq((y-340)/360.f);
        pic[y*W+x]=c*(1+start*(-.143f+.081f*power+.139f*note[Thread]-lens));
    }
    float zoom=zone(111,116,121,125)+zone(129,135,139,144);
    float roll=move(155.4125f,161.612f)*1092;
    view={640+(seatX()-640)*zoom,360+roll};z=1+.482f*zoom;pan=.027f*sinf(t*.676f)*start;
    for(int i=0;i<7;i++){
        float x=fmodf(1528+i*563.f-(b-104)*15,1528.f)-131;
        float y=122+fmodf(127*i,416);
        swift({x,y+44*sinf(t*.915f+i)},(87+29*sinf(i+.61f*t))*start,.04f*cosf(.8f*t+i),8.836f*t+i,1,.551f);
    }
    float down=-236*(1-start);
    for(int j=0;j<7;j++){
        float x=1531+521*j-69*(b-104);
        float y=wire(x);
        line({x,y+193+down},{x,y+2317+down},16,ink);
        line({x-4,y+193+down},{x-4,y+2317+down},4,C{57,76,73});
        line({x-11,y+193+down},{x-11,y+2317+down},1,opal,.68f);
        put(poles,{x,y+131+down},271,0,night);
    }
    for(int i=0;i<2;i++){
        for(int x=-130;x<1441;x+=15){
            float h=i*18-14.f+down;
            line({float(x),wire(x)+h},{x+15.f,wire(x+15)+h},3.63f,ink);
            line({float(x),wire(x)+h-1},{x+15.f,wire(x+15)+h-1},.811f,opal);
        }
        for(int j=0;j<58;j++){
            float x=fmodf(23*j+2187-(b-104)*31,1455)-81;
            halo({x,wire(x)+i*18-15+down},1.741f,sun,.431f+note[Wrist],1.377f);
        }
    }
}
void carriage(P hook,float angle,float scale,float opening,float person,float bright){
    auto pos=[&](float x,float y){return hook+spin({x*scale,y*scale},angle);};
    put(trolley,pos(0,20),322*scale,angle,white,{.5,.202});
    for(int j=0;j<2;j++){
        line(pos(j?101:-101,34),pos(j?100:-100,-25),12*scale,ink);
        line(pos(j?101:-101,34),pos(j?100:-100,-25),4*scale,sun);
        P c=pos(j?100:-100,-25);
        put(gear[j],c,126*scale,angle-1.81f*t-.38f*coil);
        halo(c,9*scale,j?ice:sun,note[j?Light:Thumb],1.184f);
    }
    for(int j:{-1,1}){
        line(pos(118*j,90),pos(90*j,173),7*scale,ink);
        line(pos(118*j,90),pos(90*j,173),2.33f*scale,sun);
    }
    line(pos(-120,107),pos(-120,159),5*scale,ink);
    line(pos(120,107),pos(120,159),5*scale,ink);
    put(cabin,pos(0,111),366*scale,angle,white,{.5,0});
    P foot=pos(0,595);
    float flag=opening*person;
    if(flag>.03){
        P prev=pos(-52,332);
        for(int i=0;i<55;i++){
            float u=(i+1)/55.f;
            P v=pos(-52-307*flag*u,332+51*flag*u+u*(28+39*air)*sinf(10*u+4*t));
            line(prev,v,(11-5*u)*scale,C{99,9,29},flag);
            line(prev,v,(6-3*u)*scale,C{235,17,36},flag*.84f);
            line(prev-P{0,scale*4},v-P{0,scale*4},scale*1.3f,sun,flag*.72f);
            prev=v;
        }
    }
    if(person>.001f)put(passenger,foot,258*scale,angle,white,{.528f,.964f},person);
    float width=270*scale*(1-.893f*opening);
    put(door,pos(-135,211),width,angle,white,{0,0},1,1,270*scale/width);
    for(int j:{-1,1})halo(pos(92*j,182),17*scale,sun,bright+.37f*note[Valve],1.64f);
    halo(pos(0,182),22*scale,ice,note[Light]+note[Iris]+ring,1.367f);
}
void lineRide(){
    float d=move(155.4125f,161.612f);
    float h=seatX(),k=.729f+.051f*note[Long]-.128f*move(141,147);
    float a=(.083f*sinf(1.622f*t)+.116f*hit[Step]-.117f*note[Thumb])*(1-d);
    P p={h,wire(h)+12-236*(1-move(105,111))};
    float near=zone(116,119,136,140)+move(155.4125f,160.0225f);
    p.y+=d*1139;
    carriage(p,a,k,near,1,.231f);
    for(int i=0;i<5;i++){
        float x=1710-(b-108-i*12.17f)*277;
        if(x< -830||x>2120)continue;
        line({x,542},{x,2203},31,ink);
        line({x-11,542},{x-11,2203},4,C{105,85,56});
        put(poles,{x,491},527,.041f,C{.649,.616,.728});
        put(relay[i%2],{x,435},123,-t*.937f,white);
        put(porcelain,{x+152,391},87,0,white);
        halo({x,435},17,gold,note[Knuckle]+.56f*hit[Valve],1.41f);
    }
}
void convoy(){
    for(int j:{1,0}){
        float x=-1591+34.f*(b-104)+j*821;
        float y=434+84*sinf(t*.82f+2*j);
        put(toy,{x,y},251-63*j,.157f*cosf(.816f*t+j),C{.871,.857,.961});
        halo({x+99-25*j,y+36},13,gold,.629f+hit[Light],1.59f);
    }
}
void messages(){
    for(auto n:notes)if(n.p==Knuckle&&b>=n.onset&&b<n.onset+5){
        // One falling pearl per tap; the last leaves a red wake.
        float u=sat((b-n.onset)/5);
        for(int i=0;i<15;i++){
            float v=max(0.f,u-.009f*i);
            P p={seatX()+52+611*v,wire(seatX())+23+537*v*v};
            halo(p,8.37f-i*.469f,n.onset>138?red:ice,(1-v)*(.95f-i*.047f),2.17f);
        }
    }
}
void rainbank(){
    float u=move(157.4125f,161);
    if(!u)return;
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
        float h=932+54*sinf(.011f*i+2*t)+19*sinf(.031f*i+t)-1282*u;
        float v=s(h+242,h-80,j);
        C c=C{249,193,136}*(.709f+.163f*sinf(i*.006f+t)+.15f*note[Thread]);
        int k=j*W+i;
        pic[k]=mix(pic[k],c,(1-v)*s(0,.39,u));
    }
}
void outside(){city();convoy();messages();lineRide();rainbank();}
void streetlights(){
    // Same light, a different octave. The one in the exchange runs
    // along the kerb as the one on the wire comes down to the stop.
    float valve=mark(Light,69,160.0225f);
    float a3=mark(Thumb,57,160.0225f);
    float back=mark(Valve,69,160.7725f);
    float land=move(valve,166),arrive=move(171.3125f,184),toward=move(185.5375f,208);
    P focus={650+178*land-297*arrive,353+13*land};
    view=tween(focus,{707,288},toward);z=1+.23f*land+.961f*toward;
    pan=.021f*sinf(.333f*t)*(1-toward);
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        P p=spin({(x-640)/z,(y-360)/z},-pan)+view;
        pic[y*W+x]=street.get(50+.97f*p.x,41+p.y*.921f)*C{.809,.887,1};
    }
    put(bay,{312,403},498);
    put(stop,{635,395},102);
    halo({635,277},18,sun,.23f+note[Light],1.97f);
    P hook={820,-545+710*land};
    float leave=move(171.515f,179);
    float d=move(168.0225f,175.51f);
    hook.y-=811*leave;
    carriage(hook,.04f*sinf(.847f*t)*(1-land),.67f,1-d,b<167?1:0,.29f);
    P stand=tween({820,564},{541,564},move(167,171.51f));
    float raise=move(177.5025f,184.341f);
    stand.y-=5.67f*abs(sinf(3.94f*(b-167)))*zone(167,167.3f,171,171.51f);
    put(passenger,stand,172,-.051f*sinf(8*t)*d,white,{.53,.962},(b>=167?1.f:0.f)*(1-raise));
    for(int i=0;i<2;i++){
        float u=s(i?a3:valve,back,b);
        float w=zone(160,160.031f,back,back+2);
        P p=tween(i?P{822,83}:P{812,568},i?P{635,257}:P{635,564},u);
        halo(p,13,i?ice:sun,w,2.41f);
    }
    float xx=1841-1174*arrive-624*move(192,207.83f);
    float yy=357+2.1f*note[Step];
    auto seat=[&](float x,float y){return P{xx+(x-512)*.83f,yy+(y-288)*.83f};};
    put(bus,{xx,yy},.83f*1024);
    for(int j:{194,737})put(tyre,seat(j,452),118,-xx/69.f);
    for(int i=0;i<10;i++){
        halo(seat(96+92*i,128),26,opal,.063f+.139f*hit[Wrist]);
        halo(seat(61+92*i,96),1.57f,sun,.57f+.76f*note[Light]);
    }
    halo(seat(52,373),22,ice,.63f+note[Light],2.16f);
    halo(seat(52,373),66,gold,.19f);
    float dew=move(162,169);
    int floor=roundf(screen({639,569}).y);
    if(floor<H&&floor>H/2){
        for(int j=floor;j<H;j++){
            int dep=j-floor;
            float w=s(161,0,dep)*.591f;
            for(int i=0;i<W;i++){
                float flow=(2.48f+.091f*dep)*sinf(j*.41f+4.861f*t+.03f*i);
                int x=clamp(int(i+flow),0,W-1);
                int y=clamp(floor-dep-1,0,H-1);
                pic[j*W+i]=mix(pic[j*W+i],pic[y*W+x]*night,w);
            }
        }
    }
    for(int i=0;i<337;i++){
        float k=hash1(i*17.f);
        float x=fmodf(2531*k+8*t,1330)-20;
        float y=fmodf(810*hash1(i+43.571f)+t*(492+112*k),790)-37;
        stroke({x,y},{x+2,y+8+9*k},.29f+.38f*k,ice,dew*(.117f+.071f*hit[Sand]));
    }
    P high=seat(96+5*92,142);
    float wave=move(181,185.5375f);
    if(wave>0){
        P point=screen(high);
        // Hold the passenger behind the old sash.
        int y0=clamp(int(point.y-44*z),0,H),y1=clamp(int(point.y+15*z),0,H);
        int x0=clamp(int(point.x-33*z),0,W),x1=clamp(int(point.x+33*z),0,W);
        for(int j=y0;j<y1;j++)for(int i=x0;i<x1;i++){
            float tx=(i-point.x)/z,ty=(j-point.y)/z;
            float a;
            C c=passenger.arr[0].get(432+9.76f*tx,487+9.76f*ty,&a);
            pic[j*W+i]=mix(pic[j*W+i],c,wave*a*.89f);
        }
    }
    float fly=move(187.5425f,205.6f);
    if(fly>0){
        P p={1091-432*fly,233-67*sinf(7*fly)+87*fly};
        swift(p,284*fly+69,-.11f*sinf(7*fly),t*11+hit[Light],1,1.11f);
        halo(p,9,opal,note[Wrist],1.97f);
    }
    float scatter=s(162.625,161,b);
    if(scatter>0)for(int i=0;i<N;i++)
        pic[i]=mix(pic[i],C{249,193,136}*(.709f+.163f*sinf((i%W)*.006f+t)+.15f*note[Thread]),scatter);
}
void crossing(){
    // A3 drops into the bass while A4 is passed back, less than a beat later.
    if(b<156.7f||b>165.9f)return;
    float low=mark(Thumb,57,160.0225f),high=mark(Light,69,160.0225f),again=mark(Valve,69,160.7725f);
    float u=zone(156.8f,158.97f,162.84f,165.47f);
    if(!u)return;
    for(int i=0;i<2;i++){
        float q=s(i?high:low,again,b);
        float v=b<low?.5f*(1-cosf(1.570796f*sat((b-156.7f)/(low-156.7f)))):.5f+.5f*sinf(1.570796f*sat((b-low)/(163.971f-low)));
        float k=(i?1:-1);
        auto path=[&](float a){
           float phase=(a-.50f)*pi*2;
           return P{677+545*sinf(phase*.79f)*k,357+202*sinf(phase+.12f)*k-58*q};
        };
        P p=path(v);
        int dir=i?-1:1;
        for(int j=1;j<52;j++){
            P r=path(v-.0017f*j);
            disk(r.x,r.y,(7.69f-.133f*j)*u,i?ice:gold,.121f*(1-j/52.f),1.88f);
        }
        float w=u*(242+87*s(157,160.1f,b)-62*q);
        float rot=.237f*sinf(t*6.07f+i);
        float beat=t*11+3.66f*i;
        C c=i?C{.69,.91,1.09}:C{1.218,.947,.811};
        plate(wings[0],p,w*.59f,rot+dir*(.72f*sinf(beat)-.174f),night,u,{.103,.853},1,dir);
        plate(bird,p,w,rot,c,u,{.362,.58},1,dir);
        plate(wings[1],p,w*.644f,rot+dir*(.72f*sinf(beat)+.211f),c,u,{.11,.853},1,dir);
        float glow=u*(i?note[Light]+hit[Valve]:note[Thumb]);
        disk(p.x,p.y,17,opal,glow,2.2f);
        if(i)disk(677,357-56*q,31,ice,1.19f*lor((b-again)*11),3.13f);
    }
}
void render(int f){
   listen(f);
   if(b<105.341f)room();else if(b<161)outside();else streetlights();
   crossing();finish();
}
int main(int argc,char**argv){
    load();registerCalls();
    if(notes.size()!=643||calls.size()!=55)return 3;
    int mute=getenv("MUTE")?atoi(getenv("MUTE")):-1;
    notes.erase(remove_if(notes.begin(),notes.end(),[&](Note n){return n.p==mute;}),notes.end());
    for(int i=1;i<argc;i++)render(atoi(argv[i]));
    return 0;
}
