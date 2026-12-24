// The Locksmith: the metal bird borrowed from one hand, set free by the other.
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
}pipework,hands,arches,actor[3][5];
enum Part{GLASS,FILM,HAZE,MIST,WATER,THUMB,KICK,SKIN,FOLD,SILK,ROUND,RIM,CATCH,POST,KITE,ROPE,BANK,REED,WAKE,FOOT,STONE,LEATHER,SLEEVE,CHAIN};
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


float press,rake,flash,far,light,bed,bow,hum,click,stepper,wash,fall,lift,speed,turn,lock,breath,open,teeth,go;
float scale,px,py,pan,railX,x0,axisY,r0,angle,flap,wing,hover,quake;
bool box,run,wide;
constexpr float joint=495;
void cue(int i){
 t=(i-joint)/33.f;box=i<joint;run=t>=2.78409f;wide=i>=855;
 b=box?t*2.8f:t*2.2f;
 flash=box?drive(GLASS,.141,.97):drive(KITE,.101,.743);
 far=box?drive(FILM,.041,.541):drive(POST,.087,.811);
 light=box?drive(HAZE,.23,.756):drive(BANK,.18,.716);
 bed=box?drive(WATER,.109,1.14):drive(FOOT,.072,.897);
 bow=box?drive(RIM,.152,.571):drive(WAKE,.113,.84);
 hum=box?drive(MIST,.434,.972):drive(ROPE,.175,1.03);
 click=box?drive(SILK,.036,.481):drive(CHAIN,.059,.613,.21);
 stepper=box?drive(KICK,.062,.743):drive(LEATHER,.03,.39);
 wash=box?drive(FOLD,.12,.54):drive(SLEEVE,.052,.273,.41);
 fall=box?drive(ROUND,.105,.655):drive(REED,.106,.682);
 lift=box?drive(THUMB,.08,.39):drive(STONE,.082,.417);
 speed=box?drive(SKIN,.051,.533):0;
 turn=box?drive(CATCH,.113,.39):0;
 lock=s(-14.9,-11.66,t);
 breath=s(-11.43,-5.7,t);
 press=s(-2.921,-1.85,t);
 rake=s(-2.326,-1.869,t);
 go=s(.032955,2.778,t);
 open=s(.032955,2.617,t);
 float change=s(-5.715,-2.916,t);
 float close=s(-13.79,-8.824,t);
 teeth=0;
 for(auto n:notes)if(n.p==(box?THUMB:CHAIN)||n.p==(box?ROUND:STONE))
   teeth+=s(n.onset,n.onset+.22f,b);
 quake=1.61f*stepper+.661f*speed;
 scale=1.225f+.221f*close+.872f*change-.614f*go;
 px=488+23*close-15*change-128*go;
 py=273-15*close+34*change-11*go;
 pan=31*lock-54*close-9*breath;
 x0=px+scale*(pan-124*(1-lock)+119*go);
 axisY=py+scale*(-51*(1-lock)-31*(1-press)-6*bed-6*lift+5*turn+4*rake-42*go+5*sinf(t*1.121f)*(1-press));
 r0=.306f*scale;
 angle=.09f*(1-lock)-.056f*breath+.137f*press-.21f*go+.06f*turn;
 flap=-.13f+.352f*lock-.25f*press+.15f*fall+go*(.371f+.551f*sinf(15*t));
 hover=1.03f;
 railX=0;
 if(run){
    float q=s(2.78,11,t);
    railX=201+782*q;
    x0=321+185*q+83*sinf(2.16f*t)+13*bed;
    axisY=299+34*sinf(1.78f*t)+44*cosf(.835f*t)-34*flash-13*bed;
    r0=.413f-.134f*q+.061f*cosf(t*1.344f);
    angle=.187f*cosf(1.78f*t)+.07f*flash;
    flap=.55f+1.027f*sinf(15.71f*t+.213f*flash);
    hover=.93f+.22f*sinf(9.181f*t);
 }
 if(wide){
    float u=(t-10.90909f)/10.90909f;
    railX=294+461*u;
    float dive=s(11.99,13.2,t),climb=s(14.11,17.596,t);
    float bank=s(16.71,20.351,t);
    x0=79+794*u+47*sinf(3.12f*u);
    axisY=171+256*dive-256*climb+33*cosf(t*2.07f)+8*stepper;
    r0=.128f-.061f*dive+.142f*bank;
    angle=.28f*cosf(2.07f*t)+.946f*(dive-climb)*cosf((t-13.76f)*1.56f+1.73f);
    flap=.49f+1.2f*sinf(16.51f*t+.221f*teeth);
 }
}
void theatre(){
 float approach=scale*.72f+.512f;
 float drift=sin(.714f*t);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float u=(x-px)/scale+433-pan,v=(y-py-quake)/scale+280;
    float h=u+44*open-12*press;
    float j=v-7*press+27*(1-lock);
    float z=s(582,585,u);
    h+=z*(+43*(1-lock)-418*open-81*breath+8*turn);
    j+=z*(27*fall+37*lock-4*flash);
    float a=0;
    C arm=hands.get(h,j,&a);
    if(j<0||j>=647||u<0||u>=1151||((h>540)!=(u>584)))a=0;
    float fg=.317f+.178f*light+.144f*hum;
    C p=pipework.get(432+(x-512)/approach*.87f+13*drift,243+(y-288)/approach*.861f);
    p=p*fg+blue*(.062f+.174f*far);
    if(open>0)p=mix(p,arches.get(224+x*.741f,124+y*.39f),.697f*open);
    float shadow=s(1,.05f,sq((x-x0+29)/(503*r0))+sq((y-axisY-227*r0)/(85*r0)));
    float sheen=lor((h-418+14*drift-24*turn+11*j*.051f)/78);
    C lit=arm*(.721f+.17f*light+.093f*speed-.56f*shadow)+gold*((.087f+.283f*flash+.133f*bow)*sheen);
    pic[y*W+x]=mix(p,lit,a);
 }
}
void valley(){
 // Move with the kingfisher until the flute repeats; only then show the drop.
 float k=wide?.959f:.271f;
 float base=wide?railX-221:railX;
 float top=wide?42+12*sinf(.421f*t):112+38*sinf(.411f*t);
 float lane=(333-top)/k;
 for(int y=0;y<H;y++){
   float v=top+y*k;
   float shift=wide?0:2.18f*sinf(v*.028f+t);
   for(int x=0;x<W;x++){
      float u=base+x*k+shift;
      C c=arches.get(u,v);
      if(!wide){
         c=(c+arches.get(u-2,v-1)+arches.get(u+2,v+1))*(1.f/3);
         c=c*C{.911,.837,.878}+blue*.24f;
      }else{
         float dot=s(114,231,c.r)*s(366,483,v);
         c=c*C{.971,.932,.947}+opal*(dot*(.11f+.67f*light+.46f*far+.32f*hum));
         if(v>345)c=c+blue*(.052f+.183f*fall+.152f*wash);
      }
      pic[y*W+x]=c;
   }
 }
 if(!wide)return;
 float r=(t-10.90909f)/10.90909f;
 float shift=452+84*r;
 float sc=.256f-.045f*r;
 float py=lane-466*sc+2.163f*bed;
 // Canal, seen edge-on; the lower hull travels behind the iron fence.
 for(int j=max(0,int(py));j<min(H,int(lane+3));j++)for(int i=int(shift-768*sc);i<int(shift+768*sc);i++){
    float u=(i-shift)/sc+768,v=(j-py)/sc;
    float a=0;C c=actor[2][2].get(u*.25f,v*.25f,&a);
    float hot=s(150,251,c.r);
    c=c*(.617f+.22f*light)+opal*(hot*(.218f+.689f*bow+.41f*flash));
    auto& p=pic[j*W+i];
    float iron=(j>lane-19&&(abs(remainderf(i*k+base,5.37f))<.673f||j>lane-2||fabsf(j-lane+16)<.819f))?.79f:0;
    p=mix(p,c,a*(1-iron));
 }
 // Lamps hanging from a second, inverted towpath.
 for(int n=0;n<37;n++){
    float x=20+39*n-base*.612f;
    float d=abs(remainderf(x*k+base-171,209.f))/94;
    float y=lane+36+16*sq(d)+7*sinf(t*.852f+.12f*n);
    if(x<0||x>=W)continue;
    for(int j=int(lane+18);j<y;j++){
      auto& c=pic[j*W+int(x)];c=mix(c,C{23,15,18},.61f);
    }
    disk(x,y,2.21f,opal,.72f+.74f*click+.59f*wash+.25f*lift,2.3f);
 }
 for(auto n:notes)if(n.p==STONE||n.p==REED||n.p==WAKE){
    float f=(b-n.onset)/2.2f;
    if(f<=0||f>2.1f)continue;
    float z=f/2.1f;
    float x=shift-133+98*sinf(6.34f*n.onset);
    for(int m=0;m<55;m++){
       float p=m/55.f;
       disk(x+169*z*(p-.5f),lane-6-42*sinf(pi*z)*(1-sq(2*p-1)),1.16f,opal,(1-z)*n.vel*.97f);
    }
 }
}
void layer(int idx,float x,float y,float theta,float size,float squash,bool rear){
 auto& m=actor[idx];
 float side=cosf(theta),up=sinf(theta);
 float r=1/size;
 float mip=clamp(log2f(r)-.283f,0.f,4.f);
 int l=int(mip),h=min(4,l+1);
 float d=mip-l;
 float tilt=.053f*teeth;
 float reach=size*(idx?518:641);
 float glint=(box?.61f:.36f)*flash+.341f*light+.66f*bow+.42f*hum;
 for(int j=max(0,int(y-reach));j<min(H,int(y+reach+1));j++)
 for(int i=max(0,int(x-reach));i<min(W,int(x+reach+1));i++){
    float u=((i-x)*side+(j-y)*up)*r,v=((j-y)*side-(i-x)*up)*r/squash;
    if(idx){
       if(u>72||u<-502||fabsf(v)>144)continue;
       float r2=u*u+v*v;
       if(r2<3456){
         float radius=s(1471,778,r2);
         // Disk rotates on the axle; no twisting the ring of teeth.
         float a=remainderf(tilt*6.547f-theta,pi/3)*radius;
         float u0=u;
         u=u*cosf(a)-v*sinf(a);v=u0*sinf(a)+v*cosf(a);
       }
    }else if(u>590||u<-575||fabsf(v)>281)continue;
    float a1,a2;
    C c=m[l].get((u+640)/(1<<l),(v+360)/(1<<l),&a1);
    C c2=m[h].get((u+640)/(1<<h),(v+360)/(1<<h),&a2);
    float alpha=a1+(a2-a1)*d;
    if(alpha<.007f)continue;
    c=mix(c,c2,d);
    float line=lor((u-177+157*sinf(1.86f*t)+.293f*v)/34);
    float sheen=lor((u-359*sinf(t*.746f)+v*.163f)/148);
    float goldrim=s(117,211,c.r);
    if(rear)c=c*night*.63f;
    else{
       c=c*(.748f+.112f*bed+.107f*light+.115f*lift+.193f*sheen);
       c=c+opal*(goldrim*glint*.38f+line*(.123f+.14f*click+.17f*flash));
       if(!idx&&sq(u-191)+sq(v+123)<2241){
           float iris=lor((u-188)*.031f)*lor((v+129)*.052f);
           c=c+gold*(.26f*fall*iris+.367f*turn*iris);
       }
    }
    auto& p=pic[j*W+i];p=mix(p,c,alpha);
 }
}
void flight(){
 if(!run){
    // The spring between the ceramic fingertip and the jewel. Wound
    // backwards, then drawn inside the pin before it takes to the air.
    float ax=px+(640-(43*(1-lock)-418*open-81*breath+8*turn)-433+pan-44*open+12*press)*scale;
    float ay=py+(267-27*fall-37*lock+4*flash-280+7*press-27*(1-lock))*scale+quake;
    float fed=s(-5.27f,-8.12f,t);
    for(int i=0;i<550;i++){
       float u=i/549.f*fed;
       float wire=sin(pi*u);
       float x=x0+(ax-x0)*u;
       float y=axisY+(ay-axisY)*u+scale*wire*(116+21*fall+3.46f*sinf(9.41f*u+t));
       disk(x,y,.87f*scale,sun,fed*(.318f+turn*.31f+click*.298f),.16f);
       if(i%55==17)disk(x,y,1.661f*scale,opal,fed*.331f,2.531f);
    }
 }
 if(run){
    // Fine gilt wire unspools in the slipstream of the bird.
    for(int j=0;j<481;j++){
       float u=j/481.f;
       float x=x0-r0*(331+884*u);
       float y=axisY+r0*(69+u*(87*cosf(10.83f*u-3*t)+61+29*click));
       disk(x,y,1.3f-.845f*u,sun,(.316f+.539f*flash+.41f*wash)*(1-u),.39f);
    }
 }
 if(t>0)layer(1,x0+18*r0*go,axisY-31*r0*go,angle+flap*(1-.18f*go)+.241f*go,r0*(1-.06f*go),hover,true);
 layer(0,x0,axisY,angle,r0,1,false);
 layer(1,x0,axisY,flap+angle,r0,hover,false);
 if(!wide){
    float u=x0+r0*(202*cosf(angle)+133*sinf(angle));
    float v=axisY+r0*(202*sinf(angle)-133*cosf(angle));
    disk(u,v,8.41f*r0,opal,.61f*flash+.63f*fall+.613f*far,3.2f);
 }
 for(int k=0;k<259;k++){
   float a=hash1(k+371),r=hash1(k+66);
   float x=1120-fmodf(1219*a+(1.1f+r)*(t+15)*26+(run?247*(t-2.78409f):0),1219);
   float y=609-fmodf(661*r+21*(t+15)*(1.76f-a),661);
   disk(x,y,.52f+1.91f*r,(k%3?gold:ice),(.115f+.11f*sinf(k+.834f*t))*(1+1.61f*speed+2.18f*click+wash),1.73f);
 }
 if(wide){
    // Points of light come free from the wire and spin into the valley.
    for(int k=0;k<119;k++){
       float seed=hash1(212.79f+k);
       float released=11.251f+seed*9.163f;
       float dt=t-released;
       if(dt<0||dt>2.2f)continue;
       float q=(released-10.90909f)/10.90909f;
       float x=79+794*q+47*sinf(3.12f*q)+dt*(18*sinf(k)+14);
       float y=171+256*s(11.99,13.2,released)-256*s(14.11,17.596,released)+33*cosf(released*2.07f)+dt*dt*93-36*dt;
       disk(x,y,(1.05f+1.3f*sin(pi*dt/2.2f)),sun,(.62f+.36f*click)*s(2.2f,.4f,dt),2.634f);
    }
 }
 if(run&&!wide){
   // Two rails at different depths go by close to the lens.
   for(int k=0;k<2;k++)for(int j=0;j<H;j++){
      float x=fmodf(2142*(k+1)-1267*(t-2.78f)+j*(.106f+.063f*k),2956);
      if(x<0)x+=2956;
      for(int i=max(0,int(x-109));i<min(W,int(x+115));i++){
         auto& p=pic[j*W+i];
         p=mix(p,C{19,24,47}+gold*(.13f*lor((i-x-36)/8)),s(98,25,fabsf(i-x))*.72f);
      }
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

 pipework.read(864,486);hands.read(1152,648,4);arches.read(1584,672);
 actor[0][0].read(1280,720,4);actor[1][0].read(1280,720,4);
 actor[2][0].read(1536,576,4);
 // Alpha-weighted minification keeps the tiny windows alive without
 // letting the original green backdrop into the ends of the feathers.
 for(auto& chain:actor)for(int h=1;h<=4;h++){
   Image& old=chain[h-1];Image& small=chain[h];
   small.w=old.w/2;small.h=old.h/2;small.c=4;small.a.resize(small.w*small.h*4);
   for(int v=0;v<small.h;v++)for(int u=0;u<small.w;u++){
     int i=4*(v*small.w+u),alpha=0;
     int c[3]={};
     for(int j:{0,1})for(int k:{0,1}){
       int p=4*((v*2+j)*old.w+u*2+k);
       alpha+=old.a[p+3];
       for(int n=0;n<3;n++)c[n]+=old.a[p+n]*old.a[p+3];
     }
     for(int n=0;n<3;n++)small.a[i+n]=c[n]/max(1,alpha);
     small.a[i+3]=(alpha+2)/4;
   }
 }
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){
    cue(atoi(argv[i]));if(run)valley();else theatre();flight();finish();
 }
}
