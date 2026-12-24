// A street inside the upright. 96 bpm, 32 fps, one tick = 5/24 frame.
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
}sharp,haze,action,lamp;
enum Part{WOOL,BRASS,KNOT,FALL,SKY,LEFT,RAIL,SHADE,FLOOR,PAD,SNAP,CHIP,WIRE,NODE,HAIR,AIR};
struct Note{int p;float onset,hold,vel;int pitch;};
vector<Note> notes,rise;
float t,b,shift,py,bow,breath,silver,mallet,click,plunk,hush,keys[13],light[13],tap,depth,ring,focus,kick,pluck,chord,spring,spill,beat,scatter,beat2;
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

float X(float k){return 574.08f+109.7435f*(k-6)-shift;}
float Y(int k){return 423.405f+1.228f*(k-6)-keys[k]-py;}
float jump(float age,float span){
  float u=sat(age/span);
  return 4*u*(1-u);
}
void touch(int f){
 b=4.8f*f;t=f/32.f;
 fill(keys,keys+13,0);fill(light,light+13,0);
 bow=drive(HAIR,33,72);
 breath=drive(AIR,27,57);
 silver=drive(BRASS,4,23,0);
 mallet=drive(KNOT,4,33);
 click=drive(SNAP,3,17,.1);
 plunk=drive(NODE,5,39,.27f);
 hush=drive(SHADE,27,121);
 tap=drive(LEFT,7,60,.18);
 depth=drive(FLOOR,45,83);
 ring=drive(WIRE,21,74);
 kick=drive(PAD,9,36,.04);
 chord=drive(RAIL,78,143);
 scatter=drive(CHIP,2,21,.29f);
 beat=drive(WOOL,9,34,.72);
 beat2=drive(FALL,6,47,.18);
 spill=drive(SKY,17,63);
 spring=s(1911,2444,b)*s(2978,2577,b);
 focus=.17f+.621f*s(636,873,b)*s(1491,1203,b)-.14f*spring;
 shift=64+48*sinf(t*.437f+.11f);
 py=43+14*sinf(t*.61f)+6*kick;
 for(auto n:notes){
    float age=b-n.onset;
    if(age<-7||age>n.hold+130)continue;
    int k=4+n.pitch;
    if(n.p==LEFT)k=(n.pitch%5)+1;
    if(n.p==WOOL||n.p==LEFT||n.p==BRASS||n.p==NODE){
       bool turn=(n.p==NODE||n.p==BRASS)&&n.onset>=2156&&n.onset<=2444;
       float a=turn?52.f:(n.p==WOOL?35.f:n.p==LEFT?21.f:24.f)*n.vel;
       float travel=s(-7,2,age)*expf(-max(0.f,age-5)/(turn?36.f:29.f));
       keys[k]+=a*travel;
       light[k]+=s(0,5,age)*expf(-max(0.f,age-5)/28)*n.vel;
    }
 }
}
void upright(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float xx=x+64+.68f*(shift-64),yy=y+py*.72;
   float wav=(ring*2.91f+bow*1.51f)*sinf(yy*.009f)*sinf(t*51+xx*.035);
   float field=lor((x-371-158*sinf(.61f*t))/186);
   C c=mix(haze.get(xx+wav,yy),sharp.get(xx+wav,yy),sat(focus*field+.086f));
   float l=lor((x-278-138*cosf(.43f*t))/113);
   c=c*C{.549,.611,.743}*(.764f+.31f*field+.17f*chord+.131f*depth);
   c=c+gold*(l*.042f*(1+ring));
   float u=x+shift;
   // The crown is a little wider than the lever; shear around the projected
   // front lip rather than slicing the felt when the action rises.
   int k=clamp(int(roundf((u-574)/109.7435f))+6,0,12);
   float v=y+py+keys[k];
   if(v>=393){
      float a=0;
      C hammer=action.get(u,v,&a);
      float sh=.776f+.314f*light[k]+.039f*click;
      float edge=lor((x-X(k))/27)*lor((y-Y(k)-51)/14);
      hammer=hammer*sh+gold*(edge*(.09f+.413f*light[k]));
      c=mix(c,hammer,a);
   }
   c=c+gold*((.058f+.17f*tap)*lor((x-X(k))/21)*lor((y-Y(k))/64));
   pic[y*W+x]=c;
 }
 for(int k=1;k<=11;k++){
    float q=light[k];
    if(q<.001f)continue;
    for(int j=0;j<63;j++){
       float r=hash1(j*1.19f+k*3.2f),u=hash1(j+k*8.333);
       float x=X(k)+(u-.5f)*(118+48*mallet);
       float y=Y(k)-17-r*(23+93*sqrtf(q));
       disk(x,y,.56f+r,opal,q*(.14f+.34f*scatter+.38f*click),1.6);
    }
 }
}
// A dielectric surface. At grazing incidence the strings appear inverted;
// in the centre the street is caught in a second, slowly turning plane.
void bead(float cx,float cy,float r,float phase,float inside,float squash,float shine,int seed){
 if(r<.516f)return;
 float a=.107f*sinf(.6f*t+seed)+.053f*bow;
 float sn=sinf(a),cs=cosf(a);
 float h=r*(1-squash),w=r*(1+squash);
 for(int y=max(0,int(cy-h-4));y<min(H,int(cy+h+5));y++){
    float v=(y-cy)/h;
    float offset=2.273f*bow*sinf(v*7+8*t)*inside+.73f*mallet*sinf(v*11+t*23);
    for(int x=max(0,int(cx-w-5));x<min(W,int(cx+w+6));x++){
       float u=(x-cx+offset)/w;
       float z2=u*u+v*v;
       if(z2>1.105f)continue;
       float z=sqrtf(sat(1-z2));
       float fresnel=powf(1-z,3);
       float mag=.67f+z*.419f;
       float px=792+421*(cs*u-sn*v)/mag+67*sinf(t*.76+seed);
       float py=337+301*(cs*v+sn*u)/mag+19*cosf(phase);
       C house=lamp.get(px,py);
       float lantern=lor((px-802)/52)*lor((py-356)/81);
       house=house*(.727f+.215f*breath+.28f*bow+.124f*beat)+gold*(.473f*beat2*lantern);
       C ref=sharp.get(576-527*u*z,332-311*v*z);
       C substrate=haze.get(576+364*u+162*cosf(phase),322-275*v)*C{.82,.911,1};
       C core=mix(substrate,house,inside);
       core=mix(core,ref,sat(.073f+.717f*fresnel));
       float outer=s(.79,1,z2);
       float theta=atan2f(v,u);
       float film=9.7f*z+3*theta+phase;
       C rainbow{112+97*cosf(film),135+85*cosf(film+2.09f),163+73*cosf(film+4.18f)};
       float wetLine=lor((z2-.934f)*41);
       C rim=rainbow*(.247f*outer+.447f*wetLine);
       float reflection=lor((v+.61f+.19f*u)/.044f)*lor((u+.536f)/.167f);
       float accent=lor((v-.63f+.36f*(u-.61f))/.067f)*lor((u-.57f)/.12f);
       float arc=lor((z2-.81f)*37)*sat(-v-u+.12f);
       float cove=lor((z2-.864f)*22)*sat(.57f*v+.39f*u);
       float q=1.4f*reflection+.9f*accent+.642f*arc+.736f*cove;
       C result=core+rim+C{218,235,255}*(q*shine*.72f);
       if(r>89){
          float left=lor((px-655)/38)*lor((py-426)/51);
          float above=lor((px-794)/39)*lor((py-242)/42);
          float right=lor((px-928)/42)*lor((py-423)/49);
          result=result+gold*(inside*(left*beat+above*spill+right*mallet)*.8f);
          float tide=.737f+.057f*sinf(theta*3+phase*.65f);
          result=result+rainbow*(.298f*lor((z2-tide)/.019f)*bow);
       }
       result=result+gold*(shine*sat(v)*lor((z2-.734f)*9)*.29f);
       float mask=s(1.017f,.976f,z2);
       pic[y*W+x]=mix(pic[y*W+x],result,mask);
    }
 }
 disk(cx-.476f*w,cy-.536f*h,.042f*r,opal,.643*shine,2.487);
}

