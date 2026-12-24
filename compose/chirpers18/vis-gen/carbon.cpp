// Double Yellow / White Gap. 31 fps: exactly 15 exposures to a beat.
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
}swift,body,needle,road;
enum Part{BASS,RUBBER,NEAR,FAR,FOOT,BEAM,FOLD,PAPER,SAND,CHIPS};
struct Note{int p;float onset,hold,vel;int pitch;};
vector<Note> notes;
float t,b,foot,bent,gleam,nearby,distant,press,unroll,needleY,dx,dy,shake,ease,flare,toast,leftX,rightX,leftY,rightY,acro,zoom,angle;
bool above;
float drive(int k,float rise,float fade,float keep=1){
 float amt=0;
 for(auto n:notes)if(n.p==k){
   float dt=b-n.onset;
   if(dt>0&&dt<n.hold+fade*7)amt+=n.vel*s(0,rise,dt)*expf(-max(0.f,dt-keep*n.hold)/fade);
 }
 return amt;
}

void angles(int f){
 t=f/31.f;b=f*6.4f;
 above=b>=1536&&b<3456;
 press=drive(BASS,9,49,.51);
 bent=drive(FOLD,6,65,.25)+.67f*drive(PAPER,4,27);
 foot=drive(FOOT,7,31,.13);
 gleam=drive(BEAM,58,99,.713);
 nearby=drive(NEAR,11,55,.49);
 distant=drive(FAR,16,89,.58);
 toast=drive(CHIPS,3,19)+drive(SAND,8,32);
 float plumb=0;
 for(auto n:notes)if(n.p==BASS){
    float u=b-n.onset;
    plumb+=s(-49,0,u)*s(n.hold+31,n.hold*.36,u);
 }
 // Ease up through the end of the last low Bb. Land on Ab, not the downbeat.
 ease=s(825,1509,b)*s(3537,3456,b);
 needleY=123*(1-plumb)+33*ease+12*nearby+8*distant;
 shake=foot*4;
 float track=s(-332,2250,b);
 dx=-114+129*track-182*s(3471,4823,b);
 dy=-174+73*track-78*s(3537,4920,b)-shake-57*ease;
 leftX=412.028f+dx;rightX=739.972f+dx;
 leftY=532.94f+dy;rightY=556.211f+dy;
 unroll=s(1659,2911,b);
 acro=s(3097,3483,b);
 zoom=.531f+.172f*unroll+.061f*acro;
 angle=.24f-.47f*s(1536,3510,b);
 flare=drive(RUBBER,15,123)+.31f*press;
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

void segment(float x0,float y0,float x1,float y1,float r,C col,float bright){
 int n=max(1,int(ceilf(hypotf(x1-x0,y1-y0))));
 for(int i=0;i<n;i++){
    float u=float(i)/n;
    disk(x0+u*(x1-x0),y0+u*(y1-y0),r,col,bright);
 }
}
void surface(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float xx=x+.703f*(y-364);
    float q=1.143f;
    float u=fmodf((above?x*.997f:xx*q)+1850-9*t,1535);
    float v=fmodf((y*1.66f-79*t+2901),1023);
    float wet=0;
    C skin=road.get(u,v,&wet);
    C c=skin*(above?.58f:.85f);
    if(!above){
       float z=(y-308+.174f*(x-528));
       float line=1.24f*s(.5,1.55,wet)+.278;
       float m=103*sinf(.481f*t);
       c=c+gold*(line*lor((x-m-134)/97)*.51f);
       c=c+blue*(line*lor((x+62*sinf(.51f*t)-827)/121)*.91f);
       c=c*(.681f+.42f*s(240,493,y));
       float edge=s(-123,43,z);
       c=mix(C{6,16,31}+blue*(.11f+.12f*sinf(x*.021+t*.346)),c,edge);
       float px=x-dx,py=y-dy;
       // Shadows at the two feet and pools of the work lamps.
       for(int j:{-1,1}){
         float l=px-576-j*164+(py-544)*.68f;
         c=c*(1-.624f*lor(l/123)*lor((py-567-j*11)/51));
         c=c+gold*((wet+.094f)*(.097f+flare*.431f)*lor(l/84)*lor((py-594)/67));
       }
       // Glints that follow the displaced papers, not the camera.
       c=c+opal*(bent*wet*lor((px-510)/137)*lor((py-697)/71)*.66f);
    }else{
       c=c+C{7,19,36}*(.2+.7*lor((x-401)/266.f)*lor((y-317)/217.f));
       c=c+blue*(wet*lor((x-862+91*sinf(.212*t))/119)*.267f);
    }
    pic[y*W+x]=c;
 }
 if(!above){
    for(int j=0;j<87;j++){
       float z=hash1(162+j*11.9);
       float x=fmodf(1412+hash1(j+221)*1160-t*(13*z+4.2f),1160)-59;
       float y=23+hash1(j+610)*181-.13f*(x-490);
       float r=3+z*z*19;
       C c=j%7==0?C{237,41,19}:j%4==0?C{115,219,246}:opal;
       disk(x,y,r,c,(.066+.098*z+.055*gleam+.147f*toast),2.24f);
    }
 }
}
// Lay bunches of individual strands in a helix. The bottom is fixed in
// the wet tar; immediately under the guides the tug has its own inertia.
void lay(float x,float y,int side,float q,float tight){
 for(int k=0;k<41;k++){
    float h=hash1(k+61*side);
    float base=(k-20)*.92f;
    float turn=hash1(k*13.77f+12)*6.283f;
    float lastX=x,lastY=y-needleY-39;
    for(int i=0;i<=192;i++){
       float u=i/192.f;
       float pull=s(0,.26f,u);
       float sag=sinf(3.1416*u);
       float lift=(1-pull)*(needleY+39);
       float yy=y+293*u-lift;
       float phase=21*u+turn+7.7*t;
       float width=(.11f+.92f*pull)*(1+q*1.19f);
       float xx=x-201*u+base*width+3.42f*pull*sinf(phase)+
           side*(sag*(28*q+14*ease)*sinf(7*u+t*3.5f+4*h));
       yy+=sag*(3.4f*cosf(phase)-q*27*sinf(h*7.11));
       float reflection=.277+.522*sq(cosf(phase-.43f));
       float v=(.081f+.08f*sat((k%6)/5.f)+reflection*.134f)*(.83+q*.31f);
       float winding=.84+.16*sinf(137*u+turn+23*t);
       float slim=s(767,834,b)*s(1540,1017,b);
       float thin=k==20?1:1-slim;
       if(i)segment(lastX,lastY,xx,yy,k==20?1.32f:.961f,k%5==0?opal:gold,k==20?.68f:v*winding*tight*thin);
       lastX=xx;lastY=yy;
    }
 }
}
void composite(Image& im,float ox,float oy,bool low){
 for(int y=0;y<H;y++){
   float v=y-oy;
   if(v<0||v>=647)continue;
   for(int x=0;x<W;x++){
     float u=x-ox;
     if(u<=0||u>=1151)continue;
     float a=0;
     C c=im.get(u,v,&a);
     if(a<.001)continue;
     float l=lor((x-387+53*sinf(.85f*t)-.34f*y)/42);
     c=c*(low?C{.79,.82,.91}:C{.91,.917,1});
     c=c*(.877f+.22f*l+.082f*foot+.121f*bent);
     c=c+opal*(l*(.056f+.07f*gleam));
     int j=y*W+x;pic[j]=mix(pic[j],c,a);
   }
 }
}
void plate(){
 composite(body,dx,dy,true);
 lay(leftX,leftY,-1,nearby,1);
 lay(rightX,rightY,1,distant,1);
 composite(needle,dx,dy-needleY,false);
 for(int i:{-1,1}){
    float x=i==-1?leftX:rightX, y=i==-1?leftY:rightY;
    float q=i==-1?nearby:distant;
    disk(x,y,6,opal,.4*press,2.7);
    disk(x,y-needleY-41,3.2f,opal,.33f+q*.381,1.7);
    for(int j=0;j<67;j++){
       float u=hash1(13.32f*j);
       float a=fmodf(1375+t*.87f+u*7,1);
       float r=hash1(j+711);
       disk(x+(r-.5f)*154*a,y-137*a*(1-a)-a*19,1.64f-.75f*a,opal,(1-a)*(bent+.7f*flare)*.66f,1.13);
    }
 }
}

