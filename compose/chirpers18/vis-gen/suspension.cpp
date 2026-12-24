// Pendulum. Two travelling rooms, camera at 59/2 fps, 15 exposures/beat.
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
}rooms,sky;
enum Part{AMBER,PANE,NEON,TOUCH,RIM,STAY,THUMB,WINDOW,THREAD,WEIGHT,LIFT,SHOE,ZIP,SAND};
struct Note{int p;float onset,hold,vel;int pitch;};
vector<Note> notes;
float t,b,pull,drop,closeIn,bell,bow,wire,drone,clink,brush,shoe,hiss,air,lean,heat,home,glass;
float camX,camY,scale,counter;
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

float X(float x){return 512+scale*(x-camX);}
float Y(float y){return 288+scale*(y-camY);}
void pose(int f){
 b=f/15.f;t=f*2/59.f;
 pull=s(1,18,b);drop=s(24,40,b);closeIn=s(38,56.5,b);
 bow=drive(AMBER,.26,1.2);
 wire=drive(THREAD,.11,.746);
 drone=drive(STAY,.18,1.23);
 clink=drive(RIM,.047,1.081,.46);
 shoe=drive(SHOE,.069,.55,.049);
 bell=drive(TOUCH,.22,.866);
 heat=drive(WINDOW,.45,1.17);
 brush=drive(THUMB,.114,.74);
 hiss=drive(SAND,.03,.47);
 air=drive(ZIP,.051,.67);
 glass=drive(NEON,.21,.67);
 lean=drive(LIFT,.161,.74,.214);
 // The repeated G at the higher octave pulls the cage the full last span.
 // The next low G resets the harmony; the brake holds until D below it.
 float stop[]={.272f,.55f,.621f,1.325f,2.10f,2.872f,3.68f,4.85f,4.87f,3.92f,3.08f,2.328f,1.55f,.781f,.781f,1.19f,1.663f,1.93f,2.422f};
 if(sizeof(stop)/sizeof(*stop)!=19)abort();
 float prev=.272f;
 int i=0;
 home=prev;
 for(auto n:notes)if(n.p==LIFT&&n.onset>=0){
    float at=stop[++i];
    float u=(b-n.onset)/min(n.hold*1.17f,1.985f);
    home+=(at-prev)*(s(-.036f,.791f,u)+.031f*s(.54,.81,u)*s(1.11,.81,u));
    prev=at;
 }
 counter=5-home;
 scale=expf(2.012f*(1-pull)+1.829f*closeIn+.11f*s(18,34,b));
 camX=-56*(1-pull)+59*closeIn+11*sinf(.266*t);
 camY=189*(1-pull)-21*pull+9*drop+closeIn*(216-counter*86.8f+6)-shoe*.611f;
}
const C bronze={116,73,43},steel={46,62,82},coal={11,17,27},flax={213,151,82};
void line(float x0,float y0,float x1,float y1,float r,C c,float alpha=1){
 float x=X(x0),y=Y(y0),a=X(x1),d=Y(y1),u=a-x,v=d-y;
 float l=1/(.0001f+u*u+v*v);
 float w=r*scale+.58f;
 int left=max(0,int(min(x,a)-w)),right=min(W,int(max(x,a)+w+1));
 int top=max(0,int(min(y,d)-w)),low=min(H,int(max(y,d)+w+1));
 if(right<=left||low<=top)return;
 for(int j=top;j<low;j++)for(int i=left;i<right;i++){
   float m=sat(((i-x)*u+(j-y)*v)*l);
   float k=sat(w-sqrtf(sq(i-x-m*u)+sq(j-y-m*v)));
   pic[j*W+i]=mix(pic[j*W+i],c,alpha*k);
 }
}
void rect(float x,float y,float w,float h,C c,float strength=1){
 int l=max(0,int(X(x-w/2))),r=min(W,int(X(x+w/2)));
 int p=max(0,int(Y(y-h/2))),q=min(H,int(Y(y+h/2)));
 for(int j=p;j<q;j++)for(int i=l;i<r;i++)pic[j*W+i]=mix(pic[j*W+i],c,strength);
}
void gear(float x,float y,float r,float a){
 if(X(x+r)<0||X(x-r)>W||Y(y+r)<0||Y(y-r)>H)return;
 for(int j=max(0,int(Y(y-r-1)));j<min(H,int(Y(y+r+1)));j++)
 for(int i=max(0,int(X(x-r-1)));i<min(W,int(X(x+r+1)));i++){
    float px=(i-X(x))/(r*scale),py=(j-Y(y))/(r*scale);
    float h=sqrtf(px*px+py*py);
    if(h>1.03)continue;
    float d=atan2f(py,px);
    float z=cosf((d+a)*8);
    float spokes=s(.81,.948,z);
    float m=max(max(s(.797,.843,h),s(.273,.205,h)),spokes);
    C metal=mix(steel,bronze,.5f+.5f*sinf(d+.33f));
    C c=metal*(.832f-.37f*py)+opal*(.617f*(lor((h-.91f)*57)+lor((h-.173f)*48)+.64f*lor((z-.969f)*53)));
    pic[j*W+i]=mix(pic[j*W+i],c,m*s(1.028f,.991f,h));
 }
}
void room(int id,float x,float y,float size,float illumination){
 float w=116*size,h=98*size;
 int l=max(0,int(X(x-w/2))),r=min(W,int(X(x+w/2)));
 int a=max(0,int(Y(y-h/2))),d=min(H,int(Y(y+h/2)));
 if(r<=l||d<=a)return;
 int ox=(id%3)*416,oy=(id/3)*351;
 float glow=.82f+.13f*sinf(y+.31*t)+illumination;
 for(int j=a;j<d;j++)for(int i=l;i<r;i++){
    float u=208+(i-X(x))*416/(w*scale),v=175.5f+(j-Y(y))*351/(h*scale);
    float alpha;
    C c=rooms.get(ox+u,oy+v,&alpha);
    if(alpha<.01)continue;
    if(id==3&&u>68&&u<139&&v>181&&v<238){
        float q;
        C tv=rooms.get(416+28+5.084f*(u-69),56+4.73f*(v-181),&q);
        float focus=s(43.52f,50.1f,b)*s(1.03f,.861f,max(fabsf((u-103.5f)/34),fabsf((v-209.5f)/28)));
        c=mix(c,tv*C{.8,.92,1}*(.919f+.114f*sinf(v*2.11+t*23)),focus);
    }
    float k=s(48,192,c.r+.114f*c.g);
    c=c*(.642f+.328f*k+.33f*glow)+C{18,36,67}*(.218f+.212f*wire);
    if(id==1){
       // A little swaying steam inside the original kitchen.
       float haze=lor((u-228-13*sinf(.121f*v+t*2.157f))/5.9f)*lor((v-144)/29);
       c=c+C{101,148,217}*(haze*(.17f+bow*.317f));
    }
    int p=j*W+i;
    pic[p]=mix(pic[p],c,alpha);
 }
 float fx=id==3?-29:id==5?-40:id==0?-35:1;
 float fy=id==3?10:id==5?-6:id==0?1:-17;
 disk(X(x+fx*size),Y(y+fy*size),size*scale*5.61f,id==3?blue:gold,.141f+glow*.089f,1.81);
}
void deck(float x,float y,float width){
 line(x-width/2,y,x+width/2,y,2.78,coal);
 line(x-width/2,y-1.44,x+width/2,y-1.44,.86,steel);
 line(x-width/2,y-.98,x+width/2,y-.98,.24,flax);
}
// A small sleeper in the upholstery. Keep the outline sharper than the
// steam, and let the last answer wake it without moving it from the chair.
void cat(float x,float y){
    float px=x+15.81,py=y+17.48;
    float look=s(49.299,49.805,b)*s(56,55.12,b);
    C fur={23,19,25};
    auto oval=[&](float dx,float dy,float rx,float ry,C c){
       float xx=X(px+dx),yy=Y(py+dy);
       float w=max(.41f,scale*rx),h=max(.41f,scale*ry);
       for(int j=max(0,int(yy-h-1));j<min(H,int(yy+h+2));j++)for(int i=max(0,int(xx-w-1));i<min(W,int(xx+w+2));i++){
          float m=sat(.57f+(1-sqrtf(sq((i-xx)/w)+sq((j-yy)/h)))*min(w,h));
          pic[j*W+i]=mix(pic[j*W+i],c,m);
       }
    };
    float sleep=.26f*sinf(2.14f*t)+.29f*drone;
    oval(.1f,-1.18,10.51,4.34f+sleep,C{83,54,46});
    oval(-.19f,-.97f,10.61f,4.24f+sleep,fur);
    for(int j=0;j<4;j++){
       float h=-6+3*j;
       line(px+h,py-2,px+h+1.1,py-.55,.34,C{41,29,36});
    }
    float xx=px-7.445f,yy=py-3.042f-3.441f*look;
    oval(-6.36,-2.27f-1.49f*look,3.36,2.81f+1.16f*look,fur);
    oval(xx-px,yy-py,4.3f,3.58f,fur);
    oval(xx-px-.63f,yy-py+.972f,.381f,.231f,C{94,62,63});
    oval(-7.97f,1.152f,2.117f,.628f,C{41,31,35});
    oval(-7.912f,1.047f,2.19f,.652f,C{25,21,25});
    oval(3.56f,-4.261f-sleep,1.79f,.19f,C{68,45,44});
    for(int k:{-1,1}){
       for(int i=0;i<=11;i++){
          float u=i/11.f;
          line(xx+k*(2.31+u*1.51),yy-1-u*4.46,xx+k*(.96+2.86*u),yy-1-u*4.46,1.07-.93*u,fur);
       }
       line(xx+k*3.86,yy-5.647,xx+k*4,yy-1.36,.099f,C{114,78,61},.9f);
       float u=xx+k*1.732-.663;
       oval(u-px,yy-py-.22f,.884,.10+.56f*look,C{255,179,62});
       oval(u-px-.22,yy-py-.22,.18,.07f+.604*look,coal);
       oval(u-px+.27,yy-py-.492,.143,.14*look,C{249,239,193});
       for(int j=-1;j<=1;j++)line(xx-.67+k*1.62,yy+.913f,xx-.61+k*6.12,yy+.81f+j*.829f,.073f,C{148,128,102},.73f);
    }
    for(int i=0;i<66;i++){
       float u=i/66.f;
       float previous=(i-1)/66.f;
       auto tx=[&](float u){return px+8.67f-9.071f*u+u*2.411f*sinf(7*u+t*1.43f);};
       auto ty=[&](float u){return py+1.47f+10.38f*u-u*u*(1.1f*sinf(t*2.4f)+.82f*bell);};
       line(tx(previous),ty(previous),tx(u),ty(u),.971f-.428f*u,i>61?C{181,144,111}:fur);
    }
}
void pulley(int side,float pos,int id){
 float x=side*59.f,y=217-pos*86.8f;
 float roll=pos*4.1f;
 for(int k:{-1,1}){
    float u=x+k*31;
    line(u,-263,u,y-44,.81,coal);
    line(u-.5,-263,u-.5,y-44,.21,flax);
    line(u,-262,u-side*15,-279,1,bronze);
    gear(u,-263,10,roll*side);
    line(u,y-45,x+49*k,y-42,1.08,bronze);
    disk(X(u),Y(y-46),1.22*scale,gold,clink*.8f,3.1f);
 }
 room(id,x,y,1,side>0?drone*.39f+bell*.21f:bow*.384f+heat*.19f);
 if(id==3)cat(x,y);
 deck(x,y+44,114);
 for(int k:{-1,1}){
    float u=x+k*54;
    for(int i=-1;i<=1;i++){
       rect(u,y+i*32,3.13,8.19,bronze);
       rect(u,y+i*32,1.32,4.81,flax);
    }
 }
 for(int j=0;j<7;j++){
   float v=y+36-j*12.3;
   disk(X(x-53*side),Y(v),scale*.863f,opal,.213f+clink*.541f,1.51);
 }
}
void structure(){
 // Four storeys look empty. Their back rails still cast a diagonal.
 for(int side:{-1,1}){
   float x=side*177;
   for(int l=-2;l<=2;l++){
      float u=118*l;
      if(l*side<0)continue;
      rect(u,54,7,687,coal);
      line(u-2.1,-285,u-2.1,397,.792,steel);
      line(u+.713,-285,u+.713,397,.39,bronze);
   }
   for(int i=0;i<8;i++){
      float y=217-(i-2)*86.8;
      deck(x,y+43,116);
      int roomsL[]={0,-1,4,2,-1,0,-1,5},roomsR[]={4,-1,5,-1,2,-1,4,0};
      int k=(side==-1?roomsL:roomsR)[i];
      if(k>=0)room(k,x,y,1,.24f*brush+.22f*glass);
      else{
          for(int d:{-1,1})line(x-d*55,y-42,x+d*55,y+42,1.544,coal);
          rect(x,y,6,6,steel);
      }
      for(int j=-10;j<=10;j++)line(x+j*5.61f,y+24,x+j*5.61f,y+42,.489,coal);
      line(x-58,y+24,x+58,y+24,.81,bronze);
      line(x-58,y+23.58f,x+58,y+23.58f,.26,flax);
      rect(x+side*57,y+17,5,9,steel);
      disk(X(x+side*57),Y(y+17),1.51f*scale,gold,.53f+.42f*wire,2.831);
   }
   // Fire escape. A copper handrail runs continuously from roof to street.
   float stair=side*260;
   line(stair+22*side,-253,stair+22*side,376,1.61f,coal);
   for(int i=0;i<7;i++){
     float y=-259+i*86.8f;
     for(int k=0;k<2;k++){
       int d=k==0?side:-side;
       float base=y+k*43.4f;
       line(stair-d*21,base,stair+d*21,base+43.4f,1.461,coal);
       line(stair-d*21,base-14.9f,stair+d*21,base+28.5f,.86f,bronze);
       for(int j=0;j<11;j++){
          float q=stair+d*(j*4.1f-20.3f);
          float z=base+4.14f*j;
          rect(q,z,5.2,1.673,steel);
          if(j%2==0)line(q,z,q,z-15,.39f,coal);
       }
     }
     line(stair-22,y,stair+22,y,1.242,steel);
     disk(X(stair-side*13),Y(y-6),1.67*scale,gold,.59f+brush*.541f,2.8f);
   }
 }
 for(float u:{-113.f,-5.f,5.f,113.f}){
   line(u,-308,u,415,.618f,flax,.66);
   for(int i=-25;i<=34;i++)rect(u,12*i,2.66,2.01,steel);
 }
 for(int i=0;i<9;i++){
    float y=-264+i*86.8;
    for(int side:{-1,1}){
       line(side*3,y,side*112,y,.84,coal,.79);
       line(side*9,y-3,side*110,y-3,.472f,bronze,.61);
    }
 }
 deck(0,-267,487);
 for(int j=-7;j<=7;j++){
    line(j*33,-272,j*33+16,-294,.88f,steel);
    line(j*33+16,-294,j*33+33,-272,.88f,steel);
 }
 deck(0,-294,497);
 for(int side:{-1,1}){
    line(12*side,-267,12*side,-359,1.4f,bronze);
    line(8*side,-267,8*side,-346,1.1f,coal);
    line(side*11,-312,side*151,-267,1,coal);
 }
 gear(0,-288,27,home*2.21f);
 pulley(-1,home,1);
 pulley(1,counter,3);
 // Steel bob and scale on the centre stile.
 float point=-140+280*(home/5);
 line(0,-291,0,point,1.34f,bronze);
 rect(0,point,7,24,coal);
 rect(0,point,4,21,flax);
 for(int a=-3;a<=3;a++)rect(0,point+a*2.41,5,.61,bronze);
 disk(X(0),Y(point),2*scale,opal,.73f+.417*lean,2.4f);
}
void skyline(){
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float u=211+107*sinf(t*.12)+i*1.083f,v=33+28*cosf(t*.37)+j*1.038f;
    C c=sky.get(u,v);
    pic[j*W+i]=c*C{.892,.876,.902}+blue*(.063f*bell+.032*wire);
 }
 // Far flock: tightening on the upstroke.
 for(int j=0;j<25;j++){
    float u=755-t*29+238*hash1(j*12.09f);
    float v=151+98*hash1(j*1.402f)+61*sinf(t*.57f+j*.165f);
    float r=4.3f+hash1(j+7)*6.71;
    for(int i=-int(r);i<int(r);i++){
       float x=i/r;
       int y=int(v+r*(.331f*x*x-.52f*fabsf(x)*cosf(9*t+j*.63f)));
       int px=int(u+i);
       if(px>=0&&px<W&&y>0&&y<H)pic[y*W+px]=coal;
    }
 }
}
void glints(){
 for(auto n:notes)if(n.p==RIM){
   float v=(b-n.onset);
   if(v<=0||v>4)continue;
   float x=X(n.pitch*35-117);
   float y=Y(-42-83*cosf(n.pitch+1.12f));
   float radius=scale*29*sqrtf(v);
   float a=n.vel*s(0,.062,v)*s(4,.125,v);
   int count=int(radius*4+51);
   for(int j=0;j<count;j++){
     float w=j*6.2832f/count;
     disk(x+radius*cosf(w),y+radius*sinf(w),1.1f,opal,a*(.167f+.211f*sq(cosf(w-1.9*t))),.41f);
   }
 }
 for(int j=0;j<221;j++){
   float q=hash1(j+947);
   float x=hash1(3.419f*j)*W+9*cosf(1.13*t+9*q);
   float y=H-fmodf(hash1(j*31.2f)*H+(.6f+q)*19*t,H);
   float alpha=.073f+.164f*air+.241f*hiss+.154f*drone;
   disk(x,y,.571f+q*.912f,gold,alpha*(.646f+.412f*sinf(t+j)),1.511f);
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
      float shade=1.073f-.178f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.41f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}

int main(int argc,char**argv){
 rooms.read(1248,702,4);sky.read(1584,672);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){pose(atoi(argv[i]));skyline();structure();glints();finish();}
}
