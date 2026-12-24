// The Penny Divers. Loose Change v10d2.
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






enum Part{Wool,Brass,Knot,Fall,Sky,Left,Rail,Shade,Floor,Pad,Snap,Chip,Wire,Node,Hair,Float};
struct Suit{Mip helm,body,sleeve[4],boot,hand,fish,tail,fin;} suit[2];
Image pool,city;
Mip cat,ledge;
Mip ladder,key,cog,signal,ring,lamp,coin,roost[6];
void load(){
    pool.read(1376,768);city.read(1376,768);
    Image a;
    for(auto& h:suit){
        a.read(1408,792,4);
        h.helm.crop(a,0,0,468,449);
        h.body.crop(a,541,18,319,386);
        h.hand.crop(a,871,99,127,144);
        h.boot.crop(a,861,266,162,142);
        for(int j=0;j<4;j++)h.sleeve[j].crop(a,20+212*j,453,193,114);
    }
    a.read(1440,810,4);
    for(int j=0;j<2;j++){
        auto& h=suit[j];
        h.fish.crop(a,10,288*j,371,288);
        h.tail.crop(a,397,288*j,310,288);
        h.fin.crop(a,738,288*j,244,288);
    }
    a.read(1408,792,4);
    ladder.crop(a,12,0,489,559);
    key.crop(a,510,26,496,92);
    signal.crop(a,708,125,303,151);
    lamp.crop(a,861,388,107,122);
    Image k=a;
    for(int j=110;j<475;j++)for(int i=674;i<1110;i++){
        if(hypotf(i-951.5f,j-583)<201.f)k.a[4*(j*a.w+i)+3]=0;
        else if(j<=415)a.a[4*(j*a.w+i)+3]=0;
    }
    cog.crop(k,509,116,198,186);
    ring.crop(a,541,274,302,301);
    coin.init(864,864);
    a.read(1248,702,4);
    for(int j=0;j<6;j++)roost[j].crop(a,9+341*(j%3),16+284*(j/3),317,259);
    cat.init(1376,768);
    ledge.init(1136,639);
    Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr C amber{255,187,82},snow{191,233,255},sherry{242,63,33},ink{24,19,31};
float note[16],pulse[16],z,pan;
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



const C green{102,242,216},rose{251,92,45};
P at(P p,float r,float x,float y){return p+spin({x,y},r);}
float bearing(P p){return atan2f(p.y,p.x);}
float beat,local,phase;
int turn;
constexpr float surf=594;
float leads[]={29,29,29,29,29,19,9,-1};
float takeoff(int j){return (243-(j?0:leads[turn]))/96.f;}
float ramp(float a,float c){return s(a,c,local);}
float gate(float a,float q,float c,float d){return ramp(a,q)*(1-ramp(c,d));}
void score(){
    for(int i=0;i<16;i++){note[i]=drive(i,.052,.241);pulse[i]=drive(i,.04,.179,.137);}
    turn=int(b/16);local=b-16*turn;
    phase=turn*pi*.5f;
}
void pilot(int j,P p,float r,float scale,float look,int sign){
    auto& h=suit[j];
    float tilt=r+.17f*sinf(t*3.63f+j)+.162f*note[Float]*sign;
    float sc=scale*.291f;
    auto point=[&](float x,float y){return at(p,tilt,(x-183)*sc*sign,(y-144)*sc);};
    float swish=cosf(t*11+j);
    C tone=mix(white,cool,.22f+.13f*note[Shade]);
    put(h.tail,point(56,144),278*sc,tilt+sign*(.16f*swish-.24f*look),tone,{.932,.5},1,sign,.584f+.237f*swish,.25f*swish);
    put(h.fish,point(10,144),371*sc,tilt,tone,{0,.5},1,sign);
    put(h.fin,point(218,154),155*sc,tilt-sign*(.232f+swish*.556f),tone,{.852,.455},1,sign,1);
    P eye=point(311,125);
    halo(at(eye,tilt,6*sc*sign,-10*sc),4*sc,snow,.537f+.226f*note[Chip]);
    for(int k=0;k<4;k++){
        float u=fmodf(t*.947f+.25f*k+.19f*j,1.f);
        P bubble=at(p,r,scale*sign*(51+9*sinf(t*3+k)),scale*(5-64*u));
        halo(bubble,scale*(1+2*u),snow,(1-u)*(.384f+.73f*note[Chip]));
    }
}
void segment(Mip& a,P p,P e,C tone){
    P d=e-p;
    put(a,p,len(d)*193/127,bearing(d),tone,{39.f/193,.50});
}
P atsole(int i,int j);
float dip(int j);
void diver(int i,P centre,float a,float sc,float reach,float kick,float lean){
    int sign=i?-1:1;
    auto& h=suit[i];
    C tone=mix(white,cool,s(surf-16,surf+73,centre.y)*.481f);
    auto pt=[&](float x,float y){return at(centre,a,sign*x*sc,y*sc);};
    for(int j:{-1,1}){
        P hip=pt(j*57,106);
        float ang=a+sign*(-j*(.091f+.234f*kick)-.827f*lean+.241f*j*reach);
        P knee=hip+bottom(ang,128*sc);
        float ankleA=ang+sign*(1.54f*lean+.515f*kick*j);
        P boot=knee+bottom(ankleA,125*sc);
        float lock=1-s(takeoff(i),takeoff(i)+.457f,local);
        if(turn<7)lock+=ramp(15.509,15.916);
        if(lock>.001f){
            boot=tween(boot,atsole(i,j),lock);
            knee=tween(knee,joint(hip,boot,129*sc,128*sc,-sign),lock);
            ankleA+=remainderf(sign*dip(i)-ankleA,2*pi)*lock;
        }
        C leg=tone*(j<0?.782f:1);
        segment(h.sleeve[2],hip,knee,leg);
        segment(h.sleeve[3],knee,boot,leg);
        put(h.boot,boot,122*sc,ankleA-sign*.61f*reach,leg,{.38,.168},1,sign);
    }
    put(h.body,centre,319*sc,a,tone,{161.f/319,225.f/386},1,sign);
    auto arm=[&](int j){
        float pose=.294f+reach*2.231f+.207f*sinf(t*2.562f+i+.3f*j)+.531f*lean;
        P shoulder=pt(j*102,-92);
        float bend=a-j*sign*pose;
        P elbow=shoulder+bottom(bend,130*sc);
        float wave=bend-j*sign*(.428f+.256f*note[Snap]+.124f*j*sin(t*4));
        P wrist=elbow+bottom(wave,119*sc);
        segment(h.sleeve[0],shoulder,elbow,tone);
        segment(h.sleeve[1],elbow,wrist,tone);
        put(h.hand,wrist,95*sc,wave,tone,{.386,.227},1,sign*j);
    };
    arm(-1);arm(1);
    float nod=a+.113f*sign*(note[i?Wool:Knot]+sinf(t*2.48f+i));
    P head=pt(0,-238);
    put(h.helm,head,352*sc,nod,tone,{239.f/468,218.f/449},1,sign);
    float hs=352.f/468*sc;
    P window=at(head,nod,hs*sign*(6+9*cosf(t*1.78f)),hs*(8*sinf(t*2.6f+i)));
    float free=turn==7?ramp(10.637f,13.948f):0;
    if(free<.991f)pilot(i,window,nod,hs*1.05f*(1-free),reach,sign);
    halo(at(head,nod,0,-171*hs),13*hs,i?snow:amber,.447f+note[i?Wool:Knot]);
    halo(at(head,nod,-49*hs,-66*hs),22*hs,snow,.119f,.61f);
    halo(pt(0,-24),13*sc,amber,.137f+note[Node]);
    halo(at(head,nod,26*hs,-62*hs),9*hs,ice,note[Sky]*.879f,3);
}

float dip(int j){
    float u=local-takeoff(j);
    return gate(.61,1.94,takeoff(j)-.39f,takeoff(j))*.126f+
        (u>0?-.174f*sinf(u*7.72f)*expf(-u*1.387f):0);
}
P hinge(int j){return {j?1172.f:108.f,306+13*cosf(t*1.37f+j)};}
P plank(int j){return at(hinge(j),(j?-1:1)*dip(j),(j?-1:1)*241,-26);}
P atsole(int i,int j){
    int sign=i?-1:1;
    return plank(i)+spin({sign*(j*21.f-3.f),-24.4f},sign*dip(i));
}
void machine(int j){
    int sign=j?-1:1;
    P p=hinge(j);
    put(ladder,p+P{0,149},226,0,cool*.887f);
    put(signal,p+P{0,213},159);
    for(int k=0;k<7;k++){
        P light=p+P{(k-3)*20.52f,202};
        int got=turn+(turn<7&&local>11.7f);
        bool on=j?(6-k)<got:k<got;
        halo(light,6,on?amber:ice,(on?.712f:.096f)+sq(cosf(beat*1.572f-k*.48f))*(.285f+note[Node]));
        if(on)put(coin,light,11,.28f*cosf(t*3.92f));
    }
    put(cog,p+P{0,63},128,sign*(t*.579f+.122f*note[Left]));
    put(key,p,325,sign*dip(j),white,{.091,.551},1,sign);
    for(int k:{-1,1}){
        P q=p+P{84.f*k,-6};
        put(lamp,q,62);
        halo(q,13,amber,.36f+.626f*note[Pad]);
    }
}
struct Pose{P centre;float angle,size,reach,kick,lean;};
Pose jump(int j){
    float u=local-takeoff(j);
    int k=j?-1:1;
    float sc=.311f;
    float lean=gate(.59f,1.864f,takeoff(j)-.309f,takeoff(j));
    P start=plank(j)+P{0,sc*(-423+68*lean)};
    float a=dip(j)*k+.27f*lean*k;
    float reach=gate(.01,.818,1.13,1.86)*(.578f+.284f*cosf(turn*2.3f+j*1.61f));
    float kick=.041f*sinf(4*t);
    if(u>=0){
        float h=sat(u/4);
        float v=s(1.187f,4.73f,u);
        P lift=hinge(j)+P{241.f*k,-26-423*sc};
        start=lift+P{k*(135*h+16*sinf(u*1.671f)*v),-98*sinf(pi*min(u/2.9f,1.f))+779*v};
        float flight=s(.01,2.49,u);
        if(turn==2||turn==6){
            start.y+=47*sin(pi*flight);
            start.x-=k*43*sin(pi*flight);
        }
        a=k*(3.14159f*s(.21,2.32,u)+3.14159f*s(3.1,5.7,u));
        reach=s(0,.451,u)*(1-s(3.38,5.1,u));
        // As F5 moves to the washer, a tucked half twist replaces
        // the straight flight. Keep the last dive very still.
        if(turn==3||turn==4){
            float spin=gate(takeoff(j),3.31,3.84,4.5);
            lean=.911f*spin;
            reach*=1-.721f*spin;
            a+=k*2*pi*s(.111,2.372,u);
            if(u>=2.372)a-=2*pi*k;
        }
        kick=s(1.94,3.55,u)*.711f*cosf(t*5.372f+j);
        sc+=.148f*s(2.37,5.177,u);
        start.y+=27*sinf(t*2.1f+j)*v;
        float dive=gate(7.75,9.92,12.4,14.66);
        float circle=(local-7.75f)*1.29f;
        float up=turn==7?0:ramp(12.31,15.172);
        float pair=gate(7.37,8.62,14.02,15.64);
        P meet={640-k*(234+33*cosf(circle+phase)),1033+62*sinf(circle+phase)+31*j};
        if(turn==1||turn==5)meet.y+=k*133*sinf(circle*.791f);
        if(turn==2||turn==6)meet.x+=k*51*sinf(circle);
        start=tween(start,meet,pair);
        if(turn==7){
            float closing=ramp(8.512,12.02);
            start.x+=closing*k*26;
            start.y+=closing*56;
        }
        a+=k*dive*(.45f*cosf(circle+.51f*j)+.124f*note[Float]);
        if(turn==1||turn==4)a+=k*2*pi*ramp(8.33,11.18);
        a+=.163f*k*sinf(t*3.07f)*v;
        float neutral=turn==1||turn==4?4*pi:2*pi;
        reach+=pair*(.391f+.221f*cosf(t*4.87f+j)+.194f*note[Wool]);
        sc-=.09f*dive;
        if(up>0){
            a+=(neutral*k+k*dip(j)-a)*up;
            sc+=up*(.311f-sc);
            start=tween(start,plank(j)+P{0,-423*.311f},up);
            // Clear the end of the key, then settle down onto its top.
            start.x+=k*139*gate(12.51,14.14,14.943,15.686);
            start.y-=64*gate(13.621,14.994,15.482,15.915);
            reach*=1-up;
            kick*=1-up;
        }
    }
    return {start,a,sc,reach,kick,lean};
}
void backdrop(){
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        P p=from({float(x),float(y)});
        float d=p.y-surf;
        float u=688+679*tanhf((p.x-640)*.001445f);
        float v=595+582*tanhf(d*.001637f);
        float h=sinf(t*1.412f+p.x*.018f);
        C c;
        if(d<0){
            float spot=lor((p.x-640)/329)*lor((p.y-399)/309);
            c=pool.get(u,v)*(.637f+.166f*note[Rail]+spot*.263f)+blue*(.113f*spot);
        }
        else{
            v=75+688*tanhf(d*.00139f);
            c=city.get(u+3*h,v+6*h)*(.79f+.063f*note[Hair]+.14f*note[Shade]);
            float caustic=.193f*sq(sinf(.016f*p.x+.007f*p.y+t+h*.71f))*lor((d-171)/239);
            c=c+ice*(caustic*(.45f+.24f*note[Floor]));
        }
        float sunset=s(0,123,b);
        pic[y*W+x]=c*mix(white,C{1.199f,.873f,.937f},sunset);
    }
}
void waterline(){
    copy(pic,pic+N,blur);
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        P p=from({float(x),float(y)});
        float d=p.y-surf;
        if(d< -9)continue;
        float rim=3*sinf(p.x*.032f+t*3.824f)+1.764f*cosf(p.x*.053f-t*5.231f);
        float power=lor(d/49);
        float ripple=sinf(d*.214f+t*6+rim*.61f)+.431f*cosf(p.x*.066f+d*.725f+t);
        float u=clamp(x+z*power*ripple*10,0.f,W-1.001f),v=clamp(y-z*rim*power,0.f,H-1.001f);
        int l=int(v)*W+int(u);u-=int(u);v-=int(v);
        C c=mix(mix(blur[l],blur[l+1],u),mix(blur[l+W],blur[l+W+1],u),v);
        pic[y*W+x]=c+snow*(lor((d-rim)/2.4f)*(.274f+.261f*note[Snap]));
    }
}
void camera(Pose left,Pose right){
    P average=tween(left.centre,right.centre,.5);
    view=turn==0?left.centre+P{0,-69}:P{640,264};
    z=turn==0?4.63f:1.03f;
    auto shot=[](float a,float end,P p,float size){
        view=tween(view,p,ramp(a,end));z+=(size-z)*ramp(a,end);
    };
    if(turn==0)shot(.09,1.82,{640,264},1.03);
    if(turn==1)shot(.01,1.36,right.centre+P{0,-63},3.598);
    if(turn==3)shot(.01,1.27,left.centre+P{0,-12},2.422);
    if(turn==2)shot(.01,1.02,{640,304},1.44);
    if(turn==6)shot(.01,1.05,right.centre,2.398);
    if(turn==7)shot(.01,1.133,{640,246},1.279);
    if(turn==5)shot(.13,1.17,{640,370},1.26);
    shot(1.49,2.177,{640,264},1.038);
    shot(2.37,3.29,{640,258},.94);
    shot(3.78,5.46,average+P{0,67},1.07);
    if(turn==3||turn==4)shot(4.213,5.33,{640,606},1.318);
    if(turn==1||turn==5)shot(4.13,5.147,right.centre+P{0,61},1.837);
    if(turn==2||turn==6)shot(4.21,5.362,left.centre+P{0,61},1.772);
    shot(5.6,7.188,average,1.132);
    const float lenses[]={1.041,1.324,.786,1.263,1.152,1.19,1.045,1.634};
    shot(7.318,9.07,{640,1034},lenses[turn]);
    shot(10.118,11.94,{643,1012},turn==7?2.48f:turn%2?1.049f:1.463f);
    if(turn!=7){
        shot(11.953,13.16,average,.962);
        shot(14.148,15.67,{640,264},1.03);
    }else shot(11.367,14.56,{560,1041},1.135);
    pan=(.037f*sinf(t*1.163f)+.027f*note[Fall]+.147f*sinf(t*1.86f)*gate(4.21,6.32,10.11,13.57))*gate(.0,.92,14.24,15.87);
}
void bead(P c,float r,C col,float alpha){
    if(alpha<.007f||r<.6f)return;
    P last=c;
    int n=r>22?72:17;
    for(int j=0;j<=n;j++){
        float a=2*pi*j/n;
        P v=at(c,a,r,0);
        if(j)line(last,v,min(1.72f,.168f*r),col,alpha*(.341f+.639f*sq(cosf(a-.71f))));
        last=v;
    }
    halo(c+P{-r*.521f,-r*.691f},min(7.f,r*.168f),snow,.818f*alpha);
}
void spray(){
    for(int i=0;i<2;i++){
        int side=i?-1:1;
        float u=local-takeoff(i);
        float origin=640-side*188;
        for(int j=0;j<79;j++){
            float v=hash1(j+51*i);
            float life=(u-2.612f-v*.618f)*(.531f+.442f*v);
            if(life<0||life>=1)continue;
            float x=origin+side*18+((j%2)?1:-1)*(31+139*life+29*v)*(.417f+.623f*hash1(j+79));
            float y=surf-4*life*(1-life)*(13+124*v);
            halo({x,y},1.28f+1.976f*v,ice,.46f*(1-life),1.143);
        }
        for(int j=0;j<43;j++){
            float v=hash1(j+167);
            float life=(u-2.786f-j*.051f)*(.311f+.273f*v);
            if(life<0||life>=1)continue;
            P p={origin+(hash1(j+113)-.5f)*192+19*cosf(11*life+j),
                surf+21+216*sinf(pi*life)+133*j/43.f*(1-life)};
            bead(p,3+11*v,snow,sinf(pi*life)*.76f);
        }
    }
    for(int j=0;j<81;j++){
        float k=hash1(111+j);
        float u=fmodf(k+t*(.118f+.051f*hash1(j)),1.f);
        P p={81+1137*hash1(j+457)+24*cosf(j+2.581f*t),1386-774*u};
        halo(p,1+2.3f*k,sun,sinf(pi*u)*(.357f+.38f*note[Chip]));
    }
}
void rope(P p,P e,float arch,C c,float fade,float weight=1){
    P last=p;
    for(int j=1;j<=38;j++){
        float u=j/38.f;
        P q=tween(p,e,u)+P{0,arch*sinf(pi*u)};
        line(last,q,weight,c,fade);
        last=q;
    }
}
void sphere(P centre,float radius,float power){
    if(power<.001||radius<.38f)return;
    bead(centre,radius,snow,.97f*power);
    bead(centre,radius*.976f,green,.43f*power);
    for(int j=0;j<13;j++){
        float a=3.51f+.047f*j;
        halo(at(centre,a,.948f*radius,0),radius*.031f,snow,.293f*power,1);
    }
    P q=at(centre,.723f,radius*.947f,0);
    halo(q,radius*.065f,amber,.424f*power);
}
P penny(){
    return {640+24*sinf(1.71f*t),991+15*cosf(2.34f*t)};
}
void signalbox(){
    // The washer is caught on the upward F. Two channels for the D:
    // enamel wired low across the pool, magnet high above.
    float arrival=turn==3?296/96.f:turn==4?272/96.f:turn==2?529/96.f:620/96.f;
    float ribbon=turn==3||turn==4?gate(2.177,272/96.f,3.76,5.83):0;
    if(ribbon>0){
        float r=turn==3?ramp(272/96.f,296/96.f):1;
        P a={640,151+22*sin(t*3)};
        P p=tween(P{451,113},a,r);
        put(ring,p,75+36*note[Brass],t*2.938f,white,{.5,.5},ribbon);
        halo(p,14,amber,ribbon*(.164f+note[Brass]));
        halo(p,9,ice,ribbon*note[Sky]);
        rope({373,230},p,-83,sun,.765f*ribbon,1.39);
        rope({907,230},a,-83,ice,.663f*ribbon,1.31);
    }
    float attack=turn==4||turn==0?553/96.f:turn==1?481/96.f:505/96.f;
    float end=turn==2?529/96.f:turn==1?505/96.f:609/96.f;
    if(turn<5){
        for(int j=0;j<2;j++){
            float start=j?attack:turn==1?417/96.f:505/96.f;
            float u=ramp(start,end),power=gate(start-.25,start,end,end+.495f);
            if(power<=0)continue;
            P p={j?859.f:421.f,535+j*49.f};
            P q={640,681};
            float height=j?-124:77;
            C c=j?sun:ice;
            float pull=j?max(note[Node],note[Sky]):max(note[Float],note[Wire]);
            rope(p,q,height,c,(.37f+.571f*pull)*power,1.09f+1.5f*pull);
            P r=tween(p,q,u)+P{0,height*sinf(pi*u)};
            halo(r,9,c,power*.714f,2.61);
        }
    }
    // Wire pulls a line across the pool. Sky runs a bead along it.
    float tension=note[Wire]*gate(.751,1.28,3.21,4.56);
    if(tension>.005){
        P left={286,311},right={994,311};
        float arch=59-119*tension;
        rope(left,right,arch,ice,tension,.972f);
        float u=ramp(127/96.f,343/96.f);
        P point=tween(left,right,u)+P{0,arch*sinf(pi*u)};
        halo(point,5,snow,.32f+.516f*note[Sky]);
    }
    float bubble=gate(5.68,6.36,7.31,8.91);
    float hit=gate(arrival-.236f,arrival,arrival+.617f,arrival+1.23f);
    if(bubble>0){
        float u=ramp(6.344,8.78);
        P c=tween(P{640,681},penny(),u);
        put(ring,c,(58+142*u)*bubble,2.81f*t,cool,{.5,.5},bubble);
        halo(c,16,sun,bubble*(.149f+.64f*hit+.289f*note[Brass]));
    }
}
void catchroom(){
    // Each dive brings back one of the six flats, then the coin
    // bearing their row of houses. The cat hears it on the last G.
    P p=penny();
    float turnIn=ramp(7.24,8.94),turnOut=turn==7?0:ramp(11.64,13.48);
    float size=turnIn*(1-turnOut);
    if(size<.001)return;
    float aperture=turn==7?1:turn==6?ramp(9.352f,10.531f):0;
    float exit=turn==7?ramp(1154.f/96,14.61):0;
    float alpha=1-exit;
    float d=207*size;
    float rot=.23f*sinf(t*2.65f)+.221f*note[Brass];
    float drift=ramp(9.17,11.77);
    P home=turn==7?P{640,1018}:P{640,265};
    if(turn!=7){
        p=tween(p,home,turnOut);
        p.x+=91*sinf(pi*turnOut);
    }else p=tween(p,home,drift);
    if(turn<6){
        float u=1.0f-ramp(10.446f,11.66f);
        put(roost[turn],p,d*.655f*u,rot*.45f,white,{.5,.5},size);
        halo(p,19,amber,.082f*size*(1+note[Shade]));
    }
    if(turn<7){
        float open=ramp(8.31,9.49);
        for(int j=0;j<turn;j++){
            float a=(j/(turn*1.f))*2*pi+t*.473f;
            P q=at(p,a,172*open*(1-drift),0);
            put(roost[j],q,58*open*(1-drift),.25f*cosf(a),white,{.5,.5},open);
            halo(q,6,sun,open*(1-drift)*.377f);
        }
    }
    put(ring,p,d*alpha,rot,white,{.5,.5},size);
    float scale=d*.694f*aperture;
    if(turn==7){
        float a=exit;
        // Scale the cat up about its bell, so the penny and the
        // brass bell never spend a frame on opposite centres.
        if(a>0){
            float breath=.013f*cosf(t*3.61f);
            P paw={home.x,home.y+220};
            put(ledge,paw,1726,0,cool,{.457,.687},a);
            put(cat,paw,826,0,white,{1033.f/1376,724.f/768},a,1,1+breath);
            home.y-=220*breath;
            halo(home+P{35,-110},5,sun,a*(.241f+.311f*note[Wool]));
        }
        scale=scale+(24-scale)*a;
        p=tween(p,home,a);
    }
    put(coin,p,scale,(1-aperture)*5+rot*.187f,white,{.5,.5},size*(1-exit*.85f));
    for(int i=0;i<min(7,turn+1);i++){
        float a=(i-3)*pi/6-pi/2+rot;
        P q=at(p,a,d*.403f,0);
        halo(q,5.11f,sun,(i==turn?drift:1)*size*alpha*(.61f+.73f*note[Brass]),2.1);
    }
    sphere(p,d*.556f,size*alpha);
    if(turn==7){
        halo(home,7,amber,exit*note[Wool],1.8);
        float free=ramp(10.637f,13.948f);
        if(free>.011){
            for(int j=0;j<2;j++){
                float u=ramp(10.637f,15.76f);
                float w=j?1:-1;
                P p0={640+214*w,982-44*w};
                P p1={878+w*87,944+w*60};
                P head=tween(p0,p1,u);
                head.y-=sinf(u*pi)*(j?45:89);
                head.y+=9*cosf(t*4+j);
                float turnfish=j?pi:0;
                float rev=j?1:cosf(ramp(14.27,15.21)*pi);
                if(!j&&rev<0)turnfish=pi;
                int face=turnfish>1?-1:1;
                if(abs(rev)>.017)pilot(j,head,.266f*cosf(t*4.3f+j),free*(.318f+.543f*u)*(.07f+.93f*abs(rev)),1,face);
                for(int n=1;n<=13;n++){
                    float a=n/13.f;
                    halo(head+P{w*(63+a*152),-a*63+14*cosf(a*7+t*6)},3*(1-a)*free,j?ice:amber,.541f*free);
                }
            }
        }
    }
}
void buoy(Pose d,int j){
    if(turn==7)return;
    float rise=gate(11.28,12.75,14.563,15.798);
    if(rise>.001){
        sphere(d.centre,483*d.size,rise);
        P top=d.centre+P{0,-483*d.size};
        P back=top+P{j?96.f:-96.f,-540};
        rope(top,back,-72,amber,.471f*rise,1.07f);
        for(int k=0;k<5;k++){
            P b=d.centre+P{(k-2)*42.f,151+181*hash1(k)+41*sinf(k+3.4f*t)};
            bead(b,6+7*hash1(k),ice,rise);
        }
    }
}
void render(int f){
    b=f/20.f;t=f/32.f;score();beat=b;
    Pose pair[]={jump(0),jump(1)};
    camera(pair[0],pair[1]);
    backdrop();
    for(int i=0;i<2;i++)machine(i);
    signalbox();
    for(int j=0;j<2;j++){
        Pose d=pair[j];
        if(turn==7){
            float u=ramp(10.637f,13.948f);
            d.centre.y+=738*u;
            d.centre.x+=(j?364:-364)*u;
            d.angle+=.691f*u;
        }
        diver(j,d.centre,d.angle,d.size,d.reach,d.kick,d.lean);
    }
    for(int j=0;j<2;j++)buoy(pair[j],j);
    waterline();spray();catchroom();finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
