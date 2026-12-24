// Morning Lift. One moving camera and two perfectly registered scales of the same kitchen.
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
 vector<Image> levels;
 void reduce(){
    const Image* in=this;
    levels.reserve(4);
    for(int k=0;k<4;k++){
       levels.emplace_back();Image &out=levels.back();
       out.c=4;out.w=in->w/2;out.h=in->h/2;out.a.resize(4*out.w*out.h);
       for(int j=0;j<out.h;j++)for(int i=0;i<out.w;i++)for(int n=0;n<4;n++){
          int p=8*(j*in->w+i)+n;
          out.a[(j*out.w+i)*4+n]=(in->a[p]+in->a[p+4]+in->a[p+4*in->w]+in->a[p+4+4*in->w]+2)/4;
       }
       in=&out;
    }
 }
 C area(float u,float v,float l,float &a)const{
    int k=clamp(int(l),0,3);
    float q=1.f/(1<<k),x=(u+.5f)*q,y=(v+.5f)*q;
    const auto& layer=k?levels[k-1]:*this;
    C c=layer.get(x-.5f,y-.5f,&a);
    if(l<=0)return c;
    float aa,m=sat(l-k);
    C d=levels[k].get(x*.5f-.5f,y*.5f-.5f,&aa);
    a=a+(aa-a)*m;
    return mix(c,d,m);
 }
}copper,room,silk,town,atlas,back,plume;
enum Part{AMBER,NEON,FINGER,WINDOW,WEIGHT,SHOE,ZIP,SAND,WIND,VESSEL,WIRE,PRINT,BODY,WOOD,THUMB,HEEL,BRUSH,FRET,AIR,HEM};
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






