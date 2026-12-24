// The Four Locks. Four handovers of the same key to a wooden catch,
// then the other way around. Subframe gate travel, continuous water.
// Projection and bloom from Counterstep.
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
    arr[0].read(w,h,4);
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
Mip valve,pier,fen,pinions,cottage,letter,sycamore;
Image months;
const C white{1,1,1},steel{.596,.751,.876},coral{255,164,146};
float key,roof,bass,shadow,glide,keel,hang,low,pedal,heel,coat,dust,wood;
float gate,fold,mist,scale,x0,y0p,openAt,river,hand,stepIn;
float change[4],hold[4],reverseAt[3],road,arrival,outbound;
int season;
C sky;
void score(int frame){
 t=frame/34.f;b=frame/15.f;
 key=drive(0,.101,.384);roof=drive(1,.162,.529);bass=drive(2,.251,.837);
 shadow=drive(3,.106,.651);glide=drive(4,.216,.683);keel=drive(5,.118,.519);
 hang=drive(6,.281,1.46);low=drive(7,.166,.847);pedal=drive(8,.125,.641);
 heel=drive(9,.032,.267,.237);coat=drive(10,.051,.211);dust=drive(11,.051,.243);
 wood=drive(12,.036,.316,.447);
 // The callbacks choose the event from this take. Keep a neutral camera
 // when muting that lane for a control rendering.
 float markers[]={6.0725,38.0725,86.0725,118.0725};
 float revs[]={150.0696,162.0675,182.0512};
 for(int k=0;k<4;k++){
    hold[k]=markers[k];change[k]=markers[k]+(k?1.25f-k*.25f:1.5f);
    for(auto n:notes)if(n.p==0&&n.pitch==60&&abs(n.onset-markers[k])<.2f){
       hold[k]=n.onset;change[k]=n.onset+n.hold;
    }
 }
 for(int k=0;k<3;k++){
    reverseAt[k]=revs[k];
    for(auto n:notes)if(n.p==12&&abs(n.onset+n.hold-revs[k])<.1f)reverseAt[k]=n.onset+n.hold;
 }
 season=0;for(int i=1;i<4;i++)if(b>hold[i]-.35f)season=i;
 int panel=0;for(int i=1;i<4;i++)if(b>hold[i]-16)panel=i;
 openAt=change[panel];stepIn=hold[panel];
 float before=panel?s(stepIn-10,stepIn-.6f,b):1;
 float after=s(openAt,openAt+5.3f,b);
 gate=before*(1-after);
 hand=s(stepIn,openAt,b)*s(openAt+2.1f,openAt+.1f,b);
 float macro=(panel==0?1-s(0,5,b):0)+(panel==2?.581f*gate:0);
 scale=411+778*macro+32*gate+43*key+4*heel+326*after;
 x0=512+25*sin(.73f*t)+44*gate*cosf(.416f*t)-167*macro;
 y0p=231+26*macro+7*sin(t*.727f)+2*heel;
 river=451+11*cosf(.731f*t)+6*pedal-3*heel;
 fold=s(reverseAt[0],reverseAt[0]+8,b);
 arrival=s(reverseAt[1],reverseAt[1]+5.7f,b);
 outbound=s(reverseAt[2],reverseAt[2]+6,b);
 mist=.164f+.06f*hang+.045f*bass+.082f*shadow;
 road=s(7,31,b)+s(39,74,b)+s(87,109,b)+s(119,145,b);
 sky=C{.96,.877,.781};
 if(season==1)sky={.573,.813,1.01};
 if(season==2)sky={.967,.739,.53};
 if(season==3)sky={.74,.875,1.047};
}
// Horizontal pivot transformed into the camera plane, with optional
// foreshortening. The bird's wrist hinges while the primaries lag behind.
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
void canal(){
 float zoom=1.04f+.106f*road+.116f*gate+.084f*fold;
 float dx=29*sinf(.481f*t)+23*sinf(.131f*t);
 float dusk=.709f+.061f*roof+.021f*heel-.367f*fold;
 float shut=s(.841f,1,gate);
 float sx=688*(season%2),sy=384*(season/2);
 for(int j=0;j<H;j++){
    float y=298+(j-river+42)*.639f/zoom;
    float d=max(0.f,j-river+49);
    float r=(sinf(.16f*j-2.217f*t)+cosf(.513f*j+t)+sin(.071f*j+t*2.331f))*s(0,61,d);
    for(int i=0;i<W;i++){
       float x=344+(i-512+dx)*.645f/zoom;
       float v=y;
       if(d>0){
          float h=sin(.031f*i+.042f*j-2.38f*t);
          v+=r*(.613f+.72f*pedal)+h*1.71f;
          x+=r*(2.71f+1.461f*low)+h*2.72f;
       }
       float X=clamp(x,2.f,684.f),Y=clamp(v,2.f,381.f);
       C color=months.get(sx+X,sy+Y);
       float lamp=s(215,251,color.r)*s(101,229,color.g);
       float haze=lor((i-512)/390.f)*lor((j-river+101)/127.f)*mist;
       float shaft=.57f+.428f*cosf(.021f*(i+.21f*j)+.471f*t);
       float hot=hang*.081f*shaft*shaft*s(474,61,j);
       C local=color*dusk+ice*(haze*.4f)+opal*(lamp*(.181f+.139f*shadow)+hot);
       pic[j*W+i]=mix(local,abyss,shut);
    }
 }
}
void leafGate(){
 if(gate<.0001f)return;
 int lock=0;
 for(int k=1;k<4;k++)if(b>hold[k]-16)lock=k;
 float edge=scale*(1+(1-gate)*.813f);
 for(int side:{-1,1}){
    float hinge=x0+side*edge;
    float cs=gate,depth=.614f*(1-gate);
    float dim=.711f+.268f*gate+.091f*pedal;
    float extent=cs*edge/(1+depth);
    float rim=hinge-side*extent;
    float clearance=extent+26;
    auto& ac=valve.level(edge);
    for(int x=max(0,int(min(hinge,rim)-2));x<min(W,int(max(hinge,rim)+3));x++){
       float r=(hinge-x)*side;
       if(r<0||r>clearance||r>extent)continue;
       float u=r/max(.001f,cs*edge-depth*r);
       float v=1+u*depth;
       float size=scale/v;
       float base=y0p+(1-1/v)*71;
       if(u>1)continue;
       float flare=lor((u-.91f)/.14f)*(.451f*key+.276f*hand);
       float shine=s(.51f,1,cosf(u*9-1.54f*t))*(.093f+.147f*roof);
       for(int y=max(0,int(base-size*.5f));y<min(H,int(base+size*.5f+1));y++){
          float fine=(y-base)/size+.5f;
          float m;C c=ac.get(u*(ac.w-1),fine*ac.h,&m);
          c=c*(dim+shine)+gold*((flare+.136f*wood)*lor((fine-.5f)/.261f));
          auto& o=pic[y*W+x];o=mix(o,c,m);
       }
    }
    // The organ's speaking length recedes behind the stone jamb.
    float x=hinge+side*scale*.169f;
    plate(pier,{x,y0p},.674f*scale,0,white*(.736f+.149f*bass+.141f*key),s(0,.27,gate),{.5,.5},1,-side);
    float catchX=rim+side*(.147f*extent);
    disk(catchX,y0p,.025f*scale,opal,(.731f*key+wood)*gate,2.2f);
 }
 // One small light travels a semicircle for the exact length of that C.
 float r=.199f*scale;
 for(int i=0;i<76;i++){
    float q=hand-i*.0024f;
    if(q<=0||q>1)continue;
    float a=pi*(q-.5f);
    disk(x0+r*cosf(a),y0p+r*sinf(a),scale*.0071f,opal,(1-i/76.f)*gate*.341f,2);
 }
 disk(x0,y0p,.053f*scale,ice,(.053f+.893f*wood)*gate,1.73f);
 if(b>hold[lock])for(int k=0;k<=lock;k++)
    disk(x0+(k-lock*.5f)*.073f*scale,y0p-.325f*scale,.0091f*scale,opal,.6f*gate,2.16f);
}

