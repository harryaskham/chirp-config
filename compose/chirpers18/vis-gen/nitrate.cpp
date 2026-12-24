// The Projectionist. Green Again v10d2.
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
Image entry,home;
void finish(int f){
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
 if(f<53){
    float a=.62f*s(0,52,f)+.38f*f/52.f;
    for(int i=0;i<N*3;i++)out[i]=int(entry.a[i]+a*(out[i]-entry.a[i])+.5f);
 }
 if(f>=2140){
    float a=sat((f-2140)/19.f);
    for(int i=0;i<N*3;i++)out[i]=int(out[i]+a*(home.a[i]-out[i])+.5f);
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








enum Part{Wind,Vessel,Wire,Print,Body,Wood,Thumb,Heel,Brush,Fret,Air,Wash,Spark,Box,Glow,Rock,Tip,Hem};
Image street,signalbox,travel,rooms;
Mip traveller,housing,reel[2],roller[4],objective,shutter,button[3],boat,neck,head,eye,bill,medal,bird,wing[2];
FILE* work;
void load(){
    work=fopen("workprint.rgb","rb");if(!work)abort();
    street.read(1584,672);
    housing.init(1376,774);
    Image a;
    a.read(1216,684,4);
    for(int i=0;i<2;i++)reel[i].crop(a,15+i*520,17,456,456);
    for(int i=0;i<4;i++)roller[i].crop(a,12+127*i,465,108,108);
    a.read(1280,720,4);
    objective.crop(a,13,27,522,522);
    shutter.crop(a,569,21,436,182);
    for(int i=0;i<3;i++)button[i].crop(a,562+142*i,196,138,154);
    boat.init(1440,810);
    a.read(1376,774,4);neck.crop(a,20,55,386,506);
    head.crop(a,424,2,577,305);eye.crop(a,442,322,126,126);
    bill.crop(a,614,327,347,110);medal.crop(a,457,460,100,113);
    a.read(1216,684,4);bird.crop(a,30,329,818,227);
    for(int j=0;j<2;j++)wing[j].crop(a,506*j,0,506,315);
    signalbox.read(560,1019,4);rooms.read(1248,702,4);
    entry.read(W,H);home.read(W,H);
    travel.w=384;travel.h=216;travel.c=3;travel.a.resize(384*216*3);
    traveller.init(848,1264);
    Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr C amber{255,187,82},snow{191,233,255},sherry{242,63,33},ink{24,19,31};
float note[18],pulse[18],z,pan;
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

P at(P p,float a,float x,float y){return p+spin({x,y},a);}
const C teal{21,241,194},red{248,36,5};
float needle,motor,hiss,wind,light,swing,dawn,lightE,echo,A,highA;
P pivot;
float lastnote(int voice,int beat){
    for(auto n:notes)if(n.p==voice&&abs(n.onset*96-beat)<.01f)return s(0,.318f,b-n.onset);
    return 0;
}
void music(int f){
    b=f/15.f;t=f/27.f;
    for(int i=0;i<18;i++){
        note[i]=drive(i,.093,.419);
        pulse[i]=drive(i,.042,.237,0);
    }
    swing=0;needle=0;
    for(auto n:notes)if(b>n.onset){
        float r=b-n.onset;
        if(n.p==Thumb||n.p==Heel)needle+=n.vel*(n.p==Thumb?.68f:.237f)*s(0,.522,r);
        if(n.p==Wire||n.p==Wind||n.p==Print)swing+=n.vel*(n.pitch-61)*.01f*expf(-r*.52f)*s(0,.36,r);
    }
    motor=t*.997f+needle*.743f;
    wind=note[Wind];hiss=note[Brush]+.4f*note[Hem]+.4f*note[Air];
    light=.684f+note[Box]*.45f+note[Glow]*.758f+note[Vessel]*.324f;
    lightE=lastnote(Wire,13105);echo=lastnote(Print,13298);
    A=lastnote(Wire,13441);highA=lastnote(Print,13472);
    dawn=.374f+move(0,116)*.585f;
    if(fseek(work,f*travel.a.size(),SEEK_SET)||fread(travel.a.data(),1,travel.a.size(),work)!=travel.a.size())abort();
}
void ground(float ox,float oy,float scale){
    C tone=mix(C{.312,.411,.653},C{.964,.941,.977},dawn)+C{.07,.071,.056}*note[Air];
    for(int i=0;i<H;i++){
        float v=(i-360)/scale+oy;
        float w=s(535,669,v);
        float ripple=w*(5+9*note[Wash])*sinf(v*.393f+2*t+4*sinf(v*.49f-6*t));
        for(int j=0;j<W;j++){
            float u=(j-640)/scale+ox+ripple;
            C c=street.get(u,v)*tone;
            if(u>=651&&u<935&&v>258&&v<419){
                C d=travel.get((u-651)*384/284,(v-258)*216/161)*C{1.01,.93,.878};
                c=mix(c,d,move(13.75,16)*.837f);
            }
            pic[i*W+j]=c;
        }
    }
}
void spool(P centre,int k,float width,float rot){
    P q=screen(centre);float r=width*z*.417f*(k?.294f+.696f*sat(b/144.f):.997f-.701f*sat(b/144.f));
    for(int y=max(0,int(q.y-r));y<min(H,int(q.y+r));y++)
    for(int x=max(0,int(q.x-r));x<min(W,int(q.x+r));x++){
        float d=hypotf(x-q.x,y-q.y);
        if(d<r)pic[y*W+x]=C{28,17,14}+C{32,17,8}*(.5f+.5f*cosf(d*1.53f+rot));
    }
    put(reel[k],centre,width,rot);
    halo(centre,width*.023f,teal,.28f+note[Rock]);
}
// Five brass levers. Catch D on the way down to B; the last B
// goes into Vessel C. Four phrases in succession share these gates.
void wicket(P source,float k,float r){
    for(int j=-2;j<=2;j++){
        P c=at(source,r,45*j*k,-38*k);
        put(button[(j+3)%3],c,37*k,r);
        halo(c,3.92f*k,opal,.157f+.359f*pulse[Wood]+.429f*note[Wire]);
    }
    for(auto v:notes){
        if(v.onset<15.99f||v.onset>=69)continue;
        int ix=lroundf(96*v.onset)%1536;
        int j=-1;
        if(ix==0&&v.p==Wind)j=0;
        if(ix==223&&v.p==Print)j=1;
        if(ix==291&&v.p==Wind)j=2;
        if(ix==356&&v.p==Print)j=3;
        if(ix==435&&v.p==Vessel)j=4;
        if(j<0)continue;
        float d=b-v.onset;
        if(d<0||d>v.hold+.8f)continue;
        P a=at(source,r,k*(j*45-90),-38*k);
        float w=s(0,.091,d)*(1-s(v.hold,v.hold+.316,d));
        halo(a,k*7.59f,j%2?ice:sun,2.3f*w,1.37);
        P q=at(a,r,k*43*s(0,v.hold,d),-k*32*sinf(pi*sat(d/v.hold)));
        halo(q,k*4.7f,j%2?ice:opal,w*1.23f);
    }
}
void arcLamp(P p,float scale,float tilt){
    auto xyz=[&](float x,float y){return at(p,tilt,scale*x,scale*y);};
    P a=xyz(203,68),c=xyz(514,68);
    line(a,c,16*scale,ink);
    for(int i=0;i<15;i++)line(xyz(214+i*19,59),xyz(222+i*19,58),1.7f*scale,amber,.87);
    put(housing,p,1024*scale,tilt,white,{0,0});
    spool(a,0,279*scale,-motor*.454f);
    spool(c,1,284*scale,-motor*.527f);
    for(int i=0;i<3;i++){
        P o=xyz(187+i*91,395);
        put(roller[i],o,76*scale,motor*(i==1?-1.7f:1.474f));
        halo(o,7*scale,amber,pulse[Wood]+.27f);
    }
    wicket(xyz(290,231),scale,tilt);
    P gate=xyz(288,327);
    put(roller[2],gate,91*scale,-motor*3.46f);
    halo(gate,32*scale,gold,(.153f+note[Fret])*light);
    for(int i=0;i<5;i++)halo(xyz(91,208+45*i),7*scale,opal,.451f+note[Box]);
    P q=xyz(969,282);
    float power=.092f+.615f*move(13.75,17)+.641f*note[Print];
    for(int j=0;j<5;j++)halo(xyz(962,217+32*j),29*scale,amber,power*.257f);
    halo(q,66*scale,snow,power*.444f);
}
void swan(P p,float scale,float a){
    auto xy=[&](float x,float y){return at(p,a,(x-512)*scale,(y-486)*scale);};
    arcLamp(xy(193,-56),.657f*scale,a);
    put(boat,p,1024*scale,a,white,{.5f,486.f/576});
    for(int k=0;k<3;k++)halo(xy(322+k*192,376),11.5f*scale,teal,note[Body]*.933f);
    for(int k=0;k<2;k++)halo(xy(202+k*605,177),9.4f*scale,amber,light*1.48f);
    P root=xy(895,331);
    float n=a+.038f*sin(t)+swing*.741f;
    put(neck,root,400*scale,n,white,{133.f/386,421.f/506});
    P face=at(root,n,114*scale,-364*scale);
    float r=a-.173f+.113f*cosf(t)+swing*.897f;
    auto uv=[&](float x,float y){return at(face,r,(x-502)*scale*.741f,(y-183)*scale*.741f);};
    put(bill,uv(745,207),256*scale,r+.08f+.233f*pulse[Wind],warm,{.108,.27});
    put(head,face,428*scale,r,white,{78.f/577,181.f/305});
    P iris=uv(639,178);
    float lid=1-.966f*powf(.5f+.5f*cosf(t*1.574f),56);
    put(eye,iris,57*scale,r,white,{.5,.5},1,1,lid);
    halo(iris,5.5f*scale,snow,(.173f+note[Vessel])*lid);
    for(int i=0;i<5;i++)halo(uv(495+31*i,45-27*sinf(i*pi/4)),5*scale,gold,.178f+.817f*note[Wire]);
}
void wake(P centre){
    float edge=screen(centre).y;
    if(edge<190||edge>=H)return;
    for(int y=int(edge)+1;y<H;y++){
        float d=y-edge,w=s(0,86,d);
        int j=clamp(int(edge-.896f*d+5*w*sinf(.41f*d+t*3)),0,H-1);
        float u=(4+7*w)*(sinf(.26f*d+1.39f*t)+.74f*cosf(.98f*d-2.183f*t));
        for(int i=0;i<W;i++){
            C v=pic[j*W+clamp(int(i+u),0,W-1)];
            C& k=pic[y*W+i];
            k=mix(k,v*C{.65,.777,.831},.916f-.641f*w);
        }
    }
}

// Swing from the low nylon note to its reply in glass. The keepsake
// in the lens is the actual final picture off the line, not a new take.
void crossing(){
    float start=move(0,9.03f),leave=move(13.75f,22.21f);
    float lens=expf(2.693f-start*3.118f+.061f*sinf(t));
    P o={640-131*start-793*leave,360+275*lens-163*move(2,7)-247*move(7,13)};
    float wt=move(0,7.63f),pass=move(1,11),hot=note[Wire]+.621f*note[Vessel];
    const C colors[]={red,sun,teal};
    float shaft=o.x+8*lens,foot=o.y+428*lens;
    if(foot<H){
        for(int k=-22;k<22;k++){
            float v=k/22.f;
            stroke({shaft+k*lens,foot},{shaft+k*lens,726},.76f*lens,ink+blue*(.09f+.92f*lor(3+7*v)),1);
        }
    }
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
        float u=(i-o.x)/lens,v=(j-o.y)/lens;
        if(u<-258||u>297||v<-495||v>521)continue;
        float alpha=0;
        C c=signalbox.get(259.65f+u,495.48f+v,&alpha);
        if(alpha<=0)continue;
        int idx=v<-137?0:v<137?1:2;
        float y=v+(1-idx)*274.74f;
        float r2=sq(u)+sq(y);
        if(r2<101*101){
            float r=sqrtf(r2),m=.605f+.395f*sqrtf(1-sq(r/101));
            float l=.06f+.36f*(idx==0)+.441f*hot+.171f*note[Rock];
            C shot;
            if(idx==0)shot=entry.get(640+u*6.61f/m,360+y*6.61f/m);
            else if(idx==1)shot=travel.get(192+u*1.784f/m,108+y*1.784f/m);
            else shot=home.get(640+u*5.2f/m,360+y*5.2f/m);
            float groove=.948f+.052f*cosf(r*2.813f);
            float flare=lor((u+50)/12)*lor((y+34)/33);
            c=mix(c,shot*(m*groove)+colors[idx]*l*(.747f+.099f*cosf(r*1.344f))+snow*flare,s(101,92,r)*(.774f+.226f*wt));
        }
        auto& a=pic[j*W+i];a=mix(a,c,alpha);
    }
    for(int i=0;i<3;i++)disk(o.x,o.y+(i-1)*275*lens,lens*77,colors[i],(.21f*note[Wire]+.151f*note[Glow]+.111f*note[Vessel])*pass,1.24);
}
void floatglass(P p){
    for(int j=0;j<260;j++){
        float x=hash1(j*1.31f+41),r=hash1(j*19.1f+17);
        float a=fmodf(t*.041f*(.5f+x)+r,1.f);
        P q=screen(p+P{2331*(x-.5f)+64*sinf(t*.3f+14*r),-962*a});
        disk(q.x,q.y,(.9f+2*hash1(j+8))*z,j%3?gold:ice,sin(pi*a)*(.133f+.751f*hiss),.882f);
    }
}
void ferryman(float height){
    // Small travelling lights walk round the hull in the wake of Thumb.
    for(int j=0;j<62;j++){
        float k=fmodf(j*.219458f+t*.247f,1.f),m=1-k;
        P q=screen(pivot);
        float x=q.x-z*(334+567*k),d=z*(18*sinf(j*157)+21*k);
        float y=height+d;
        float r=z*(1+2.3f*hash1(j+113));
        stroke({x,y},{x+54*k,y+1},r*.607f,sun,m*(.18f+.54f*note[Heel]+.481f*note[Wash]));
        disk(x,y,r,snow,m*(.489f+note[Brush]),1.66f);
    }
}
void lighting(float x,float y,float k,float power){
    if(power<.001)return;
    for(int i=max(0,int(x));i<W;i++){
        float r=(i-x)*.344f+42*k;
        for(int j=max(0,int(y-r));j<min(H,int(y+r));j++){
            float u=(j-y)/r;
            float w=.531f+.219f*cosf(21*u+t)+.146f*sinf(43*u-2*t)+.061f*sinf(57*u+4*t);
            auto& o=pic[j*W+i];
            o=o+opal*(power*w*s(1,.65f,abs(u))*.687f);
        }
    }
    for(int j=0;j<192;j++){
        float f=fmodf(hash1(j+33)+t*(.032f+.084f*hash1(j*.842f)),1.f);
        float u=hash1(.213f*j)-.5f;
        disk(x+f*980,y+(u+.033f*sinf(t+j))*f*650,.92f+2*hash1(j),ice,power*.681f*sin(pi*f),.82f);
    }
}
void vessel(){
    float track=move(4,24),crane=move(22,36.28125),close=move(36.28125,47.844f);
    pivot={-1031+1018*track,534+8*sinf(1.626f*t)+5*note[Heel]};
    float roll=.017f*cosf(t*1.52f)+swing*.061f;
    P spindle=pivot+spin({(.657f*514+193-512)*.758f,(.657f*68-56-486)*.758f},roll);
    view=tween(P{63+46*cosf(.23f*t),316},spindle,crane);
    float v=move(32,41);
    view=view+P{(1-close)*36*v,(1-close)*55*v};
    pan=.016f*sin(t*.66f)*(1-v)-.112f*v;
    z=(.819f+.211f*track+.653f*crane+7.47f*close*close);
    ground(792-229+321*track+134*crane,378,1.364f+.641f*crane);
    if(b>4){
        P barrel=screen(pivot+spin({(.657f*968+193-512)*.758f,(.657f*282-56-486)*.758f},roll));
        lighting(barrel.x,barrel.y,z,note[Print]+.22f*move(13.75f,22));
        swan(pivot,.758f,roll);wake(pivot);ferryman(screen(pivot).y);floatglass(pivot);
    }
    if(b<22.21)crossing();
}


float rip(float x){
    return 63*sinf(x*.0049f+t*.763f)+33*cosf(x*.00265f-1.314f*t)+3*hiss*sinf(2*t+x*.068f);
}
void pupil(P c,float radius,float open,float opacity,float wheel){
    plate(objective,c,radius*2,wheel,white,opacity);
    for(int i=0;i<12;i++){
        float a=wheel+i*pi/6.f;
        P p=at(c,a,.674f*radius,0);
        float r=a+2.657f-1.063f*open;
        plate(shutter,p,1.155f*radius,r,mix(white,night,.29f),opacity,{.119,.357});
    }
    disk(c.x,c.y,radius*.228f,teal,opacity*open*light*.467f,1.417f);
}

void walking(P foot,float h,int flip,float stride,float alpha,bool shadow){
    float k=h/1264;
    auto& tex=traveller.level(.66f*h);
    float f=tex.w/848.f;
    float level=shadow?131:238+43*move(61.95f,67.821f);
    auto surface=[&](float x){return .64f*rip(x)-level*(.93f+.072f*sinf(x*.005f+t))*.5f;};
    foot.y+=surface(foot.x);
    float phase=cosf(stride);
    for(int pass=0;pass<=2;pass++){
        float dir=pass==0?-1:1;
        float shift=dir*(1+phase)*72;
        float sole=pass==0?1193:1220;
        float lift=max(0.f,-dir*sinf(stride))*68;
        float dx=(pass==0?-101:70)-shift;
        float slope=(surface(foot.x+k*dx)-surface(foot.x))/k;
        float delta=1220-sole+9-lift+slope;
        for(int j=max(0,int(foot.y-h));j<min(H,int(foot.y+51));j++)
        for(int i=max(0,int(foot.x-.51f*h));i<min(W,int(foot.x+.51f*h));i++){
            float x=flip*(i-foot.x)/k+436,y=(j-foot.y)/k+1220;
            float hinge=sat((y-909)/255.f);
            if(pass==2){
                if(y>933)continue;
                y+=21*sq(sinf(stride))*(1-s(702,903,y));
                y+=s(378,118,x)*s(272,322,y)*s(557,471,y)*46*sinf(4.36f*t+x*.025f);
                x+=21*s(622,846,y)*s(921,850,y)*sin(t*3);
            }else{
                if(y<921)continue;
                x+=shift*hinge;
                y-=delta*hinge;
                if(pass!=(x>430-.108f*(y-950)))continue;
            }
            if(x<1||x>=846||y<1||y>=1261)continue;
            float m;C c=tex.get(x*f,y*f,&m);
            if(shadow)c=mix(blue,c*C{.287,.44,.69},.66f);
            auto& a=pic[j*W+i];a=mix(a,c,alpha*m);
        }
    }
}
void release(P p,float sc,float phase,float glow){
    float r=-.178f+.094f*sinf(phase);
    float v=-.15f+.96f*cosf(phase);
    float size=sc*169;
    plate(wing[0],p,size*.59f,r-v+.19f,night,1,{.103,.853},1,-1);
    plate(bird,p,size,r,white,1,{.362,.58},1,-1);
    plate(wing[1],p,size*.664f,r-v-.226f,white,1,{.11,.853},1,-1);
    disk(p.x,p.y,4.73f*sc,amber,.393f+glow,.921f);
}
Image frames[9];
void contact(){
    for(int j=0;j<9;j++){
        Image& a=frames[j];
        a.w=384;a.h=216;a.c=3;a.a.resize(a.w*a.h*3);
        int n=j*240+(int(roundf(15*b))+2170-j*5)%240;
        if(fseek(work,n*a.a.size(),SEEK_SET)||fread(a.a.data(),1,a.a.size(),work)!=a.a.size())abort();
    }
}
void perforate(float y,float h,float speed,float entry,float shade){
    for(int i=0;i<W;i++){
        float centre=y+rip(i)*.64f,phase=(i+speed)/(1.458f*h);
        float width=h*(.93f+.072f*sinf(i*.005f+t)),v=phase-floorf(phase);
        int k=((int(floorf(phase))+900)%9);
        Image& scene=frames[k];
        float gap=abs(v-.5f);
        for(int j=max(0,int(centre-width*.507f));j<min(H,int(centre+width*.507f));j++){
            float g=(j-centre)/width;
            float e=abs(g);
            float alpha=s(.504,.494,e)*entry;
            C color=ink+gold*(.024f*note[Body]+.079f*note[Tip]);
            if(e>.41f&&e<.471f&&abs(fmodf(9*v,1.f)-.5f)<.256f){
                alpha*=.213f;
                if(e>.464f)alpha=.92f;
                color=opal;
            }else if(e>.479f||abs(e-.396f)<.006f)color=amber*.83f;
            else if(gap<.476f&&e<.38f){
                color=scene.get((v-.024f)*402,108+g*281);
                color=mix(C{11,9,18},color,.807f+.12f*note[Print]);
                color=color+C{61,57,41}*(lor((i+.37f*j-723-566*cosf(t*.871f))*.044f)*.798f);
            }
            C& c=pic[j*W+i];c=mix(c,color*shade,alpha);
        }
    }
}
void onfilm(){
    contact();
    float launch=move(46.11f,51.74f);
    float fold=move(61.95f,67.821f);
    float exit=move(75.17f,80);
    float y=556-124*fold+618*exit;
    float h=238+43*fold;
    float x=139+247*move(46,56)+149*move(56,66)+114*move(66,80);
    float lower=y+rip(x)*.64f-.485f*h;
    float shift=(b-48)*91+34*needle+71*swing;
    float hold=move(72,80);
    ground(792+(103*cosf(.201f*t)-79)*(1-hold),322+5*hold,1.283f+(.074f*sinf(.49f*t)-.062f)*(1-hold));
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
        C& c=pic[j*W+i];
        c=mix(c,c*C{.617,.738,.896},span(49,57,73,80)*s(0,392,j));
    }
    // The silver side of the stock. An early shadow becomes a real passenger.
    float sp=move(47.3f,51.1f),height=381-168*fold;
    perforate(545-216*fold-519*exit,131,3418-122*t,move(52,59),.51f);
    float ghost=span(51,55,72,76);
    float u=588+491*move(48,67);
    walking({u,545-216*fold-519*exit},height*.685f,1,6.03f*t,ghost,true);
    for(int j=0;j<13;j++){
        float k=hash1(j+72);
        disk(fmodf(528*j+183*t,1400)-60,248+k*341+26*sinf(t+j),13+k*13,opal,.16f*note[Glow]+.132f*note[Print],1.711f);
    }
    for(int k=0;k<5;k++){
        float e=k==0?wind:k==1?note[Print]:k==2?note[Vessel]:k==3?note[Tip]:note[Spark];
        float u=x-87-31*k;
        disk(u,lower-41-k*16,7+e*9,k%2?ice:sun,sp*e*1.466f,1.073f);
    }
    walking({x,y},height,1,6.248f*t,sp,false);
    perforate(y,h,shift,launch,1.09f);
    if(b<54){
        P c={640-1245*move(48,54),337+95*sinf((b-48)*.556f)};
        pupil(c,781-378*move(47,54),.52f+.268f*note[Rock],1,-.49f*motor);
    }
    if(b>57){
        float v=move(58,72);
        P p={-148+1746*move(63,79)+63*(1-v),187+75*sinf(.82f*t)};
        release({x+258+88*cosf(t)+973*exit,lower-height*.746f+26*sinf(t*2.133f)},1.047f*v,6.61f*t,note[Spark]);
        release({p.x,57+p.y},.62f*v,7.611f*t,note[Tip]);
    }
}

// Four tiny two-note shutter actions. C goes from 50:28 to 26:52,
// dropping an octave on the second outing. The next B stays in place.
// Instead of dissolving the films, lift the actual windows out of them.
float liftAt(int k){
    int ticks[]={7876,7954,9404,9482,10932,11010,12460,12538};
    for(auto n:notes)if(n.p==Vessel&&abs(n.onset*96-ticks[k])<.01f)return n.onset;
    return 200;
}
void flat(P c,int idx,float w,float r,float amount){
    if(w<2||amount<.001)return;
    P u=spin({1,0},r),v=spin({0,1},r);
    float h=w*.799f;
    for(int j=max(0,int(c.y-h));j<min(H,int(c.y+h));j++)
    for(int i=max(0,int(c.x-w));i<min(W,int(c.x+w));i++){
        float x=(i-c.x)*u.x+(j-c.y)*u.y,y=(i-c.x)*v.x+(j-c.y)*v.y;
        float g=max(abs(x)-w*.5f,abs(y)-h*.5f);
        if(g>.5f)continue;
        float a;
        C col=rooms.get(208+idx%3*416+413*x/w,175+((idx/3)%2)*351+347*y/h,&a);
        C d=mix(ink,col,a)*1.217f+gold*.04f;
        if(g>-w*.049f)d=gold*(.63f+.39f*cosf(g*.84f));
        if(g>-w*.025f)d=ink;
        if(g>-w*.013f)d=opal;
        C& k=pic[j*W+i];k=mix(k,d,s(.5,-.5,g)*amount);
    }
}
void takewing(float sc,float ox,float oy){
    auto ps=[&](float x,float y){return P{640+sc*(x-ox),360+sc*(y-oy)};};
    P source=ps(792,339);
    float launch[8]={7826,7904,9362,9440,10898,10976,12434,12512};
    for(int j=0;j<8;j++){
        float dt=liftAt(j)-launch[j]/96.f;
        float a=s(0,dt,b-launch[j]/96.f);
        if(a>0&&a<1){
            P p=source+P{j%2?59.f:-59.f,0};
            float len=54*a;
            stroke(p+P{-len,-54*a},p+P{-len,54*a},3.41f,gold,.96f);
            stroke(p+P{len,-54*a},p+P{len,54*a},3.41f,ice,.96f);
            disk(p.x,p.y,23,opal,.62f*sinf(pi*a),1.732f);
        }
    }
    for(int i=0;i<8;i++){
        float transfer=liftAt(i),e=b-transfer;
        float a=move(transfer,transfer+.58f);
        float hold=move(transfer+.03f,transfer+2.9f);
        float settle=move(transfer+4.1f,transfer+11.83f);
        int d=i%2?-1:1;
        float side=i%2?1:-1;
        if(e<-.61f)continue;
        float x=1007,y=251+52*(i/2);
        if(side<0)x=1584-x;
        P end=ps(x,y);
        P stage=ps(792+side*111,261);
        float arc=sinf(pi*hold);
        P box=tween(tween(source+P{side*59,0},stage,hold),end,settle);
        box.y-=47*arc+41*sinf(pi*settle);
        float w=28+hold*116-112*settle;
        float angle=side*.25f*sinf(3*t+d)*(1-settle);
        P q=at(box,angle,0,-w*.681f);
        P p=at(q,angle,side*56*s(0,3,e),-68*move(transfer+7,transfer+11));
        p.y-=851*move(transfer+9,transfer+13);
        float leave=s(8,10,e);
        if(e<10){
            for(int k:{-1,1}){
                P corner=at(box,angle,k*w*.45f,-w*.363f);
                stroke(corner,p,1.66f,amber,(1-leave)*a);
            }
        }
        flat(box,i,w,angle,a);
        if(e<14)release(p,.81f*a,t*7.173f+i,note[Spark]);
        disk(box.x,box.y,11+.11f*w,opal,(.297f*settle+.848f*lor(e*3))*a,2.41f);
    }
}
void palace(){
    float pull=move(80,92),sail=move(87,124),punch=move(103,112)*(1-move(112,126));
    float ox=792+89*sinf(t*.354f)*punch,oy=327-4*pull;
    float sc=1.283f-.15f*pull+.629f*punch;
    ground(ox,oy,sc);
    view={ox,oy};z=sc;pan=0;
    for(int i=0;i<2;i++)for(int j=0;j<31;j++){
        P p=screen({i?1041.f:543.f,226+j*7.17f});
        disk(p.x,p.y,2.68f*sc,j%2?snow:sun,(.29f+.87f*note[Spark])*(.68f+.33f*sinf(.42f*j+t*6)),2.75f);
    }
    float sx=-144+1926*sail;
    pivot={sx,571+4.8f*sinf(t*1.52f)};
    float roll=.023f*sinf(t*2.13f);
    float k=.347f-.132f*punch;
    P barrel=screen(pivot+spin({(.657f*968+193-512)*k,(.657f*282-56-486)*k},roll));
    P to=screen({792,336});
    float power=move(92,96)*(1-move(106,113))*(.317f+.462f*note[Print]+.39f*note[Wind]);
    if(power>.002f){
        for(int j=0;j<158;j++){
            float v=j/157.f;
            stroke(barrel,to+P{(v-.5f)*272*sc,0},1.84f,sun,power*(.091f+.041f*cosf(v*72+t)));
        }
        disk(barrel.x,barrel.y,29,snow,power,1.37);
    }
    swan(pivot,k,roll);wake(pivot);ferryman(screen(pivot).y);
    floatglass(pivot);takewing(sc,ox,oy);
}

// The E exposed in two registers: at the join, the last two delivery
// birds let go. The strip leaves the gate. A is still in the string when
// the same A comes on in the glass; settle onto the exact first picture.
void lastLight(){
    float enter=move(131.7f,136.51f);
    float first=13105/96.f,turn=13298/96.f,last=13441/96.f,rise=13472/96.f;
    float x=640+1163*(1-enter),y=405-enter*42;
    float z=(.438f+.097f*enter)*(1+.348f*move(first,turn));
    float lens=z*(1+11.812f*move(rise,143.62f));
    float height=y+275*lens*(1-move(first,turn))-275*lens*move(turn,rise);
    float open=move(141,143.96f);
    float bound=height+416*lens;
    if(bound<H){
        stroke({x,bound},{x,721},25*lens,ink,1);
        stroke({x-7,bound},{x-7,721},4*lens,blue,.671f);
    }
    float amberLight=lightE*(1-A),go=A;
    for(int j=0;j<H;j++)for(int i=max(0,int(x-260*lens));i<min(W,int(x+301*lens));i++){
        float u=(i-x)/lens,v=(j-height)/lens;
        if(v<-495||v>521)continue;
        float alpha=0;
        C c=signalbox.get(259.65f+u,495.48f+v,&alpha);
        if(alpha<=0)continue;
        int idx=v<-137?0:v<137?1:2;
        float h=v+(1-idx)*274.74f;
        float r2=sq(u)+sq(h);
        if(r2<101*101){
            float r=sqrtf(r2);
            float m=.598f+.402f*sqrtf(1-sq(r/101));
            float power=idx==0?(1-go):idx==1?amberLight:go*(1-.949f*open);
            C shade=idx==0?red:idx==1?sun:teal;
            float factor=lens*(1+open*(1-open)*.327f);
            C room=home.get(640+u*factor/m,360+h*factor/m);
            C g=shade*power*(.95f+.153f*cosf(r*1.783f));
            float spec=lor((u+41)/13)*lor((h+53)/29);
            if(idx!=2)g=g+travel.get(192+1.88f*u/m,108+1.93f*h/m)*.269f;
            else g=g+room*m*(.38f+.39f*highA+.273f*open);
            c=mix(c,g+snow*spec,s(101,92,r)*.902f);
        }
        auto& a=pic[j*W+i];a=mix(a,c,alpha);
    }
    disk(x,height,73*lens,gold,amberLight*.216f,1.373f);
    disk(x,height+275*lens,76*lens,teal,go*(1-open)*.529f,1.293f);
    if(b>133&&b<142){
        float take=move(133,first);
        float depart=move(turn,last+.88f);
        float yb=538+217*(1-take)-267*move(first,turn)-297*depart;
        float root=580+34*cosf(t*3)+985*depart;
        for(int k=0;k<100;k++){
            float v=k*.01f,h=(v-1)*.45f;
            float dx=687*(v-1);
            float dy=75*sinf(5*v+2*t)*(1-v)+126*(v-1);
            float w=1-depart;
            float a=s(0,.16f,v)*(1-echo)*take;
            P pos={root+dx,yb+dy};
            P q={pos.x+7,pos.y+2+4*cosf(t+v*5)};
            stroke(pos,q,16*w,ink,a);
            if(k%6<4)stroke(pos,q,8*w,k%12<6?blue:sherry,.612f*a);
            if(k%2==0)for(int j:{-1,1}){
                P dot=pos+P{0,j*12.f};
                stroke(dot,dot+P{6,0},2.351f,amber,a);
            }
            if(k%4==0){
                float glint=sin(pi*v)*(.261f+echo*.524f);
                disk(pos.x,pos.y+98*echo*h,1.77f+4.24f*v,opal,glint,1.813f);
            }
        }
        float scale=2.13f*take*(1+.168f*echo);
        release({root,yb},scale,4.83f*t+echo*1.53f,note[Wire]);
        if(echo>0)for(int j=0;j<68;j++){
            float k=hash1(j*1.66f+3);
            P d=spin({k*487*depart,0},j*1.73f);
            disk(root+d.x,yb+d.y,2.79f+3*k,ice,echo*(1-depart),1.49f);
        }
    }
}
void render(int f){
    music(f);if(b<47.5f)vessel();else if(b<80)onfilm();else {palace();if(b>131)lastLight();}finish(f);
}
int main(int argc,char**argv){load();for(int i=1;i<argc;i++)render(atoi(argv[i]));return 0;}
