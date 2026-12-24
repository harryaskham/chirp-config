// The Third Hand. Under the Flyover v10d1.
// Filters from The Kite String.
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





enum Part{Latch,Roof,Floor,Shadow,Glide,Keel,Hang,Ground,Pedal,Sole,Coat,Dust,Tread};
Image port;
Mip terrace,moon,star,glove;
Mip organ,pontoon,keys[2],piper,felts,gear,wheel,iris,wren,wing,fen,pinions,room;
struct Hand{Mip palm,arm,cuff,bone[3],stud[3];} hand[3];
void load(){
    port.read(1376,768);
    Image a;
    a.read(1440,810,4);
    keys[0].crop(a,39,294,46,91);keys[1].crop(a,10,291,29,65);
    for(int j=400;j<550;j++)for(int i=0;i<133;i++)a.a[4*(j*a.w+i)+3]=0;
    organ.crop(a,9,1,1006,429);pontoon.crop(a,122,430,775,144);
    a.read(1408,792,4);
    piper.crop(a,17,0,978,314);
    felts.crop(a,10,317,78,225);gear.crop(a,85,348,171,194);
    wheel.crop(a,257,333,215,230);iris.crop(a,475,340,202,216);
    // Separate the flying wren from its perch and the adjacent pinion.
    Image cut=a;
    for(int y=495;y<730;y++)for(int x=1210;x<1290;x++){
        if(x>1262||y<583||y>612||y<583+(x-1221)*.386f||y>609-(x-1221)*.034f)
            cut.a[4*(y*a.w+x)+3]=0;
        else a.a[4*(y*a.w+x)+3]=0;
    }
    wren.crop(cut,701,381,219,115);wing.crop(a,897,337,117,208);
    for(auto& k:hand){
        a.read(1120,630,4);
        k.palm.crop(a,24,11,486,318);k.arm.crop(a,6,340,456,229);k.cuff.crop(a,506,343,444,230);
        for(int j=0;j<3;j++){
            k.bone[j].crop(a,538,23+j*116,359-j*48,98);
            k.stud[j].crop(a,902,17+j*116,104,110);
        }
    }
    fen.init(1216,684);pinions.init(1024,576);
    a.read(1280,720,4);room.crop(a,29,411,266,161);
    a.read(1440,810,4);
    terrace.crop(a,1,0,570,566);moon.crop(a,583,5,233,306);
    star.crop(a,818,59,190,198);glove.crop(a,585,358,439,218);
    Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr C amber{255,187,82},snow{191,233,255},sherry{242,63,33},ink{24,19,31};
float note[13],pulse[13],z,pan;
P view;
float move(float a,float d){return s(a,d,b);}
float span(float a,float q,float c,float d){return move(a,q)*(1-move(c,d));}
P screen(P p){return P{640,360}+spin(p-view,pan)*z;}
P from(P p){return view+spin(p-P{640,360},-pan)*(1/z);}
void halo(P p,float r,C c,float power,float trail=.86f){
 P q=screen(p);disk(q.x,q.y,z*r,c,power,trail);
}
void line(P a,P c,float w,C color,float alpha=1){
 stroke(screen(a),screen(c),z*w,color,alpha);
}
void put(Mip& m,P p,float w,float a=0,C c=white,P pt={.5,.5},float alpha=1,int side=1,float scale=1,float bend=0){
 plate(m,screen(p),w*z,a+pan,c,alpha,pt,scale,side,bend);
}
float angle(P d){return atan2f(-d.x,d.y);}
P bottom(float a,float length){return spin({0,length},a);}
float len(P d){return hypotf(d.x,d.y);}
P joint(P a,P c,float u,float v,int side){
 P d=c-a;
 float h=max(1.f,len(d));
 float x=clamp(.5f*(h+(u*u-v*v)/h),0.f,h);
 float y=sqrtf(max(0.f,u*u-x*x));
 return a+d*(x/h)+P{-d.y,d.x}*(side*y/h);
}


const C green{102,242,216},blush{255,100,47};
const float contacts[]={7.5725f,39.3225f,101.8225f};
const float water=447;
float swell,depth,pitch,mirror,nightfall,flash,drop,shimmer;
int side;
P mid;
float moveAt(float a,float h,float c,float d){return span(a,a+h,c,c+d);}
P at(P p,float r,float x,float y){return p+spin({x,y},r);}
P box(float x,float y){return at(mid,pitch,(x-512)*swell,(y-288)*swell);}
void part(Mip& a,float x,float y,float w,float turn=0,C c=white,P pivot={.5,.5},float power=1,int sign=1,float h=1){
    put(a,box(x,y),w*swell,turn+pitch,c,pivot,power,sign,h);
}
float whitekey(int m){
    const float scale[]={0,.5f,1,1.5f,2,3,3.5f,4,4.5f,5,5.5f,6};
    return 211+43*(scale[m%12]+7*(m/12-4)-3);
}
bool ebony(int m){int k=m%12;return k==1||k==3||k==6||k==8||k==10;}
float active(int p,int key,float t0,float rise=.079f,float fade=.162f){
    float result=0;
    for(auto n:notes)if(n.p==p&&n.pitch==key)
        result=max(result,n.vel*s(n.onset-rise,n.onset,t0)*s(n.onset+n.hold+fade,n.onset+n.hold,t0));
    return result;
}
float keypress(int m){
    float a=max(active(Tread,m,b),active(Latch,m,b));
    float c=active(Shadow,m,b);
    return min(1.f,1.44f*(side?c+.277f*a:a+c*flash+.623f*active(Floor,m,b)));
}
P keypoint(int m){
    return box(whitekey(m),(ebony(m)?333.f:369.f)+10*keypress(m));
}
void score(){
    for(int i=0;i<13;i++){note[i]=drive(i,.094,.29);pulse[i]=drive(i,.05,.19,.173);}
    drop=span(96.8675,97.5375,97.565,98.874);
    flash=0;
    for(float a:contacts)flash+=span(a-.941,a-.071,a+.531,a+1.393);
    depth=span(29.29,37.114,63,75.637);
    nightfall=span(46.13,51.44,79,89);
    shimmer=note[Dust]+.427f*note[Coat];
    swell=.682f+.021f*sinf(t*.683f)+.024f*note[Ground];
    pitch=.024f*sin(t*1.27f)+.012f*note[Sole]-.014f*note[Floor];
    mid={640+14*sinf(t*.637f),water-260*swell+7*cosf(t*1.577f)+3*note[Pedal]};
}
float bearing(P d){return atan2f(d.y,d.x);}
float reach(int lane,float key,float distance){
    float y=key;
    for(auto n:notes)if(n.p==lane){
        float u=s(n.onset-distance,n.onset,b);
        if(u>0)y+=(n.pitch-y)*u;
    }
    return y;
}
float slide(float v){
    int m=int(floorf(v));
    return whitekey(m)+(v-m)*(whitekey(m+1)-whitekey(m));
}
void limb(Mip& piece,P a,P e,float ratio,C tone,float alpha=1){
    P d=e-a;
    put(piece,a,len(d)*ratio,bearing(d),tone,{.106,.5},alpha);
}
void digit(Hand& h,P knuckle,P tip,float spread,float height,float scale,int curl,C tone,float alpha){
    P u=tip-knuckle;
    float length=max(.1f,len(u)),a=bearing(u);
    // Three rotary bearings. Aim the last phalanx more steeply
    // than the proximal pair; distribute any extension over all three.
    float k=max(scale,length/601);
    float endAngle=a+curl*spread;
    P distal=at(tip,endAngle,-181*k,0);
    P middle=joint(knuckle,distal,264*k,207*k,-curl);
    P dots[]={knuckle,middle,distal,tip};
    const float dx[]={264,207,181};
    for(int j=0;j<3;j++){
        P d=dots[j+1]-dots[j];
        float w=(359-j*48)*len(d)/dx[j];
        put(h.bone[j],dots[j],w,bearing(d),tone,{51.f/(359-j*48),.50},alpha,1,k*(359-48*j)/max(.1f,w));
        if(j>0)put(h.stud[j],dots[j],74*k,bearing(d)+height,tone,{.5,.5},alpha);
    }
}
float anticipation(int p){
    float amp=0;
    for(auto n:notes)if(n.p==p){
        amp=max(amp,s(n.onset-2.341f,n.onset-.230f,b)*s(n.onset+n.hold+2.433f,n.onset+n.hold+.133f,b));
    }
    return amp;
}
P musician(int idx,float present){
    bool under=idx==2;
    int sign=idx==1?-1:1;
    int lane=under?Shadow:idx?Latch:Tread;
    float k=reach(lane,idx?65:56,under?.92f:1.327f);
    float touch=active(lane,int(roundf(k)),b,.147,.213);
    float lift=1-sat(1.82f*touch);
    float strike=lift*(39+17*sin(t*3.67f+idx));
    float dark=0;
    for(int i=53;i<=77;i++)if(ebony(i))dark+=s(1,0,abs(i-k));
    float y=369-36*dark+10*keypress(roundf(k));
    float pos=slide(k);
    bool rising=under&&!side;
    if(rising){pos=whitekey(60);y=369+10*keypress(60);}
    int dir=rising?-1:1;
    int curl=dir*sign;
    float show=present*(rising?1:anticipation(lane));
    P target=box(pos,y-dir*strike);
    // A lifted hand goes entirely out of the picture. Never let the
    // palm of an inactive hand obscure the player who took over.
    float withdraw=1-show;
    if(rising){
        target=box(pos,369+10*keypress(60)+48*lift);
        target.y+=withdraw*394;
        target.x-=withdraw*77;
    }else{
        target.x-=sign*withdraw*(619+sign*(pos-512))*swell;
        target.y-=165*withdraw;
    }
    if(show<.001)return target;
    P wrist=target+spin({sign*(-347-24*lift)*swell,(-147-36*lift)*dir*swell},pitch);
    float angle=bearing(target-wrist)-curl*(.286f+.102f*lift+.032f*cosf(t*1.47f));
    float K=(under?.413f:.436f)*swell;
    float alpha=s(0,rising?.351f:.236f,show);
    C tone=under?mix(cool,white,.411f+touch*.381f):idx?white:mix(warm,white,.46f);
    auto& h=hand[idx];
    P prev=wrist+spin({-181*swell,7*swell*curl},angle);
    P farP=prev+spin({-618*swell,-29*curl*swell},angle-.117f*curl);
    put(h.arm,prev,len(prev-farP)*1.729f,bearing(prev-farP),tone,{.825,.5},alpha,1,.214f);
    put(h.cuff,prev,len(prev-wrist)*1.415f,bearing(wrist-prev),tone,{.175,.5},alpha,1,.82f);
    auto posPalm=[&](float x,float y){return at(wrist,angle,(x-97)*K,(y-161)*K*curl);};
    put(h.palm,wrist,486*K,angle,tone,{73.f/486,150.f/318},alpha,1,curl);
    for(int j:{0,1,3,2}){
        P centre=posPalm(443+16*sinf(pi*j/3),88+45*j);
        P tip=target;
        if(j!=2){
            float spread=j==0?64:j==1?32:-42;
            float v=j==0?131:j==1?78:45;
            tip=tip+spin({sign*spread*swell,-v*dir*swell},pitch);
            tip=tip+P{sign*6*sin(2.628f*t+j),-12*dir*note[Keel]};
        }
        digit(h,centre,tip,.701f+.12f*lift+.064f*j,.926f*lift,.927f*K,curl,tone,alpha);
    }
    P thumb=posPalm(284,268);
    P end=posPalm(699+37*note[lane],414-27*lift);
    digit(h,thumb,end,.323f,.078f*lift,.761f*K,-curl,tone,alpha);
    halo(posPalm(252,172),18*K,idx==2?green:amber,alpha*(.21f+.641f*touch),2.7);
    halo(target,6.14f,under?green:amber,alpha*touch*.812f,2.23);
    return target;
}
void candle(P p,float power,float h){
    P q=p;
    for(int i=0;i<22;i++){
        float u=i/21.f;
        P v=p+P{2.37f*sinf(u*6.24f+t*6+p.x)+h*u,-17*u-4*u*note[Hang]};
        line(q,v,1+2.66f*sinf(pi*u),opal,power);
        q=v;
    }
    halo(p,11,amber,power*.481f,1.37);
    halo(q,25,amber,power*.131f);
}
void organCase(){
    part(pontoon,510,502,775,0,white*(.85f+.197f*note[Pedal]));
    for(int j:{-1,1}){
        line(box(512+331*j,413),box(512+304*j,465),7,{71,31,16});
        line(box(512+331*j,413),box(512+304*j,465),2.07f,amber);
        part(gear,512+304*j,465,31,.281f*t*j);
    }
    part(organ,512,215.5f,1006);
    part(piper,512,169,584,0,white*(.841f+.174f*note[Hang]),{.5,.5},1,1,1.027);
    for(int i=0;i<26;i++){
        float x=512+(48+(i%13)*26+608*(i/13)-506)*584.f/978;
        float y=169+107*584.f/978;
        float a=active(i<13?Floor:Roof,51+i,b);
        float c=active(i<13?Keel:Hang,51+i,b);
        halo(box(x,y),3.97f,side?green:amber,.111f+1.271f*a+.91f*c,1.658f);
        if(a+c>.001f){
            float u=39+44*(a+c);
            line(box(x,y-19),box(x,y-u),1.65f,side?green:sun,.587f*(a+c));
            halo(box(x,y-u),9.2f,side?green:opal,.381f*(a+c));
        }
    }
    for(int i:{-1,1}){
        P p=box(512+440*i,81);
        candle(p,1,.6f*i+2.61f*note[Coat]);
        halo(box(512+351*i,458),7,sun,.622f*note[Sole]+.085f);
    }
    for(int i=0;i<2;i++)for(int m=53;m<=77;m++)if(ebony(m)==bool(i)){
        float force=keypress(m),x=whitekey(m);
        float y=(i?332:350)+force*10;
        part(keys[i],x,y,i?29:46,0,(side?cool:white)*(1-.178f*force));
        halo(box(x,y+(i?7:21)),8.7f,side?green:sun,force*.438f);
    }
    for(int j=0;j<26;j++)halo(box(211+24*j,508),2.47f,amber,.111f+note[Ground]*sq(sinf(t*3.889f-j*.172f)));
}
P clockPos;
void songbird(P pos,float w,int sign,float turn,float alpha,float phase){
    if(alpha<=.002f)return;
    float flap=cosf(phase+note[Glide]*.71f);
    put(wing,pos,w*.367f,turn-sign*(.62f+.736f*flap),cool,{.5,.873},alpha,sign,.833f);
    put(wren,pos,w,turn,white,{.371,.626},alpha,sign);
    put(wing,pos,w*.399f,turn-sign*(1.194f+.841f*flap),side?cool:warm,{.5,.873},alpha,sign,.876f);
    halo(at(pos,turn,w*.286f*sign,-w*.142f),w*.021f,amber,alpha*(.259f+note[Glide]));
}
void face(){
    clockPos=box(512,167);
    float rot=t*.537f+.204f*note[Keel];
    float door=span(18.63,21.3075,30,32)+span(44.527,48.3075,91.531,95.57)+span(101.792,102.8075,117,122);
    part(gear,486,143,64,rot*1.487f);
    part(wheel,534,178,77,-rot);
    halo(clockPos,20,amber,.137f+.148f*note[Hang]);
    part(iris,512,167,123*(1-door),-rot*1.232f);
    // The last three flute notes turn the dial into a street.
    float town=move(102.0512,105.8075);
    if(town>.005){
        float size=134*town;
        float roll=.61f*(1-town);
        part(terrace,512,167,size,roll,white,{.504,.49},town);
        auto sky=[&](float x,float y){
            P q=spin({(x-290)*size/570,(y-277)*size/570},roll);
            return box(512+q.x,167+q.y);
        };
        float u=move(102.8075,109.835);
        float v=move(117.065,124.5375);
        P dawn=sky(160+205*u,167-69*sinf(u*pi)-34*u);
        P high=tween(dawn,{666,22},v);
        high.x+=83*sinf(v*pi);
        put(moon,high,(20+46*v)*town,-.42f+.876f*u+v*.317f,white,{.46,.51},town);
        halo(high,(13+22*v)*town,snow,.137f+.126f*note[Roof]);
        const float windows[]={103.24,104.99,107.74,112.24,112.99,115.74,120.24};
        for(int j=0;j<7;j++){
            float glow=move(windows[j],windows[j]+.5125f);
            float y=303+11*cosf(2*j);
            halo(sky(146+48*j,y),2.21f*town,sun,glow*(.385f+.243f*note[Floor]),2.44);
        }
    }
    for(int i=0;i<12;i++){
        float a=i*pi/6;
        halo(box(512+77*cosf(a),167+77*sinf(a)),2.751f,sun,.154f+note[Tread]*sq(cosf(a+rot)));
    }
    float p=span(19.29,21.306,29.76,32.56);
    if(p>0){
        float u=move(21.3075,29.84);
        P bird=clockPos+P{172*sinf(pi*u),-78*sin(2*pi*u)};
        songbird(bird,p*(53+47*note[Glide]),1,-.191f*cosf(t*4),p,t*9);
    }
    // A troupe in the reflection performs the inversion of the music.
    for(int j=0;j<4;j++){
        const float starts[]={48.3075,50.8075,53.3075,54.8075};
        float start=starts[j];
        float alive=span(start-1,start+1.67,83.24f+j*2.26f,85.23f+j*2.26f);
        if(alive<.001)continue;
        float a=(t-start*60/136)*.857f+j*2;
        float v=sin(a);
        P fly=clockPos+P{191*sinf(a),87*cosf(2*a+.784f*j)-16-22*note[Glide]}*alive;
        float w=(84+24*v+19*note[Glide])*alive;
        songbird(fly,w,j%2?-1:1,.197f*sinf(a*3),alive,t*6.77f+j);
    }
    float last=move(102.0512,105.8075);
    if(last>0){
        float returnFlight=move(109.835,115.54);
        P fly=tween(clockPos,box(609,135),last);
        fly=tween(fly,box(865,40),returnFlight);
        fly.y-=51*sinf(returnFlight*pi);
        fly.y-=63*sinf(last*pi);
        songbird(fly,68*last,1,.141f*note[Hang],last,t*8.23f);
    }
}
void mechanism(){
    for(int j=0;j<15;j++){
        const int natural[]={0,2,4,6,7,9,11};
        int m=53+12*(j/7)+natural[j%7];
        float amount=side?active(Shadow,m,b):active(Tread,m,b)+active(Floor,m,b);
        float x=211+j*43,a=-.421f+.972f*amount+.083f*pulse[Coat];
        part(felts,x,300,17,a,white,{.532,.849});
    }
}
void heron(){
    if(b>10.32)return;
    float e=move(.25,2.059825),u=move(2.059825,6.326);
    float flap=t*4.22f+.391f*pulse[Sole];
    float w=218+87*e+119*u;
    P centre={966-114*e-1134*u,172+16*sin(flap)+48*e-189*u-72*sinf(u*pi)};
    float a=-.225f+.163f*e+.385f*u;
    auto tr=[&](float x,float y){return at(centre,a,-(x-453)*w/1024,(y-368)*w/1024);};
    P joint=tr(387,345);
    float swing=.216f+.79f*cosf(flap);
    float show=1-move(8.72,10.32);
    put(pinions,joint+P{-w*.043f,-w*.031f},w*.731f,a-swing-.341f,cool,{.771f,.8f},show,-1,.791,.227f*sinf(flap));
    put(fen,centre,w,a,white,{453.f/1024,368.f/576},show,-1);
    halo(tr(676,108),w*.007f,gold,show*(.251f+note[Hang]));
    put(pinions,joint,w*.746f,a-swing,white,{.771f,.8f},show,-1,.69f+.274f*cosf(flap+.8f),.296f*sinf(flap));
    P beak=tr(962,142);
    P light=tween(beak+P{-7*cosf(t*4.6f),47},clockPos,e);
    line(beak,light,1.126f,opal,1-move(1.842,2.05982));
    float release=1-move(2.059825,3.22);
    put(room,light,82*release,.232f*cosf(t*4.7f)*(1-e));
    halo(light,23,sun,.325f*release);
}
void filament(P a,P d,float u,float arch,C c,float power){
    P p=a;
    for(int j=0;j<=72;j++){
        float k=j/72.f;
        P q=tween(a,d,k);
        q.y+=arch*sinf(k*pi);
        if(j>0){
            float light=lor((k-u)*14);
            line(p,q,1.57f,c,power*(.327f+.591f*light));
            if(j%3==0)halo(q,3.32f,c,power*light);
        }
        p=q;
    }
    P head=tween(a,d,u)+P{0,arch*sinf(u*pi)};
    put(star,head,29*power,3.1f*u+t*.953f,mix(white,c*(1/255.f),.688f));
    halo(head,5.62,c,.682f*power);
}
void scorelines(){
    int ix=0;
    for(float a:contacts){
        float lengths[]={.685,.335,.2287};
        float end=a+lengths[ix++];
        float k=span(a-1,a-.518,end,end+.72f);
        if(k>.005){
            P key=keypoint(60);
            P other={key.x,2*water-key.y};
            filament(key,other,move(a,end),-22,side?green:amber,k);
            halo(key,18,side?green:opal,k*.417f);
        }
    }
    float power=span(96.52,97.251,98.317,99.3);
    if(power>0){
        P high=keypoint(72),low=keypoint(60);
        filament(high,low,move(96.8675,97.5375),-84,amber,power);
        filament(high,box(636,177),move(97.565,98.926),-23,green,power);
        halo(high,27,snow,power*.28f);
    }
    float close=span(101.31,101.8225,102.6575,104.27);
    if(close>0)filament(keypoint(60),clockPos,move(102.0512,102.6575),-61,sun,close);
}
void lens(){
    view={672,211};z=1.571f;
    auto shot=[](float a,float d,P p,float scale){
        view=tween(view,p,move(a,d));z+=(scale-z)*move(a,d);
    };
    P keyboard=box(459,351);
    shot(1.82,5.42,{648,344},1.023);
    shot(5.95,7.441,keyboard+P{0,63},1.613);
    shot(9.02,14.53,{639,338},.983);
    shot(16.53,21.1,box(582,164),2.418);
    shot(24.56,30.12,{660,water},1.05);
    shot(33.182,38.126,{598,water+41},1.511);
    shot(41.24,45.28,{640,2*water-mid.y},1.31);
    shot(46,49.85,{640,2*water-box(512,167).y},2.56);
    shot(54.61,59.54,{640,2*water-mid.y},1.664);
    shot(61.631,71.232,{640,water},.901);
    shot(73.51,77.73,box(294,305),1.949);
    shot(80.05,85.372,{640,319},1.091);
    shot(90.528,95.93,box(529,253),1.674);
    shot(98.13,101.45,{613,water-37},1.753);
    shot(102.121,103.624,box(512,204),2.261);
    shot(103.624,105.8075,box(543,154),4.364);
    shot(105.81,109.835,box(535,163),5.864);
    shot(110.231,116.33,{640,324},1.256);
    shot(117.065,127.173,{640,407},.787);
    pan=pi*depth+.016f*sinf(t*.789f)+.022f*note[Coat];
}
void underpass(){
    float light=note[Hang]*.146f+.086f*note[Floor];
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        P p=from({float(x),float(y)});
        float u=688+669*tanhf((p.x-640)*.001807f);
        float v=466+451*tanhf((p.y-water)*.00244f);
        float stain=lor((p.x-640)/289)*lor((p.y-191)/198);
        C c=port.get(u,v);
        pic[y*W+x]=c*(1+light)+blue*(.251f*stain);
    }
    for(int j=0;j<147;j++){
        float seed=hash1(j+101);
        float y=425-fmodf(391*hash1(j+3)+t*(6+28*seed),390.f);
        float x=624+1118*(hash1(j+46)-.5f)+34*sinf(t*.68f+j);
        float h=.74f+seed;
        halo({x,y},h,side?green:opal,(.31f+shimmer*.605f)*sq(sinf(j+2.133f*t)));
    }
}
void scene(){
    underpass();
    organCase();mechanism();face();
    float present=move(3.51,5.906)*(1-move(117.31,125));
    float quiet=(1-span(43.177,48,61,66))*(1-span(102.6575,104.11,110,112));
    if(side){
        musician(1,present*quiet*(1-anticipation(Shadow)));
        musician(2,present*quiet);
    }else{
        musician(1,present*quiet);
        musician(0,present*quiet);
    }
    heron();
    scorelines();
}
C reflected[N];
void swapWorld(){
    side=1;view.y=2*water-view.y;pan=-pan;
    scene();
    copy(pic,pic+N,reflected);
    side=0;view.y=2*water-view.y;pan=-pan;
    scene();
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        P a=from({float(x),float(y)});
        float d=a.y-water;
        if(d< -4)continue;
        float h=cosf(.018f*a.x+2.781f*t);
        float rip=.56f*sin(.312f*d+h*2+4*t)+.271f*sin(.55f*d+.017f*a.x+2*t);
        float strength=(.834f+1.681f*note[Sole]+.871f*note[Ground])*(1-.771f*nightfall);
        float r=(4*lor(d/37)+2)*rip*strength;
        float u=clamp(x+r,0.f,W-1.001f),v=clamp(H-1-y+r*.375f,0.f,H-1.001f);
        int k=int(v)*W+int(u);u-=int(u);v-=int(v);
        C c=mix(mix(reflected[k],reflected[k+1],u),mix(reflected[k+W],reflected[k+W+1],u),v)*mix(C{.588,.821,.874},white,.826f*nightfall);
        c=c+blue*((.091f+.051f*rip)*strength);
        C& o=pic[y*W+x];
        o=mix(o,c,s(-2,2,d-1.72f*h))+
           snow*(lor((d-h*2)/1.71f)*(.146f+.211f*shimmer));
    }
    // The third hand climbs clear of its own world just on the returned C.
    if(flash>.001){
        P finger=musician(2,flash);
        // The water beads separate from the enamel when it breaks
        // the surface. On the second pass the camera itself is inverted.
        for(float a:contacts)for(int j=0;j<26;j++){
            float u=(b-a+.479f-.367f*hash1(j+59))*.816f;
            if(u<0||u>1)continue;
            P p={finger.x-66+142*hash1(j)-56*u,water-4*u*(1-u)*(27+86*hash1(j+77))};
            float r=(1.123f+2.12f*hash1(j+32))*s(.98f,.62f,u);
            halo(p,r,green,.521f,1.21);
            halo(p+P{-.27f*r,-.46f*r},.54f*r,snow,.97f);
        }
    }
    for(auto n:notes)if(n.p==Sole||n.p==Keel){
        float u=(b-n.onset)*.394f;
        if(u<=0||u>1)continue;
        P center={640+(n.p==Sole?-1:1)*(172+151*hash1(n.onset)),water+21+24*hash1(n.onset+71)};
        P last=center;
        for(int j=0;j<=72;j++){
            float a=pi*j/36;
            P p=center+P{153*u*cosf(a),11*u*sinf(a)};
            if(j)line(last,p,1.136,side?green:opal,.572f*(1-u)*n.vel);
            last=p;
        }
    }
}
void banks(){
    // Reeds in the foreground and the stars coming off the arch.
    float open=span(10,16,19,25)+span(22,32,37,42)+span(54,68,71,77)+move(112,123);
    if(open<.001)return;
    for(int sign:{-1,1}){
        P tip={640+sign*(767-53*open+38*sinf(t*.713f)),851+11*cosf(t*1.31f)};
        put(glove,tip,422,sign*.19f+.052f*sinf(t*.81f),cool*.683f,{.5,.799},open,sign);
    }
    for(int i=0;i<17;i++){
        float x=640+((i%2)?-1:1)*(319+291*hash1(i+14));
        float y=137+142*sinf(t*.315f+i*4.05f);
        float size=10+18*hash1(i+2);
        P p={x,y};
        float life=open*(.269f+.531f*sq(cosf(i+t*1.648f)));
        put(star,p,size,t*.653f+i,cool,{.5,.5},life);
        halo(p,size*.291f,snow,life*.386f);
    }
}
void render(int f){
    t=f/34.f;b=f/15.f;score();lens();swapWorld();banks();finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
