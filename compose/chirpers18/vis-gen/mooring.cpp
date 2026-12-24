// The Winter Garden, Towpath 05. Water is an independent moving camera.
// 132 bpm. 33 fps gives 15 frames per quarter. The first frame is beat 360.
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
}town,vessel;
enum Part{POST,KITE,ROPE,BANK,REED,WAKE,FOOT,STONE,FAR};
struct Note{int p;float onset,hold,vel;int pitch;};
vector<Note> notes;
float t,b,lighting[5],level,centre,second,waterline,scale,tilt,pan,depth,release,rub,reed,bass,anchor,window,nightfall,exchange;
float drive(int k,float rise,float fade,float keep=1){
 float amt=0;
 for(auto n:notes)if(n.p==k){
   float dt=b-n.onset;
   if(dt>0&&dt<n.hold+fade*7)amt+=n.vel*s(0,rise,dt)*expf(-max(0.f,dt-keep*n.hold)/fade);
 }
 return amt;
}
void settime(int frame){
 b=frame/15.f;t=frame/33.f;
 bass=drive(FOOT,.21,1.08,.16);
 rub=drive(WAKE,.47,1.39);
 reed=drive(REED,.23,.92);
 anchor=drive(ROPE,.19,1.32);
 window=drive(KITE,.32,1.42);
 float last=drive(POST,.087,1.09);
 release=s(20.5025,31.4,b);
 depth=s(11,34,b);
 nightfall=s(23.1,42,b);
 float progress=s(-14,65,b);
 level=399-186*depth+16*s(35,48,b);
 centre=252+434*progress;
 second=centre-302*release;
 scale=2.911+.806*depth;
 tilt=.008f*sinf(t*1.71f)+.009f*bass-.007f;
 waterline=level+47+1.48*sinf(t*1.71f)+bass*1.86;
 pan=34+142*progress;
 exchange=s(18.8,20.5025,b)*s(24.5,22.0025,b);
 fill(lighting,lighting+5,.286f+.75*last);
 for(auto n:notes)if(n.p==ROPE||n.p==KITE||n.p==POST){
    float u=b-n.onset;
    if(u>=0&&u<n.hold+5){
       int h=n.pitch%5;
       lighting[h]+=(n.p==KITE?.44f:1.06f)*n.vel*s(0,.186,u)*expf(-max(0.f,u-n.hold)*.97f);
    }
 }
}
// Waterline rolled with the weight of the bow. Render the plate at the
// current angle of the boat, down to the red band just above the pitch.
C boat(C bg,float x,float y,float at,float height,float slant,bool down){
 float u=768+(x-at)*scale;
 float v=474+(y-height-(x-at)*slant)*scale;
 if(u<0||u>=1535||v<60||v>=518)return bg;
 float alpha=0;
 C res=vessel.get(u,v,&alpha);
 float lit=0;
 if(v>273&&v<396&&u<939){
    int k=clamp(int((u-350)/116),0,4);
    float rr=sq(u-(407.7f+k*115.6f))+sq(v-336);
    float q=lighting[down?4-k:k];
    res=res*(1.0f-(.658f-.65f*q)*s(873,622,rr));
    lit+=q*lor(rr/1517);
 }
 if(u>=923&&u<1295)lit+=.16*reed*s(554,222,v);
 res=res*(down?C{.67,.706,.86}:C{.851,.895,1});
 return mix(bg,res,alpha)+gold*(lit*.39f);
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
void water(int y,float baseY,float sx){
 float f=y-level;
 float tau=t*.94f;
 for(int x=0;x<W;x++){
   float tx=pan+sx*x;
   // The far wall recedes to the right in the painted plate.
   float bank=649-.077f*tx;
   float shore=bank-baseY;
   C upper=town.get(tx,baseY);
   C col=upper;
   if(shore<0){
     float under=-shore;
     float flow=s(0,187,under);
     float u=under+.0022f*x;
     float noise=sinf(.057*x+tau*2.16f+.36f*u)+.4*sinf(.154*x-.548*u+tau*3.2f);
     float waves=.4*sin(.051*x+tau*1.67f+u*.684f)+.6*sinf(.021f*x-tau*1.151f+u*.24f);
     float ripple=(waves+.61*noise)*(.8f+flow*6.14f);
     float waterX=tx+.8f*ripple+noise;
     float waterY=bank+.72f*under;
     waterY=min(waterY,731.f-9*sinf(under*.095f+tau));
     C texture=town.get(waterX,waterY+ripple);
     float mirror=bank-under+7*noise+5*ripple;
     C sky=town.get(waterX+1.33f*ripple,mirror);
     float k=s(1,59,under);
     col=mix(texture*C{.58,.71,.892},sky*C{.67,.64,.706},k*.66);
     col=col+opal*(.051f*sat(.54f*noise+.6f*waves)*k);
     // Fold the bank away through the water. Replaces only the reflection;
     // the actual wall and boat stay north of the waterline.
     float clear=nightfall*s(21,120,under);
     C other=town.get(tx+.39f*ripple,clamp(612.f+f*(-1.518f)+ripple*.306f,30.f,732.f));
     col=mix(col,other*C{.63,.74,.946},clear*.937);
     float bottom=y-waterline;
     if(bottom>=-1){
       float base=waterline+18+103*release+4*rub;
       float warp=(.97f*waves+.74f*noise)*(1+2.8f*s(0,90,bottom))*(1-.908f*release);
       float up=2*base-y-18-103*release+warp;
       C ship=boat(col,x+warp*.48,up,second,waterline,-tilt+.008f*release,true);
       col=mix(col,ship,.72f+.24f*release);
       col=col+gold*(.071f*sat(.58f*noise+.67f*waves)*s(0,5,bottom));
     }
     // White leading edge with a dark trough and a fine brass interior.
     float bow=centre+721/scale;
     float wake=bow-x;
     float w=bottom-(wake*.106+2.38f*sinf(.06f*wake+3*tau));
     if(wake>0){
        float power=expf(-wake*.0061f);
        col=col+opal*(power*(.46f+.34f*waves)*lor(w/1.51f));
        col=col+blue*(power*(.7f+.43f*noise)*lor((w-6)/.88));
     }
     if(b>38.99f)for(auto n:notes)if(n.p==STONE){
       float age=(b-n.onset)/2.2f;
       if(age<0||age>3.8)continue;
       float rr=hypotf(x-(n.pitch==3?711:749),(bottom-68)*3);
       float wave=rr-65*age;
       float impact=(.8f+.36f*noise)*s(0,.063,age)*s(3.8,.67,age);
       col=col+opal*(impact*(.81f*lor(wave/2.3f)+.36f*lor((wave+12)/1.6)));
     }
     col=mix(upper,col,s(0,5,under));
   }
   // The distant windows have quiet, separate answers.
   if(shore>0&&f>-176&&f<0){
     float w=lor((tx-796)*.052f)*lor((baseY-477)*.061f);
     float u=lor((tx-151)*.043f)*lor((baseY-458)*.052f);
     col=col+gold*((.11f*window+.32f*rub)*w+(.28f*anchor+.17f*reed)*u);
   }
   // Arrival of the actual boat occludes the upper bank and its own wake.
   col=boat(col,x,y,centre,waterline,tilt,false);
   pic[y*W+x]=col;
 }
}
void detail(){
 // Five birds know the way back to this bend. Distant, not a second lead.
 for(int i=0;i<5;i++){
   float x=835-15*t+i*28;
   float y=level-309+9*sinf(.6*t+i*3.33f)+i*6;
   float sz=6.8+1.54*sinf(i*5.2f);
   for(int j=max(int(x-sz)-1,0);j<min(W,int(x+sz+2));j++){
     float u=(j-x)/sz;
     float yy=y+sz*(.42f*sinf(8*t+i*4.4f)*fabsf(u)+.29f*u*u-.12f*u);
     for(int l=max(0,int(yy)-2);l<min(H,int(yy)+3);l++){
       float k=s(1.09f,.76f,fabsf(u))*s(1.23f,.09f,fabsf(l-yy));
       pic[l*W+j]=mix(pic[l*W+j],C{12,23,36},k*.9f);
     }
   }
 }
 // Pools from the festoon lights. Project from the Blender camera.
 float sx=centre-399.8f/scale;
 float sy=waterline-322.6f/scale+(sx-centre)*tilt;
 for(int i=0;i<39;i++){
   float u=(i+.5f)/39;
   disk(sx-133*u+17*sinf(8*u+1.32*t)*u,sy-78*u+8*cosf(6*u-t)*u,1+12*u,
        C{153,167,194},(.041f+.019*window)*s(1,.1,u));
 }
 for(int k=0;k<18;k++){
   float x=centre+(-369+k*31.6f)/scale;
   float y=waterline+(-272+39*sinf((k%6+.4f)*.5236f))/scale;
   disk(x,y,1.63,opal,.272+.158*window,1.6);
 }
 // The bow carries a subdued lantern and a brass finial.
 float x=centre+674/scale;
 disk(x,waterline-158/scale+(x-centre)*tilt,3.12,gold,.51f+.23f*anchor,1.2);
 for(int j=0;j<5;j++){
   float x=second+(-360+116*j)/scale;
   float y=waterline+18+103*release+139/scale;
   disk(x,y,4.23,opal,release*(.093f+.361f*rub),2.21);
 }
 // A line runs below the keel. The low D stretches it exactly to its
 // release; five thousandths of a beat later the bowed octave picks it up.
 if(release>0||exchange>0){
   float high=waterline,low=waterline+19+103*release;
   float sag=28+14*rub+21*anchor;
   for(int j=0;j<392;j++){
     float u=j/391.f;
     float xx=centre*(1-u)+second*u+23*sinf(6.2832f*u)*release;
     float yy=high*(1-u)+low*u+sag*release*sinf(3.142*u)*(.36f+.53*sinf(t*.633f));
     float bright=lor((u-s(20.5025,24.071f,b))/.054f);
     float q=.116f+.15f*reed+.37f*bright;
     disk(xx,yy,1,opal,q*release*1.71);
     if(j%27==0)disk(xx,yy,1.91,gold,q*release*1.6f,1.23);
   }
 }
 for(int j=0;j<183;j++){
   float v=hash1(j*17.4f+.87f);
   float w=hash1(j*4.91f);
   float x=hash1(1.325f*j)*1035-8*sinf(t+v*6);
   float y=level-55+310*w+9*cosf(.83f*t+v*5);
   float blink=.56f+.44f*sinf(v*4.45f+t*1.63f);
   float intensity=blink*(.124f+.438f*nightfall+.244*reed);
   disk(x,y,.54+.76f*v,opal,intensity,1);
 }
}
void finish(){
 static unsigned char out[N*3];
 constexpr int k=10;
 for(int y=0;y<H;y++){
   C a={};
   for(int x=-k;x<W;x++){
     auto hot=[](C c){return c*s(169,277,c.r+.15f*c.g);};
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
      float shade=1.007f-.174f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.41f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}
int main(int argc,char**argv){
 town.read(1376,768);vessel.read(1536,576,4);
 Note e;
 while(scanf("%d%f%f%f%d",&e.p,&e.onset,&e.hold,&e.vel,&e.pitch)==5)notes.push_back(e);
 if(notes.empty())abort();
 for(int j=1;j<argc;j++){
   settime(atoi(argv[j]));
   for(int y=0;y<H;y++)water(y,588+(y-level)*1.307f,1.115f);
   detail();finish();
 }
}
