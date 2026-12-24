// The Tide Watch. 04v9 beats 416..544. One continuous move through glass.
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
}pipes,hands,watch,red,whitefish,garden;
enum Part{GLASS,FILM,UNDER,HAZE,MIST,WATER,THUMB,PRINT,KICK,SKIN,FOLD,SILK,SWEEP,ROUND,TRACE,SPOKE,RIM,CATCH};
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
 P rot(float a)const{return {x*cosf(a)-y*sinf(a),x*sinf(a)+y*cosf(a)};}
};
P polar(float angle){return {cosf(angle),sinf(angle)};}
P between(P a,P c,float u){return a+(c-a)*u;}
float F[18],angle,radius,stage,surface,down,up,lower,transfer,spin,eye;
float hinge,turn,again,d1,d2,cd1,cd2,final1,final2,second,release;
P centre;
float note(int part,int pitch,float after){
 for(auto n:notes)if(n.p==part&&n.pitch==pitch&&n.onset>after)return n.onset;
 return 144;
}
void action(int frame){
 b=frame*.1f;t=frame/28.f;
 for(int k=0;k<18;k++)F[k]=drive(k,.133f,.516f,.81f);
 F[KICK]=drive(KICK,.052,.387,.06);F[SILK]=drive(SILK,.051,.21,.113);
 F[MIST]=drive(MIST,.571,1.32,.84);
 F[WATER]=drive(WATER,.191,.71,.3);
 hinge=note(PRINT,76,0);turn=note(PRINT,76,32);
 d1=note(FILM,62,54);d2=note(PRINT,74,58);release=note(FILM,66,57);
 cd1=note(GLASS,78,90);cd2=note(GLASS,78,108);
 final1=note(ROUND,66,100);final2=note(ROUND,66,116);
 second=note(FILM,76,115);again=note(FILM,76,101);
 transfer=s(turn-.26f,d1+.391f,b);
 lower=s(d1,d1+1.967f,b)*s(d2+1.45f,d2,b);
 float clear=s(hinge,16,b);
 float look=s(19,36,b);
 float out=s(38,49,b);
 float hit=s(release,77,b);
 stage=s(68,81,b);
 spin=1.043f*t-.181f*F[SWEEP]+.117f*F[THUMB]+.061f*F[TRACE];
 eye=3.1f*s(.21,hinge,b)-3.103f*s(hinge,hinge+4.564f,b);
 radius=108+48*clear+168*look-69*out+109*transfer+553*hit+1.1f*F[KICK];
 angle=-.836f+.22f*sinf(.491f*t)+.693f*clear+.306f*F[RIM]-.147f*F[SWEEP]+.164f*lower;
 centre={504+21*sinf(.73f*t)+10*F[THUMB]+86*look-71*out-72*lower,
         294+19*cosf(1.138f*t)+9*F[KICK]-25*look+9*out+89*lower-37*transfer};
 down=s(cd1,again+.327f,b)*s(final1+.483f,final1-2.773f,b);
 up=s(cd2,second+.421f,b)*s(final2+.12f,final2-1.852f,b);
 surface=255+167*(1-s(73,90,b))-51*down+68*up+8*F[WATER]-4*F[KICK];
}
void dial(){
 float z=1152/(radius*11.5f/3.589f);
 float ux=cosf(angle)*z,uy=sinf(angle)*z;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float dx=x-centre.x,dy=y-centre.y;
   float r2=(sq(dx)+sq(dy))/sq(radius);
   auto& o=pic[y*W+x];
   if(r2>1.011f){
      o=pipes.get(432+(x-512)*.718f+41*sinf(.481f*t),245+(y-288)*.731f+16*F[UNDER]);
      o=o*(.71f+.157f*F[MIST]+.113f*F[GLASS]);
      float u=(x-512)*.998f+576,v=(y-288)*1.032f+321;
      u+=(x<512?1:-1)*(19*F[ROUND]+6*F[CATCH]+174*s(21,35,b)-123*s(38,51,b)+149*transfer);
      v+=(x<512?-1:1)*(8*sinf(t)+7*F[THUMB]+31*s(27,37,b));
      if(u>=0&&u<1151&&v>=0&&v<647){
        float a;C hand=hands.get(u,v,&a);
        o=mix(o,hand*(.832f+.257f*F[ROUND]+.214f*F[CATCH]),a);
      }
   }else{
      float bow=1.06f-.284f*s(0,1,r2)*(1-stage);
      float px=dx*bow/radius,py=dy*bow/radius;
      float u=688+px*506,v=583+py*181;
      float ripple=.642f*sinf(.046f*x+1.88f*t)+.571f*cosf(.029f*x-2.34f*t);
      float wy=y-surface+(1.41f+1.84f*F[FOLD])*ripple;
      float gy=384+(wy<0?wy*min(1.106f,368.f/surface):wy*min(1.106f,369.f/(576-surface)));
      u+=(689+(x-512)*1.213f+27*cosf(.813f*t)-u)*stage;
      v+=(gy-v)*stage;
      bool submerged=v>384;
      if(submerged){
         u+=2.19f*sinf(.031f*v+t)+1.1f*F[SKIN]+3.17f*F[UNDER];
         v+=1.413f*ripple;
      }
      C g=garden.get(u,v);
      float glint=s(141,216,g.r)*s(103,196,g.g);
      float caustic=lor((u-533+.43f*(v-400)+62*sinf(t*.773f))/68);
      float shaft=(.043f+.093f*F[HAZE]+.105f*F[SWEEP])*caustic;
      o=g*(.739f+.138f*F[HAZE]+.078f*stage)+opal*(glint*(.154f+.11f*F[CATCH]))+ice*shaft;
      if(submerged)o=o+C{14,56,62}*(.124f+.45f*F[MIST]);
   }
   if(r2>.932f&&r2<2.696f){
      float u=576+ux*dx+uy*dy,v=576-uy*dx+ux*dy;
      if(u>0&&v>0&&u<1151&&v<1151){
        float a;C c=watch.get(u,v,&a);
        float h=lor((u+.33f*v-811-614*cosf(.817f*t))/29);
        o=mix(o,c*(.81f+.107f*F[WATER]+.421f*h+.136f*F[RIM]),a);
      }
   }
 }
}

