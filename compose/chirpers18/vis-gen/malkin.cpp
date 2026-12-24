// Night Watch. A coin can ring. A house cat can hear it from another album track.
// The crossed gait is driven by Shoe. All four legs pivot in separate cut masks.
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
}cat,sky,stack,wall,flats,coin;
enum Part{WOOL,KNOT,FALL,LEFT,RAIL,SHADE,LOW,PAD,SNAP,CHIP,WIRE,NODE,HAIR,AMBER,NEON,TOUCH,RIM,STAY,THUMB,WINDOW,THREAD,WEIGHT,LIFT,SHOE,ZIP,SAND};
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







float amber,neon,touch,rim,stay,thumb,windowLight,thread,bass,lift,shoe,zipper,sand;
float travel,mag,ox,oy,road,angle,phase,roll,tilt,radius,X,Y,contact;
float gait,head,breath,look,bell,blink,closeup,pan;
bool endSong;
vector<float> steps;
struct P{
 float x,y;
 P operator+(P v)const{return {x+v.x,y+v.y};}
 P operator-(P v)const{return {x-v.x,y-v.y};}
 P operator*(float v)const{return {x*v,y*v};}
};
P mapCat(P a){return {ox+mag*(a.x-762),oy+mag*(a.y-656)};}
void score(int frame){
 t=(frame-472)/29.5f;endSong=t<0;
 b=t*(endSong?96:118)/60;
 amber=endSong?drive(WOOL,.129,.541):drive(AMBER,.182,.611);
 neon=endSong?drive(KNOT,.067,.376):drive(NEON,.093,.576);
 touch=endSong?drive(FALL,.071,.48):drive(TOUCH,.084,.562);
 rim=endSong?drive(LEFT,.091,.434):drive(RIM,.067,.257);
 stay=endSong?drive(RAIL,.183,.69):drive(STAY,.072,.322);
 thumb=endSong?drive(SHADE,.163,.582):drive(THUMB,.077,.537);
 windowLight=endSong?drive(LOW,.174,.643):drive(WINDOW,.217,.66);
 thread=endSong?drive(PAD,.067,.462):drive(THREAD,.137,.826);
 bass=endSong?drive(SNAP,.06,.384):drive(WEIGHT,.171,.481);
 lift=endSong?drive(CHIP,.062,.383):drive(LIFT,.127,.841);
 shoe=endSong?drive(WIRE,.15,.541):drive(SHOE,.066,.482,.42);
 zipper=endSong?drive(NODE,.089,.512):drive(ZIP,.042,.312);
 sand=endSong?drive(HAIR,.171,.665):drive(SAND,.051,.433);
 float reveal=s(-15.48,-10.231,t);
 float reach=s(-10.13,-5.429,t);
 float lean=s(-5.416,-.623,t);
 float rise=s(.022f,3.916f,t);
 float track=s(4.073f,10.231f,t);
 float crane=s(13.331f,18.742f,t);
 float near=s(20.46f,24.372f,t);
 look=s(-4.633,-1.907,t);
 closeup=lean*(1-rise);
 phase=0;
 if(!endSong)for(int k=0;k<int(steps.size());k++){
    float d=k?steps[k-1]:6.411f;
    phase+=s(d,steps[k],b);
 }
 gait=endSong?0:s(6.512,7.97,b);
 float cycle=pi*phase;
 float wave=sinf(2*cycle);
 float step=fabsf(sinf(cycle));
 travel=phase*131;
 head=-.133f*amber-.143f*neon+.151f*touch+.042f*sinf(.857f*t)+.136f*reach-.193f*look-.116f*thread+.061f*wave-.116f*rise;
 breath=4*sinf(t*2.16f)+4.31f*stay+4.33f*thumb+11*step-8*bass;
 bell=.281f*sinf(t*1.72f)+.037f*breath+.314f*zipper+.293f*rim;
 blink=s(-7.333f,-7.17f,t)*s(-6.819f,-7.173f,t)+s(-.773f,-.624f,t)*s(-.365f,-.613f,t)+s(7.52f,7.677f,t)*s(7.87f,7.697f,t)+s(21.22f,21.34f,t)*s(21.62f,21.343f,t);
 mag=.281f+.146f*reveal+.131f*reach+1.238f*lean-1.207f*rise-.181f*track-.127f*crane+.282f*near;
 ox=67+294*reveal+129*reach-557*lean+498*rise-141*track+93*crane-121*near;
 oy=804-306*reveal-37*reach+619*lean-587*rise-69*track+13*crane+41*near;
 road=oy-6*mag;pan=54+91*reveal+118*track+128*crane+67*near;
 float arrive=s(-13.47f,-6.817f,t);
 float up=s(-15.52f,-11.547f,t);
 float leave=s(-9.122f,-6.76f,t);
 roll=up*4*pi+3.41f*arrive+2.89f*leave;
 angle=roll+.144f*sand;
 tilt=up*pi*2+.316f*shoe+.177f*zipper+.091f*rim+pi*2*s(-10,-8.113,t);
 radius=104+32*up-130*arrive;
 X=696+183*up+(ox+mag*(337-85*head+17*bell)-879)*arrive+91*sinf(pi*arrive);
 Y=245+61*up+(oy-mag*(278+breath-66*head)-306)*arrive+20*sinf(t*1.932f)*(1-arrive)-33*thread+83*sinf(pi*arrive);
}
void city(){
 float shade=s(-8,-3,t);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float v=23+j+51*s(-16,-5,t)-33*s(4.07,15.64,t);
    C c=sky.get(pan+i,v);
    float warm=s(114,213,c.r);
    float blur=s(.0,1,shade);
    c=c*(.794f+.157f*windowLight+.093f*thumb)+gold*(warm*(.231f*amber+.364f*neon));
    pic[j*W+i]=mix(c,c*night,.443f*blur);
 }
}
void chimney(float mx,float bottom,float m){
 if(mx+261*m<0||mx-261*m>W)return;
 float top=bottom-639*m;
 for(int j=max(0,int(top));j<min(H,int(bottom));j++)for(int i=max(0,int(mx-391*m));i<min(W,int(mx+391*m));i++){
    float alpha;C c=stack.get((i-mx)/m+568,(j-top)/m,&alpha);
    auto& p=pic[j*W+i];
    p=mix(p,c*(.782f+.243f*windowLight+.146f*bass),alpha);
 }
}
void houses(){
 float liftIn=s(1.26f,4.127f,t),draw=s(7.51,16.19,t);
 float scale=.957f-.29f*draw+.391f*s(20.39f,24.172f,t);
 float x0=1368-693*liftIn-124*draw-.279f*travel;
 float y0=578-357*liftIn-131*draw-58*lift;
 if(t<1.2)return;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float x=(i-x0)/scale,y=(j-y0)/scale;
    if(x<0||x>1247||y<0||y>701)continue;
    int k=clamp(int(x/416),0,2);
    int row=y>345;
    float score=(k==0?windowLight:k==1?amber:neon);
    float open=s(4.127f+4.067f*k,4.76f+4.067f*k,t);
    float c=1;
    C v=flats.get(x,y,&c);
    float glow=s(109,224,v.r);
    float light=(.55f+.283f*score+.17f*thumb+.176f*stay);
    float blackout=row?.69f+.324f*thread:.37f+.661f*open;
    v=v*light*blackout+blue*(.154f*(1-open))+opal*(open*glow*(.17f+.37f*score+.074f*zipper));
    pic[j*W+i]=mix(pic[j*W+i],v,c);
 }
}
void ridge(){
 float k=.78f+mag*.471f;
 float y=road-414*k;
 if(y>=H)return;
 for(int j=max(0,int(y));j<H;j++)for(int i=0;i<W;i++){
    float u=(i-ox+travel*mag)/k+2718;
    float v=(j-y)/k;
    if(v>=639)continue;
    float a;C c=wall.get(fmodf(u,1135),v,&a);
    float shadow=lor((j-road-4)/(7+12*mag))*s(463,271,abs(i-ox)/mag);
    c=c*((.817f+.137f*windowLight+.092f*rim)*(1-.63f*shadow));
    pic[j*W+i]=mix(pic[j*W+i],c,a);
 }
}
void body(){
 if(oy-722*mag>=H)return;
 const float sn=sinf(-head),co=cosf(head);
 // Four separate moving masks for occluded limbs. Back paws cross behind
 // the nearer socks. The joints blend back into the same texture at the hip.
 for(int layer=0;layer<5;layer++){
    bool trunk=layer==4,front=layer%2==1,far=layer<2;
    float pivot=trunk?0:front?1003:592;
    float move=pi*(phase+float(far)+float(front));
    float direction=sinf(move);
    float spread=front?129:122;
    float dx=gait*(cosf(move)*89+(front?-1:1)*(far?1:-1)*spread);
    float dy=gait*(max(0.f,direction)*-59+4*shoe)+(far?13:0);
    float low=trunk?-100:372;
    float left=trunk?0:pivot-364,right=trunk?1456:pivot+394;
    for(int j=clamp(int(oy+(low-656)*mag),0,H);j<min(H,int(oy+67*mag));j++){
       float y=(j-oy)/mag+656;
       float flex=s(434,642,y);
       float lock=s(446,589,y);
       for(int i=clamp(int(ox+(left-762)*mag),0,W);i<min(W,int(ox+(right-762)*mag));i++){
          float x=(i-ox)/mag+762;
          float u=x,v=y;
          if(!trunk){
             u-=dx*flex+(front?11:-21)*sinf(pi*flex)*gait;
             v-=dy*lock;
          }
          if(trunk&&x<598){
             float a=s(581,105,x);
             v+=a*(79*sinf(t*1.881f+x*.0041f)+42*rim+34*thread+59*sand+66*sinf(phase*2.68f));
             u+=19*a*sinf(t*.931f+x*.0081f);
          }
          bool face=trunk&&x>918&&y<493;
          if(face){
             float w=s(938,1081,x)*s(481,361,y);
             float ax=x-1033,ay=y-297;
             u+=((co-1)*ax-sn*ay)*w;
             v+=(sn*ax+(co-1)*ay)*w;
             float h=s(181,106,v);
             u+=h*(14*neon-18*zipper+8*thread+31*touch+6*sinf(t*2.81f));
             float shut=s(32,11,hypotf(u-1197,(v-215)*.91f));
             v+=(v-215)*blink*3.7f*shut;
             float collar=s(352,378,v)*s(44,18,fabsf(u-1102));
             u-=bell*17*collar;
          }
          v+=breath*(1-s(339,639,v));
          if(u<0||u>1454||v<0||v>718)continue;
          float joint=u<736?421:u<865?471:430;
          if(!trunk){
             if((u>799)!=front||v<joint-4)continue;
             float divide=front?968-(v-446)*.051f:593+min(68.f,v-418)*.348f-.364f*max(0.f,v-486);
             if((front?u>divide:u<divide)!=far)continue;
             if(!front&&v>482&&v<563&&u<611&&!far)continue;
             if(!front&&v>508&&v<613&&u>559&&far)continue;
          }else if(v>joint+2&&v>412)continue;
          float alpha;
          C c=cat.get(u,v,&alpha);
          if(alpha<=.005)continue;
          if(!trunk&&far)c=c*.811f;
          float warm=s(1027,1257,u)*s(427,178,v);
          float dark=s(91,39,c.r);
          c=c*C{.846f,.823f,.921f}*(.939f+.111f*windowLight+.065f*amber+.094f*lift)+gold*(warm*(.097f*amber+.071f*bass));
          c=c+blue*(dark*(.072f+.067f*thread+.074f*thumb+.041f*sand));
          if(face){
             float eye=s(19,9,hypotf(u-1198,(v-216)*.824f));
             c=c+opal*(eye*(.031f+.072f*amber+.087f*neon));
             float ex=u-1201-1.3f*sinf(t),ey=v-216;
             float room=s(6,5,abs(ex))*s(8,7,abs(ey))*s(.31f,1.17f,min(abs(ex),abs(ey)));
             c=mix(c,C{244,189,81},room*closeup*(.51f+.316f*amber));
             if(blink>0&&abs(v-216)<24&&abs(u-1198)<20){
                float slit=lor((v-216+.018f*sq(u-1198))/2.6f);
                c=mix(c,C{52,48,65}*(1-.907f*slit),blink*s(23,14,fabsf(u-1198)));
             }
          }
          auto& m=pic[j*W+i];m=mix(m,c,alpha);
       }
    }
 }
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
         float lum=.74f+.211f*amber+.121f*thread+.145f*thumb;
         float sheen=lor((v+.41f*xd+.79f+.142f*sinf(t*2.91f))/.091f);
         tone=f*(lum*(.71f+.281f*fabsf(co)))+sun*(q*bright*(.56f+.39f*rim))+ice*(sheen*.244f*bright);
         tone=tone+gold*(s(.97f,1,hypotf(x,y))*.196f);
      }else{
         float x=copysignf(side,-si);
         float z=(u-x*co)/(fabsf(si)<1e-5f?.00001f:si);
         float milled=sin(116*(atan2f(v,x)-angle));
         float f=s(-.87f,.86f,milled);
         float l=1.01f-.471f*v+.073f*thumb;
         tone=mix(C{63,29,18},C{201,139,65},f)*l+ice*(lor((v+.237f)/.074f)*.57f)+gold*(.34f*s(.05,.071,fabsf(z)));
      }
      auto& p=pic[j*W+i];
      p=mix(p,tone,fade);
   }
 }

}
void tracks(){
 if(endSong||t<4.076)return;
 for(int j=0;j<int(steps.size());j++){
    float age=b-steps[j];
    if(age<0||age>11)continue;
    float x=ox+(131*(j+1)-travel+188)*mag;
    float y=road+17*mag+mag*(j%2?-3:3);
    for(int k=0;k<5;k++){
       float xx=x+(k==4?-6:11)*mag,yy=y+(k==4?0:4.2f*(k-1.5f))*mag;
       for(int v=max(0,int(yy-11));v<min(H,int(yy+11));v++)
       for(int u=max(0,int(xx-14));u<min(W,int(xx+14));u++){
          float a=s(1,.21f,sq((u-xx)/((k==4?19:8)*mag))+sq((v-yy)/((k==4?7:4)*mag)));
          auto& p=pic[v*W+u];
          p=mix(p,C{49,84,123},a*.622f*s(11,8,age));
       }
    }
 }
}
void powder(){
 for(int i=0;i<643;i++){
    float u=hash1(i*3.861f),v=hash1(i+.273f),a=(t+16)*(19+v*51);
    float y=fmodf(713*v+a,638)-26;
    float x=512+remainderf(u*1182-.44f*a-84*phase*v+8*sinf(t*1.21f+9*u),1108);
    disk(x,y,.51f+2.02f*v*v,ice,(.082f+.191f*sand+.13f*zipper+.09f*stay)*(.67f+.313f*sinf(i+t)),.88f);
 }
 if(t<0)return;
 for(int i=0;i<int(steps.size());i++){
    float age=(b-steps[i])*60/118;
    if(age<0||age>.71f)continue;
    for(int j=0;j<56;j++){
       float dx=957-762+112*(i%2?1:-1)+age*511*(hash1(j+.81f)-.81f);
       float dy=(627*age-66-268*hash1(j*1.113f))*age;
       if(dy<0)disk(ox+dx*mag,road+mag*dy,.61f+1.72f*hash1(j+.41f),ice,s(.673,.173,age)*(.46f+.171f*shoe));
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





 cat.read(1456,720,4);sky.read(1584,672);stack.read(1136,639,4);wall.read(1136,639,4);flats.read(1248,702,4);coin.read(864,864,4);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5){
    notes.push_back(n);if(n.p==SHOE)steps.push_back(n.onset);
 }
 for(int i=1;i<argc;i++){
    score(atoi(argv[i]));city();houses();
    chimney(112-.211f*travel,road+97,.841f);
    chimney(1181-.171f*travel,road+92,.591f);
    ridge();tracks();body();if(t< -6.77f)token();powder();finish();
 }
}