void weather(bool near){
 int count=near?46:331;
 for(int i=0;i<count;i++){
    float q=hash1(i+247.6f+21*near),p=hash1(i+.39f+29*near);
    float z=.371f+q*.786f+(near?1.79f:0);
    float phase=p*37.13f;
    float x=-146+fmodf(i*235.947f+2231+(season==2?121:33)*z*t+46*sin(.673f*t+phase),1321.f);
    float y=-109+fmodf(733+641.3f*p+(season==2?83:43)*z*t+53*cos(.787f*t+phase),794.f);
    float alpha=(1-gate)*(.53f+.287f*dust)*s(518,362,y);
    if(season==0){
       float a=t*2.4f+phase;
       for(int j=0;j<4;j++){
          float h=a+pi*j*.5f;
          disk(x+2.21f*z*cosf(h),y+1.712f*z*sinf(h)*cosf(a),1.791f*z,j%2?coral:C{254,214,232},alpha*.534f,.161f);
       }
    }else if(season==1){
       float wave=.5f+.5f*sin(4.212f*t+phase);
       float ribbon=s(45,52,b)*s(78,73,b);
       float f=(i+2.31f*t)*.214f;
       float X=512+sin(f+.33f*t)*369;
       float Y=212+cos(2*f+.66f*t)*99+61*sinf(t*.775f+.071f*i);
       x=x*(1-ribbon)+ribbon*(X+42*q);y=y*(1-ribbon)+ribbon*(Y+66*p);
       disk(x,y,1.814f*z,opal,alpha*(.13f+wave+.361f*coat),2.816f);
    }else if(season==2){
       if((i%6==0||near)&&alpha>.001f){
          float w=(near?43:19)*z;
          plate(sycamore,{x,y},w,phase+t*2.336f,white,alpha*1.064f,{.5,.5},.53f+.42f*cosf(i+t*2.5f));
       }else disk(x,y,2.36f*z,coral,alpha*.531f,.713f);
    }else{
       disk(x,y,z*1.683f,ice,alpha*(.49f+.381f*roof),.337f);
       if(near&&i%4==1){
          for(int k=0;k<6;k++){
             float h=phase+k*pi/3+t;
             for(int j=1;j<7;j++)disk(x+1.74f*j*cosf(h),y+1.74f*j*sinf(h),1.261,ice,alpha*.412f);
          }
       }
    }
 }
}
void reflection(){
 // The high-water mark is continuous across both leaves and the bird.
 for(int j=river;j<H;j++){
    float d=j-river;
    float w=sin(j*.203f+3.37f*t)+.864f*cosf(j*.472f-2.753f*t);
    float z=.95f+(.61f+.6f*heel)*lor(d/26);
    for(int i=0;i<W;i++){
       float a=sin(.037f*i+.148f*j-.861f*t);
       float u=i+(w*z+a)*(.981f+.971f*low+.048f*d);
       float v=river-d*.873f+(w*z+a)*(.63f+.713f*heel+.024f*d);
       int x=clamp(int(u),0,W-2),y=clamp(int(v),0,int(river)-2),p=y*W+x;
       C row=mix(pic[p],pic[p+1],sat(u-x));
       C next=mix(pic[p+W],pic[p+W+1],sat(u-x));
       C sample=mix(row,next,sat(v-y));
       auto& o=pic[j*W+i];
       float caustic=.022f*(.61f+.627f*pedal)*sq(w+a);
       o=mix(o,sample*C{.618,.791,.93},.691f+.148f*gate)+ice*(caustic+.083f*lor(d/3));
    }
 }
 for(auto n:notes)if(n.p==9||n.p==7){
    float age=b-n.onset;
    if(age<=0||age>5)continue;
    float x=170+684*hash1(n.onset+.331f);
    float r=age*83;
    for(int j=0;j<524;j++){
       float a=j*2*pi/523;
       float X=x+r*cosf(a),Y=river+53+.164f*r*sinf(a)+2*cosf(X*.211f+4*t);
       disk(X,Y,.884,n.p==7?opal:ice,.264f*n.vel*s(5,0,age));
    }
 }
}
P beak;
float birdSize;
void heron(P at,float w,float angle,int side,float a,float offset){
 float phase=t*3.017f+offset+glide*.411f+.291f*heel;
 float flap=.942f*cosf(phase);
 auto tr=[&](float x,float y){return at+spin({(x-453)*side,(y-368)},angle)*(w/1024);};
 beak=tr(963,142);birdSize=w;
 P joint=tr(387,345);
 C light=mix(white,sky,.371f)*(.897f+.087f*roof+.143f*shadow);
 float swing=.216f+.826f*flap;
 plate(pinions,joint+P{w*.043f*side,-w*.031f},w*.731f,angle+side*(swing+.341f),light*steel,a,{.771f,.8f},.791f,side,.227f*sinf(phase));
 plate(fen,at,w,angle,light,a,{453.f/1024,368.f/576},1,side);
 P eye=tr(676,108);
 disk(eye.x,eye.y,w*.006f,gold,a*(.19f+glide),1.61f);
 plate(pinions,joint,w*.746f,angle+side*swing,light,a,{.771f,.8f},.69f+.274f*cosf(phase+.8f),side,.296f*sin(phase));
 disk(at.x,at.y,w*.031f,sun,a*(.136f+.271f*key+.17f*hang),1.61f);
}
P courier(){
 float u=0;
 if(b<38){
    u=s(10,37,b);
    float w=261+297*s(11,22,b)-254*s(26,36,b);
    heron({-276+1629*u,319-38*sin(pi*u)+18*cosf(3*t)-24*glide},w,.012f+.231f*glide,1,1,0);
 }else if(b<86){
    // The two Glide phrases have the same pitches. First bring the
    // envelope into the fireflies. Come back for it on the repeat.
    u=s(43,64,b);
    float m=s(55,62,b);
    float fly=s(62,84,b);
    float w=216+391*sin(pi*u);
    if(b<64){
       heron({1277-1679*u,324-17*sin(pi*u)+19*cosf(3*t)-31*glide},w,.084f-.241f*glide,-1,1,1.05f);
       birdSize=birdSize*(1-m)+964*m;
       return tween(beak,{514+104*sinf(t),229+64*cosf(2*t)},m);
    }
    float back=s(64,72,b);
    heron({-366+1910*fly,319-61*fly+19*cosf(3*t)-27*glide},298+234*sin(pi*fly),.259f-.113f*glide,1,1,0);
    birdSize=964*(1-back)+birdSize*back;
    return tween({514+104*sinf(t),229+64*cosf(2*t)},beak,back);
 }else if(b<118){
    u=s(90,118,b);
    float w=237+679*sin(pi*u);
    heron({1211-1492*u,344+54*sin(pi*u)+16*sinf(3*t)-24*glide},w,-.101f+.017f*pedal,-1,1,.39f);
 }else{
    u=s(121,143,b);
    float leave=s(149,161,b);
    float w=314+319*u-389*leave;
    heron({-292+637*u+1097*leave,321-58*leave+13*sinf(t*3.11f)-26*glide},w,.215f+.117f*fold-.518f*leave,1,1,.31f);
 }
 return beak;
}
void constellation(){
 if(fold<=0)return;
 P prev={0,0};
 int i=0;
 for(auto n:notes)if((n.p==0&&n.onset>149)||(n.p==4&&n.onset>164)){
    float dt=b-n.onset;
    float x=124+768*fmodf(.417f*n.pitch+.711f*n.onset+.316f,1);
    float y=67+(75-n.pitch)*4+11*sinf(t*.467f+n.pitch);
    P pt={x,y};
    float strength=fold*s(0,.431f,dt)*s(23,11,dt)*.849f;
    if(strength>.001){
       disk(x,y,2.51,ice,strength,2.311f);
       for(int h=-9;h<=9;h++){
          disk(x+h,y,.703f,opal,strength*.271f);
          disk(x,y+h,.691f,opal,strength*.296f);
       }
       if(i){
          int count=1+int(hypotf(prev.x-x,prev.y-y));
          int last=count*s(0,1.242f,dt);
          for(int h=0;h<=last;h++){
             P at=tween(prev,pt,float(h)/count);
             disk(at.x,at.y,.86f,ice,.199f*strength);
          }
       }
    }
    prev=pt;i++;
 }
}
void parcel(P tip){
 float width=birdSize*.217f;
 float release=s(145,reverseAt[0],b);
 float rock=.137f*sinf(2.571f*t)+.081f*coat;
 float w=(width+(193-width)*release)*(1+2.57f*fold-.64f*arrival);
 P p=tip+P{sin(t*3.18f)*width*.131f,width*.206f};
 P chest=tween(p,{512+17*sinf(t),river-11+6*cosf(.681f*t)},release);
 chest.y-=163*sinf(pi*release);
 if(release<.941f){
    for(int j=0;j<17;j++){
       float u=j/16.f;
       P h=tween(tip,p,u);
       disk(h.x,h.y,width*.008f,sun,.492f*(1-release));
    }
 }
 if(b<reverseAt[2]+6)plate(letter,chest,w,rock*(1-fold),white,1-outbound,{.5,.5},1-.871f*fold);
 if(fold<=0)return;
 float size=(447+331*arrival-618*outbound);
 float h=.067f+.933f*fold;
 // Unseal and turn the envelope's flap behind the cottage. The wax
 // follows the apex rather than the bottom edge of the folded sheet.
 float turn=s(reverseAt[0],reverseAt[0]+3.66f,b);
 float lid=cosf(pi*turn),half=.298f*w;
 float seam=chest.y-w*.121f*(1-.871f*fold);
 float point=seam+w*.181f*lid;
 float alpha=s(0,.037f,turn)*s(.881f,.426f,turn);
 if(alpha>0&&abs(point-seam)>.7f){
    for(int i=max(0,int(chest.x-half));i<min(W,int(chest.x+half+1));i++){
       float u=(i-chest.x)/half;
       float end=point+(seam-point)*abs(u);
       float edge=min(end,seam);
       for(int j=max(0,int(edge));j<min(H,int(max(end,seam)));j++){
          float shade=.72f+.12f*lid+.09f*u+.127f*s(4,0,abs(end-j));
          auto& v=pic[j*W+i];
          v=mix(v,C{245,201,144}*shade,alpha);
       }
    }
    disk(chest.x,point,.022f*w,gold,alpha*.761f,1.782f);
 }

 float glow=(.746f+.139f*key+.077f*heel+.086f*wood+.079f*roof);
 P bottom=chest-P{0,3+62*outbound};
 plate(cottage,bottom,size,.019f*sinf(.91f*t)*fold,white*glow,fold,{.5,520.f/576},h);
 auto apt=[&](float x,float y){return bottom+P{x-512,(y-520)*h}*(size/1024);};
 for(auto n:notes)if(n.p==0||n.p==12){
    float dt=b-n.onset;
    if(dt<0||dt>7)continue;
    P p=apt(n.pitch<56?343:n.pitch<=58?433:n.pitch<62?529:704,n.pitch==60?264:396);
    disk(p.x,p.y,.029f*size,opal,fold*s(0,.122,dt)*s(6,.871,dt)*.451f,2.711f);
 }
 // Coda: Keel hands F, Bb and Ab to Latch. The lights climb from the
 // two garden lanterns, through the letter slot, to the upstairs rooms.
 // Match the ends, not a grid. The last Ab also touches a wooden C.
 for(auto n:notes)if(n.p==5&&n.onset>153){
    float elapsed=b-n.onset;
    if(elapsed<0||elapsed>n.hold+5)continue;
    float at=n.onset+n.hold;
    bool pass=false;
    for(auto k:notes)if(k.p==0&&abs(k.onset-at)<.0001f&&k.pitch==n.pitch)pass=true;
    if(!pass)continue;
    float lamp=n.pitch==58?817:259;
    P start=apt(lamp,264),slot=apt(467,418);
    P end=apt(n.pitch==58?529:433,264);
    float f=s(n.onset,at,b),g=s(at,at+.916f,b);
    float intensity=s(0,.06f,elapsed)*s(at+4.7f,at,b);
    disk(start.x,start.y,size*.041f,gold,intensity*(.51f+keel)*s(1,.37f,f),2.431f);
    for(int i=0;i<29;i++){
       float u=clamp(f-i*.023f,0.f,1.f);
       P p=tween(start,slot,u);
       p.y-=sin(pi*u)*size*.164f;
       p=tween(p,end,s(.018f*i,1.001f,g));
       disk(p.x,p.y,size*.0083f,sun,intensity*(1-.03f*i)*.412f,1.431f);
    }
    disk(end.x,end.y,size*.051f,opal,intensity*g*(.293f+key),1.517f);
 }
 for(float x:{384,711}){
    P p=apt(x,63);
    for(int j=0;j<72;j++){
       float age=fmodf(j*.01389f+t*.29f,1);
       float rx=age*73+6*sin(11*age+2*t);
       disk(p.x+rx,p.y-age*177,4+age*11,ice,fold*(1-age)*.019f,1.316f);
    }
 }
}
int main(int argc,char**argv){
 months.read(1376,768);
 valve.init(848,848);pier.init(480,960);fen.init(1216,684);pinions.init(1024,576);
 cottage.init(1152,648);letter.init(544,306);sycamore.init(720,405);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int j=1;j<argc;j++){
    score(atoi(argv[j]));canal();constellation();weather(false);parcel(courier());leafGate();reflection();weather(true);finish();
 }
}