struct Fish {P pos;float a,width,flip;};
Fish swim(int i){
 float side=i?-1:1;
 float orbit=spin*.538f+angle*.43f+.38f+pi*i;
 float lean=.49f+.061f*F[SPOKE]-.107f*F[PRINT]+.041f*sin(2.16*t);
 float enlargement=s(21,36,b)*s(54,41,b);
 float zoom=min(352.f,radius);
 P start=centre+polar(orbit)*(lean*zoom);
 float tilt=orbit+pi*.5f+.153f*sinf(2.31f*t+1.3f*i);
 float w=zoom*(1.049f+.15f*enlargement+.064f*F[GLASS]);
 // Pause with the faces together. Red dives to D4; white answers on D5.
 float meet=s(42,turn,b);
 float returnToSky=s(release,74,b);
 P near=centre+P{-119*side+16*sinf(t*.832f),33*side+85*side*lower-19*F[PRINT]};
 start=between(start,near,meet);
 float aim=i?pi:0;
 tilt+=(aim+4*pi-tilt)*meet;
 float angle2=aim+4*pi-.194f*side+.24f*cosf(2.013f*t+i)+.29f*lower*(i?-1:1);
 tilt+=(angle2-tilt)*meet;
 w+=(269+38*transfer-w)*meet;
 // Enter the watch and separate on the low answer.
 float phi=(b-75)*.134f+pi*i;
 P turnAt={507+225*sinf(phi),301-96*cosf(phi)+27*F[WATER]};
 float wide=s(74,cd1,b);
 float v=sat((b-cd1)/(cd2-cd1));
 float h=sat((b-cd2)/(final2-cd2));
 float leap=sin(pi*h);
 float q=sin(pi*v);
 float shift=(v-h)*476;
 float x=512+side*(shift-238)+37*cosf(t*1.716f)+17*F[FILM];
 float y=surface+24+q*(101+51*side)-leap*(141+67*side)+33*side+6*F[ROUND];
 P end={x,y};
 P outside=between(turnAt,end,wide);
 float turnAngle=(aim+4*pi)+.43f*sinf(phi-.03f);
 float a1=side*.59f*cosf(pi*v);
 float a2=pi+side*1.169f*cosf(pi*h);
 float turnBack=s(final1-1.84f,cd2+1.401f,b);
 float attitude=aim+4*pi+(a1+(a2-a1)*turnBack);
 float target=turnAngle+(attitude-turnAngle)*wide;
 float finalBow=s(final2,128,b);
 if(i)outside.y+=16*down+26*finalBow;
 outside.y+=59*down-23*up+24*finalBow;
 outside.x-=side*75*finalBow;
 target+=side*1.063f*finalBow;
 return {between(start,outside,returnToSky),tilt+(target-tilt)*returnToSky,
   w+returnToSky*(43+71*sin(phi*1.61f)*(1-wide)-52*wide+15*F[CATCH]),
   (i?-1.f:1.f)*(1-2*turnBack)};
}
void fish(int k,Fish f){
 Image &im=k?whitefish:red;
 float z=960/f.width,co=cosf(f.a),sn=sinf(f.a);
 float flip=1;
 if(b>49){
    float turn=s(49,54,b);
    flip+=turn*(f.flip-1);
 }
 float fin=F[FOLD]*.367f+F[SILK]*.417f;
 float p=4.12f*t+k*3.534f+.45f*F[TRACE]+.27f*F[THUMB];
 float amp=.72f+.311f*F[ROUND]+.123f*F[CATCH];
 float size=.591f*f.width;
 for(int y=max(0,int(f.pos.y-size));y<min(H,int(f.pos.y+size+1));y++)
 for(int x=max(0,int(f.pos.x-size));x<min(W,int(f.pos.x+size+1));x++){
   float dx=(x-f.pos.x)*z,dy=(y-f.pos.y)*z;
   float u=480+co*dx+sn*dy,v=(-sn*dx+co*dy);
   if(u<0||u>915)continue;
   float q=s(643,19,u);
   v+=amp*(84*sq(q)*sinf(p-.009f*u)+18*q*cosf(.017f*u+2*t));
   float spread=(1+q*.127f*cosf(p-.016f*u))*(1+.108f*fin);
   v=270+v/(spread*(flip>=0?1:-1)*max(.67f,abs(flip)));
   if(v<=1||v>538)continue;
   u+=s(300,452,v)*s(231,471,u)*s(686,582,u)*42*sinf(p+.71f);
   float a;C c=im.get(u,v,&a);
   if(a<=0)continue;
   // Footprint filtering on the gold wires where the fish are tiny.
   if(z>1.42f){
      float w=z*.227f;
      c=(im.get(u-w,v-w)+im.get(u+w,v-w)+im.get(u-w,v+w)+im.get(u+w,v+w))*.25f;
   }
   float r2=(sq(x-centre.x)+sq(y-centre.y))/sq(radius);
   a*=s(1,.939f,r2);
   float star=lor((u+.43f*v-633-414*sinf(1.971f*t+k))/36);
   float wave=.53f+.471f*cosf(.043f*u+t*3.19f+v*.014f);
   float deep=s(-8,24,y-surface)*stage+(1-stage);
   float light=.82f+.132f*F[k?SPOKE:GLASS]+.131f*F[k?FILM:ROUND];
   c=c*(light+.33f*star+.047f*wave)+ice*(.12f*deep*wave+.09f*s(661,31,u)*F[TRACE]);
   c=mix(c,c*C{.71f,.94f,.97f}+C{2,14,21}*(.47f+.57f*wave),deep*stage*.82f);
   auto& o=pic[y*W+x];o=mix(o,c,a);
 }
}
void glasswork(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float u=(x-centre.x)/radius,v=(y-centre.y)/radius;
    float r=sq(u)+sq(v);
    if(r>1)continue;
    auto& o=pic[y*W+x];
    float c=(1-stage);
    float band=lor((u+.51f*v+.574f-.291f*sinf(.739f*t))*11);
    float point=lor((sq(u+.441f)+sq(v+.653f))*220);
    float edge=lor((r-.902f)*28);
    o=o*(1-.39f*sq(r)*c)+ice*((.14f*band+.461f*edge+.81f*point)*c*(.74f+.573f*F[GLASS]));
 }
 // The twelve little windows take the notes in pitch order.
 if(stage<1)for(int i=0;i<12;i++){
    float a=angle+pi*i/6;
    P win=centre+P{0,-1.115f*radius}.rot(a);
    float strength=.13f+.244f*F[RIM];
    for(auto n:notes){
        if(n.pitch%12!=i||n.pitch<55)continue;
        float age=b-n.onset;
        if(age>0&&age<5)strength+=n.vel*s(0,.076f,age)*s(n.hold+1.21f,n.hold*.31f,age);
    }
    disk(win.x,win.y,.036f*radius,opal,strength*.813f,2.86);
 }
}
void gift(Fish a,Fish c){
 // A bright air pearl passes at releases. The start and follow are the
 // mouths, not marks on the screen; the note register sets its arc.
 auto mouth=[](Fish f){return f.pos+polar(f.a)*(.386f*f.width);};
 for(auto n:notes){
    float age=b-n.onset;
    if(n.pitch<58||age<0||age>n.hold+.51f)continue;
    bool give=n.p==PRINT||n.p==SPOKE||n.p==FILM;
    bool answer=n.p==ROUND||n.p==TRACE;
    if(!give&&!answer)continue;
    float power=s(0,.089f,age)*s(n.hold+.431f,.7f*n.hold,age);
    float phase=s(0,n.hold,age);
    P h=mouth(a),j=mouth(c);
    if(answer||n.p==SPOKE)swap(h,j);
    for(int k=9;k>=0;k--){
       float u=sat(phase-.029f*k);
       P v=between(h,j,u);
       v.y+=sin(pi*u)*(n.pitch<69?61:-62);
       float cap=(sq(v.x-centre.x)+sq(v.y-centre.y))/sq(radius);
       if(cap>.944)continue;
       float bright=(1-.089f*k)*power;
       disk(v.x,v.y,k?2.04f:5.14f,answer?ice:opal,(k?.65f:1.051f)*bright,1.91f);
    }
 }
}
// Read back below the surface; a ripple leaves the colours doubled
// in a thin sheet. The little wakes follow the actual point of entry.
void waterline(Fish a,Fish c){
 if(stage<.69f)return;
 float power=s(.69f,.99f,stage);
 for(int x=0;x<W;x++){
    float line=surface-(1.41f+1.84f*F[FOLD])*(.642f*sinf(.046f*x+1.88f*t)+.571f*cosf(.029f*x-2.34f*t));
    float d1=abs(x-a.pos.x),d2=abs(x-c.pos.x);
    float w=lor(d1/68)*lor((surface-a.pos.y)/61)+lor(d2/68)*lor((surface-c.pos.y)/61);
    float wave=cosf(x*.079f+t*7.413f);
    line+=w*(6*wave+4*sinf(.17f*x-3.61f*t));
    for(int y=max(0,int(line-7));y<min(H,int(line+113));y++){
       float z=y-line;
       float q=lor((z-9)/9);
       float rip=sinf(z*.933f+.083f*x+t*4.88f)+.54f*cosf(.417f*z+t*5.4f);
       int u=clamp(int(x+rip*(3.71f+w*12.4f)),0,1023);
       C ref=pic[clamp(int(line-z*.69f+rip*2),0,575)*W+u];
       auto& o=pic[y*W+x];
       if(z>2)o=mix(o,ref,power*(.118f+.417f*w)*s(97,6,z)*(.411f+.33f*rip));
       o=o+ice*(power*(.31f*lor(z/1.73f)+w*(.481f*lor(z/3)+.138f*q*abs(rip))));
    }
 }
 for(auto f:{a,c}){
   float speed=lor((f.pos.y-surface)/67);
   for(int j=0;j<87;j++){
      float k=hash1(j+93),dx=(k-.5f)*233;
      float age=t*(.94f+.41f*hash1(j+54))+j*.171f;
      age-=floorf(age);
      float x=f.pos.x+dx*(age+.31f);
      float y=surface-4*age*(1-age)*(.67f+speed)*(6+49*hash1(j))+.04f*dx;
      float alpha=power*speed*(1-age)*.811f;
      disk(x,y,.91f+2.33f*hash1(j+211),ice,alpha,2.11f);
   }
 }
}
void splash(){
 for(int i=0;i<301;i++){
    float x=551+541*cosf(i*4.361f)+12*sinf(t+i);
    float y=622-fmodf(703*hash1(i)+t*(11+27*hash1(i+92)),691);
    float l=s(0,.13f,hash1(i+.128f))*(.083f+.366f*F[SILK]+.164f*F[SKIN]);
    disk(x,y,.73f+1.56f*hash1(i+16),i%4?opal:ice,l*(.747f+.37f*cosf(t*2+i)),1.81f);
 }
 if(stage<.97f)return;
 for(auto n:notes){
   if(n.onset<cd1)continue;
   if(n.p!=SPOKE&&n.p!=PRINT&&n.p!=ROUND&&n.p!=FILM)continue;
   float age=(b-n.onset)/2.8f;
   if(age<0||age>1.861f)continue;
   float side=n.p==ROUND?-1:1;
   float x=512+side*219*sin((n.onset-cd1)*.267f+1.31f);
   for(int i=0;i<31;i++){
     float f=hash1(i+n.onset),dt=age-.135f*f;
     if(dt<0)continue;
     float power=s(1.51f,.58f,dt);
     float h=dt*(104+f*297-dt*321);
     if(h<0)continue;
     float dx=dt*(hash1(i+n.onset+.93f)-.5f)*424;
     float r=1+3.1f*sq(hash1(i+1.01f));
     disk(x+dx,surface-h,r,ice,.441f*power,1.61f);
     disk(x+dx-1,surface-h-1,.44f*r,opal,power,1.71f);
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
      float shade=1.067f-.134f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.22f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}




int main(int argc,char**argv){
 pipes.read(864,486);hands.read(1152,648,4);watch.read(1152,1152,4);
 red.read(960,540,4);whitefish.read(960,540,4);garden.read(1376,768);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int i=1;i<argc;i++){
    action(atoi(argv[i]));dial();
    Fish a=swim(0),c=swim(1);
    fish(1,c);fish(0,a);gift(a,c);glasswork();waterline(a,c);splash();finish();
 }
}
