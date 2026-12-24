// Under the Flyover. Six beams under each arch.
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
}land,passage,home;
enum Part{ROOF,FLOOR,SHADOW,GLIDE,KEEL,HANG,GROUND,PEDAL,SOLE,COAT,DUST,TREAD};
struct Note{int p;float onset,hold,vel;int pitch;};
vector<Note> notes,steps;
float t,b,foot,wing,release,organ,glass,wood,veil,deep,air,wind,openDoor,wooden[3],hush,panX,panY,mag,pipe[2][9];
bool closeup;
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
   float a=s(1.2,.61,z)+halo/(1+3*z);
   pic[j*W+i]=pic[j*W+i]+color*(a*light);
 }
}

void cue(int f){
 b=f/15.f;t=f/34.f;
 closeup=b>=24&&b<41.3075;
 organ=drive(ROOF,.14,.91);
 foot=drive(SOLE,.051,.55,.14);
 wing=drive(GLIDE,.31,.856);
 veil=drive(HANG,1,2.01);
 wood=drive(TREAD,.091,.971);
 glass=drive(SHADOW,.117,1.147);
 wind=drive(COAT,.047,.48)+drive(DUST,.037,.32);
 deep=drive(FLOOR,.32,1.058)+.4*drive(PEDAL,.524,.716);
 air=drive(KEEL,.363,1.16);
 hush=drive(GROUND,.28,1.08);
 openDoor=s(35.5225,40.86,b);
 for(auto& a:pipe)fill(a,a+9,0.f);
 fill(wooden,wooden+3,0.f);
 int k=0;
 for(auto n:notes){
    float age=b-n.onset;
    if(n.p==TREAD){
      if(age>0)wooden[k]=s(0,.07,age)*expf(-max(0.f,age-n.hold)*.55f);
      k++;
    }
    if(n.p==ROOF||n.p==SHADOW){
      int j=n.pitch+1;
      if(age>0)pipe[n.p==SHADOW][j]+=1.27f*n.vel*s(0,min(.18f,n.hold*.24f),age)*expf(-max(0.f,age-n.hold)*1.46f);
    }
 }
 if(closeup){
    mag=1.029f+.213f*s(24,42,b);
    panX=579+51*s(23,41,b);
    panY=350-101*s(25,42,b)+1.1f*foot;
 }else{
    float w=s(-4,34,b);
    mag=.872f+.127f*w-.124f*s(41,51,b);
    panX=576+51*w-34*s(41,54,b);
    panY=331+46*w+1.15*foot+2.6f*hush;
 }
}
float X(float x){return (x-panX)*mag+512;}
float Y(float y){return (y-panY)*mag+288;}
struct Ring{float x,y,r,intensity;};
vector<Ring> impact;
void contacts(){
 impact.clear();
 int k=0;
 for(auto n:steps){
    float u=(b-n.onset)/2.2666667f;
    if(u>=0&&u<3.43f&&!closeup){
       float x=142+41*k,y=574-1.32f*k+(k%2)*12;
       impact.push_back({x,y,115*u,s(0,.058,u)*s(3.39,.12,u)*n.vel});
    }
    k++;
 }
 for(auto n:notes)if(n.p==SHADOW||n.p==COAT){
    float u=(b-n.onset)/2.2666667f;
    if(u<=0||u>2.75f)continue;
    float x=342+74*n.pitch+(n.p==COAT?128:-173);
    float y=570-73*hash1(n.onset);
    impact.push_back({x,y,104*u,s(0,.043,u)*s(2.74,.075,u)*n.vel*.83f});
 }
}
C room(float u,float v){
 float a=clamp(u,0.f,1.f),h=clamp(v,0.f,1.f);
 float edge=.862f-.827f*openDoor;
 if(a<edge){
    float r=a/edge;
    float z=.5f+(h-.5f)/(1-.082f*r*openDoor);
    return passage.get(530+151*r,31+351*z)*(.886f-.29f*openDoor+.091f*organ);
 }
 C other=home.get(934+233*a-24*openDoor,245+326*h+11*(1-openDoor));
 return mix(C{242,179,76},other*(1.046f+wing*.26f),s(0,.218f,openDoor))+gold*(.24f*lor((a-edge)/.044));
}
void nave(){
 contacts();
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float px=panX+(x-512)/mag,py=panY+(y-288)/mag;
   float ax=px,ay=py;
   float d=fabsf(px-(closeup?635.f:629.f));
   float line=closeup?(541-301*s(170,184,d)+184*s(345,379,d)):
                      (413+89*s(53,420,d)+12*s(330,384,d)-25*s(382,459,d));
   if(!closeup&&d<67)line=470;
   float wet=s(0,21,py-line);
   float waves=0,foam=0;
   if(wet>0){
      float v=py*.139f+2*sinf(px*.011f-.73f*t);
      waves=sinf(1.74f*v+.067f*px-t*1.813f)+.48f*sinf(4.56f*v-.033f*px+t*2.86f)+.18f*sinf(9.3f*v+t*4.3f+.171*px);
      for(auto q:impact){
         float rx=px-q.x,ry=(py-q.y)*3.64f;
         if(abs(rx)>q.r+26||abs(ry)>q.r+26)continue;
         float z=sqrtf(rx*rx+ry*ry)-q.r;
         float amp=q.intensity*lor(z/12);
         waves+=amp*6.8f*sinf(z*.43f);
         foam+=amp*(lor(z/2.43f)+.667f*lor((z+9)/1.46f));
      }
      float rip=wet*(1.21f+1.87f*s(line+20,line+156,py));
      ax+=waves*rip*.56f;
      ay+=waves*rip;
   }
   C c=closeup?passage.get(ax,ay):land.get(ax,ay);
   float doorX=closeup?530:595,doorY=closeup?31:302;
   float wid=closeup?179:57,hei=closeup?352:119;
   float u=(ax-doorX)/wid,v=(ay-doorY)/hei;
   if(u>0&&u<1&&v>0&&v<1){
     c=mix(c,room(u,v),s(0,.023,u)*s(1,.979,u)*s(0,.014,v)*s(1,.983,v));
   }
   if(!closeup&&openDoor>.5&&u>0&&u<1&&ay>506&&ay<618){
      float z=(618-ay)/112;
      c=mix(c,room(u,z)*night,.66f*wet*s(0,.061,u)*s(1,.942,u)*s(0,.09,z)*s(1,.91,z));
   }
   float haze=lor((ax-(closeup?399:542))/(closeup?72:81.f))*lor((ay-(closeup?141:334))/(closeup?136.f:91.f));
   c=c*C{.731,.789,.92}+C{21,43,72}*(haze*(1+.44*veil));
   if(!closeup&&b>=19.5225&&b<20.25){
     // The F passes from a mouth to the second step across a wet glissando.
     float r=s(19.5225,19.6925,b);
     float x1=221+(629-221)*r;
     float y1=318+(438-318)*r;
     float turn=s(19.5225,19.559,b)*s(20.25,19.69,b);
     c=c+opal*(turn*(.591f*lor((ax-x1)/16.2f)*lor((ay-y1)/9.6f)+.086f*lor((ax-x1)/72)*lor((ay-y1)/44)));
   }
   float gutter=lor((ax-(closeup?611:629))/(closeup?73.f:29.f));
   if(wet>0){
      c=c*(1-wet*.245f);
      c=c+opal*(foam*wet*.731f)+blue*(wet*(.073f+.041f*waves+.064f*deep));
      c=c+gold*(gutter*(.13f+.31f*wing)*wet*sat(.62f+.26f*waves));
   }
   if(closeup){
      for(int j=0;j<3;j++){
         float yy=496-j*47;
         c=c+gold*(.687f*wooden[j]*lor((ax-633)/148)*lor((ay-yy)/6));
      }
   }else{
      for(int j=0;j<3;j++){
         float yy=452-j*14;
         c=c+gold*(.884f*wooden[j]*lor((ax-629)/48)*lor((ay-yy)/3));
      }
   }
   float stripe=lor((ax-377-113*sinf(t*.702f)+ay*.74f)/96.f);
   c=c+blue*((.078f+veil*.139f+air*.143f)*stripe);
   pic[y*W+x]=c;
 }
}

