// Top Deck: twenty-four beats in four to five bars in five. Cut at 360.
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
}key,coach,deep;
enum Lane{FELT,LEFT,CHORD,CURRENT,AIR,INTAKE,RING,KEY,RIDE,HELD,BREATH,PANE,VELOUR,AXLE,CORD,WHEEL,DROPS};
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
float pan,yo,scale,pitch,co,si,fog,shimmer,ebb,under,breath;
struct P{float x,y;};
P cam(float x,float y){
 float a=(x-586.9f)*scale,h=(y-296.27f)*scale;
 return {pan+co*a-si*h,yo+si*a+co*h};
}
float ray(float x,float y,float time){
 float q=.073f*x+.047f*y+time;
 float d=sinf(q+1.36f*sinf(.0261f*y-.0121f*x+time*.67f));
 float m=.052f*y+.41f*sinf(2*q)-time*.466f;
 return .61f*lor(6.7f*(d+.81f*cosf(m)))+.54f*lor(4.3f*(.87f*sinf(m+.21f*q)-d));
}
C ocean(float u,float v,float dx,float dy){
 float offset=.36f*t;
 float x=193+u*1.024f+118*sinf(t*.191f)+4*dx;
 float y=33+v*.991f+18*sinf(offset)+3*dy;
 float dist=s(0,214,v)*s(573,321,v);
 float ripple=1.054f*sinf(.121f*v+.019f*u+3*t);
 C m=deep.get(x+ripple,y+.72f*cosf(.12f*u+.066f*v+2*t));
 float d=.5f+.5f*sinf(2*offset+x*.019f+v*.004f);
 return m*(.82f+.131f*d+.152f*fog)+blue*((.17f*d+.088f*fog)*dist);
}
void bead(float x,float y,float r,float e){
 if(e<.001||x<-r||x>W+r||y<-r||y>H+r)return;
 for(int j=max(0,int(y-r-1));j<min(H,int(y+r+2));j++)
 for(int i=max(0,int(x-r-1));i<min(W,int(x+r+2));i++){
    float a=(i-x)/r,b=(j-y)/r;
    float R=sqrtf(a*a+b*b);
    if(R>1.09)continue;
    C k=pic[j*W+i];
    float band=lor((R-.903f)*min(16.f,r));
    pic[j*W+i]=k*(1-e*.24f)+ice*(e*band*(.225f-.136f*b)) + sun*(e*lor(19*(a-.416f))*lor(14*(b-.447f)));
 }
 disk(x-.341f*r,y-.493f*r,r*.17f,ice,e*1.63f,1.3f);
}
void fibres(float z,float cx,float cy,float wave){
 // A napped thread catches the light along one edge. Preserve all of the
 // key, including the silk loop through the bow.
 for(int i=0;i<25789;i++){
   float x=1402*hash1(i*.151f+9),y=789*hash1(i*.377f+6);
   float u=512+(x-cx)*z,v=288+(y-cy)*z;
   if(u<1||u>=1022||v<1||v>=574)continue;
   C k=key.get(x,y);
   if(k.r>k.b*1.143f||sq((x-437)/166)+sq((y-431)/143)<1.1f)continue;
   float h=1+4*hash1(i*2.63f);
   float arc=.56f+.341f*sinf(t*1.888f+.031f*x-1.04f*wave+.412f*i);
   for(int q=0;q<h*z;q++){
      int px=u+arc*q,py=v-q;
      if(px<0||px>=W||py<0||py>=H)continue;
      auto& p=pic[py*W+px];
      p=p*.84f+ice*(.016f+.048f*q/(h*z));
   }
 }
}
void seat(){
 float strike=drive(KEY,.091,.391,.181),felt=drive(FELT,.242,.673);
 float bass=drive(LEFT,.32,.706),breathing=drive(AIR,.77,1.2);
 float tick=drive(RIDE,.109,.61),lo=drive(CURRENT,.391,1.08);
 float mist=drive(INTAKE,.25,1.08),chord=drive(CHORD,.317,3.18);
 float approach=s(-14.4f,-.216f,b);
 float z=.776f+.103f*s(-24,-15,b)+.641f*approach;
 float cx=714+21*sinf(.286f*b)-277.15f*approach;
 float cy=392+39.53f*approach;
 float q=s(-9.06,-.317,b);
 fog=chord;
 float cx2=512+(436.85f-cx)*z,cy2=288+(431.53f-cy)*z;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    float x=cx+(i-512)/z,y=cy+(j-288)/z;
    float dx=(x-437)/133,dy=(y-431)/113;
    float r=sqrtf(dx*dx+dy*dy);
    C k=key.get(x,y);
    float light=lor((x-4.11f*(y-317)-712-556*cosf(t*.733f))/291);
    float glint=.248f*(felt+tick)*lor((r-1.265f)*17.4f);
    float beam=s(78,201,k.r);
    float warm=.091f*breathing+.143f*lo;
    C c=k*(.97f+warm+.43f*light)+sun*(glint+beam*light*.39f)+blue*(.157f*mist);
    if(r<1.043f){
       C town=ocean(512+256*dx,288+204*dy,dx*r,dy*r);
       float rim=s(1.014f,.932f,r);
       float ripple=lor(21*(r-fmodf(b+25.f,2.47f)*.485f));
       float a=s(.32f,.67f,1.09f-r+.12f)*.233f+.736f;
       // The low A opens the whole scene inside the bow, including its church.
       town=town*(1.04f+.091f*chord)+ice*(a*.13f*ripple*s(-.03f,-2.52f,b));
       c=mix(c,town,q*rim);
    }
    pic[j*W+i]=c;
 }
 fibres(z,cx,cy,bass);
 for(int j=0;j<4;j++){
    float x=512+(1130.1f+j*50.69f-cx)*z,y=288+(301.33f-j*13.025f-cy)*z;
    float k=0;int m=0;
    for(auto n:notes)if(n.p==KEY&&n.onset>-17&&m++==j){
        float dt=b-n.onset;
        k=n.vel*s(0,.044,dt)*s(1.67,0,dt);
    }
    disk(x,y,13*z,opal,k*1.49f,2.73);
 }
 // Bubbles already escaping into air before the cut.
 for(int j=0;j<47;j++){
    float delay=hash1(j+.731f);
    float a=b+7.991f-7.98f*delay;
    if(a<0||a>5.5f)continue;
    float u=cx2+z*(91*cosf(j*2.41f)+4*sinf(t*2.26+j));
    float v=cy2-z*(12+64*a*(.44f+hash1(j*2.14f)));
    bead(u,v,(1.36f+6*hash1(j*.21f))*s(0,.643f,a),.632f*s(5.12,3.12,a));
 }
 disk(cx2,cy2,112*z,blue,.12f*q+.116f*strike,2.14);
 disk(cx2+109*z,cy2-118*z,6.5f*z,gold,.273f+strike+felt*.358f,2.76f);
}
// At the edge of visibility. Later the audience will meet it again.
C passing(C c,float x,float y){
 float u=(x+316-47*(b-12))/342.f;
 float v=(y-103-24*cosf(t*.41f))/342.f+.082f*u-.094f*u*u*sinf(.8f*t);
 if(u<-1.15||u>1.05||fabsf(v)>.53f)return c;
 float r=.111f*sqrtf(max(0.f,1-sq(1.02f*u)))*(.86f+.53f*u);
 float body=s(r+.029f,r-.008f,fabsf(v))*s(-1.02f,-.92f,u)*s(1.013f,.948f,u);
 float tail=s(.092f,.017f,fabsf(u+.876f+.943f*fabsf(v)))*s(.174f,.062f,fabsf(v));
 float tip=s(.071f,.01f,fabsf(u-.461f+1.31f*v))*s(0,.102f,v)*s(.327f,.212f,v);
 float fin=s(.057f,.021f,fabsf(v+.106f))*s(.121f,0,fabsf(u+.29f));
 return mix(c,C{5,46,63},s(12.06f,18.8f,b)*max({body,tail,tip,fin})*(.31f+.065f*ebb));
}
void topdeck(){
 float pull=s(.031f,12.031f,b),shore=s(12.535f,25.57f,b);
 float cord=drive(CORD,.141,1.27),heel=drive(WHEEL,.11,.577,.131);
 shimmer=drive(PANE,.149f,.63f);
 fog=drive(VELOUR,.554,2.691);
 ebb=drive(AXLE,.48f,1.22f);
 breath=drive(BREATH,.51f,.867f);
 under=drive(DROPS,.081,.62);
 pitch=pull*(.031f+.129f*cosf(t*.423f)-.154f*shore);
 co=cosf(pitch);si=sinf(pitch);
 scale=expf(1.941f*(1-pull)-.647f*pull-.331f*shore);
 pan=512-161*pull+329*shore;
 yo=288+pull*(31*sinf(t*1.647f)+62*ebb-51*breath+4*heel)-67*shore;
 float inside=s(5.117f,.71f,b);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   float dx=(i-pan)/scale,dy=(j-yo)/scale;
   float a=co*dx+si*dy,h=co*dy-si*dx;
   float x=a+586.9f,y=h+296.27f;
   C k=ocean(i,j,0,0);
   if(b>12)k=passing(k,i,j);
   if(x>0&&y>0&&x<1151&&y<647){
      float alpha=0;
      C c=coach.get(x,y,&alpha);
      if(alpha>0){
         // Give each silhouette a brim or a bun, chin, collar and shoulders.
         int id=clamp(int((x-237.406f)/87.374f+.5f),0,6);
         if(id==1||id==3||id>4){
             float f=x-237.406f-87.374f*id-6.1f;
             float g=y-269.335f-6.7345f*id-4.44f;
             auto oval=[&](float x,float y,float r,float h){return sq((f-x)/r)+sq((g-y)/h);};
             float cap=(id==5||id==1)?min(oval(0,-6,15,1.57),oval(0,-8,9.5,6.8)):oval(-7,-5,6,7.2);
             float mask=min({oval(0,-.82,9.61,10.77),oval(-.81,9.21,5.1,7.4),oval(-3,18.7,16.84,7.21),oval(8.8,1.38,2.84,1.51),cap});
             if(g<20&&mask<1.35f)c=mix(c,C{19,28,33},s(1.35f,.86f,mask));
         }
         float glass=s(156,232,c.r);
         float caustic=ray(.854f*x,.832f*y,t*1.66f);
         float shadow=s(26,612,y);
         c=c*C{.971f,.914f,.847f}*(.726f+.147f*glass-.118f*shadow)+C{8,34,46}*(.412f+.493f*shadow);
         c=c+C{76,134,137}*(caustic*(.192f+shimmer*.73f+under*.214f))+gold*(glass*(.081f+breath*.141f));
         // The window is a three-dimensional meniscus matching the key.
         if(fabsf(a)<39&&fabsf(h)<44&&inside>.01){
            float u=a/27.61f,v=h/26.02f;
            float r=sqrtf(u*u+v*v);
            float band=lor((r-1.02f)*64);
            C town=ocean(512+u*256,288+v*204+71*pull,u*r,v*r);
            c=mix(c,town*(1.135f-.34f*pull),s(1.018,.914,r)*inside);
            c=c+opal*(band*.56f*inside);
         }
         k=mix(k,c,alpha);
      }
   }
   pic[j*W+i]=k;
 }
 for(int i=0;i<7;i++){
    P q=cam(237.4f+87.374f*i,269.34f+6.735f*i);
    float a=.097f+.261f*shimmer;
    if(i!=0&&i!=4)disk(q.x,q.y,39*scale,gold,a,1.17);
 }
 for(auto p:{cam(875,544),cam(966,525)}){
    disk(p.x,p.y,22*scale,opal,.837f+.56f*heel,2.86f);
    // Cones of light diverge in the particles rather than a hard-edged beam.
    for(int i=max(0,int(p.x));i<W;i++){
      float u=(i-p.x)/scale;
      float v=p.y+(i-p.x)*(.128f+pitch);
      float d=scale*(11+u*.244f);
      float foglight=s(683,0,u)*(.283f+.242f*heel);
      for(int j=max(0,int(v-d));j<min(H,int(v+d));j++){
         float a=(j-v)/d;
         pic[j*W+i]=pic[j*W+i]+sun*(foglight*sq(1-a*a));
      }
    }
 }
 P periscope=cam(895.5f,97.7f);
 disk(periscope.x,periscope.y,26*scale,ice,.503f+.724f*cord,3.633f);
 for(auto n:notes)if(n.p==DROPS){
    for(int j=0;j<12;j++){
       float age=b-n.onset-j*.0611f;
       if(age<0||age>6.7)continue;
       float seed=n.onset*11+j*1.3f;
       float speed=61+79*hash1(seed);
       P q=cam(335.88f-age*94+23*sinf(seed+age*2.53f),71.66f-age*speed);
       float r=scale*(3.6f+14.4f*hash1(seed-.21f))*s(0,.342,age);
       bead(q.x,q.y,r,n.vel*1.31f);
    }
 }
}
void shoal(){
 // Tiny red fish negotiate a turn below the travelling house.
 float drift=s(7,12,b);
 for(int j=0;j<54;j++){
    float h=hash1(j*14.147f);
    float px=1260-49*b+344*h-168*hash1(j*2.372f);
    float py=436+67*sinf(h*3+.43f*b)+83*hash1(j+.2f);
    float z=3.44f+10*hash1(j*5.61f);
    if(px<-23||px>1046)continue;
    float a=.361f*cosf(.43f*b+h*3),w=.261f*sinf(j+11*t);
    for(int y=max(0,int(py-z));y<min(H,int(py+z));y++)
    for(int x=max(0,int(px-z));x<min(W,int(px+z));x++){
        float u=(x-px)/z,v=(y-py)/z+a*u;
        v+=w*u*u;
        float k=sq((u+.147f)*1.463f)+sq(v*3.686f);
        if(k>1&&(u<.39f||fabsf(v)>(u-.39f)*.644f))continue;
        C c=mix(C{101,33,32},sun,s(.341f,-.21f,v)*(.82f+.23f*shimmer));
        if(sq(u+.576f)+sq(v+.036f)<.0034f)c=abyss;
        auto& p=pic[y*W+x];p=mix(p,c,drift*(.57f+.391f*h));
    }
 }
 for(int j=0;j<703;j++){
    float seed=hash1(j*.071f);
    float x=1148-fmodf(hash1(j+101)*1283+(11+seed*25)*t,1283);
    float y=H+21-fmodf(hash1(j)*623+t*(1.67f+seed*8),623);
    float a=.113f+.082f*cosf(j+2*t)+.067f*under;
    disk(x,y,.461f+2.17f*seed,ice,a,1.35);
 }
 // The front plane moves appreciably faster than the roofs, as though
 // the audience is travelling past rather than the houses drifting.
 for(int i=0;i<79;i++){
   float h=hash1(17.43f*i);
   float x=1164-fmodf(1611*hash1(i*.734f)+t*127,1611);
   float span=(33+268*powf(h,4))*drift;
   float w=3.5f+h*12;
   for(int j=max(0,int(576-span));j<H;j++){
     float r=(H-j)/max(1.f,span);
     float px=x-103*r*r+23*sinf(r*3.69f+i+1.542f*t)*r;
     float d=w*sqrtf(max(0.f,1-r))*(.531f+.546f*sq(cosf(r*6+t+i)));
     for(int k=max(0,int(px-d-2));k<min(W,int(px+d+2));k++){
        float a=fabsf(k-px);
        C m=mix(abyss,C{24,91,89},.51f*h+.33f*lor((a-d)/2));
        auto& p=pic[j*W+k];
        p=mix(p,m,s(d+1.57f,d-1.72f,a)*.884f);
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
      C c=(pic[i]+a*(.41f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}


int main(int argc,char**argv){
 key.read(1408,792);coach.read(1152,648,4);deep.read(1584,672);
 Note n;
 while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){
   int f=atoi(argv[i]);t=f/28.f;b=f<360?(f-360)/15.f:(f-360)*5.f/84;
   if(f<360)seat();else{topdeck();shoal();}
   finish();
 }
}
