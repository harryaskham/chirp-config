// The Borrowed Fair. Follow one living whale from a flooded street to
// the outside row of a fairground carousel. No cut between the two records.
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
}frame,sea,pier,actor[4][5];
enum Part{BREATH,WIPER,UPPER,PANE,RAIL,VELOUR,AXLE,CORD,WHEEL,HUSH,DROPS,GLASS,UNDER,HAZE,MIST,WATER,THUMB,PRINT,KICK,SKIN,FOLD,SILK,ROUND,CATCH};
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

float landing,drum,zoom,X,Y,turn,lift,shine,shade,oil,tap,horns,plume,spark,iron,veil,lace,answer,gild,high,shuttle,load,crank,hum,clearance,second;
bool first;
void pose(int f){
 t=(f-420)/28.f;first=f<420;b=first?t*5/3:t*2.8f;
 landing=s(-5.7f,7.6f,t);
 drum=s(5.71428f,13.91f,t);
 // Keep periods in seconds here: both records are audible in the room
 // through the small interval around the change of tempo.
 float approach=s(-14.43f,-.19f,t);
 float pull=s(.271f,12.33f,t);
 lift=first?drive(AXLE,.41,.92):drive(WATER,.35,1.02);
 shine=first?drive(PANE,.19,.78):drive(GLASS,.12,1.24);
 oil=first?drive(VELOUR,.45,1.28):drive(HAZE,.73,1.72);
 horns=first?drive(BREATH,.37,.79):drive(UNDER,.26,1.55);
 tap=first?drive(DROPS,.07,.59,.21):drive(SKIN,.084,.413,.18);
 answer=first?drive(RAIL,.04,.94):drive(CATCH,.084,1.03);
 gild=first?drive(UPPER,.224,.868):drive(PRINT,.096,.52);
 plume=first?drive(CORD,.14,.68):drive(THUMB,.194,1.24);
 spark=first?drive(HUSH,.065,.337):drive(SILK,.07,.793,.27);
 iron=first?drive(WHEEL,.104,.44):drive(KICK,.05,.659,.161);
 veil=first?drive(WIPER,.121,.91):drive(MIST,.348,.775);
 lace=first?0:drive(FOLD,.113,.591);
 shuttle=first?0:drive(ROUND,.22,.71);
 high=s(-1.941f,-.725f,t)*s(3.01f,1.13f,t);
 // The front pole comes to rest on F#3; the wheel does not start until
 // the second F#5, when bass and drum enter together.
 turn=.553f*max(0.f,t-5.7142857f)*s(5.71f,6.421f,t);
 zoom=1.411f+1.871f*approach-2.636f*pull+.102f*s(13,17.9,t);
 X=512-94*(1-approach)+74*sinf(.593*t)*drum;
 Y=293+zoom*(111*pull-7)-19*sinf(.711*t)*(1-drum)+1.67f*iron;
 clearance=s(-3.93f,.39f,t);
 second=s(-1.44f,5.42f,t);
}
float ux(float x){return X+(x-624)*zoom;}
float uy(float y){return Y+(y-480)*zoom;}
void outside(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float q=x+.364f*y;
    float w=sin(.028f*q+.52f*t);
    float rip=(1.06f+1.31f*tap)*sinf(.174f*y+.031f*x+1.86f*t);
    float dx=3.6f*w+1.761f*sin(.046f*y+.014f*x+.891f*t);
    C c=sea.get(261+x+149*sinf(.14f*t)+rip,29+y+dx+11*sinf(.24f*t));
    float beam=sq(.5f+.5f*sinf(.0267f*q+.58f*t));
    c=c*(.741f+.172f*oil+.12f*beam)+blue*(veil*.18f+plume*.126f+horns*.217f);
    if(landing>0){
       float wet=s(371,554,y);
       C outside=pier.get(224+x*1.078f-81*sinf(.267f*t)+wet*rip,18+y*1.097f+wet*.76f*dx);
       c=mix(c,outside*(.74f+.18f*oil)+blue*(.063f+veil*.249f),landing);
    }
    if(landing>.01f)c=c*(1-.67f*landing*s(1,.52f,sq((x-X)/(522*zoom))+sq((y-uy(650))/(47*zoom))));
    pic[y*W+x]=c;
 }
}
void deck(){
 float fade=s(-5.98f,2.47f,t);
 if(fade<=0)return;
 float sparks[1248]={};
 for(int i=0;i<1248;i++){
   float u=asinf(clamp((i-624)/518.f,-1.f,1.f));
   sparks[i]=(.76f+.212f*cosf(24*(u+turn*.24f)))*(.26f+.73f*s(-.01,1.57,t));
   for(auto n:notes)if(n.p==GLASS||n.p==CATCH){
      float dt=t-n.onset/2.8f;
      if(dt<0||dt>3.1)continue;
      float dir=n.p==GLASS?1:-1;
      float wash=u-dir*(dt*1.341f-1.13f);
      sparks[i]+=n.vel*1.233f*lor(wash*6.11f);
   }
 }
 for(int y=0;y<H;y++)for(int x=max(0,int(ux(102)));x<min(W,int(ux(1147)));x++){
   float u=(x-X)/zoom+624,v=(y-Y)/zoom+480;
   // Puddles catch only a broken image of the mirrored valance.
   bool reflected=v>671;
   if(reflected){
      u+=7*sinf(.411f*v+t*1.432f)+2.7f*cosf(.129f*v-u*.137f);
      v=1340-v-3.48f*sinf(.275f*v+t);
   }
   if(v<0||v>=701)continue;
   if(!reflected&&v>598&&v<641){
      // Worn boards travel beneath the fixed skirt.
      float slide=11*sinf(turn*8+(u-624)*.011);
      u+=slide*s(598,612,v)*s(641,632,v);
   }
   if(v<112) v+=s(637,726,u)*6.8f*sinf(t*4.384f-.061f*u);
   float a=0;
   C c=frame.get(u,v,&a);
   if(a<.01f)continue;
   float hot=s(116,213,c.r)*s(171,242,v);
   float light=sparks[int(u)];
   if(v<351) c=c*(.537f+.294f*light)+gold*(hot*light*.242f);
   else{
      float stripe=lor(8*sinf((u-624)*.051f-turn));
      c=c*(.662f+.268f*landing)+opal*(.35f*hot*stripe+.123f*gild);
   }
   c=c+C{14,58,83}*((1-landing)*.693f);
   if(reflected)c=c*(.443f+.283f*sin(.517f*y+1.26f*t));
   auto& p=pic[y*W+x];
   p=mix(p,c,fade*a*(reflected?.537f:1));
 }
 for(int j=-6;j<=6;j++){
   float ang=j*pi/12;
   float x=624+513*sinf(ang);
   float y=257+28*cosf(ang);
   disk(ux(x),uy(y),6.1*zoom,gold,sparks[int(x)]*fade*.559f,2.7f);
 }
}
void rod(float x,float y,int k,float face,float a){
 float z=zoom,dy=22*face;
 float low=uy(599+dy),hi=uy(318+dy);
 float extent=3.741f*z;
 float top=y-(y-hi)*clearance,base=y+(low-y)*clearance;
 for(int j=max(0,int(top));j<min(H,int(base));j++){
    float v=(j-y)/z;
    for(int i=max(0,int(x-extent));i<min(W,int(x+extent+1));i++){
       float u=(i-x)/extent;
       float twist=.621f*sinf(.381f*v+u*2.612f-turn*5);
       float h=lor(5.43f*(u-.267f*twist+.12f));
       C c=mix(C{66,37,24},gold,.41f+.37f*twist)+opal*h;
       pic[j*W+i]=mix(pic[j*W+i],c,a*s(1,.88f,fabsf(u)));
    }
 }
 for(int m=0;m<=4;m++){
    float u=m/4.f;
    float v=top*(1-u)+base*u;
    float energy=.169f+.389f*answer;
    if(k==0)energy+=.374f*high;
    disk(x,v,z*3.38f,sun,a*energy,1.49f);
 }
}
void rider(int k,float face,bool back){
 const int which[]={0,1,2,3,0,1,2,3};
 int n=which[k];
 float phase=turn+pi*k/4;
 float side=sinf(phase);
 float depth=(1+face)*.5f;
 float x=ux(624+382*side),y=uy(456+face*24);
 float a=k?second:1;
 float wave=drum*(23+5*lift)*sinf(phase*3+2.67f*t);
 y+=zoom*(wave-(1-second)*(8*horns+10*lift)+tanhf(iron)*3);
 if(!k){
    x-=(1-s(-14.98f,-2.73f,t))*246;
    y+=43*(1-clearance)*sinf(.773f*t);
 }
 if(back)a*=.814f;
 // Let the two faces turn through a common edge rather than swapping
 // between a right- and a left-facing cutout in a single exposure.
 a*=.53f+.47f*s(.016,.211,fabsf(face));
 // Objects turn edge-on; near the flanks retain their actual breadth.
 float width=(n==0?246:n==1?213:n==2?224:203);
 float sz=zoom*(.881f+.119f*depth);
 float sx=sz*sqrtf(sq(face)*.9775f+.0225f);
 float sy=sz;
 if(x+width*sz<0||x-width*sz>W||a<=.015)return;
 if(clearance>0)rod(x,y,k,face,(k?second:1)*clearance);
 if(!back&&clearance>0){
   // A worn brass stirrup under each mount; the stirrup lags the rigid pole.
   float swing=5.6f*sinf(phase*2-t*2.87f)*drum;
   for(int j=0;j<40;j++){
      float r=j/39.f;
      float u=sin(pi*(r-.5f));
      float v=cosf(pi*(r-.5f));
      float px=x+sz*(17*u+swing*v),py=y+sz*(13+39*v);
      disk(px,py,1.17f*sz,opal,.26f*a*clearance,1.02f);
   }
 }
 auto& im=actor[n][0];
 float z=width/im.w;
 float level=clamp(log2f(1/(sqrtf(sx*sy)*z))-.22f,0.f,4.f);
 int l=int(level),h=min(4,l+1);
 float mixmip=level-l;
 float glimmer=first?gild:answer;
 float bat=(1-clearance)*sinf(t*1.91f);
 for(int j=max(0,int(y-94*sz));j<min(H,int(y+94*sz));j++)
 for(int i=max(0,int(x-width*sx*.55f));i<min(W,int(x+width*sx*.55f));i++){
   float u=(i-x)/(sx*z),v=(j-y)/(sy*z);
   if(back)u=-u;
   v-=side*13;
   u+=im.w*.5f;v+=im.h*.5f;
   if(n==0){
      float flap=1.1f-.86f*clearance;
      v+=flap*(79*sq(s(635,88,u))*sinf(t*1.973f-1.95f+.0036f*u)+.047f*(u-699)*cosf(t*.831f));
      float fin=s(429,624,v)*s(579,728,u)*s(1017,836,u);
      u+=fin*55*bat;v+=fin*33*cosf(1.91f*t)*flap;
   }
   if(u<1||u>=im.w-1||v<1||v>=im.h-1)continue;
   float alpha;
   float a2;
   C c=actor[n][l].get((u+.5f)/(1<<l)-.5f,(v+.5f)/(1<<l)-.5f,&alpha);
   C m=actor[n][h].get((u+.5f)/(1<<h)-.5f,(v+.5f)/(1<<h)-.5f,&a2);
   c=mix(c,m,mixmip);
   alpha+=mixmip*(a2-alpha);
   if(alpha<.02)continue;
   if(n==0){
      float glass=s(215,236,v)*s(283,262,v)*s(613,646,u)*s(983,953,u)*s(99,211,c.r);
      float ridge=lor((v-377+39*sinf(.021f*u-1.571f*t)+22*sinf(.042f*u+t))/11);
      c=c+ice*(ridge*(.256f+shine*.21f)*(1-landing))+gold*(glass*(.121f+shine*.592f+.512f*answer));
   }
   float trim=lor(.021f*(u-im.w*(.52f+.44f*sinf(phase+.772f*t)))+.007f*v);
   c=c*(.693f+.298f*depth+.17f*oil)+blue*(.19f-.12f*landing)+opal*(trim*(.038f+.28f*glimmer));
   if(back)c=c*night;
   auto& p=pic[j*W+i];
   p=mix(p,c,a*alpha);
 }
 if(k==0){
    float trace=s(-8.87f,-7.89f,t)*s(4.1f,3.01f,t);
    for(int i=0;i<4;i++)
      disk(x+(i-1)*13.41f*sz,y-22.38f*sz,2.18f*sz,gold,trace*(.216f+.47f*shine),2.1f);
 }
}
void lamps(){
 // The delay measured from the glass to its echo becomes the flight
 // of a little bead. Begin with one, then two, then three answers.
 // The last F#3 release and the first F#4 echo sit either side of
 // Glass F#5, 724.5 and 725.446 ms away. Cross the pitch in light.
 float up=s(-.7245f,0,t),down=s(0,.7254464f,t);
 if(t>-.7245f&&t<1.25f){
   float r=s(-.7245f,-.576f,t)*s(1.24f,.73f,t);
   float px=X+zoom*(12+46*sinf(up*pi)-11*up);
   float py=Y-zoom*(23+49*up);
   float f=r*(1-.87f*down);
   disk(px,py,zoom*3.44f,ice,f*1.81f,3.46f);
   disk(px,py,zoom*14.4f,sun,f*.234f,2.31f);
 }
 if(!first)for(auto n:notes)if(n.p==CATCH){
    float onset=-99;
    for(auto q:notes)if(q.p==GLASS&&q.pitch==n.pitch&&q.onset<n.onset)onset=q.onset;
    float u=s(onset,n.onset,b);
    float life=s(onset,onset+.164f,b)*s(n.onset+2.421f,n.onset+.037f,b);
    if(life<.001)continue;
    float x=ux(624+382*sinf(turn));
    float y=uy(457+21*cosf(turn));
    if(onset==0){x=X+zoom;y=Y-72*zoom;}
    float dest=ux(624+211*sinf(.42f*onset));
    float home=uy(298+11*sinf(onset));
    dest=clamp(dest,69.f,953.f);
    home=clamp(home,62.f,312.f);
    x=clamp(x,109.f,915.f);
    y=clamp(y,154.f,514.f);
    for(int j=0;j<35;j++){
       float r=sat(u-j*.0081f);
       float px=x*(1-r)+dest*r+91*sinf(r*pi);
       float py=y*(1-r)+home*r-39*sinf(r*pi);
       disk(px,py,j?1.6f:5.6f,opal,n.vel*(j?.24f:2.39f)*life*(1-j/35.f),1.7f);
    }
 }
 for(int k=0;k<367;k++){
   float seed=hash1(k+521),d=hash1(k*9.46f);
   float x=1108-fmodf(1122*d+(1+seed)*21*(t+15),1122);
   float y=599-fmodf(hash1(k*3.69f)*619+(13.15f+27*seed)*(t+15),619);
   float u=.451f+.39f*sinf(.47f*k+1.769f*t);
   float glint=.139f+.26f*tap+.33f*spark+.31f*lace+.23f*shuttle;
   disk(x,y,seed*1.89f+.411f,mix(ice,sun,landing),glint*u,1.51f);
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
      C c=(pic[i]+a*(.41f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}



int main(int argc,char**argv){
 frame.read(1248,702,4);sea.read(1584,672);pier.read(1584,672);
 actor[0][0].read(1376,768,4);actor[1][0].read(1152,648,4);
 actor[2][0].read(1536,576,4);actor[3][0].read(1376,768,4);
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
    pose(atoi(argv[i]));outside();
    vector<pair<float,int>> horses;
    for(int k=0;k<8;k++)horses.push_back({cosf(turn+k*pi/4),k});
    sort(horses.begin(),horses.end());
    for(auto [depth,k]:horses)if(depth<0)rider(k,depth,true);
    deck();
    for(auto [depth,k]:horses)if(depth>=0)rider(k,depth,false);
    lamps();finish();
 }
}
