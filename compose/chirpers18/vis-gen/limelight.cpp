// The Catch. The Long Way Round, v10d3.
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




enum Part {Glass,Film,Under,Haze,Mist,Water,Thumb,Print,Kick,Skin,Fold,Silk,Sweep,Round,Trace,Spoke,Rim,Catch};
Image sky;
Mip wheel,car[3],foot,wing,pearl,phase[4],stage,curtain;
struct Costume{
 Mip mask,coat,limb[4],palm,shoe,bar,star,scarf;
 void read(){
    Image a;a.read(1440,810,4);
    mask.crop(a,11,5,368,356);coat.crop(a,414,45,192,292);
    for(int k=0;k<4;k++)limb[k].crop(a,628+91*k,22,82,k<2?213:277);
    palm.crop(a,646,326,88,110);shoe.crop(a,831,337,144,99);
    bar.crop(a,12,508,488,63);star.crop(a,478,386,136,125);
    scarf.crop(a,38,390,379,113);
 }
} costume[2];
void load(){
 sky.read(1376,768);Image a;a.read(1536,864,4);
 wheel.crop(a,12,12,552,552);
 for(int i=0;i<3;i++)car[i].crop(a,692,9+178*i,210,171);
 for(auto& m:costume)m.read();
 a.read(1328,747,4);wing.crop(a,48,8,416,431);
 a.read(1328,747,4);pearl.crop(a,682,27,214,217);
 for(int i=0;i<4;i++)phase[i].crop(a,675+i*77,275,76,76);
 a.read(1328,747,4);foot.crop(a,232,175,560,400);
 a.read(1376,774,4);stage.crop(a,13,5,634,553);curtain.crop(a,709,67,265,379);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
}
constexpr C amber{255,187,82},snow{191,233,255},sherry{242,63,33},ink{24,19,31};
float note[18],pulse[18],z,pan,clockhand,nightfall;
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
constexpr P hub={640,306};
struct Player{
 int side,k;
 float ang,size,lean,yaw,reach,release,opening;
 P hip,head,shoulder[2],wrist[2],elbow[2],bar;
 P body(float x,float y)const{return hip+spin({x*yaw*size,y*size},ang);}
 void pose(int id,float contact,float tangle,float hold){
    k=id;side=id?-1:1;
    float q=side;
    float drift=sinf(.971f*t+q*.337f);
    float air=note[Under]*11+7*note[Water]+6*note[Thumb];
    float ripple=14*sinf(1.767f*t+q*.319f)+5*note[Silk];
    float lift=span(53,58,80.81,90.25);
    float arc=move(171,193);
    float change=move(65.42,75.16)-move(143.58,152.618);
    // Cross through the hub on different arcs. The winged room stays central.
    size=.489f+.033f*drift-.057f*lift;
    float cross=1-2*change;
    yaw=q*(1-2*s(.31f,.69f,change));
    side=yaw>=0?1:-1;
    reach=abs(yaw);
    release=max(span(56.39f+id*3,57.66f+id*3,66.044f+id*3,67.331f+id*3),
                span(112+id*2,113+id*2,119.14+id*2,120+id*2));
    release=max(release,span(65.51,67.913,72.14,74.516));
    release=max(release,span(143.25,145.2,150.99,152.682));
    opening=tangle;
    float dx=341+(21*drift+14*note[Film])*(1-contact)-217*contact;
    dx+=56*move(202.78,204.47);
    dx-=51*release+93*hold;
    hip={640-q*dx*cross,353+ripple+air+q*(134*sinf(pi*change)+25*lift)-54*arc-39*release};
    float tumble=move(57.9+id*3,65.9+id*3)+move(113+id*2,119+id*2);
    ang=q*(.136f*drift+.087f*note[Kick]+.129f*contact+.147f*lift+.051f*note[Round]+(tumble-roundf(tumble))*2*pi);
    head=body(0,-282);
    for(int j=0;j<2;j++)shoulder[j]=body(j?58:-58,-174);
    lean=.16f*q*drift+.106f*note[Fold];
    wrist[0]=body(-163,-364);
    P high={640-427*q*cross+24*sin(t*2.019f+q),42+39*cosf(t*2.2f+q)};
    wrist[0]=tween(wrist[0],body(-191,-208-71*drift),release);
    bar=tween(wrist[0]+spin({-yaw*16,-14},lean),high,release);
    P open=body(253,-207-67*drift-35*pulse[Skin]-37*note[Spoke]);
    P goal={640-yaw*7,249+yaw*3*sinf(t*3.5f)-34*arc};
    wrist[1]=tween(open,goal,contact);

    if(tangle>0)wrist[1]=tween(wrist[1],body(177,-349),tangle);
    wrist[1]=tween(wrist[1],P{640-145*yaw,295+17*cosf(t*1.75f)},hold);
    for(int j=0;j<2;j++){
       P a=shoulder[j],dest=wrist[j];
       P d=dest-a;
       if(len(d)>251*size)wrist[j]=a+d*(251*size/len(d));
       elbow[j]=tween(tween(a,wrist[j],.5),joint(a,wrist[j],130*size,122*size,j==1?side:-side),reach);
    }
 }
 void segment(int i,P a,P e){
    float length=i==0?130:i==1?122:i==2?191:193;
    float stretch=len(e-a)/length/size;
    put(costume[k].limb[i],a,82*size,angle(e-a),white,{.5f,41.f/(i<2?213:277)},1,side,stretch);
 }
 void draw(){
    auto& c=costume[k];
    float q=yaw;
    // The bar is connected to a pair of independently lit fly lines.
    for(int j:{-1,1}){
       P end=bar+spin({j*156*size,0},lean);
       P a={end.x-116*q*cosf(t*.712f),-392};
       line(a,end,1.78f,ink);
       line(a+P{1,0},end+P{1,0},.517f,amber);
    }
    put(c.bar,bar,361*size,lean);
    float flutter=sin(4.19f*t)+note[Sweep];
    put(c.scarf,body(-15,-184),366*size*reach,ang-q*(.498f+flutter*.233f),white,{.058f,.5f},1,-side,1,.134f*flutter);
    for(int j:{-1,1}){
       float phase=sin(1.679f*t+.31f*q);
       float r=q*(j<0?1.014f+.521f*phase:.021f-.147f*phase)+j*(1-reach)*.271f+j*release*.733f;
       P a=body(28*j,0);
       P knee=a+bottom(ang+r,191*size);
       P foot=knee+bottom(ang+r+q*(.551f+.309f*j+.267f*phase+.278f*pulse[Kick]+.239f*opening),193*size);
       segment(2,a,knee);segment(3,knee,foot);
       put(c.shoe,foot,144*size,ang+r,white,{.278,.354},1,side);
    }
    float narrow=.357f+.643f*reach;
    put(c.coat,hip,192*size*narrow,ang,white,{.5f,245/292.f},1,side,1/narrow);
    for(int j:{0,1}){
       segment(0,shoulder[j],elbow[j]);segment(1,elbow[j],wrist[j]);
       put(c.palm,wrist[j],88*size,angle(wrist[j]-elbow[j]),white,{.5,.227},1,side);
    }
    float look=ang+q*(.067f*note[Rim]+.085f*sinf(t*1.13f)+.131f*note[Trace]);
    float tilt=.197f+.803f*reach;
    put(c.mask,head,331*size*tilt,look,white,{.5,.5},1,side,1/tilt);
    if(reach<.49f)put(c.star,head,116*size*tilt,look,white,{.5,.5},1-s(0,.49f,reach),side,1/tilt);
    if(release>.01f){
       for(int j=0;j<42;j++){
          float u=fmodf(1.279f*t+hash1(j+674),1.f);
          float r=68*u;
          P p=body(-175*u,-193)+P{q*93*u,r*(hash1(493+j)-.5f)};
          halo(p,1.318f+1.473f*hash1(62+j),k?snow:sun,release*(1-u)*.948f);
       }
    }
    halo(body(0,-36),6,k?ice:amber,.33f+.733f*pulse[Spoke]);
    halo(head+spin({q*17,-31},look),4,k?ice:amber,.441f*note[Glass]);
    if(release<.988f){
       // Slim folded fingers on the near side of the wooden bar.
       for(int i=0;i<4;i++){
          P p=bar+spin({16*q+(i-1.5f)*4.37f,1.21f},lean);
          line(p+spin({-.71f,-6.44f},lean),p,1.78f,{255,246,232},1-release);
       }
    }
 }
} sunman,moonman;
void theatre(){
 P delta=spin({1/z,0},-pan);
 float l=.748f+.201f*note[Haze]+.154f*note[Mist];
 C skycol=mix(white,C{.359,.493,.713},nightfall)*l;
 for(int j=0;j<H;j++){
    P p=from({0.f,float(j)});
    for(int i=0;i<W;i++,p=p+delta){
       float u=688+675*tanhf((p.x-640)*.001419f),v=655+(p.y-637)*.814f;
       if(v<0)v=abs(v)*.183f;
       if(v>726)v=726+39*tanhf((v-726)/39);
       if(u<0)u=-u;
       if(u>1374)u=2748-u;
       pic[j*W+i]=sky.get(u,v)*skycol;
    }
 }
 for(int j=0;j<167;j++){
    float n=hash1(j+502);
    P p={hash1(j+83)*1524-122,521*n-19};
    halo(p,.61f+hash1(j+72),ice,nightfall*(.242f+.198f*sinf(3.5f*t+j)+note[Silk]*.442f));
 }
 float a=clockhand;
 put(wheel,hub,559,a,mix(cool,white,.58f+note[Haze]*.211f));
 put(foot,hub,560,0,white,{.5f,69/400.f});
 for(int j=0;j<16;j++){
    float w=a+j*pi/8;
    P axis=hub+spin({242,0},w);
    float lean=.062f*sinf(1.66f*t+2*j)+.083f*note[Water]*cosf(w);
    put(car[j%3],axis,84,lean,white,{.5,24/171.f});
    for(int k=0;k<7;k++){
       P lamp=hub+spin({260,0},w+k*pi/56);
       float ac=sq(max(0.f,cosf(.39f*b-w)));
       halo(lamp,2.751f,k%2?amber:snow,.267f+.346f*ac+.73f*pulse[Fold]+.218f*note[Rim]);
    }
    halo(axis,3,sun,.52f*note[Round]);
    // A single carriage takes the D, followed by a ghost in Trace.
    float p=0;
    for(auto n:notes){
       if(n.p!=Thumb&&n.p!=Round&&n.p!=Trace)continue;
       if(n.pitch!=62)continue;
       float dt=b-n.onset;
       if(dt<0||dt>n.hold+2)continue;
       int key=n.p==Thumb?10:n.p==Round?11:12;
       if(j==key)p+=span(n.onset,n.onset+.071f,n.onset+n.hold,n.onset+n.hold+.83f);
    }
    halo(axis+P{0,29},17,j==12?ice:amber,p*.924f);
    if(p>.002f)line(hub,axis,2.131f,snow,p*.729f);
    if(j%4==1){
       P op=hub+spin({146,0},w);
       put(phase[j/4],op,31,0,white);
       halo(op,7,snow,(.2f+.718f*pulse[Silk])*nightfall);
    }
 }
}
void aperture(float u){
 // Rack focus between the sixteen gondolas and the two performers.
 float a=min(1.f,.946f*u);
 if(a<.004f)return;
 int r=clamp(int(z*3.65f),3,12);
 for(int j=0;j<H;j++){
    C sum={};
    for(int x=-r*2;x<W;x++){
       float k=1.f/(2*r+1);
       sum=sum+pic[clamp(x+r,0,W-1)+W*j]*k;
       if(x>0)sum=sum+pic[clamp(x-r-1,0,W-1)+W*j]*-k;
       if(x>=0)blur[j*W+x]=sum;
    }
 }
 for(int i=0;i<W;i++){
    C sum={};
    for(int y=-r*2;y<H;y++){
       float k=1.f/(2*r+1);
       sum=sum+blur[clamp(y+r,0,H-1)*W+i]*k;
       if(y>0)sum=sum+blur[clamp(y-r-1,0,H-1)*W+i]*-k;
       if(y<0)continue;
       int m=y*W+i;
       pic[m]=mix(pic[m],sum*C{.617,.649,.816}+C{6,8,18},a);
    }
 }
}