float lead,echo,wire,glass,body,wood,deep,heel,brush,click,air,hem,heat;
float yaw,white,spool,pull,cloud,fleet,sky,px,py,dawn;
void cue(int f){
 t=(f-432)/27.f;
 bool n=f<432;
 b=t*(n?118:108)/60;
 lead=drive(n?AMBER:WIND,.145,.58);
 echo=drive(n?NEON:VESSEL,.103,.57);
 wire=drive(n?FINGER:WIRE,.127,.537);
 glass=n?0:drive(PRINT,.054,.532);
 body=drive(n?WINDOW:BODY,.178,.711);
 wood=n?0:drive(WOOD,.092,.36);
 deep=drive(n?WEIGHT:THUMB,.137,.687);
 heel=drive(n?SHOE:HEEL,.104,.513,.63);
 brush=drive(n?ZIP:BRUSH,.073,.414);
 click=drive(n?SAND:FRET,.042,.354);
 air=n?0:drive(AIR,.291,.771);
 hem=n?0:drive(HEM,.14,.92);
 heat=.121f+.27f*air+.543f*lead+.593f*glass+.396f*heel+.464f*body;
 float open=s(-16,-8.051f,t),reach=s(-8.049f,-2.446f,t),breath=s(-2.331f,-.45f,t),release=s(.016f,1.398f,t);
 // The first octave answer pulls focus. Without it we stay with the kettle.
 pull=0;
 for(auto q:notes)if(q.p==PRINT){pull=s(q.onset*60/108,8.891f,t);break;}
 cloud=s(7.57f,9.87f,t)*s(13.371f,9.91f,t);
 fleet=s(13.331f,17.77f,t);
 float bank=s(17.77f,22.23f,t),home=s(22.23f,27.06f,t);
 dawn=s(-10,3.617,t);sky=s(1.551f,12.77f,t);
 spool=expf(logf(267)+.631f*open+.428f*reach-.063f*breath-.057f*release-3.46f*pull-.531f*fleet+.572f*bank-.624f*home);
 px=521-114*open+192*reach+29*release+87*pull-224*fleet-75*bank-105*home+11*cosf(.821f*t);
 py=304+34*open+17*reach-31*breath-52*release+183*pull-136*fleet+72*bank-9*home+4*deep+2.61f*sinf(1.33f*t);
 yaw=.013f*sinf(t*1.07f)+.011f*wire+.019f*heel+.021f*air-.036f*fleet+.041f*bank;
 white=.83f+.13f*echo+.161f*lead+.093f*deep;
}
void landscape(){
 float x0=45+401*s(0,27.03f,t),y0=6+73*s(1.4,13.21,t);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float y=y0+j;
    C c=town.get(x0+i,y);
    float lit=s(113,209,c.r)*s(311,445,y);
    pic[j*W+i]=c*(.839f+.092f*body+.056f*echo)+ice*(lor((y-319)/101)*.065f)+gold*(lit*(.151f+.133f*wire+.122f*wood));
 }
 for(int n=0;n<8;n++){
    float u=fmodf(n*.137f+.059f*(t+16),1.f);
    if(n%2)u=1-u;
    float y=498+151*u;
    float x=802-29*u+(n%2?-1:1)*(5+6*u);
    for(int side:{-1,1})disk(x-x0+side*(1+2*u),y-y0,1.3f+1.31f*u,n%2?ice:C{255,61,18},.57f+.242f*u,1.63f);
 }
}
void cable(float a,float c,float u,float v,float gauge,C shade){
 int count=1+int(hypotf(a-u,c-v));
 for(int k=0;k<=count;k++){
    float w=float(k)/count,x=a+(u-a)*w,y=c+(v-c)*w;
    for(int j=max(0,int(y-gauge-1));j<min(H,int(y+gauge+2));j++)
    for(int i=max(0,int(x-gauge-1));i<min(W,int(x+gauge+2));i++){
       auto& p=pic[j*W+i];p=mix(p,shade,s(gauge+.68f,gauge-.41f,hypotf(i-x,j-y)));
    }
 }
}
void cabin(float x,float y,float z,float theta,int flat){
 float sn=sinf(theta),co=cosf(theta);
 float age=0,flash=0;
 if(t>=0)for(auto note:notes)if(note.p==PRINT){
    float q=(b-note.onset)*60/108;
    if(q>=0&&q<1.08f){age=q;flash=s(0,.11f,q)*s(1.08f,.36f,q);}
 }
 float mag=s(208,278,z),level=log2f(134/z),lo=log2f(81/z);
 for(int j=max(0,int(y-2.13f*z));j<min(H,int(y+2.16f*z));j++)
 for(int i=max(0,int(x-2.43f*z));i<min(W,int(x+2.43f*z));i++){
    float u=((i-x)*co+(j-y)*sn)/z,v=((j-y)*co-(i-x)*sn)/z;
    float a=1;C c{};
    if(flat==1){
       float m=mag*s(.967,.847,abs(u))*s(.545,.463,abs(v));
       if(m<1)c=room.area(576+u*150,324+v*150,level,a);
       if(m>0)c=mix(c,copper.get(608+u*626.16f,342+v*626.16f),m);
       if(a<=.002f)continue;
       float window=s(134,212,c.b)*s(.882f,.511f,abs(u))*s(.49,.312,v);
       float shine=lor((u-.316f-.133f*sinf(1.46f*t)-.051f*deep+v*.224f)/.033f)*lor((v-.346f)/.19f);
       // Each high answer runs down the lid like light from a passing car.
       float travel=0;
       if(flash>0)travel=flash*lor((u-.084f-.52f*age+.19f*v)/.061f);
       c=c+ice*(travel*.693f*lor((v-.137f)/.12f)*s(51,151,c.r));
       C cool=mix(C{.314,.411,.646},C{1,.861,.692},dawn);
       c=c*((1-window*(.66f-.323f*dawn))*white)+sun*(s(123,217,c.r)*(.121f*lead+.084f*brush)+shine*(.176f+.421f*echo+.516f*wire));
       C skyline=town.get(596+279*u,308+194*v+68*s(-6,1,t));
       c=mix(c,skyline*cool+ice*(.096f+.114f*body),.734f*window);
    }else{
       if(fabsf(u)>2.297f||fabsf(v)>1.736f)continue;
       c=atlas.area(208+(flat%3)*416+u*88,177+350*(flat/3)+v*89,lo,a);
       c=c*(.831f+.187f*lead+.23f*body+.317f*glass);
    }
    auto& base=pic[j*W+i];
    base=mix(base,c,a*s(2.175f,1.935f,fabsf(v)));
 }
}
void lift(int flat,float x,float y,float z,float phase){
 float turn=flat==1?yaw:.064f*sinf(t*.861f+phase);
 float lean=.041f*sinf(.977f*t+phase)+.013f*wood-.012f*echo;
 float u=x+z*4.417f*lean,v=y-z*3.88f,centre=v-z*5.821f;
 float pulse=flat==1?heat:.267f+.441f*wire+.273f*sin(t*2.24f+phase);
 if(y-1.5f*z>-36)for(int k:{-1,1}){
    float ax=x+z*2.031f*k+z*1.61f*turn,ay=y-z*1.693f+turn*k*z*2.031f;
    for(int n=-1;n<=1;n++){
       float end=u+(.873f*k+n*.173f)*z;
       cable(ax,ay,end,v,z*.014f+.18f,n?C{68,47,39}:C{192,104,36});
       disk(end,v,z*.056f,opal,.57f+pulse,2.81f);
    }
 }
 if(v>-33){
    float level=log2f(69.f/z);
    float ripple=.0084f*sinf(t*3.331f+phase)+.008f*air+.013f*heel;
    float a=cosf(lean),g=sinf(lean);
    for(int j=max(0,int(centre-6.231f*z));j<min(H,int(v+z*.28f));j++)
    for(int i=max(0,int(u-5.737f*z));i<min(W,int(u+5.737f*z));i++){
       float xx=(i-u)/z,yy=(j-centre)/z;
       float dy=a*yy-g*xx;
       float dx=(a*xx+g*yy)*(1-ripple*(.82f+sinf(dy*1.716f+t)));
       float alpha;
       C c=silk.area(456+dx*77.197f,570+dy*77.197f,level,alpha);
       if(alpha<.001f)continue;
       if(flat%3==0)c=mix(c,C{c.b*.56f,c.r*.713f,c.r*.91f},.75f);
       if(flat==2)c=mix(c,C{c.r*.86f,c.g*.921f,.61f*c.r},.741f);
       if(flat==5)c=mix(c,C{c.g*.93f,c.b*.57f,c.r*.663f},.62f);
       float flame=lor(dx/2.419f)*lor((dy-3.31f)/2.63f);
       float spot=lor((dy-3.74f)/.73f)*lor(dx/1.29f);
       c=c*(.731f+.152f*body+.147f*glass+flame*.312f*pulse)+sun*((spot*.37f+flame*.36f)*pulse);
       auto& p=pic[j*W+i];p=mix(p,c,alpha);
    }
    disk(u,v-z*.229f,z*.534f,sun,.116f+.514f*pulse,3.027f);
    disk(u,v-z*.476f,z*.226f,ice,.287f+.34f*glass,1.696f);
 }
 cabin(x,y,z,turn,flat);
}

