// The Horse Painter. Towpath v10d1.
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





enum Part{Post,Pawl,Kite,Far,Rope,Bank,Reed,Wake,Foot,Sweep,Stone,Leather,Sleeve,Chain};
Image sky;
Mip neck,cheek,eye[2],ear[2],feather[3],barrel,tail,upper[2],shin[2],shoe[2],box,brush,fan,arch,lily,room;
void load(){
 sky.read(1376,768);
 Image a;
 a.read(1504,846,4);
 cheek.crop(a,523,56,406,335);
 for(int j=0;j<2;j++){
    eye[j].crop(a,566+115*j,434,96,76);
    ear[j].crop(a,845+77*j,395,76,166);
 }
 for(int j=0;j<3;j++)feather[j].crop(a,345+53*j,284,53,266);
 for(int j=413;j<a.h;j++)for(int i=487;i<651;i++)a.a[4*(j*a.w+i)+3]=0;
 neck.crop(a,0,0,428,550);
 a.read(1536,864,4);
 for(int y=147;y<184;y++)for(int x=843;x<871;x++)a.a[4*(y*a.w+x)+3]=0;
 barrel.crop(a,15,10,624,345);tail.crop(a,4,351,606,223);
 for(int j=0;j<2;j++){
    upper[j].crop(a,646+179*j,8,166,261);
    shin[j].crop(a,640+j*97,271,84,211);
    shoe[j].crop(a,848,283+j*132,156,131);
 }
 a.read(1344,756,4);
 box.crop(a,0,7,1024,454);brush.crop(a,0,462,1016,97);
 a.read(1200,675,4);
 fan.crop(a,0,40,683,502);arch.crop(a,688,30,320,219);lily.crop(a,703,280,303,188);
 a.read(1328,747,4);room.crop(a,682,27,214,217);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr C amber{255,187,82},snow{191,233,255},sherry{242,63,33},ink{24,19,31};
float note[14],pulse[14],z,pan;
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

P mare,bit,girth,forehead,hoof[4],ears,paintbox;
float trot,pitch,pace,scaleM,flight;
P horse(float x,float y){return mare+spin({(x-330)*scaleM,(y-198)*scaleM},pitch);}
void stride(int index){
    int j=index&1;
    bool far=index<2;
    P thigh=horse(j?153:495,j?184:201);
    float phase=pace+(j?.342f:0)+(far?.5f:0);
    float u=phase-floorf(phase);
    float lift=s(0,.26,u)*s(.563f,.253f,u);
    float dx=cosf((1-u)*2*pi+pi);
    float ground=508+8*note[Stone];
    P ankle=thigh+P{scaleM*((j?-36.f:22.f)+dx*108*trot+(far?-31.f:31.f)*(1-trot)),ground-thigh.y-scaleM*(44+99*trot*lift)};
    ankle=tween(ankle,thigh+spin({0,247*scaleM},(j?.81f:-.801f)+.37f*dx),flight);
    P knee=joint(thigh,ankle,146*scaleM,145*scaleM,j?1:-1);
    C m=far?C{.475,.512,.651}:white;
    float k=scaleM;
    put(upper[j],thigh,166*k,angle(knee-thigh),m,{.5f,77.f/261},1,1,len(knee-thigh)/(146*k));
    put(shin[j],knee,84*k,angle(ankle-knee),m,{.5f,34.f/211},1,1,len(ankle-knee)/(145*k));
    float a=.015f+.612f*lift*trot+flight*(j?.49f:-.483f);
    put(shoe[j],ankle,156*k,a,m,{68/156.f,30/131.f},1,1,.761f);
    hoof[index]=ankle+spin({7,64},a)*k;
}
void gilded(int j){
 float opened=0;
 for(auto n:notes)if(n.p==Wake&&n.pitch==72){
    if(n.onset<75)opened+=move(n.onset,n.onset+n.hold);
    else opened+=.18f*span(n.onset,n.onset+.35f,n.onset+n.hold,n.onset+n.hold+2);
 }
 opened*=1-move(89.7575,95.33);
 if(opened<=0)return;
 float wave=sinf(5.66f*t+.476f*j);
 float w=(j?283:231)*opened;
 float a=pitch+(j?-.639f:-.228f)+(j?.368f:.182f)*wave+.092f*note[Far];
 P root=horse(j?328:366,j?177:152);
 float fanout=.092f+.908f*min(1.f,opened);
 put(fan,root,w*fanout,a,j?white:cool,{.495,.902},1,1,(1+.22f*wave)/fanout);
 halo(root,w*.073f,amber,.227f+.47f*note[Far]);
 for(int i=0;i<19;i++){
    P p=root+spin({0,-w*.623f},a+(i-9)*.099f);
    halo(p,1.317f*opened,sun,.591f*note[Chain]);
 }
}
void equine(){
 float k=scaleM;
 stride(0);stride(1);gilded(0);
 float tailwave=.129f*sinf(t*5.337f)+.073f*note[Far];
 put(tail,horse(68,139),606*k*.712f,pitch-.519f+tailwave,white,{.953,.364},1,1,.959f,-.366f+tailwave);
 put(barrel,mare,624*k,pitch,white,{315/624.f,188/345.f});
 stride(2);stride(3);gilded(1);
 P shoulder=horse(492,198);
 float lower=.102f*sinf(4*pi*pace)*trot+.064f*note[Post]+.071f*note[Pawl]-.097f*note[Kite];
 float a=pitch-.186f+lower;
 float nk=k*.803f;
 put(neck,shoulder,428*nk,a,white,{164/428.f,414/550.f});
 P poll=shoulder+spin({197,-297},a)*nk;
 float h=pitch+lower*1.24f+.13f*note[Wake]-.119f*note[Sweep]+.093f*sinf(t*1.77f);
 float hk=.713f*k;
 auto head=[&](float x,float y){return poll+spin({x-619,y-145},h)*hk;};
 for(int j=0;j<2;j++){
    put(ear[j],head(620+45*j,107),76*hk,h+(j?.319f:-.298f)+.137f*note[Reed]+.117f*sinf(4.13f*t+j),white,{.5,.85});
 }
 for(int j=0;j<3;j++){
    float a2=h+(j-1)*.35f-.48f+.092f*sinf(5.02f*t+j);
    put(feather[j],head(649,135),53*hk,a2,white,{.51,.92},1,1,1.13f,.083f*note[Chain]);
 }
 put(cheek,poll,406*hk,h,white,{96/406.f,89/335.f});
 float blink=0;
 for(auto n:notes)if(n.p==Pawl)blink=max(blink,span(n.onset-.097f,n.onset+.037f,n.onset+.128f,n.onset+.305f));
 P iris=head(718,178);
 put(eye[0],iris,96*hk,h,white,{.5,.5},1-blink,1,1-.95f*blink);
 put(eye[1],iris,96*hk,h,white,{.5,.5},blink);
 bit=head(773,299);ears=head(650,73);forehead=iris;girth=horse(153,184);
 P last=bit;
 for(int j=1;j<=61;j++){
    float u=j/61.f;
    P p=tween(bit,horse(456,110),u)+P{0,61*sinf(u*pi)+sin(2*pi*u+t*4.22f)*6*u*(1-u)};
    line(last,p,1.29f,ink);line(last-P{0,1.2f},p-P{0,1.2f},.44f,amber);last=p;
 }
 halo(horse(249,64),8,sun,.314f+.316f*note[Pawl]);
 halo(iris,2*hk,snow,.332f*note[Wake]);
}

float draw,orient,boatSize,dist;
P anchor,tip;
C bankview[N];
void canal(){
    float warmth=.819f+.117f*note[Bank]+.073f*note[Kite];
    float glint=.224f*note[Foot]+.078f*note[Chain];
    P dx=spin({1/z,0},-pan);
    for(int j=0;j<H;j++){
        P p=from({0.f,float(j)});
        for(int i=0;i<W;i++,p=p+dx){
            float x=688+654*tanhf((p.x-728+dist)*.001266f);
            float dy=p.y-416;
            float y=445+dy*.882f;
            if(y<0)y=-y*.153f;
            float ripple=0;
            if(dy>0){
                ripple=(sinf(.033f*x+dy*1.211f+t*2.112f)+sinf(.069f*x+dy*.213f-t*2.08f))*(.55f+glint);
                x+=ripple*dy*.068f;y+=4*ripple;
                if(y>714)y=714+47*tanhf((y-714)*.02f);
            }
            C col=sky.get(x,y);
            C c=col*C{warmth,.812f,.921f}+C{9,8,12};
            float l=(col.r+col.g*2+col.b)*.25f;
            float grain=hash1((i+1801*j)%2167);
            float paper=.97f+.081f*grain;
            float wet=s(435,540,p.y);
            C wash=C{.947f,.847f,.673f}*((.65f*l+93)*paper);
            float edge=(p.x-584)*.00213f+.093f*sinf(p.y*.043f)+.217f*sinf(.006f*p.y)+.053f*grain;
            float paint=max(move(16.52f,19.285f),s(-.09,.05,edge+2.312f*draw-1.412f));
            c=mix(wash,c,paint);
            pic[j*W+i]=c+snow*(wet*sq(max(0.f,ripple-1.179f))*glint);
        }
    }
    for(int j=0;j<154;j++){
        float x=1510*hash1(j+37)-92;
        float u=fmodf(t*.113f+hash1(j+178),1.f);
        float y=431-271*u;
        P p={x+22*cosf(1.88f*t+j),y};
        halo(p,.45f+hash1(j+54)*1.266f,sun,(.146f+.428f*note[Reed])*sinf(pi*u));
    }
}
P point(float x,float y){
    return paintbox+spin({x-460,y-426},orient)*boatSize;
}
void punt(){
    for(int i=0;i<4;i++){
       float x=339+37*i;
       line(point(x,283),point(x+33,91),1.621f,ink);
       line(point(x,90),point(x,290),1.11f,amber);
    }
    put(arch,point(426,178),342*boatSize,orient,white,{.5,.5});
    for(int i=0;i<13;i++){
       float a=i*pi/12;
       P q=point(425-151*cosf(a),268-168*sinf(a));
       halo(q,2.218f,amber,.187f+note[Stone]+pulse[Chain]);
    }
    put(box,paintbox,1024*boatSize,orient,white,{460/1024.f,419/454.f});
    for(int j=0;j<9;j++){
       float v=note[Sweep]+.31f*note[Kite]+pulse[Pawl];
       P p=point(261+j*46,335);
       float chosen=(j*37%9)*.163f;
       v+=span(95+chosen,101,114,120)*(.576f+.571f*cosf(4*t+1.15f*j));
       halo(p,4,snow,v*.55f);
    }
    for(int j=0;j<28;j++){
       float x=139+j*23;
       float y=397-14*sq((x-437)/355.f);
       halo(point(x,y),1.267f,amber,.61f+note[Stone]);
    }
    for(P p:{point(353,217),point(460,144)})halo(p,13*boatSize,amber,.379f+.631f*note[Post]);
    anchor=point(941,200);
}
// Sweep starts the D, C and G; the developing edge remains fixed
// at the change of hands and the bow carries it the rest of the way.
float transfer(){
    float m=0;
    for(auto n:notes){
        if(n.onset<4||n.onset>16)continue;
        if(n.p==Sweep)m+=move(n.onset,n.onset+n.hold)*.12f;
        if(n.p==Post&&n.pitch==62)m+=move(n.onset,n.onset+n.hold)*.04f;
        if(n.p==Wake&&n.onset>9)m+=move(n.onset,n.onset+n.hold)*.16f;
    }
    return sat(m);
}
void reveal(){
    if(draw>=1)return;
    P dx=spin({1/z,0},-pan);
    for(int y=0;y<H;y++){
        P p=from({0.f,float(y)});
        for(int x=0;x<W;x++,p=p+dx){
            int i=x+y*W;
            C c=pic[i],o=bankview[i];
            if(c.r==o.r&&c.g==o.g&&c.b==o.b)continue;
            float diff=abs(c.g-o.g)+abs(c.r-o.r)+abs(c.b-o.b);
            float grain=hash1((x*17+y*431)%5867);
            float d=(p.x-tip.x)+.12f*(p.y-tip.y)+7*grain+7*sinf(p.y*.217f)+2*sinf(p.y*.391f);
            float alpha=s(-9,15,d);
            float stain=s(-72,-2,d)*(1-alpha);
            C trace=mix(C{22,55,82},C{239,187,83},grain);
            pic[i]=mix(mix(o,trace,stain*sat(diff/49)),c,alpha);
        }
    }
}
void cord(){
    float taut=0;
 for(auto n:notes)if(n.pitch==62&&n.onset>=30.56f&&n.onset<=33.2f&&(n.p==Pawl||n.p==Wake||n.p==Kite||n.p==Sweep))taut+=.25f*move(n.onset,n.onset+n.hold);
    if(taut<.001f)return;
    P last=anchor;
    halo(girth,4.711f,amber,.518f*taut);
    for(int i=1;i<=88;i++){
       float u=i/88.f;
       P q=tween(anchor,girth,u)+P{0,(28+37*(1-note[Rope])+13*cosf(4.17f*t+u*7))*sinf(u*pi)};
       if(u<=taut){
          line(last,q,1.84f,ink);line(last-P{0,1.53},q-P{0,1.53},.87f,amber);
          if(i%2==0)halo(q,1.821f,sun,.191f+.726f*note[Chain]);
       }
       last=q;
    }
}
void wake(){
 // Pigment knocked off by a hoof becomes a lily. The second sweep of
 // brush and flute leaves a row of these lights behind the excursion.
 float k=move(44.5,48.5);
 if(k<=0)return;
 for(auto n:notes){
    if(n.p!=Foot&&n.p!=Stone&&n.p!=Sweep)continue;
    float age=b-n.onset;
    if(age<0||age>17||n.onset<45)continue;
    float x=(n.p==Sweep?644.f:n.p==Stone?336.f:1016.f)-56*age;
    float y=541+47*hash1(int(n.onset*211))+11*sinf(.97f*t+.31f*n.onset);
    float amp=s(0,1.38f,age)*s(16.9f,9.7f,age)*k;
    float r=amp*(n.p==Sweep?130:71);
    if(n.p!=Foot||n.pitch==36||n.pitch==34){
       put(lily,{x,y},r,.038f*sinf(t*2+n.onset),white,{.5f,.837f});
       halo({x,y-.223f*r},r*.086f,amber,.427f+.649f*pulse[Stone]);
    }
    if(age>6)continue;
    for(int j=0;j<4;j++){
       float width=(163+31*j)*age*.324f;
       P last={x+width,y};
       for(int l=1;l<=48;l++){
          float a=2*pi*l/48;
          P p={x+width*cosf(a),y+width*.129f*sinf(a)};
          line(last,p,.77f,j%2?ice:amber,k*.386f*(1-age/6));
          last=p;
       }
    }
 }
 for(P p:hoof)for(int i=0;i<24;i++){
    float u=fmodf(hash1(i+77)+t*1.886f,1.f);
    P l=p+P{-u*(62+37*hash1(i+34)),-sin(u*pi)*(18+39*hash1(i+81))};
    float g=s(451,513,p.y)*k*(1-u)*(.287f+.571f*note[Leather]);
    halo(l,.917f+hash1(i+51)*1.43f,i%4?ice:amber,g);
 }
}
void mirror(){
    copy(pic,pic+N,blur);
    P dx=spin({1/z,0},-pan);
    for(int j=0;j<H;j++){
       P p=from({0.f,float(j)});
       for(int i=0;i<W;i++,p=p+dx){
          float y=p.y-508;
          if(y<0)continue;
          float w=sinf(.041f*p.x+y*.552f+t*3.287f)+cosf(.017f*p.x+1.418f*y-t*2);
          P q=screen({p.x+w*(1.16f+.087f*y),512-y*1.048f+w*(.061f*y+.914f)});
          if(q.x<0||q.x>W-2||q.y<0||q.y>H-2)continue;
          float x=q.x,v=q.y;
          int m=int(v)*W+int(x);
          C c=mix(mix(blur[m],blur[m+1],x-int(x)),mix(blur[m+W],blur[m+W+1],x-int(x)),v-int(v));
          float a=.53f+.134f*w+.13f*note[Wake];
          pic[j*W+i]=mix(pic[j*W+i],c*cool,s(0,18,y)*s(0,66,q.y)*a);
       }
    }
}
void render(int f){
 t=f/33.f;b=f/15.f;
 for(int i=0;i<14;i++){
    note[i]=drive(i,.111f,.592f);
    pulse[i]=drive(i,.073f,.211f,0);
 }
 draw=transfer();
 dist=-252+move(17,117)*412;
 float catchup=move(22,48);
 trot=move(17,21)*.337f+move(46.55f,50)*.663f;
 float travel=move(30,66);
 flight=span(75.7375,80.8025,89.7575,95.33);
 scaleM=.627f-.068f*travel;
 pace=.217f*b;
 // A held bass becomes a walking pattern and the drums come back.
 for(auto n:notes)if(n.p==Foot&&n.onset>=48){
    pace+=.292f*move(n.onset-.449f,n.onset+n.hold+.29f);
 }
 pitch=-.011f-.032f*note[Wake]+.029f*note[Far]+.037f*sinf(2*pi*pace)*trot-.163f*flight;
 orient=.026f*cosf(1.234f*t)-.054f*note[Stone]-.017f*note[Foot];
 boatSize=.541f-.104f*travel;
 mare={768+142*catchup+31*sinf(t*.718f),513-287*scaleM-86*flight+12*note[Leather]+8*sinf(4*pi*pace)*trot};
 paintbox={293+33*sinf(.718f*t+.521f)-86*(1-catchup),501+6*sinf(t*1.517f)+11*pulse[Pawl]};
 tip={1213-903*draw,251+136*sin(4*pi*draw)-55*note[Sweep]+67*note[Wake]};
 float lead=move(0,4.8975f);
 tip=tween(point(347,259),tip,lead);
 P rest=point(623,254);
 tip=tween(tip,rest,move(16.52f,21.753f));
 float pick=span(29,30.56,45.241,49.6);
 float take=0;
 for(auto n:notes){
    if(n.pitch!=62||n.onset<30.56||n.onset>33.2)continue;
    if(n.p==Pawl||n.p==Wake||n.p==Kite||n.p==Sweep)take+=.25f*move(n.onset,n.onset+n.hold);
 }
 P target=tween(point(941,200),horse(153,184),take);
 tip=tween(tip,target,pick);
 tip.y+=58*sinf(take*pi)*pick;
 float pass=span(42.72,45.195,46.505,49.71);
 tip=tween(tip,horse(334,145),pass);
 view={346,402};z=2.381;
 auto frame=[&](float a,float d,P u,float zoom){
    view=tween(view,u,move(a,d));z+=(zoom-z)*move(a,d);
 };
 frame(0,4.8,{874,320},1.177);
 frame(8.49,15.382,{689,309},1.101);
 frame(16.52,19.33,horse(703,-27),2.153);
 frame(20.08,23.33,horse(729,-59),2.368);
 frame(24,29,{586,352},1.072);
 frame(29.47,31.2,tip,1.831);
 frame(34.97,38.7,horse(368,161),1.427);
 frame(40.15,43.21,tip,1.743);
 frame(45.18,48.04,{639,345},1.013);
 frame(50.65,53.83,horse(326,478),2.057);
 frame(56.17,60.4,{684,398},.938);
 frame(62.83,66.4,horse(700,-25),2.484);
 frame(67.59,70.13,horse(303,43),1.853);
 frame(71.67,76.3,{704,311},.978);
 frame(78,81.64,{693,278},.922);
 frame(86,91,horse(332,134),1.187);
 frame(91.99,95.54,horse(231,327),1.537);
 frame(96,100.65,paintbox+P{94,-85},1.837);
 frame(101.12,105.28,paintbox+P{-16,-97},3.914);
 frame(107,112,{640,361},.971);
 frame(114,120,horse(678,-51),2.131);
 pan=.029f*sinf(t*.716f)+.068f*note[Sleeve];
 view.y+=6*sinf(1.801f*t)+11*pulse[Leather];
 canal();punt();
 if(draw>0){
    if(draw<1)copy(pic,pic+N,bankview);
    equine();reveal();cord();
 }
 float a=.884f+.239f*sinf(2.77f*t)+.089f*move(2,4.85f)-.297f*note[Sweep];
 a=tween({a,0},{.376f,0},move(15.441,19.282)).x;
 a+=.857f*pick+.065f*sinf(4.371f*t);
 float putaway=move(48.71,52);
 a+=(1.292f-a)*putaway;
 put(brush,tip,396-261*putaway+37*note[Sweep],a,white,{.969,.438},1,1,1,.077f*note[Wake]);
 halo(tip,13,amber,.11f+.641f*note[Sweep]+.213f*note[Post]);
 mirror();wake();
 // The last brush stroke frees the room that was under the saddle.
 // The returning flute notes carry it back along the gold cord.
 float born=move(91.9725,93.2825);
 if(born>0){
    float progress=0;
    for(auto n:notes)if(n.p==Kite&&n.onset>96)progress+=move(n.onset,n.onset+n.hold)/3;
    float end=move(100.9375,102.2575);
    P p=tween(horse(331,173),horse(153,184),move(93.2825,95.49));
    p=tween(p,anchor,progress);
    p.y+=59*sinf(progress*pi);
    P shelf=point(428,196);
    p=tween(p,shelf,end);
    p.y-=64*sinf(pi*end);
    float size=born*(47+13*end+7*note[Far]);
    if(end>.9f)line(point(424,72),p,1.041f,amber,move(102.021,102.34));
    float turn=.132f*sinf(2.684f*t)+.493f*pulse[Chain];
    put(room,p,size,turn,white);
    halo(p,size*.283f,amber,.126f+.118f*note[Far]);
    for(int i=0;i<76;i++){
       float u=fmodf(hash1(i+284)+t*.631f,1.f);
       float a=2*pi*hash1(i+514)+u;
       P q=p+spin({size*(.43f+u*.531f),0},a)+P{0,32*u*u};
       halo(q,.741f+hash1(i+8),sun,born*(1-u)*.919f);
    }
 }
 finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