// An inset performance is projected into the opening of the travelling
// theatre. It is rendered from the same pose, never a previous frame.
C copyview[N],backstage[N];
C sample(C* data,P p){
 float x=clamp(p.x,0.f,W-1.001f),y=clamp(p.y,0.f,H-1.001f);
 int i=int(y)*W+int(x);x-=int(x);y-=int(y);
 return mix(mix(data[i],data[i+1],x),mix(data[i+W],data[i+W+1],x),y);
}
void waterline(){
 if(from({640,720}).y<524)return;
 copy(pic,pic+N,blur);
 P dx=spin({1/z,0},-pan);
 for(int y=0;y<H;y++){
    P p=from({0.f,float(y)});
    for(int x=0;x<W;x++,p=p+dx){
       float dy=p.y-638;
       if(dy<0)continue;
       float ripple=sinf(dy*2.178f+.021f*p.x+t*1.38f)+cosf(.747f*dy+.071f*p.x+t*2.611f);
       float h=627-3.41f*dy+ripple*(1.23f+.119f*dy);
       P q=screen({p.x+1.913f*ripple,h});
       float f=s(0,59,q.y)*s(1,21,dy)*(.31f+.069f*ripple+.172f*note[Water]);
       pic[y*W+x]=mix(pic[y*W+x],sample(blur,q)*cool,f);
    }
 }
}
void flight(P p,float size,float angle,float open){
 if(open<.001f)return;
 float h=size*open;
 for(int j:{-1,1}){
    float a=angle+j*(.125f+.411f*sinf(t*6.36f)+.184f*pulse[Spoke]);
    P root=p+spin({j*size*.283f,0},angle);
    put(wing,root,h,a,white,{.151f,.876f},1,j,1,.13f*cosf(t*4.813f));
    for(int l=0;l<9;l++){
       float u=fmodf(hash1(l+22)+t*1.261f,1.f);
       P q=root+spin({j*(.23f+.44f*hash1(l+18)),-.44f+.373f*u},a)*h;
       halo(q,h*.0084f,ice,.54f*(1-u));
    }
 }
}
void show(P p,float scale,float a,float draw){
 // A live miniature drawn from the performers on the current frame.
 if(scale<.01f)return;
 float k=scale/634;
 auto local=[&](float x,float y){return p+spin({x-330,y-281},a)*k;};
 P q=screen(local(330,310));
 float hw=221*k*z,hh=130*k*z;
 int bound=int(hw+hh)+1;
 P dx=spin({1,0},-a-pan);
 for(int j=max(0,int(q.y-bound));j<min(H,int(q.y+bound+1));j++){
    int i=max(0,int(q.x-bound));
    P u=spin(P{float(i),float(j)}-q,-a-pan);
    for(;i<min(W,int(q.x+bound+1));i++,u=u+dx){
       if(abs(u.x)>hw||abs(u.y)>hh)continue;
       P pos={640+u.x*640/hw,360+u.y*360/hh};
       float h=sat(225/hw-.301f)*1.111f;
       C sub=sample(copyview,pos);
       if(h>.063f){
          C acc={};
          for(int k:{-1,1})for(int l:{-1,1})acc=acc+sample(copyview,pos+P{h*k,h*l});
          sub=mix(sub,acc*.25f,.754f);
       }
       pic[j*W+i]=sub*C{1,.917f,.846f};
    }
 }
 float gather=1-.87f*draw;
 for(int j:{-1,1}){
    put(curtain,local(330+216*j,311),225*k*gather,a,white,{.015f,.49f},1,-j,.819f/gather);
 }
 put(stage,p,scale,a);
 for(int j=0;j<29;j++){
    P l=local(64+j*19,469);
    halo(l,k*6,sun,.337f+.371f*note[Glass]+.249f*cosf(t*7-j*.73f));
 }
 halo(local(330,112),k*19,amber,.271f+.316f*note[Spoke]);
}
void prologue(P cargo,float f,float wind,float depth){
 if(f<=0)return;
 float w=(301+24*note[Glass]+174*depth)*f;
 float a=.056f*sinf(1.618f*t)*(1-depth);
 float zsave=z,psave=pan;
 P vsave=view;
 copy(pic,pic+N,backstage);
 z=.997f;view={640,314};pan=.016f*sinf(t*1.52f);
 theatre();sunman.draw();moonman.draw();
 put(pearl,hub,87,.23f*sinf(t*3.92f));
 copy(pic,pic+N,copyview);
 copy(backstage,backstage+N,pic);
 view=vsave;z=zsave;pan=psave;
 flight(cargo,w*.648f,a,wind);
 show(cargo,w,a,span(189.34,193.77,226,228));
}
void render(int f){
 t=f/28.f;b=f/10.f;
 for(int k=0;k<18;k++){
    note[k]=drive(k,.126f,.518f);
    pulse[k]=drive(k,.081f,.301f,0);
 }
 clockhand=.071f*b;
 for(auto n:notes)if(n.p==Water)clockhand+=.234f*n.vel*move(n.onset,n.onset+n.hold+1.171f);
 nightfall=span(16,73,177,222);
 float close=0,phaseTurn=0,fly=0,unfold=0,exchange=0,trace=0;
 float stagebeat=999,wingbeat=999,hold=0;
 for(auto n:notes){
   float d=n.onset;
   if(n.p==Catch&&(n.pitch==66||n.pitch==64)){
      if(d>190&&d<198)hold=span(d-2.417f,d,d+n.hold,d+n.hold+3.844f);
      if(d<184){
         float speed=.724f;
         for(auto q:notes)if(q.p==Print&&q.pitch==78&&abs(q.onset+q.hold-d)<.001f)speed=q.hold;
         close=max(close,span(d-4.382f,d-.433f,d+.39f,d+3.379f));
         float v=move(d-speed,d);
         exchange+=v;
         fly+=sinf(v*pi)*(n.pitch==64?58:28);
      }
   }
   if(n.p==Print&&n.pitch==78){
      if(d>92&&d<95&&n.hold>.3f){
         float v=move(d-.379,d);
         exchange+=v;
         fly+=sinf(pi*v)*29;
         close=max(close,span(d-1,d-.637,d+.184,d+2.843));
      }
      phaseTurn+=move(d-.31,d+n.hold+.523);
   }
   if(n.p==Trace&&n.pitch==62)trace+=span(d,d+.09f,d+n.hold,d+n.hold+1.844);
   if(n.p==Spoke&&n.pitch==74&&d>184){
      if(d<199)stagebeat=d;
      else wingbeat=d;
   }
 }
 float l=span(184.217,189.77,207,216);
 sunman.pose(0,close,l,hold);moonman.pose(1,close,l,hold);
 P left=sunman.wrist[1],right=moonman.wrist[1];
 P cargo=tween(left,right,.5f-.5f*cosf(pi*exchange));
 cargo.y-=fly;
 // The pearl orbits through the two leaps while both hands are free.
 for(int j=0;j<3;j++){
    float a=j==0?55.43f:(j==1?110.82f:142.11f);
    float c=j==0?76.91f:(j==1?122.77f:154.51f);
    float u=move(a,c);
    float v=span(a,a+3.95f,c-3.276f,c);
    P orbit=hub+spin({0,-141},u*(j==0?4:2)*pi)*(.877f+.154f*note[Rim]);
    cargo=tween(cargo,orbit,v);
 }
 // Thumb B3 is clipped from 155 to 50 ticks. Both releases meet
 // Round D4 at Spoke D5. The first opens a stage, the next grows wings.
 unfold=move(stagebeat,stagebeat+2.712f);
 float wings=move(wingbeat,wingbeat+1.215f);
 float travel=move(wingbeat+.181f,wingbeat+9.631f);
 float nested=move(213.57,223.253);
 float arc=move(183.878,188.76);
 P lift={640+travel*(1-nested)*73*sinf(t*1.317f),282-54*travel*(1-nested)+19*cosf(t*1.75f)};
 cargo=tween(cargo,lift,arc);
 float h=note[Print]+.626f*note[Glass];
 view={640,344};z=.964;
 auto frame=[&](float a,float d,P u,float zoom){
    view=tween(view,u,move(a,d));z+=(zoom-z)*move(a,d);
 };
 frame(0,9,{640,330},1.081);
 frame(10,13,{640,260},1.526);
 frame(15,20,moonman.head,3.43);
 frame(23,28,hub,1.237);
 frame(32,38,sunman.head,3.363);
 frame(39,44,{640,252},1.576);
 frame(49,56,hub,.929);
 frame(57,63,{640,309},.871);
 frame(72,77,hub,1.139);
 frame(82,86,{640,288},1.059);
 frame(89,94,{640,229},1.922);
 frame(95,99,moonman.head,2.786);
 frame(101.1,109,hub,1.477);
 frame(111,114,hub,.905);
 frame(121,126,{640,224},1.821);
 frame(130,134,{640,323},1.047);
 frame(135,139,moonman.head,2.489);
 frame(139.77,144.55,{640,323},.887);
 frame(151,157,{640,261},1.674);
 frame(158,163,hub,1.037);
 frame(172,182,hub,1.818);
 frame(183,188.89,cargo,2.563);
 frame(190.11,192.36,cargo,2.285);
 frame(192.4,194.13,cargo,1.641);
 frame(196,202,hub,.972);
 frame(207,213,cargo,1.116);
 frame(214,223.92,cargo+P{0,26},4.831);
 pan=(.051f*sinf(.8f*t)+.019f*pulse[Kick]+.238f*sinf(2.407f*t)*span(55.3,60.1,64.2,74.1))*(1-nested);
 view=view+P{11*sinf(.819f*t),5*sinf(2.14f*t)+4*note[Under]}*(1-nested);
 theatre();aperture(.549f+.372f*close+.186f*unfold+.119f*note[Mist]);sunman.draw();moonman.draw();
 float w=(54+16*h+37*arc)*(1-move(stagebeat,stagebeat+1.361f));
 float r=.19f*sinf(t*2.177f)+phaseTurn*2*pi;
 // Two lengths of B below
 // the final Ds tension the lines and make the canopy flare on release.
 for(auto n:notes)if(n.p==Thumb&&n.pitch==59&&n.onset>184){
    float d=n.onset,at=d+n.hold;
    float flare=span(d,at,at+.021f,at+.721f);
    if(flare<.001)continue;
    for(int j:{-1,1}){
       P p=hub+spin({j*244.f,0},clockhand);
       line(p,cargo,1.4f,snow,flare);
       halo(p,7,snow,flare);
       halo(tween(p,cargo,move(d,at)),12,sun,flare,1.5f);
    }
 }
 if(trace>.003f){
    P q=tween(cargo,P{cargo.x,612-cargo.y},.836f*trace);
    put(pearl,q,w*.911f,-r,cool,{.5,.5},.537f*trace,1,-1);
    halo(q,17,snow,trace*.471f);
 }
 put(pearl,cargo,w,r);
 halo(cargo,.247f*w,amber,.091f+.218f*note[Catch]);
 halo(cargo,w*.722f,amber,.069f+.091f*pulse[Print]);
 for(int j=0;j<89;j++){
    float l=fmodf(t*.671f+hash1(j+415),1.f);
    float a=hash1(j+49)*6.28f+l*1.786f;
    P p=cargo+P{cosf(a),sinf(a)}*((.48f+.68f*l)*w)+P{0,53*l*l};
    halo(p,.614f+1.38f*hash1(j+915),j%2?snow:amber,(1-l)*(.38f+note[Catch]+close*.467f));
 }
 prologue(cargo,unfold,wings,nested);
 waterline();
 finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