// Turned brass centres: shade the inner lip separately and keep the axial
// hole transparent even as the inclination changes sign.
void washer(float x,float y,float r,float yaw,float angle,float brightness){
 float sn=sinf(angle),cs=cosf(angle),h=max(.09f,fabsf(cosf(yaw)));
 for(int j=max(0,int(y-r-3));j<min(H,int(y+r+4));j++)
 for(int i=max(0,int(x-r-3));i<min(W,int(x+r+4));i++){
   float u=((i-x)*cs-(j-y)*sn)/r;
   float v=((i-x)*sn+(j-y)*cs)/r;
   float z=sqrtf(u*u+sq(v/h));
   float bevel=lor((z-.93f)*34)+.86f*lor((z-.57f)*28);
   float k=atan2f(v/h,u);
   float m=cosf(k*2+yaw+angle);
   float alpha=s(.44,.56,z)*s(1.07,.96,z);
   C c=gold*(.4f+.25f*m)+opal*(bevel*.72f+.81f*powf(fabsf(m),12));
   c=c*(.921f+.079f*cosf(64*k+angle));
   pic[j*W+i]=mix(pic[j*W+i],c*brightness,alpha);
 }
}
void ornaments(){
 // Plucked droplets settle on the unused keys. Bowing rounds out the
 // reservoir. The lower edge lifts away from the felt on the airy return.
 float lift=s(12,447,b)*s(903,691,b)+s(1542,1854,b)*s(2977,2586,b);
 float drift=sin(t*.851f-.3f);
 float cx=X(6)+42*drift+12*beat2;
 float R=103+29*lift+7*spring+10*breath+4*beat;
 float cy=max(R+26,423.4f-py-keys[6]*.41f-R-14-46*lift-9*bow+7*cosf(.89*t));
 float scene=.126f+.814f*lift+.096f*breath+.042f*bow;
 float phase=t*1.92f+2.67f*ring+bow;
 float shape=.021f*sinf(7.863f*t)*beat+.047f*(mallet-silver)+.018f*click;
 // Pools of light in the defocussed bridges. Every change of direction
 // follows either a string or a tiny return, never a broadband flash.
 for(int j=0;j<56;j++){
   float a=hash1(77+j*5.33f),z=hash1(j+5.91f);
   float x=40+924*a-21*sinf(.87f*t+j);
   float y=62+204*z+9*sinf(t+j*1.63f);
   float level=.014f+.041f*bow+.037f*scatter+.033f*spill;
   disk(x,y,6+14*hash1(j+429),a<.44f?opal:C{107,158,231},level,1);
 }
 for(int j=0;j<226;j++){
    float u=hash1(j+31.87f),a=hash1(j*.51f),v=hash1(j+411);
    float x=u*W+11*cosf(.66f*t+v*8);
    float y=433*v+13*sinf(.942f*t+u*18);
    disk(x,y,.61f+a*2.762f,opal,(.091f+.27f*scatter+.196f*plunk+.23f*spill)*(.132f+.633f*u),1.86f);
 }
 for(int k=2;k<=10;k++){
    if(k==6||k==5||k==7)continue;
    float r=7+12*hash1(k+41.3f)+5*light[k];
    float x=X(k)+12*sinf(1.73*t+k);
    float y=Y(k)-r-9-66*light[k];
    bead(x,y,r,k+t,.25f+light[k]*.56f,.053f*light[k],1.16,k);
    disk(x,Y(k)-1,6.81f,gold,.23f+.17f*light[k],2.17);
 }
 // G and D are held inside a moving ellipse. Pass behind the lens.
 for(int j=0;j<3;j++){
    float a=.931*t+2.0944f*j;
    float x=cx+(175+48*ring)*cosf(a);
    float y=cy+67*sinf(a)+21*cosf(a);
    float r=(18+10*bow+8*silver)*(.81f+.24f*sinf(a));
    if(sinf(a)<0)washer(x,y,r,t*2.93f+3*j,sinf(2*a),.89f+silver*.29f);
 }
 bead(cx,cy,R,phase,sat(scene),shape,1.09+.274*silver,4);
 disk(cx,cy+R+4,11,gold,.126+.214*ring,2.84);
 for(int j=0;j<3;j++){
    float a=.931*t+2.0944f*j;
    float x=cx+(175+48*ring)*cosf(a);
    float y=cy+67*sinf(a)+21*cosf(a);
    float r=(18+10*bow+8*silver)*(.81f+.24f*sinf(a));
    if(sinf(a)>=0)washer(x,y,r,t*2.93f+3*j,sinf(2*a),.89f+silver*.29f);
 }
 // A narrow fan of caustics travels across the white felt. Dust motes
 // refract twice, caught first in the glass, then in the strings.
 for(int k=4;k<=8;k++){
   float x=X(k),d=x-cx;
   float r=lor(d/124);
   float reflected=.098f+.252f*ring+.161f*bow+.291f*plunk;
   for(int l=-36;l<=36;l++){
     float y=Y(k)-4+2.71f*sinf(.125f*l+phase);
     disk(x+l,y,2.61f,opal,r*reflected*lor((l-19*cosf(phase))*.095f),.51f);
   }
 }
 // Alternate node and brass. One bead for each present note; the old F
 // between C and D has gone. Stretch over one attack, dissolve into the rim.
 for(auto n:rise){
    float age=b-n.onset;
    if(age<-12||age>367)continue;
    int k=4+n.pitch;
    float fly=s(0,143,age);
    float up=s(141,239,age);
    float drift=(k-6)*1.73f;
    float tx=cx+R*sinf(drift*.526f+up*.517f);
    float ty=cy+R*cosf(drift*.526f+up*.517f);
    float x=X(k)*(1-fly)+tx*fly;
    float y=(Y(k)-36)*(1-fly)+ty*fly-119*jump(age,143);
    float r=24*s(-6,2,age)*s(234,131,age);
    bead(x,y,r,phase+n.pitch,.84f,sinf(fly*9)*.135f,1.37f,k);
    for(int j=0;j<29;j++){
      float u=hash1(j+139*k);
      float v=hash1(j+11.19*k);
      float a=6.28f*u;
      float halo=s(130,206,age)*51;
      disk(tx+halo*cosf(a)*v,ty+halo*sinf(a)*v,1.15f+v,
           n.p==BRASS?opal:C{158,214,246},.747f*s(124,153,age)*s(283,172,age),1.19);
    }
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
      float shade=1.035f-.167f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.301f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}

int main(int argc,char**argv){
 sharp.read(1152,648);haze.read(1152,648);action.read(1152,648,4);lamp.read(1584,672);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5){
   notes.push_back(n);
   if((n.p==NODE||n.p==BRASS)&&n.onset>=2156&&n.onset<=2444)rise.push_back(n);
 }
 if(notes.empty())abort();
 for(int j=1;j<argc;j++){
    touch(atoi(argv[j]));upright();ornaments();finish();
 }
}