void steam(){
 if(spool<11)return;
 float ox=px+spool*(-.223f-.091f*yaw),oy=py+spool*(.099f-.23f*yaw);
 float tension=1.047f+.413f*glass+.173f*lead+.417f*echo+.276f*heel;
 float turn=s(-8.159f,-4.226f,t)*s(1.4f,-1.104f,t);
 for(int k=0;k<7;k++)for(int n=0;n<366;n++){
    float q=n/366.f;
    float y=oy-spool*(.001f+q*.914f);
    if(y<-36||y>H+66)continue;
    float h=t*1.98f-6.471f*q+.42f*k;
    float x=ox+spool*(-q*.19f+q*q*.24f+(.068f+.014f*k)*sinf(h+1.43f*sinf(.757f*h))*q*tension);
    float wake=sin(11*q-2.916f*t+.322f*k)+.61f*cosf(17*q-1.342f*t+.131f*k);
    x+=spool*q*(.031f*wake-.114f*turn);
    float r=max(.781f,spool*(.0011f+.0124f*q)*(.916f+.235f*wake));
    float alpha=(.032f+.073f*lead+.031f*wire+.032f*air)*s(0,.037,q)*s(.893,.15,q)*s(23,116,spool);
    disk(x,y,r,k%2?C{217,223,213}:ice,alpha*(.227f+.42f*abs(sinf(h))),.56f);
 }
 // In the last, bare D, one eddy of vapour assumes a bird's outline.
 float fold=s(-3.539f,-2.122f,t)*s(1.73,.294f,t);
 if(fold>0){
    float u=ox-spool*(.06f+.094f*cosf(t*.847f)),v=oy-spool*(.307f+.032f*(t+2.523f));
    for(int k=-96;k<=96;k++){
       float a=k/96.f,w=abs(a),x=u+a*spool*(.157f+.21f*glass);
       float y=v-spool*(.044f*sinf(pi*w)+w*.053f*sinf(4.7f*t))-3*sinf(3*a+.57f*t);
       for(int i=0;i<4;i++)disk(x,y+i*.00287f*spool,spool*(.0031f+.006f*(1-w)),ice,fold*(1-w)*.033f,.762f);
    }
 }
}
void birds(){
 if(t<1.38f)return;
 int k=0;
 for(auto n:notes)if(n.p==PRINT){
    int j=k++;
    float age=(b-n.onset)*60/108;
    if(age<0||age>7.648)continue;
    float width=(9+hash1(j)*21)*(1+.39f*echo+.17f*air);
    float x=px+age*(104+9*hash1(j))*(j%3?1:-1);
    float y=py-age*(79+14*hash1(j+.44f))+31*sinf(j+.921f*age);
    float wing=.7f*sinf(12.741f*age+j)+.361f*glass;
    float a=s(0,.446f,age)*s(7.613f,5.178f,age)*s(2.66,5.04,t);
    for(int i=-42;i<=42;i++){
       float p=i/42.f,h=abs(p);
       float u=x+width*p,v=y-width*(.347f*sinf(pi*h)+h*wing*.47f);
       for(int m=0;m<5;m++){
          float yy=v+m*width*.033f*(1-h);
          for(int q=max(0,int(yy-1));q<min(H,int(yy+2));q++)for(int r=max(0,int(u-1));r<min(W,int(u+2));r++){
             auto& c=pic[q*W+r];
             c=mix(c,m==0?C{176,127,97}:C{21,27,42},a*s(1.36f,.21f,hypotf(r-u,q-yy)));
          }
       }
    }
    disk(x,y,width*.053f,opal,a*(.69f+.417f*glass),2.684f);
 }
}
// The old passenger from Inside Lane crosses on the third Wind entry.
// Work backwards into the two articulated feathers from the camera plane.
void messenger(){
 if(t<16.812f||t>23.39f)return;
 float u=s(16.821f,23.41f,t);
 float x=-213+1731*u,y=463-231*u+71*sinf(u*2*pi)-27*lead;
 float w=351+199*sinf(u*pi);
 float h=.422f+.161f*sinf(9.14f*t)+.234f*glass+.22f*lead;
 float len=log2f(1116.f/w);
 float angle=-.144f-.107f*cosf(6.28f*u)+.053f*wood;
 float sn=sinf(angle),co=cosf(angle);
 for(int layer:{0,1,2}){
    bool torso=layer==1;
    float lift=h+(layer==0?.153f+.036f*cosf(9.14f*t):0);
    float a=layer==0?.281f:.634f,d=.341f+.111f*lift;
    for(int j=max(0,int(y-w*.971f));j<min(H,int(y+w*.396f));j++)
    for(int i=max(0,int(x-w*1.1f));i<min(W,int(x+w*.45f));i++){
       float q=((i-x)*co+(j-y)*sn)/w,r=((j-y)*co-(i-x)*sn)/w;
       float tx,ty,alpha;
       if(torso){
          tx=886+q*1245;ty=367+r*1245-36*s(530,61,tx)*sinf(5.67f*t);
       }else{
          q-=layer==0?.036f:.013f;r+=layer==0?.054f:.012f;
          float span=-(q*d+r*.84f)/(a*d+lift*.84f);
          float breadth=-(q+a*span)/.84f;
          tx=1280-1240*span;
          ty=355+1240*breadth-93*sinf(span*pi)*sinf(7.77f*t-span);
       }
       if(tx<0||tx>1374||ty<0||ty>766)continue;
       C c=(torso?back:plume).area(tx,ty,len,alpha);
       if(alpha<.01f)continue;
       c=c*(layer==0?.723f:1.106f)+sun*(s(94,213,c.r)*(.216f+.53f*glass+.33f*air));
       auto& p=pic[j*W+i];p=mix(p,c,alpha);
    }
 }
}
void mist(){
 for(int i=0;i<354;i++){
    float u=hash1(i*1.941f),v=hash1(i+.713f);
    float a=(t+16)*(3+v*12);
    float x=512+remainderf(u*1119-a-71*t*sky*v,1091);
    float y=fmodf(v*741+a+81*sky,624)-25;
    disk(x,y,.546f+1.643f*v*v,opal,(.062f+.117f*click+.096f*brush+.097f*hem)*(.742f+.233f*sinf(i+t)),1.037f);
 }
 if(cloud<.001)return;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float u=i*.009f+1.514f*t,v=j*.014f-.487f*t;
    float q=.5f+.24f*sinf(u+cosf(1.132f*v))+.16f*sin(1.731f*u-v)+.082f*sinf(2.134f*v+sin(2.173f*u))+.061f*cosf(v*.414f+3.5f*u);
    float a=cloud*s(1,.19f,q)*s(194,508,j+77*sinf(.013f*i+t));
    auto& p=pic[j*W+i];p=mix(p,C{224,221,216},.617f*a);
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




 copper.read(1216,684);room.read(1152,648,4);silk.read(912,1140,4);
 town.read(1584,672);atlas.read(1248,702,4);
 back.read(1376,768,4);plume.read(1376,768,4);
 for(auto sheet:{&room,&silk,&atlas,&back,&plume})sheet->reduce();
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int i=1;i<argc;i++){
   cue(atoi(argv[i]));
   landscape();
   if(t>1.38f)for(int k:{0,2,3,4,5}){
      float v=s(4.442f+2.01f*k,12.412f+2.38f*k,t);
      const float across[]={98,0,229,551,677,925},height[]={187,0,403,347,207,429},size[]={6.71f,0,9.72f,6.31f,8.19f,15.51f};
      float x=across[k]+(1-fleet)*135+33*sinf(.283f*t+k+1.5f)-48*s(21.61f,26.67f,t);
      float y=827+(height[k]-827)*v+29*cosf(.423f*t+2.423f*k)-19*wire;
      lift(k,x,y,size[k]+.24f*wire,k);
   }
   lift(1,px,py,spool,0);steam();birds();messenger();mist();finish();
 }
}