// The walker is a marsh bird. Its long legs take a different articulation
// from the quick wrist of the swifts. The water catches its second outline.
void stroke(float px,float py,float qx,float qy,float width,float amount,C colour){
   int len=1+hypotf(qy-py,qx-px);
   for(int i=0;i<len;i++){
      float u=float(i)/len;
      float x=X(px+(qx-px)*u),y=Y(py+(qy-py)*u),r=width*mag;
      for(int j=max(0,int(y-r-1));j<min(H,int(y+r+2));j++)
      for(int k=max(0,int(x-r-1));k<min(W,int(x+r+2));k++){
        float a=s(sq(r+.71f),sq(max(.01f,r-.54f)),sq(j-y)+sq(k-x));
        pic[j*W+k]=mix(pic[j*W+k],colour,a*amount);
      }
   }
}
void bird(){
 if(closeup)return;
 int j=0;
 while(j+1<int(steps.size())&&b>=steps[j+1].onset)j++;
 float u=j+1<int(steps.size())?s(steps[j].onset,steps[j+1].onset,b):s(44,49,b);
 float hop=sinf(3.1416f*u);
 float x=141+41*(j+u-.41f);
 float y=574-1.32f*(j+u)+6;
 float z=y-78-6*hop;
 for(int pass:{1,0}){
   auto proj=[&](float h){return pass?y+(y-h)*.847f:h;};
   float glow=.47f+.36f*s(45,422,x)+.17f*glass;
   C dark=C{93,142,166}*glow;
   auto leg=[&](float a,float h,float q,float g,float w,C c){
     stroke(a,proj(h),q,proj(g),w,pass?.169f:.933f,pass?C{8,27,44}:c);
   };
   for(int k=0;k<2;k++){
      bool plant=j%2==k;
      float fx=142+41*(plant?j:j-1+2*u);
      float fy=574-1.32f*(plant?j:j-1+2*u)+12*k-(plant?0:27*hop);
      float mx=.46f*x+.54f*fx-8,my=.48f*fy+.52f*z;
      leg(x+4*k,z+4,mx,my,2,C{34,45,58});
      leg(mx,my,fx,fy,1.49f,C{22,38,48});
      leg(fx-3,fy,fx+13,fy-1,1.35f,C{41,47,51});
      leg(mx+1,my,fx+1,fy-.64,.33,C{157,101,47});
   }
   for(int i=-42;i<27;i++){
      float h=i/42.f;
      float q=13.7f*sqrtf(sat(1-sq((i+5)/33.f)))*(1+.34*h);
      float v=z+h*h*8-4-h*6;
      leg(x+i,v-q,x+i,v+q,1,dark);
      if(!pass&&i>-31)leg(x+i,v-q,x+i+1,v-q,.671,C{141,124,83});
   }
   for(int i=0;i<9;i++)leg(x+6,z-12+i*1.01f,x-45+i*1.1,z+8+i*.61,1.42,C{17.f+i*2,33.f+i*4,48.f+i*6});
   float neck=x+23,tip=z-17,tx=x+38+7*hop,ty=z-53+5*sinf(u*3.14159f);
   leg(x+16,z-6,neck,tip,7.22,dark);
   for(int i=1;i<=20;i++){
      float a=i*.05f,v=a*a*(3-2*a);
      float hx=x+23+v*(tx-x-23)-6.5f*sinf(a*4.8f);
      float hy=z-17+a*(ty-z+17);
      leg(neck,tip,hx,hy,6.72f-3.11f*a,dark);
      if(!pass)leg(neck+5-a*2,tip,hx+5-a*2,hy,.55f,C{159,135,99});
      neck=hx;tip=hy;
   }
   leg(tx,ty-2,tx+11,ty-4,5.63,C{191,184,146});
   leg(tx+4,ty-6,tx-17,ty-4,1.23,C{12,24,41});
   leg(tx+8,ty-5,tx-17,ty-1,1.23,C{16,25,32});
   for(int i=0;i<13;i++){
     float q=hash1(i+.27f);
     leg(x+12-i*1.49,z-13+q*4,x-18-i*1.37,z+4+i*.47,.582f,C{57,89,112});
   }
   leg(tx+12,ty-4,tx+27,ty-2,1.97,C{163,94,35});
   leg(tx+12,ty-4,tx+40,ty,.87,C{232,164,81});
   if(!pass)disk(X(tx+10),Y(ty-5),1.31,opal,.78,1.31);
 }
}
void breathing(){
 if(!closeup){
   for(int side=0;side<2;side++)for(int j=0;j<9;j++){
      float x=side?1033+(j-4)*13.7f:221+(j-4)*14.9f;
      float y=(side?324:318)-6*fabsf(j-4);
      float q=pipe[side][j];
      float top=y-124-46*sinf(j*.58f);
      for(int i=max(int(Y(top)),0);i<min(H,int(Y(y)));i++){
         float u=(i-Y(top))/(Y(y)-Y(top));
         disk(X(x),i,2.16,side?C{106,204,251}:gold,q*.201f*u);
      }
      disk(X(x),Y(y),5,side?C{144,204,246}:opal,q*.871f,1.73f);
      disk(X(x),Y(378),10,gold,.153f*q,2.26);
   }
 }
 float x=closeup?699:648, y=closeup?191:367;
 disk(X(x),Y(y),17*mag,gold,.078f*(.76f+organ+glass+wing),3.2f);
 for(int j=0;j<508;j++){
    float a=hash1(j*4.754f+.711f),d=hash1(j*7.8f+31);
    float x=a*1140-35+15*sinf(t*.54f+j);
    float y=50+fmodf(304 +d*424+7*t,424)+15*cosf(t*.44f+82*a);
    float strength=(.061f+.52f*wind+.082f*organ+.47f*wood+.121f*air)*(.5f+.5f*sinf(2*t+j*12));
    disk(x,y,.42+1.31*d,opal,strength,1.41);
 }
}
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
      float shade=1.018f-.214f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.41f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}

int main(int argc,char**argv){
 land.read(1200,675);passage.read(1152,648);home.read(1376,768);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5){
   notes.push_back(n);
   if(n.p==SOLE&&n.onset>=0)steps.push_back(n);
 }
 if(notes.empty()||steps.size()!=20)abort();
 for(int j=1;j<argc;j++){
    cue(atoi(argv[j]));nave();bird();breathing();finish();
 }
}
