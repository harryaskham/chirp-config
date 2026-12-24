// The Penny Moon. The wire bows under the weight of the coin. A second,
// lighter wire takes the treble. Rotation is integrated in units of radius.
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
}door,box,coin,roofs;
enum Part{ROOF,FLOOR,SHADOW,KEEL,HANG,GROUND,PEDAL,SOLE,COAT,DUST,TREAD,WOOL,BRASS,KNOT,FALL,LEFT,RAIL,LOW,PAD,SNAP,CHIP,FLOAT};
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






float high,root,breath,wing,last,low,bass,foot,hand,dust,wood;
float radius,tilt,angle,X,Y,contact,span,roll;
float wire(float x){
 float d=x-X;
 float bow=lor(d/(117+radius*.63f));
 float slope=(.042f*sinf(1.091f*t)+.021f*hand);
 return contact+d*slope-(21*low+9*root+12)*(1-bow)
    +(2.073f+19*breath+9*wood)*sinf(.053f*d)*cosf(b*8.72f-.04f*fabsf(d))*lor(d/381);
}
void cue(int f){
 t=(f-480)/32.f;
 bool evening=t<0;
 b=t*(evening?136:96)/60;
 high=evening?drive(ROOF,.163,.561):drive(WOOL,.084,.467);
 root=evening?drive(FLOOR,.161,.591):drive(LEFT,.076,.297);
 breath=evening?drive(SHADOW,.084,.581):drive(BRASS,.046,.43);
 wing=evening?drive(KEEL,.13,.73):drive(KNOT,.047,.36);
 last=evening?drive(HANG,.272,.94):drive(FLOAT,.156,.601);
 low=evening?drive(GROUND,.137,.929):drive(LOW,.13,.73);
 bass=evening?drive(PEDAL,.113,.761):drive(RAIL,.102,.7);
 foot=evening?drive(SOLE,.068,.501,.293):drive(PAD,.053,.29);
 hand=evening?drive(COAT,.044,.423):drive(SNAP,.037,.247);
 dust=evening?drive(DUST,.046,.487):drive(CHIP,.031,.271);
 wood=evening?drive(TREAD,.047,.411):drive(FALL,.062,.422);
 float move=s(-7.916f,-3.819f,t),part=s(-3.471f,-.5f,t);
 float sky=s(.03f,4.68f,t);
 float drift=s(5.03f,9.93f,t),home=s(14.32f,17.351f,t);
 span=0;float rise=0;
 if(!evening)for(auto n:notes)if(n.p==LEFT||n.p==PAD||n.p==SNAP){
    float a=b-n.onset;
    if(a<=0)continue;
    float duration=n.p==LEFT?.77f:n.p==PAD?1.706f:1.042f;
    float u=sat(a/duration);
    float arc=u*(1-u)*4;
    float weight=n.vel*(n.p==PAD?197:n.p==LEFT?64:152);
    rise+=weight*arc;
    span+=s(0,1,a/duration)*n.vel*(n.p==LEFT?1.347f:1.927f);
 }
 roll=span*.78f+.092f*max(t,0.f);
 float pullback=s(9.91f,10.711f,t);
 radius=107+72*move+71*part-158*sky+37*drift-62*pullback+48*home;
 tilt=.024f*sinf(t*1.841f)+.135f*hand+.122f*wing+.212f*breath+.161f*wood;
 tilt+=s(-3.372f,-.437f,t)*pi*2+pi*(s(.96f,2.166f,t)*2+s(7.09375f,8.4f,t)*2+s(10,11.087f,t)*2+s(15,15.964f,t)*2);
 angle=evening?.163f*hand+.183f*high-.076f*root:roll;
 X=512+63*sinf(1.167f*t)*move*(1-part)-133*sky+186*drift-123*pullback+197*home+31*sinf(roll);
 contact=288+radius+sky*3+18*root+12*foot+12*low;
 Y=contact-radius-rise;
 if(evening){
    X+=56*(1-move);
    Y=288+61*(1-move)+7*sinf(1.46f*t)*(1-part)+4*hand;
 }
}
void lockside(){
 float approach=s(-15,-7.92f,t);
 float x=557+48*approach+4*wing;
 float y=336-128*approach-6*foot;
 float scale=.932f+2.381f*approach;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float a=(i-512)/scale+x,v=(j-288)/scale+y;
    float depth=s(329,425,v);
    a+=depth*(1+1.727f*bass)*(.827f*sin(.267f*v+t*3.4f)+.726f*cos(.114f*a+v*.613f+.74f*t));
    C c=door.get(a,v);
    float warm=s(101,221,c.r);
    c=c*(.684f+.201f*low+.176f*root+.082f*breath)+gold*(warm*(high*.313f+wing*.23f));
    pic[j*W+i]=c;
 }
 // Air from the organ pedal breaks free of the water between the pilasters.
 for(auto q:notes)if(q.p==PEDAL){
   float age=(b-q.onset)*60/136;
   if(age<=0||age>4.61f)continue;
   for(int k=0;k<49;k++){
      float a=hash1(k+q.onset);
      float v=hash1(k+.338f);
      float x0=(k%2?758:453)+18*sinf(4*age+v)+105*(a-.5f);
      float y0=426-(38+72*v)*age+19*a;
      float r=scale*(1.146f+.771f*sinf(k+.923f*age));
      float alpha=q.vel*s(0,.127f,age)*s(4.613f,2.125f,age);
      float i=(x0-x)*scale+512,j=(y0-y)*scale+288;
      disk(i,j,r,ice,alpha*.256f,1.221f);
      disk(i-r*.37f,j-r*.54f,r*.391f,opal,.886f*alpha);
   }
 }
 for(int i=0;i<8;i++){
    float a=512+((i%2?670:543)-x)*scale;
    float c=288+(263-y+52*(i/2))*scale;
    disk(a,c,2.45f*scale,opal,(.224f+foot+hand+wood+last)*.271f,2.25f);
 }
}
void plate(){
 float r=radius/107;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float u=(i-X)/r+672,v=(j-Y)/r+378;
    float sheen=lor((u-v*.32f-481-161*sinf(.97f*t)-191*hand)/46);
    C c=box.get(u,v);
    float shine=s(82,181,c.r);
    float shade=s(171,98,hypotf(u-672,v-378));
    c=c*(.724f+.142f*root+.15f*low+.13f*high)+sun*(shine*(sheen*.368f+.046f+.192f*wing));
    pic[j*W+i]=c*(1-.351f*shade);
 }
 for(int i=0;i<8;i++)for(int side:{-1,1}){
    float d=(.271f+i*.231f)*247;
    disk(X+side*d*r,Y+.51f*247*r,r*2.41f,opal,(.333f+hand+foot)*(.131f+.721f*dust),2.27f);
 }
}
void skyline(){
 float pan=8+536*s(-.1,20.91,t);
 float y=46+22*sinf(.491f*t)+6*foot;
 float sunup=s(9.4f,14.9f,t);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    C c=roofs.get(i+pan,j+y);
    float lit=s(89,235,c.r);
    float mist=lor((j-353)/103.f);
    c=c*C{.881f,.897f,.934f}*(.728f+.137f*bass+.181f*low+.052f*high);
    c=c+opal*(lit*(.123f+.162f*root+.061f*wing))+blue*(mist*.12f*sunup);
    pic[j*W+i]=c;
 }
 for(int i=0;i<3;i++){
    float x=955+i*63+173*sat(t/20)-pan;
    disk(x,425+i*1.729f-y,2.26f,opal,.313f+.237f*high,2.1f);
 }
 float spun=s(.011f,.419f,t);
 for(int i=0;i<W;i++){
    float a=wire(i),d=i-X;
    float glint=lor((d+88*t-331*roll)/57);
    for(int k=0;k<3;k++){
       float v=a+k*(6+(.031f*d)*cosf(t*.841f)+1.867f*breath*sinf(d*.061f));
       float tail=spun*s(t*561+61,t*561-12,fabsf(d));
       float y=v-.61f*cosf(.671f*d+k);
       for(int j=max(0,int(v-4));j<min(H,int(v+5));j++){
          float q=j-y;
          auto& c=pic[j*W+i];
          C strand=mix(C{44,22,16},k?C{198,137,69}:C{248,197,108},s(1.459f,.38f,fabsf(q+.32f)));
          c=mix(c,strand,tail*s(2.163f,.673f,abs(q)));
       }
       if(k==0)disk(i,y,.88f,opal,tail*(.327f+glint+hand+breath),.456f);
    }
 }
}
// Reflections in red brass. The wire has ordinary tuning pins at each end.
void anchor(float x,float y,float scale,int flip){
 if(x<-124||x>W+124)return;
 for(int j=max(0,int(y-92*scale));j<H;j++)for(int i=max(int(x-89*scale),0);i<min(W,int(x+89*scale));i++){
    float dx=(i-x)/scale*flip,dy=(j-y)/scale;
    float h=abs(dx),w=26+17*s(83,113,dy)+15*lor((dy-72)/4)+31*s(161,263,dy);
    float d=hypotf(dx,dy);
    float r=hypotf(dx*.79f,dy*.826f);
    C metal={34,26,25};
    float u=0;
    if(dy>=0&&h<w){
       u=s(w,w-2,h);
       float gleam=lor((dx-w*.43f)/4)+.74f*lor((dx+w*.811f)/5);
       metal=C{57,27,16}+gold*(.457f*gleam)+blue*(.497f*s(-12,41,dx));
       metal=metal*(.56f+.41f*s(61,96,dy));
       if(dy>83&&dy<101)metal=metal+gold*(.31f*lor(remainderf(dy,5)));
    }
    if(r<58){
       u=s(58,56,r);
       float pat=.44f+.34f*sin((dx*.123f+dy*.094f))+.27f*cosf(r*.381f);
       metal=C{24,19,27}+gold*(.371f*pat+.47f*lor((r-53)/1.33f)+.366f*lor((r-49)/.74f));
       float bolts=hypotf(abs(dx)-39,abs(dy)-34);
       if(bolts<7)metal=gold*(.23f+lor((bolts-5)/1.23f));
    }
    if(d<36){
       float tilt=atan2f(dy,dx)+span;
       float z=d+.723f*sinf(27*tilt);
       metal=C{24,23,26}+sun*(.476f*lor((z-34)/2.7f)+.13f*sinf(27*tilt));
       if(d<28)metal=C{83,48,34}+gold*(.733f*lor((dx+.32f*dy-10)/7.3f)+.18f*sinf(d));
       float head=d*max(abs(cosf(tilt)),abs(sinf(tilt)));
       if(head<16)metal=C{21,19,21}+opal*(.572f*lor((head-13)/1.23f)+.184f*cosf(d*.23f));
    }
    auto& p=pic[j*W+i];
    p=mix(p,metal*(.78f+.18f*root),u);
 }
 disk(x+flip*28*scale,y-5*scale,5*scale,sun,.31f+hand,2.71f);
}
void flight(){
 // Little gilt wings come out of the stamp. The first five movements are
 // the five D# entries, still together until Brass separates them.
 float hdir=s(.959f,4.762f,t),returning=s(10.02f,14.732f,t);
 for(int i=0;i<5;i++){
    float dt=t-i*(.625f/96);
    float release=s(.381f+.093f*i,2.92f+.415f*i,dt);
    if(release<=0)continue;
    float x=X+(47+71*i)*release+(222+13*i)*sinf(dt*.63f-.323f*i)*hdir-(371+61*i)*returning;
    float y=Y-radius*(.23f+.548f*release)-(86+13*i)*release+48*hdir*sinf(dt*1.16f+i*.733f);
    float width=11+6*hash1(i+.28f)+9*sinf(.767f*dt)*release;
    float wing=sinf((t-i*.117f)*14.86f)+.871f*breath+.516f*high;
    for(int k=-28;k<=28;k++){
       float u=abs(k)/28.f;
       float dx=k/28.f*width;
       float dy=-sinf(pi*u)*width*.373f-width*wing*u*.547f;
       float a=(1.017f-u)*.921f;
       disk(x+dx,y+dy,1.311f+.41f*a,sun,release*a);
    }
    disk(x,y,1.72f,opal,release*(.431f+.217f*wood),1.91f);
 }
 float x=1141-249*s(3.231f,4.54f,t)+246*s(5.065f,7.664f,t);
 anchor(x,wire(x),1.14f,-1);
 float end=1147-257*s(14.417f,19.776f,t);
 anchor(end,wire(end),1.3f,-1);
}
void token(){
 // Ray intersection with a tilted, reeded cylinder. Face and milled edge
 // share the rolling angle. True silhouette at ninety degrees.
 float co=cosf(tilt),si=sinf(tilt);
 float a=cosf(angle),c=sinf(angle);
 float depth=.0721f;
 float half=radius*(fabsf(co)+depth*fabsf(si));
 for(int j=max(0,int(Y-radius-2));j<min(H,int(Y+radius+2));j++){
   float v=(j-Y)/radius;
   if(fabsf(v)>1)continue;
   float side=sqrtf(max(0.f,1-v*v));
   float dim=fabsf(co)*side+fabsf(si)*depth;
   for(int i=max(0,int(X-half-1));i<min(W,int(X+half+1));i++){
      float u=(i-X)/radius;
      float fade=s(-.45f,.671f,(dim-fabsf(u))*radius);
      if(fade<=0)continue;
      C tone;
      float xd=(u-copysignf(depth,co)*si)/(fabsf(co)<1e-5f?copysignf(1e-5f,co):co);
      if(fabsf(xd)<=side){
         float x=a*xd+c*v,y=-c*xd+a*v;
         float uv=432+x*422.5f,vv=432+y*422.5f;
         float m=clamp(101/radius,.291f,1.541f);
         C f=(coin.get(uv+m,vv-.3f*m)+coin.get(uv-m,vv+.3f*m)+coin.get(uv+.3f*m,vv+m)+coin.get(uv-.3f*m,vv-m))*.25f;
         float q=lor((xd-.32f*v-.41f-.114f*sinf(angle)-1.53f*si)/.183f);
         float bright=s(81,196,f.r);
         float lum=.74f+.211f*high+.121f*wing+.145f*root;
         float sheen=lor((v+.41f*xd+.79f+.142f*sinf(t*2.91f))/.091f);
         tone=f*(lum*(.71f+.281f*fabsf(co)))+sun*(q*bright*(.56f+.39f*breath))+ice*(sheen*.244f*bright);
         tone=tone+gold*(s(.97f,1,hypotf(x,y))*.196f);
      }else{
         float x=copysignf(side,-si);
         float z=(u-x*co)/(fabsf(si)<1e-5f?.00001f:si);
         float milled=sin(116*(atan2f(v,x)-angle));
         float f=s(-.87f,.86f,milled);
         float l=1.01f-.471f*v+.073f*root;
         tone=mix(C{63,29,18},C{201,139,65},f)*l+ice*(lor((v+.237f)/.074f)*.57f)+gold*(.34f*s(.05,.071,fabsf(z)));
      }
      auto& p=pic[j*W+i];
      p=mix(p,tone,fade);
   }
 }
 if(t<0)return;
 float glimmer=.072f+.643f*hand+.71f*breath+.38f*wood;
 float x=X+half*cosf(angle+1.731f),y=Y+radius*sinf(angle+1.731f);
 for(int i=-51;i<52;i++){
    float q=glimmer*lor(i/8.f);
    disk(x+i,y-.063f*i,1.047f,ice,q);
    disk(x+.116f*i,y+i*.73f,1.22f,opal,q);
 }
 disk(x,y,5.71f,sun,glimmer,3.11f);
}
void flurry(){
 float wind=s(3.927f,17.18f,t);
 for(int i=0;i<791;i++){
    float v=hash1(i+61.28f),u=hash1(3*i+.57f);
    float a=(t+15)*(7+v*36);
    float y=fmodf(v*768+a,618)-21;
    float x=512+remainderf(1176*u-.371f*a-51*wind*t+9*sinf(t+v*19),1104);
    float light=(.092f+.156f*last+.138f*dust+.116f*hand+.25f*wind)*(.723f+.211f*sinf(t+i));
    float r=.484f+v*v*(.884f+1.271f*wind);
    disk(x,y,r,t<0?opal:ice,light,1.014f);
 }
 for(auto q:notes)if(q.p==LEFT||q.p==BRASS||q.p==CHIP||q.p==SNAP){
    if(t<0)continue;
    float u=(b-q.onset)*.625f;
    if(u<=0||u>.87)continue;
    for(int i=0;i<29;i++){
       float x=X+(hash1(i*3.22f+.83f)-.487f)*471*u;
       float dy=(417*u-57-hash1(i+.63f)*273)*u;
       if(dy>0)continue;
       disk(x,wire(x)+dy,.712f+1.76f*hash1(i),i%2?opal:ice,q.vel*(.761f+dust)*s(.78,.07,u),1.52f);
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




 door.read(1152,648);box.read(1344,756);coin.read(864,864,4);roofs.read(1584,672);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int i=1;i<argc;i++){
   cue(atoi(argv[i]));
   if(t< -7.916f)lockside();
   else{
      if(t<0)plate();else skyline();
      if(t>=0)flight();
      token();
   }
   flurry();finish();
 }
}