// The needle stops. Its copies shuttle independently across the rail,
// carrying the colour of the street into the goldwork.
void brocade(){
 float ca=cosf(angle),sa=sinf(angle);
 for(int side:{-1,1}){
   float d=side==-1?nearby:distant;
   for(int j=0;j<54;j++){
     float h=hash1(j+41*side);
     float rand=hash1(j*11+side*91);
     float splay=s(1696,2154,b)*s(3890,3340,b);
     float hue=.5f+.5f*h;
     float p=0;
     for(int y=-2;y<H+3;y+=2){
       float center=512+113*sinf(.003*y+t*.54f);
       float spread=96+277*unroll;
       float u=y/576.f;
       float bu=.74f+.26*cosf(u*5+t*1.35f+h*2);
       float x=center+side*(spread+bu*splay*(171*rand+37*d)*cosf(6*u+h*1.24f+t*.573f)+sin(11*u+4*h+4.41*t)*d*33);
       x+=16*sinf(9.73*u+2.21f*t)*splay+7.21f*(h-.5f);
       float v=(.124f+.116f*d)*hue*(.6f+.42f*sinf(u*42+t*6+rand*14));
       if(y>=0)segment(p,y-2,x,y,.814f,j%5?gold:opal,v);
       p=x;
     }
   }
 }
 float wave=sin(t*2.91f);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float u=(x-512)/zoom,v=(y-289)/zoom;
   float sX=(ca*u-sa*v);
   float sY=(sa*u+ca*v);
   float q=sX<0?nearby:distant;
   sY+=sq(sX/620)*(wave*34+77*gleam-22*q);
   sX*=1+.08f*sq(sX/607)*sinf(.004f*sY+t*2.91f);
   float ax=fabsf(sX);
   float edge=unroll*896-112-ax-abs(sY)*.39f;
   if(ax>682||abs(sY)>379||edge<-81)continue;
   float comb=26*sinf(.324*sY+.051*sX)+12*sin(.087f*sY);
   float weight=s(-71,12,edge+comb);
   if(weight<=0)continue;
   float light=lor((sX-41-444*sinf(t*.88f)+sY*.47f)/106);
   C rgb=swift.get(688+sX,384+sY);
   float mask=s(9,49,max(rgb.b,rgb.r));
   int i=y*W+x;
   float fire=lor((edge+comb)/29);
   C c=rgb*(.583f+light*.295f+gleam*.268f+q*.171f);
   c=c+opal*(fire*.71f+.11f*light);
   c=c+gold*(.31f*bent*lor(sX/221)*lor((sY+46)/47));
   pic[i]=mix(pic[i],c,mask*weight);
 }
 // Each return lights a different pair of windows. Locate them under
 // the same displaced embroidery coordinates used in the stitch map.
 const float w[][2]={{274,424},{327,397},{361,392},{396,370},{433,370},{540,316},{582,316},{626,356},{659,356},{730,360},{795,323},{839,322},{935,394},{982,393},{1025,396},{1077,420}};
 for(int i=0;i<16;i++){
   float a=w[i][0]-688,h=w[i][1]-384;
   for(int j=0;j<4;j++){
     float q=a<0?nearby:distant;
     float y=h-sq(a/620)*(wave*34+77*gleam-22*q);
     a=(w[i][0]-688)/(1+.08f*sq(a/607)*sinf(.004f*y+t*2.91f));
   }
   float local=a<0?nearby:distant;
   float y=h-sq(a/620)*(wave*34+77*gleam-22*local);
   float x=512+(ca*a+sa*y)*zoom;
   float v=289+(-sa*a+ca*y)*zoom;
   float tag=.23f+.51f*local+.37f*gleam+.094f*sinf(t*3+i*2.1f);
   float show=s(5,47,unroll*896-112-fabsf(a)-fabsf(y)*.39f);
   disk(x,v,3.8f,opal,tag*show,2.15);
   disk(x,v,14,gold,.117f*tag*show,1.73);
 }
 // Travelling filaments wind into the hem and scatter at the tips.
 for(int side:{-1,1}){
   float h=side==-1?nearby:distant;
   for(int i=0;i<17;i++){
     float r=hash1(711.7f*i+side*51);
     float edge=s(1731,2174,b)*s(3022,2786,b);
     float ox=0,oy=0;
     for(int j=0;j<=94;j++){
        float u=j/94.f;
        float c=s(0,1,u);
        float ax=side*((1-c)*(297+49*r)+c*(unroll*608-12+52*r));
        float ay=(1-c)*(-314-44*r)+c*(-67+138*r+27*sinf(t*2.13f))+144*sinf(3.1416f*u)*(r-.31f);
        float x=512+(ca*ax+sa*ay)*zoom;
        float y=289+(ca*ay-sa*ax)*zoom;
        float strength=(.171f+.26f*h)*(.7f+.21f*sinf(u*65-18*t))*edge;
        if(j)segment(ox,oy,x,y,.761f,opal,strength);
        ox=x;oy=y;
     }
   }
 }
 for(int i=0;i<320;i++){
   float h=hash1(i+7);
   float v=hash1(i*11.1f);
   int sgn=i%2?1:-1;
   float dx=(unroll*796+78*h-47)*sgn;
   float dy=283*(v-.5)+91*h*cosf(4*t+v*9);
   float x=512+dx*zoom;
   float y=276+dy*.83f-sa*dx*zoom;
   disk(x,y,.42f+1.07f*h,opal,(.19f+.34f*gleam)*s(1780,1945,b)*s(3208,2842,b),2.03);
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
      float shade=1.013f-.218f*(sq((x-512)/516.f)+sq((y-288)/294.f));
      C c=(pic[i]+a*(.309f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}

int main(int argc,char**argv){
 swift.read(1376,768);body.read(1152,648,4);needle.read(1152,648,4);road.read(1536,1024,4);
 Note e;
 while(scanf("%d%f%f%f%d",&e.p,&e.onset,&e.hold,&e.vel,&e.pitch)==5)notes.push_back(e);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){
   angles(atoi(argv[i]));
   surface();
   if(above)brocade();else plate();
   finish();
 }
}
