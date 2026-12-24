// The Wash Line. Last Light on the Estate v10d1.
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







enum Part{Amber,Lastpane,Neon,Touch,Rim,Stay,Thumb,Window,Thread,Weight,Lift,Shoe,Zip,Sand};
Image yards;
Mip face,ear[2],iris,body,bow,bell,gear,limb[4],paw[2],tail[2];
Mip bird,wing[2];
Mip apron[6],roost[6],cradle[2],pin[2],pulley[2],bracket[2],frame,sash;
struct Fish{Mip fish,tail,fin;} fish[2];
void load(){
    yards.read(1584,672);
    Image a;
    a.read(1536,864,4);
    face.crop(a,15,37,590,506);
    iris.crop(a,610,43,151,137);
    ear[0].crop(a,618,181,193,353);
    ear[1].crop(a,815,181,200,353);
    a.read(1536,864,4);
    body.crop(a,7,1,676,275);
    bow.crop(a,675,22,294,150);
    bell.crop(a,715,182,118,125);
    gear.crop(a,843,176,159,143);
    for(int i=0;i<4;i++)limb[i].crop(a,i*244,326,237,136);
    for(int i=0;i<2;i++){
        paw[i].crop(a,i*203,464,154,96);
        tail[i].crop(a,450+i*241,470,236,94);
    }
    a.read(1440,810,4);
    for(int j=0;j<2;j++){
        auto& h=fish[j];
        h.fish.crop(a,10,288*j,371,288);
        h.tail.crop(a,397,288*j,310,288);
        h.fin.crop(a,738,288*j,244,288);
    }
    a.read(1248,702,4);
    for(int j=0;j<6;j++)roost[j].crop(a,9+341*(j%3),16+284*(j/3),317,259);
    a.read(1376,774,4);
    for(int j=0;j<2;j++){
        pin[j].crop(a,23+j*182,0,156,357);
        cradle[j].crop(a,400+j*311,0,306,358);
        pulley[j].crop(a,33+238*j,359,216,217);
        bracket[j].crop(a,507+j*238,358,222,218);
    }
    a.read(1376,774,4);
    frame.crop(a,0,0,763,576);sash.crop(a,766,12,254,447);
    for(auto& h:apron)h.init(992,688);
    a.read(1216,684,4);bird.crop(a,30,329,818,227);
    for(int j=0;j<2;j++)wing[j].crop(a,506*j,0,506,315);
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

constexpr float tau=6.283185307f;
float stride,along,sag;
float wire(float x){
    float r=x-along;
    return 520+71*sinf(.00189f*x)+sag*lor(r/406)+4*cosf(t*2.931f+.008f*r);
}
struct Kitty{
    P spine,head,medal,eye,ankle[4],shoulder[4];
    float tilt,nod;
    P on(float x,float y){return at(spine,tilt,x-315,y-154);}
};
float walk(float b){
    return b/2.84f+.26f*s(5,13,b)+1.57f*s(24,38,b)-1.52f*s(48,55,b)+2.51f*s(69,95,b)-1.592f*s(135,143,b);
}
Kitty block(){
    for(int i=0;i<14;i++){note[i]=drive(i,.096,.331);pulse[i]=drive(i,.056,.218,.15);}
    stride=walk(b)+(51.33f-walk(b))*move(140.5,143);
    along=270*stride;
    sag=53+16*note[Weight]+11*pulse[Shoe]+6*sinf(4*pi*stride);
    Kitty cat;
    float theta=bearing(P{324,wire(along+162)-wire(along-162)});
    cat.spine={along,wire(along)-196+9*sinf(4*pi*stride)};
    cat.tilt=theta+.029f*cosf(4*pi*stride);
    cat.head=cat.on(609,55);
    cat.nod=theta*.41f+.056f*sinf(stride*tau)+.106f*note[Thumb]-.151f*note[Amber];
    cat.nod+=.217f*move(143,145.47)-.196f*move(147.37,150);
    cat.eye=at(cat.head,cat.nod,48,-33);
    cat.medal=cat.on(633,178);
    for(int j=0;j<4;j++){
        int front=j%2;
        int side=j/2;
        float phase=side*.5f+front*.21f;
        float f=stride+phase;
        float beat=f-floorf(f);
        float contact=.596f;
        float lift=sat((beat-contact)/(1-contact));
        float x=270*(floorf(f)-phase+contact*.5f+s(0,1,lift))+(front?171:-166)-20;
        float rest=move(141.66,143.91);
        lift*=1-rest;x+=(along+(front?171:-166)-39+side*45-x)*rest;
        float y=wire(x)-31-65*sinf(pi*lift);
        cat.ankle[j]={x,y};
        cat.shoulder[j]=front?cat.on(481,149):cat.on(143,158);
    }
    return cat;
}
void leg(const Kitty& cat,int j){
    int front=j%2;
    C tone=j<2?C{.533,.596,.761}:white;
    P a=cat.shoulder[j],c=cat.ankle[j];
    P k=joint(a,c,front?91:111,front?115:109,front?1:-1);
    auto bone=[&](int n,P u,P v){
        P d=v-u;
        put(limb[2*front+n],u,237*len(d)/127,bearing(d),tone,{66.f/237,.5});
    };
    bone(0,a,k);bone(1,k,c);
    float r=atanf((wire(c.x+34)-wire(c.x-34))/68)+.006f*(wire(c.x)-31-c.y);
    put(paw[front],c,154,r,tone,{50.f/154,50.f/96});
    float onwire=s(18,0,wire(c.x)-31-c.y);
    halo(c+P{37,30},6,amber,onwire*(.127f+.813f*pulse[Shoe]));
}
void catwalk(Kitty cat){
    P base=cat.on(69,143);
    for(int j=0;j<21;j++){
        float u=j/20.f;
        float a=pi+.271f+.746f*sinf(t*1.52f-2.967f*u)+u*.636f+u*note[Thread]*.376f;
        P d=spin({22-6*u,0},a);
        put(tail[j==20],base,85-19*u,a,white,{.238,.5},1,1,1.74f-.52f*u);
        base=base+d;
    }
    leg(cat,0);leg(cat,1);
    put(body,cat.spine,676,cat.tilt,white,{308.f/676,153.f/275});
    leg(cat,2);leg(cat,3);
    P centre=cat.head;
    float r=cat.nod;
    float sc=.429;
    auto spot=[&](float x,float y){return at(centre,r,sc*(x-300),sc*(y-318));};
    auto twitch=[&](int j){
        float a=r-.241f+.162f*sinf(t*3.17f+j*2.7f)+(.159f+.209f*j)*pulse[Zip];
        put(ear[j],spot(j?202:333,j?202:146),195*sc,a,j?white:cool,{.54,.826});
    };
    twitch(0);
    put(face,centre,590*sc,r,white,{285.f/590,281.f/506});
    twitch(1);
    P eye=spot(408,242);
    float shut=1-sq(sq(sq(sq(sq(sq(sq(sq(cosf(t*1.171f+1.018f)))))))));
    put(iris,eye,121*sc,r,white,{.5,.5},1,1,.059f+.941f*shut);
    halo(eye,10,amber,.17f*shut*(1+note[Stay]));
    for(int i=0;i<6;i++){
        auto whisker=[&](float h){
            return spot(455-255*h+11*i,336+8*i+(-87+i*27)*h-22*sinf(pi*h)+6*h*cosf(t*1.983f+i));
        };
        for(int k=0;k<15;k++)line(whisker(k/15.f),whisker((k+1)/15.f),.631f-.024f*k,opal,.617);
    }
    P collar=cat.on(616,156);
    float a=.313f*sinf(t*5.24f)+.357f*note[Rim];
    P link=collar+bottom(a,42);
    line(collar,link,2.1,opal);
    put(bow,collar,106,a*.383f,white,{.471,.511});
    put(bell,link,55,a,white,{.487,.21});
    halo(link+bottom(a,24),6,gold,.32f+note[Touch]);
}


void towel(int n,float x,float y,float w,float h,float lit,float wind,float loose=0){
    int k=n%6;
    auto& pattern=apron[k].level(z*w);
    auto& room=roost[k].level(z*w*.536f);
    float q=t*2.37f+1.73f*n;
    P left={x-w*.5f,y},right={x+w*.5f,y};
    left.y+=(wire(left.x)-y)*(1-loose);right.y+=(wire(right.x)-y)*(1-loose);
    left.y+=loose*19*sinf(q*.642f);
    right.y-=loose*19*sinf(q*.642f);
    float tilt=bearing(right-left);
    P top=tween(left,right,.5);
    P origin=screen(top);
    float a=tilt+pan;
    P u=spin({1/(w*z),0},a),v=spin({0,1/(h*z)},a);
    P mid=screen(at(top,tilt,-w*.069f,h*.5f));
    float ex=(.874f*w+.736f*h*abs(sinf(a)))*z,ey=(.814f*h+.834f*w*abs(sinf(a)))*z;
    float sway=.089f*wind*sinf(q),curl=.105f*wind;
    for(int j=max(0,int(mid.y-ey));j<min(H,int(mid.y+ey+1));j++){
        for(int i=max(0,int(mid.x-ex));i<min(W,int(mid.x+ex+1));i++){
            P d=P{i+.5f,j+.5f}-origin;
            float p=d.x*u.x+d.y*u.y+.5f,f=d.x*v.x+d.y*v.y;
            if(f<-.03f||f>1.18f||p<-.38f||p>1.33f)continue;
            float breeze=sinf(7*f+q+3*p);
            p+=f*(.108f+sway+curl*breeze);
            if(p<-.042f||p>1.03f)continue;
            float deep=sinf(23*p+3*f+q*.572f);
            f-=.066f*(1-4*sq(p-.5f))+.044f*deep*f+.031f*f*breeze;
            p+=.017f*f*deep;
            if(f<=0||f>=1||p<=0||p>=1)continue;
            float alpha;C c=pattern.get(p*pattern.w,f*pattern.h,&alpha);
            if(alpha<.01f)continue;
            float weave=.94f+.116f*deep+.063f*sinf(57*p+4.7f*f+q)+.079f*breeze;
            float glow=lit*s(.357f,.103f,sq(p-.5f)+sq(f-.485f));
            c=c*mix(C{.65,.739,.843},C{1.08,1,.914},glow);
            if(abs(p-.5f)<.262f&&abs(f-.476f)<.3f&&lit>.001f){
                float m;C r=room.get((p-.238f)*room.w/.524f,(f-.176f)*room.h/.6f,&m);
                c=mix(c,r*1.47f+gold*.083f,lit*m);
            }
            C& o=pic[j*W+i];
            o=mix(o,c*weave,alpha*(.911f+.087f*glow));
        }
    }
    for(int i:{-1,1}){
        P pinAt=tween(left,right,.5f+i*.452f);
        put(pin[n%2],pinAt,.058f*w,.127f*sinf(q+i),white,{.5,.805});
    }
}

void flyer(P p,float sc,float phase,float glow){
    float r=-.178f+.094f*sinf(phase);
    float v=-.15f+.96f*cosf(phase);
    float size=sc*169;
    put(wing[0],p,size*.59f,r-v+.19f,night,{.103,.853},1,-1);
    put(bird,p,size,r,white,{.362,.58},1,-1);
    put(wing[1],p,size*.664f,r-v-.226f,white,{.11,.853},1,-1);
    halo(at(p,r,-5*sc,0),4.73f*sc,amber,.393f+glow);
}

void row(){
    const float atNote[]={84.8025,86.8075,100.8025,102.7725,105.2975,116.8025,118.7725,121.2975,123.815};
    for(int j=0;j<28;j++){
        float x=536*j-361,w=393+91*hash1(j),h=w*.694f;
        float y=wire(x),light=s(x-212,x+100,along);
        float loose=0;
        if(j>=16&&j<=24){
            float u=b-atNote[j-16];
            loose=s(0,2.134,u);
            float heave=s(0,6.272,u);
            float distant=s(1,14,u);
            float phase=3.656f*t+j;
            float k=s(-.75,0,u);
            float bank=j%2?1:-1;
            x+=heave*(107+46*max(u,0.f)+196*bank);
            y-=heave*(847+104*bank+83*sinf(.83f*t+j))+distant*(372+211*hash1(j+.34f));
            light+=(1-light)*loose;
            w*=1-.713f*distant;h=w*.694f;
            for(int i:{-1,1})if(k>.003f){
                float v=i*19*sinf((2.37f*t+1.73f*j)*.642f);
                P pinAt={x+.452f*i*w,y-v*loose};
                pinAt.y+=(wire(x+.5f*i*w)-y)*(1-loose);
                P q=pinAt+P{26*loose,-w*(.222f+.045f*sinf(phase+i))};
                line(q,pinAt,1.36,amber,k);
                flyer(q,k*w*.00243f,phase*3.63f+i,note[Lastpane]);
                halo(pinAt,7,amber,k*(.43f+note[Lastpane]));
            }
        }
        if(abs(x-view.x)>865/z+w||abs(y-view.y)>778/z+w)continue;
        towel(j,x,y,w,h,light*(.837f+.163f*note[Window]),.68f+.36f*note[Lift],loose);
    }
}

// The penny has become a tether for two pilots.
void pilot(int j,P p,float r,float scale,int sign){
    auto& h=fish[j];
    float tilt=r+.235f*sinf(t*3.14f+j)+.106f*note[Stay]*sign;
    float sc=scale/371;
    auto point=[&](float x,float y){return at(p,tilt,(x-183)*sc*sign,(y-144)*sc);};
    float swish=cosf(t*9.32f+j);
    C tone=mix(white,cool,.168f+.134f*note[Window]);
    put(h.tail,point(56,144),278*sc,tilt+sign*(.26f*swish-.14f),tone,{.932,.5},1,sign,.624f+.247f*swish,.25f*swish);
    put(h.fish,point(10,144),371*sc,tilt,tone,{0,.5},1,sign);
    put(h.fin,point(218,154),155*sc,tilt-sign*(.232f+swish*.556f),tone,{.852,.455},1,sign);
    halo(point(312,123),9*sc,snow,.594f+.552f*note[Touch]);
}
P sagline(P a,P b,float u,float w,float power,C col){
    P v=tween(a,b,u);
    v.y+=w*sinf(pi*u);
    if(power>.01f)halo(v,6,col,power);
    return v;
}
P strand(P a,P b,float u,float w,float power,C col){
    P p=a;
    for(int i=1;i<=65;i++){
        P q=sagline(a,b,i/65.f,w,0,col);line(p,q,1.263f,col,.751f*power);p=q;
    }
    return sagline(a,b,u,w,power,col);
}
void exchange(Kitty cat){
    // A pair of echos comes off the bell, the D passes down
    // the legs while the E flares across its reflection.
    P link=cat.on(616,156)+bottom(.313f*sinf(t*5.24f)+.357f*note[Rim],66);
    auto glint=[&](P p,float u,float power,C c){
        halo(p,7,c,power,2);
        for(int i=0;i<39;i++){
            float a=hash1(i)*tau;
            float d=fmodf(t*1.73f+hash1(31*i),1.f);
            halo(at(p,a,71*d*u,0),1.87f*(1-d),c,power*(1-d));
        }
    };
    float fire=span(.041,.831,5.71,6.84);
    if(fire>.001){
        P h=cat.eye;
        C a=amber,m=snow;
        P pin=cat.on(481,149);
        P contact=cat.ankle[3]+P{29,27};
        P v=strand(h,link,move(3.07,4.82),-16,fire*(.32f+note[Thread]),a);
        v=tween(v,pin,move(4.82,5.31)); glint(v,.57,fire,a);
        P q=strand(link,pin,move(2.5125,3.29),69,fire,m);
        P r=strand(pin,contact,move(3.29,4.135),-39,fire,m);
        P u=strand(contact,cat.ankle[2]+P{24,28},move(4.135,5.135),78,fire,m);
        glint(tween(tween(tween(q,r,move(3.23,3.29)),u,move(4.076,4.135)),link,move(5.135,5.5525)),.73,fire,m);
    }
    float under=span(5.22,8.49,49.77,52.46);
    for(int j=0;j<2;j++){
        float x=along+178+(j?-1:1)*362;
        P start={x,wire(x)};
        float a=.174f*sinf(2.427f*t+j)+.111f*note[Amber];
        P cradleAt=start+bottom(a,64);
        if(under>.01){
            line(start,cradleAt,2.3,opal,under);
            put(pulley[j],start,57,-along*.035f,white,{.5,.5},under);
            put(cradle[j],cradleAt,197,a,white,{.5,.079},under);
            for(int side:{-1,1})halo(at(cradleAt,a,side*79,114),8,gold,under*(.62f+note[Thumb]));
        }
        float out=j?move(49.5625,52.385):move(48.57,50.635);
        P basket=at(cradleAt,a,0,86+19*sinf(3*t+j));
        P free=cat.head+P{514+201*cosf(t*1.73f+j*pi),-94+159*sinf(t*1.73f+j*pi)};
        P p=tween(basket,free,out);
        p.y-=387*sinf(pi*out);
        float alpha=span(8.41f+j,9.305f+j,138,142);
        float close=span(53.76,56.21,61.62,65.39);
        if(alpha>0){
            pilot(j,p,.13f*sinf(3*t+j),alpha*(104+34*out+128*close),1);
            for(int i=0;i<26;i++){
                float h=fmodf(t*.81f+hash1(i),1.f);
                halo(p+P{-68-198*h,(hash1(i+3)-.5f)*71*h},2.76f*(1-h),j?snow:amber,alpha*(.264f+.926f*pulse[Sand]));
            }
        }
        float e=span(48.276,49.5625,53.31,54.78);
        if(e>0){
            P q=strand(link,p,move(50.32,50.635),-67,e,j?snow:amber);
            glint(tween(q,cat.eye,move(50.635,52.385)),.8,e,opal);
            halo(cat.eye,13,snow,note[Touch]*e);
        }
    }
}

void yard(){
    float m=.745f*powf(.65f/z,.371f);
    float sky=s(0,1,b/160);
    m=min(.788f,m);
    float cx=552+481*sky;
    float cy=311+54*sky-153*s(211,-441,view.y);
    cy=clamp(cy,31+360*m,641-360*m);
    float dist=23+23*note[Window];
    for(int y=0;y<H;y++)for(int x=0;x<W;x++){
        float u=cx+(x-640)*m,v=cy+(y-360)*m;
        C c=yards.get(u,v);
        float warm=s(139,254,c.r);
        c=c*mix(C{.866,.78,.892},C{.37,.437,.637},sky)+opal*(warm*dist/125);
        pic[y*W+x]=c+blue*(.026f+note[Lift]*.041f);
    }
}
void cable(){
    float radius=822/z;
    float start=floorf((view.x-radius)/8)*8;
    for(float x=start;x<view.x+radius;x+=8){
        P p={x,wire(x)},q={x+8,wire(x+8)};
        line(p,q,5.1,ink);
        line(p,q,3.6,C{141,91,41});
        line(p+P{0,-2},q+P{0,-2},1.2,opal);
        line(p+P{0,-3},p+P{5,3},1.04,ink,.7);
    }
}

P landing={14549,331};
void casement(){
    if(b<109)return;
    P p=landing;
    float arrival=move(132,142);
    for(int j=0;j<4;j++){
        P q=p+P{(j%2?135.f:-135.f),-91+178.f*(j/2)};
        float rel[]={148.0525,150.0225,152.5475,155.065};
        float x=rel[j];
        float open=move(x,x+.85f);
        put(roost[j==3?5:j],q,281,0,mix(night,white,.18f+open*.78f),{.5,.5},1,1,.863);
        halo(q,42,amber,span(x,x+.28f,x+.67f,x+1.97f)*(.827f+note[Lastpane]));
        if(open>0){
            P v=strand(q,q+P{(j%2?1:-1)*454.f,-338},move(x,x+.84375f),-67,open*(1-move(x+.97f,x+2.19f)),opal);
            halo(v,8,snow,span(x,x+.2f,x+.89f,x+2.13f)*note[Neon]);
        }
    }
    put(frame,p,851,0,mix(cool,white,arrival),{.5,.48});
    for(int j:{-1,1}){
        float close=1-.948f*move(143.62,147.33);
        P q=p+P{135.f*j,0};
        put(sash,q,273,-j*.04f*close,white,{.5,.5},1,1,.849);
        halo(p+P{330.f*j,65},15,gold,.326f+.579f*note[Lift]);
    }
}
void lastE(Kitty cat){
    if(b<135)return;
    P link=cat.on(616,156)+bottom(.313f*sinf(t*5.24f)+.357f*note[Rim],66);
    P pane=landing+P{-135,-91};
    P first=cat.eye+P{151,-81};
    float e=span(136.52,137.305,142.0675,144.765);
    P q=strand(link,cat.eye,move(136.57,137.305),-31,e*note[Thread],amber);
    if(b>=137.305)q=strand(cat.eye,first,move(137.305,139.07),145,e*note[Amber],gold);
    if(b>=139.07)q=strand(first,pane+P{-111,-31},move(139.07,141.3175),-117,e*note[Thread],opal);
    if(b>=141.3175)q=strand(pane+P{-111,-31},pane,move(141.3175,142.0675),57,e*note[Neon],snow);
    halo(q,11,opal,e,1.77f);
    float sheen=span(142.042,142.44,143.11,144.36);
    float y=move(142.0675,143.5925);
    for(int i=-55;i<=55;i++){
        float x=y*290-145+i;
        if(abs(x)<121){
            float k=lor(i/11.f)*sheen;
            line(pane+P{x+7,-74},pane+P{x-7,74},.819,snow,k*.48f);
        }
    }
    halo(pane,59,gold,note[Lastpane]*sheen);
}

void camera(Kitty cat){
    z=.928;pan=.026f*sinf(t*1.462f);
    view=cat.spine+P{51,11};
    auto shot=[](float a,float x,float y,float d,P q,float size,float tilt){
        float u=span(a,x,y,d);view=tween(view,q,u);z+=(size-z)*u;pan+=(tilt-pan)*u;
    };
    shot(-2,-1,1.46,4.77,cat.eye,4.65,.024);
    shot(7,9.3,11,15,cat.spine+P{97,175},1.921,-.064);
    shot(16,21,28,34,cat.spine+P{157,174},.639,-.096);
    shot(35,40,43,47,cat.head+P{206,289},1.589,.02);
    shot(46,48.41,48.81,50.62,cat.medal+P{111,-18},2.63,.073);
    shot(48.85,50.58,53.78,55.96,cat.head+P{94,-44},.823,-.093);
    shot(54.67,56.74,61.327,66.72,cat.head+P{514,-94},1.318,.132);
    shot(61,67,75,82,cat.spine+P{359,121},.539,.024);
    shot(80,84.6,85.22,88,cat.spine+P{-112,304},.916,-.028);
    shot(85.32,89.6,94,99,cat.spine+P{-349,-217},.526,.059);
    shot(97,102.16,108,112,cat.spine+P{114,-201},.578,-.134);
    float u=b-105.2975f;
    float rise=s(0,6.272,u);
    float deep=s(1,14,u);
    float x=10359;
    float y=wire(x);
    x+=rise*(-89+46*max(u,0.f));
    y-=rise*(743+83*sinf(.83f*t+20))+deep*(372+211*hash1(20.34f));
    shot(108,111.92,115.84,119.74,{x+71,y+26},1.539f+.351f*deep,-.172);
    shot(116.1,121.04,127.11,133.17,cat.spine+P{52,-284},.453,.078);
    shot(131,136,137.522,141,cat.head+P{129,0},1.871,.01);
    shot(137.592,141.3175,142.617,147,landing+P{-276,-48},1.492,.036);
    shot(143.66,147,157,162,landing+P{-242,33},.81,.0);
    shot(155.18,159.98,162,164,landing+P{138,93},3.74,0);
}

// A single line of steam follows every pane exchange, changing
// from cold silk to a warm filament on the hand-off.
void silk(Kitty cat){
    float thread=note[Neon];
    float glass=note[Lastpane];
    float a=thread+glass;
    if(a<.004)return;
    P source=cat.eye;
    C c=mix(snow,amber,sat(glass*1.67f));
    halo(source,9,c,a*.69f);
    if(b<74||b>137)return;
    for(auto& n:notes)if(n.p==Neon&&n.onset>=74){
        float u=b-n.onset;
        if(u<=0||u>n.hold+1.74f)continue;
        float x=cat.spine.x+(n.pitch-65)*72.f;
        P p={x,wire(x)};
        P q=p+P{-63,226};
        float r=s(0,n.hold,u),v=s(n.hold,n.hold+1.39f,u);
        float flash=s(0,.096,u)*(1-s(n.hold+.63f,n.hold+1.52f,u));
        P knot=strand(source,p,r,-114,flash*(1-v)*thread,snow);
        if(u>=n.hold)knot=strand(p,q,v,37,glass*flash,amber);
        halo(knot,12,c,flash);
        for(int k=0;k<31;k++){
            float w=fmodf(t*.838f+hash1(k),1.f);
            P dust=knot+P{(hash1(k+71)-.5f)*166*w,-143*w};
            halo(dust,2.54f*(1-w),c,flash*(.412f+pulse[Sand]));
        }
    }
}

void render(int f){
    b=f/15.f;t=2*f/59.f;
    Kitty cat=block();camera(cat);
    yard();
    row();
    casement();
    cable();
    catwalk(cat);
    exchange(cat);
    silk(cat);
    lastE(cat);
    finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
