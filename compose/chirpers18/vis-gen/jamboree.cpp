// The Concertina. Double Yellow v10d2.
// Filters from The Kite String.
#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int W=1280,H=720,N=W*H;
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
};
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
};
P tween(P a,P b,float u){return a+(b-a)*u;}
P spin(P a,float w){return {a.x*cosf(w)-a.y*sinf(w),a.x*sinf(w)+a.y*cosf(w)};}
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
      float shade=1.067f-.134f*(sq((x-640)/645.f)+sq((y-360)/368.f));
      C c=(pic[i]+a*(.22f/(2*k+1)))*shade;
      auto cv=[](float n){return (unsigned char)clamp(n>199?199+56*(1-1/(1+(n-199)/56)):n,0.f,255.f);};
      out[3*i]=cv(c.r);out[3*i+1]=cv(c.g);out[3*i+2]=cv(c.b);
   }
 }
 if(fwrite(out,1,sizeof(out),stdout)!=sizeof(out))abort();
}




struct Mip {
 Image arr[6];
 void init(int w,int h){
    arr[0].read(w,h,4);levels();
 }
 void crop(Image& tex,int x,int y,int w,int h){
    int left=x*tex.w/1024,top=y*tex.w/1024;
    auto& a=arr[0];a.w=(x+w)*tex.w/1024-left;a.h=(y+h)*tex.w/1024-top;a.c=4;
    for(int j=0;j<a.h;j++){
       auto p=tex.a.begin()+4*((top+j)*tex.w+left);
       a.a.insert(a.a.end(),p,p+4*a.w);
    }
    levels();
 }
 void levels(){
    for(int k=1;k<6;k++){
       Image& a=arr[k-1];Image& d=arr[k];d.w=a.w/2;d.h=a.h/2;d.c=4;
       d.a.resize(d.w*d.h*4);
       for(int j=0;j<d.h;j++)for(int i=0;i<d.w;i++){
          int x=(j*d.w+i)*4;
          int r=0,g=0,b=0,n=0;
          for(int l:{0,1,a.w,a.w+1}){
             int y=(j*2*a.w+2*i+l)*4;
             int m=a.a[y+3];
             r+=a.a[y]*m;g+=a.a[y+1]*m;b+=a.a[y+2]*m;n+=m;
          }
          if(n){d.a[x]=r/n;d.a[x+1]=g/n;d.a[x+2]=b/n;}
          d.a[x+3]=(n+2)/4;
       }
    }
 }
 Image& level(float w){int k=0;while(k<5&&arr[k].w>1.77f*w)k++;return arr[k];}
};
void plate(Mip& mip,P at,float w,float a,C light,float opacity=1,
           P pivot={.5,.5},float stretch=1,int flip=1,float twist=0){
 if(w<1||opacity<.002||abs(stretch)<.009)return;
 auto& tex=mip.level(w*min(1.f,sqrtf(abs(stretch))));
 float h=w*tex.h/tex.w;
 P u=spin({w*flip,0},a),v=spin({0,h*stretch},a);
 P mid=at+u*(.5f-pivot.x)+v*(.5f-pivot.y);
 float ex=.5f*(abs(u.x)+abs(v.x))+1,ey=.5f*(abs(u.y)+abs(v.y))+1;
 P p=u*(tex.w/sq(w)),q=v*(tex.h/sq(h*stretch));
 for(int j=max(0,int(mid.y-ey));j<min(H,int(mid.y+ey+1));j++)
 for(int i=max(0,int(mid.x-ex));i<min(W,int(mid.x+ex+1));i++){
    P d={i-at.x,j-at.y};
    float x=p.x*d.x+p.y*d.y+tex.w*pivot.x;
    if(x<0||x>=tex.w-1)continue;
    float y=q.x*d.x+q.y*d.y+tex.h*pivot.y;
    if(twist)y+=twist*tex.h*sq(x/tex.w-pivot.x);
    if(y<0||y>=tex.h-1)continue;
    float m;C c=tex.get(x,y,&m);
    auto& o=pic[j*W+i];o=mix(o,c*light,m*opacity);
 }
}

const C white{1,1,1},warm{1,.841,.69},cool{.669,.887,1};
void stroke(P a,P b,float r,C c,float alpha){
 P d=b-a;
 float den=sq(d.x)+sq(d.y)+1e-6f;
 for(int j=max(0,int(min(a.y,b.y)-r-2));j<min(H,int(max(a.y,b.y)+r+2));j++){
    float denom=abs(d.y)>.01f?d.y:.01f;
    float x=a.x+d.x*sat((j-a.y)/denom);
    float e=(r+1)*(1+abs(d.x/denom));
    for(int i=max({0,int(min(a.x,b.x)-r-2),int(x-e-1)});i<min({W,int(max(a.x,b.x)+r+2),int(x+e+2)});i++){
       float g=sat(((i-a.x)*d.x+(j-a.y)*d.y)/den);
       float l=hypotf(i-a.x-d.x*g,j-a.y-d.y*g);
       C& o=pic[j*W+i];o=mix(o,c,s(r+.621f,r-.528f,l)*alpha);
    }
 }
}





enum Part{Line,Rubber,Near,Far,Tine,Tape,Span,Bend,Foot,Paper,Lip,Chips,Sand,Beam,Arc,Crease};
Image market;
Mip fen,pinions,rose,irisDoor,dropper[3],skull,jaw,pupil,horn,ear,scales[3],flag,claw,arm,lantern,fox,jacket,boot,tail,sleeve,glove,ends[2],pleat,house,rail;
struct Release{float start,off,end;int pitch;};
vector<Release> pairs;
void load(){
 market.read(1376,768);Image a;
 a.read(1504,846,4);
 skull.crop(a,0,0,765,436);jaw.crop(a,120,440,534,122);pupil.crop(a,828,32,150,148);
 for(int y=547;y<a.h;y++)for(int x=1277;x<1320;x++)a.a[4*(y*a.w+x)+3]=0;
 ear.crop(a,887,375,117,185);
 for(int j=551;j<a.h;j++)for(int i=1278;i<a.w;i++)a.a[4*(j*a.w+i)+3]=0;
 horn.crop(a,787,185,230,375);
 a.read(1152,648,4);
 for(int i=0;i<3;i++)scales[i].crop(a,i*304+4,8,284,392);
 flag.crop(a,12,408,404,146);arm.crop(a,450,405,242,123);claw.crop(a,696,401,172,146);lantern.crop(a,879,397,129,176);
 a.read(1408,792,4);
 fox.crop(a,0,0,461,344);// Mend a tiny transparent stitch at the centre of the jacket.
 for(int y=199;y<=212;y++)for(int x=906;x<=922;x++)for(int c=0;c<4;c++)
    a.a[(y*a.w+x)*4+c]=a.a[(y*a.w+x+18)*4+c];
 jacket.crop(a,473,0,383,328);boot.crop(a,584,335,195,224);
 tail.crop(a,0,350,552,216);sleeve.crop(a,857,6,127,203);glove.crop(a,864,210,117,116);
 a.read(1280,720,4);
 ends[0].crop(a,0,0,298,405);ends[1].crop(a,720,0,298,405);
 pleat.crop(a,323,57,357,295);house.crop(a,29,411,266,161);rail.crop(a,297,417,709,116);
 a.read(1184,666,4);
 rose.crop(a,30,4,566,566);irisDoor.crop(a,633,25,286,274);
 for(int i=0;i<3;i++)dropper[i].crop(a,607+122*i,317,115,222);
 fen.init(1216,684);pinions.init(1024,576);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(auto l:notes)if(l.p==Line)for(auto r:notes)if(r.p==Rubber&&l.pitch==r.pitch
    &&l.onset<r.onset&&r.onset<l.onset+l.hold&&l.onset+l.hold<r.onset+r.hold)
    pairs.push_back({l.onset,l.onset+l.hold,r.onset+r.hold,l.pitch});
}
constexpr C amber{255,187,82},snow{191,233,255},sherry{242,63,33},ink{24,19,31};
float note[16],pulse[16],z,pan;
P view;
float move(float a,float d){return s(a,d,b);}
float span(float a,float q,float c,float d){return move(a,q)*(1-move(c,d));}
P screen(P p){return P{640,360}+spin(p-view,pan)*z;}
P from(P p){return view+spin(p-P{640,360},-pan)*(1/z);}
void halo(P p,float r,C c,float power,float trail=.86f){
 P q=screen(p);disk(q.x,q.y,z*r,c,power,trail);
}
void line(P a,P c,float w,C color,float alpha=1){
 stroke(screen(a),screen(c),z*w,color,alpha);
}
void put(Mip& m,P p,float w,float a=0,C c=white,P pt={.5,.5},float alpha=1,int side=1,float scale=1,float bend=0){
 plate(m,screen(p),w*z,a+pan,c,alpha,pt,scale,side,bend);
}
float angle(P d){return atan2f(-d.x,d.y);}
P bottom(float a,float length){return spin({0,length},a);}
float len(P d){return hypotf(d.x,d.y);}
P joint(P a,P c,float u,float v,int side){
 P d=c-a;
 float h=max(1.f,len(d));
 float x=clamp(.5f*(h+(u*u-v*v)/h),0.f,h);
 float y=sqrtf(max(0.f,u*u-x*x));
 return a+d*(x/h)+P{-d.y,d.x}*(side*y/h);
}

P coat,chin,box,head,mouth;
float gait,tilt,bow,reach,open,awaken,drop,turn,scaleD,aim,fly,kick,bass,fall;
float wave(float delay){
    float amt=0;
    for(auto r:pairs){
        float u=b-r.off-delay;
        amt+=(r.pitch==46?1.f:-.86f)*s(0,.237,u)*s(r.end-r.off+.682,.165,u);
    }
    return amt;
}
P at(P p,float a,float x,float y){return p+spin({x,y},a);}
P face(float x,float y){return at(head,aim,(x-309)*scaleD,(y-341)*scaleD);}
P player(float x,float y){return at(coat,tilt,x,y);}
float ticks(int k){return k/96.f;}
void pose(){
    for(int i=0;i<16;i++){
        pulse[i]=drive(i,.065,.206,.142);
        note[i]=drive(i,.103,.283);
    }
    // Opening the bellows is the real, shortened string. Follow the
    // oscillator through the part of its release where the string has stopped.
    reach=0; bass=drive(Rubber,.156,.241);kick=pulse[Foot];
    for(auto p:pairs)reach+=s(p.start,p.off,b)*s(p.end+.432,p.off,b);
    open=88+112*reach+32*note[Line]+21*note[Near]+13*bass;
    gait=pi*b*.671f-.27f;
    turn=span(14,22,82,94);
    fly=span(66.8,72.7,81,87);
    fall=span(69.3,74.3,79.44,84);
    tilt=.064f*sinf(gait)+.099f*note[Far]-.106f*turn;
    bow=tilt+.067f*sinf(t*1.87f)+.142f*note[Tine]-.165f*note[Near];
    coat={314+41*sinf(t*.47f)+60*move(87,107),400+7*cosf(gait*2)+11*kick+14*fall};
    chin=player(10*turn,-86);
    box=player(6+17*note[Near],38+9*note[Far]-22*fly);
    awaken=move(8.047,22.73);
    drop=0;
    for(int k:{2882,3650,4418,5234,5954,6722,9794}){
        float a=ticks(k);
        drop+=span(a-1.23,a,a+.242,a+1.542);
    }
    float late=move(ticks(10754),ticks(11666));
    P launch=at(box,bow,open*.5f+81,0);
    P high={852+78*sinf(t*.473f)+33*note[Far]+68*fly,
       231+41*cosf(t*.873f)+39*drop-33*note[Arc]-17*note[Beam]+185*fall};
    high=tween(high,{694,246},late);
    head=tween(launch,high,awaken);
    head.y-=118*sin(pi*awaken);
    head.y+=13*wave(2.72)*(1-late);
    aim=-.19f+.202f*sinf(t*1.313f)+.191f*note[Crease]+.317f*drop+.586f*fall-.391f*note[Arc]-.167f*note[Beam];
    scaleD=(.064f+.55f*awaken+.067f*fly+.047f*wave(2.53))*(1-.925f*late);
    mouth=face(699,349);
}
void instrument(){
    float u=open+17;
    put(pleat,box,u,bow,warm*(.917f+.275f*bass),{.5,.5},1,1,124/u);
    for(int j=0;j<2;j++){
        int sign=j*2-1;
        P handle=at(box,bow,sign*(open*.5f+39),0);
        put(ends[j],handle,103,bow,white*(.961f+.247f*note[j?Near:Far]));
        float spinny=b*(j?-.981f:.922f);
        for(int i=0;i<12;i++){
            P q=at(handle,bow+pi*i/6,17,0);
            halo(q,1.511f,amber,(.1f+note[Tine]*.774f)*sq(cosf(spinny+i*pi/6)));
        }
        for(int k=-2;k<=2;k++){
            P key=at(handle,bow,k*5.874f,-40+abs(k)*4.1f);
            halo(key,2.551f,snow,.155f+.988f*note[j?Near:Far]*sq(cosf(k*2.7f+t*6)));
        }
        P wrist=at(handle,bow,sign*23,15-7*pulse[Line]);
        P shoulder=player(sign*59,-39);
        P elbow=joint(shoulder,wrist,77,65,-sign);
        P d=elbow-shoulder;
        put(sleeve,tween(shoulder,elbow,.476),45,angle(d),white,{.5,.5},1,1,(len(d)+21)/72);
        d=wrist-elbow;
        put(sleeve,tween(elbow,wrist,.441),39,angle(d),white,{.5,.5},1,1,(len(d)+18)/62);
        put(glove,wrist,51,bow+sign*1.36f,white);
    }
}
void musician(){
    P root=player(-51,74);
    put(tail,root,244,.167f+.302f*sinf(gait*.5f)+.148f*note[Paper],warm,{.92,.514},1,1,1,.194f*sin(gait));
    for(int k:{-1,1}){
        float step=gait+k*pi*.5f;
        P knee=player(44*k,73);
        P shoe={coat.x+46*k+34*cosf(step),583-37*max(0.f,sinf(step))};
        float a=angle(shoe-knee)*max(.27f,sinf(step));
        line(knee,tween(knee,shoe,.698),17,ink);
        put(boot,shoe,103,a*.712f-.202f*kick,k<0?cool:white,{.337f,.83f},1,k);
    }
    put(jacket,coat,246,tilt);
    float nod=tilt+.126f*note[Near]-.284f*turn+.144f*note[Lip]-.231f*fly;
    put(fox,chin,306,nod,white*(.992f+.073f*note[Span]),{.482f,.873f});
    for(int j:{-1,1}){
        P eye=at(chin,nod,48.44f*j,-76);
        float shut=0;
        for(auto n:notes)if(n.p==Lip&&n.pitch==55)shut+=span(n.onset,n.onset+.138,n.onset+.17,n.onset+.313);
        if(shut>0){
            P v=spin({16,0},nod);
            line(eye-v*.421f,eye+v*.421f,17,{189,76,25},shut);
            line(eye-v,eye+v,2.126f,ink,shut);
        }
        halo(at(eye,nod,4.5,-3.41),3.541f,opal,(.19f+.7f*note[Beam])*(1-shut));
    }
    instrument();
}
P spine(float u){
   float d=move(22,33),v=u*awaken,r=1-move(ticks(10754),ticks(11666));
   P p=head+P{-724*v*r,(70+125*d)*sinf(v*7.2f)*r};
   float wind=(sinf(7.68f*u-2.148f*t)*53+36*wave(2.75f*(1-u)))*r;
   p.y+=s(0,.46,v)*wind;
   p.y-=s(.21,.72,u)*d*158*r;
   p.y+=s(.6,.96,u)*(86+50*note[Span])*r;
   p.y=76.f+(.5f*((p.y-76)+sqrtf(169+sq(p.y-76))));
   p.y-=s(.48,.71,u)*fall*174*r;
   P root=at(box,bow,open*.5f+59,0);
   p=tween(tween(head,root,u),p,move(13,23));
   p.y-=101*sinf(u*pi)*span(10,17,20,28);
   return p;
}
void procession(){
    if(b<7.24)return;
    float size=move(7.24,9.87)*scaleD;
    P end=spine(1);
    for(int i=-1;i<=1;i++)
       put(flag,end,397*size,.43f*i+.373f*sinf(t*2.584f+i*.72f),white,{.932,.5},1,1,1,.31f*sinf(t*2+i));
    // One folded silk sleeve under the scales; the gilt rib is visible on tight turns.
    P last=end;
    for(int i=51;i>=0;i--){
       float u=i/52.f,w=69*size*(1-.5f*u);
       P p=spine(u);
       line(last,p,w,{82,23,26});line(last,p,w*.767f,{196,44,16});
       line(last,p,w*.16f,amber);
       if(i%2)halo(p,w*.221f,sun,.123f+.42f*note[Bend]);
       last=p;
    }
    for(int i=13;i>=0;i--){
        float u=i/13.f;
        P p=spine(u),d=spine(u-.027)-spine(u+.027);
        float a=atan2f(d.y,d.x),w=241*size*(1-.46f*u+.093f*wave((1-u)*2.75f)+.081f*bass);
        int j=i%4==2?2:i%2;
        if((i==3||i==9)&&w>2){
            float h=.611f*sinf(gait*.5f+.527f*i)+.491f*note[Paper];
            P elbow=at(p,h,0,.786f*w);
            put(arm,tween(p,elbow,.5),1.261f*w,h+1.861f);
            put(claw,elbow,w*.736f,h,{1,.899,.82},{.207,.223});
        }
        put(scales[j],p,w,a,white*(.817f+.207f*note[Tape]+.163f*wave((1-u)*2.75f)),{.5,.595});
        if(j==2){
            halo(p,w*.129f,amber,.142f+.217f*note[Span]+.129f*bass);
            
        }
        // One wave of gold leaves the stops at each release; the
        // associated oscillator is already there. The two notes travel opposite sides.
        float h=wave(2.75f*(1-u));
        P q=at(p,a,0,w*(h>0?-.36f:.32f));
        halo(q,w*.086f,h>0?opal:ice,abs(h)*.708f);
    }
}
void beast(){
    float k=scaleD*move(7.25,9.41);
    if(k<.005)return;
    for(int j:{-1,1}){
        P top=face(333+j*51,148);
        put(horn,top,183*k,aim-1.088f+j*.265f+.15f*note[Near],j>0?white:cool,{.161,.934});
        put(ear,face(226,215),128*k,aim-.722f-.344f*pulse[Paper],white,{.657,.862});
    }
    float bite=.111f+.253f*note[Arc]+.194f*note[Crease]+.277f*drop+.096f*note[Beam];
    put(jaw,face(307,359),534*k,aim+bite,white,{.144,.502});
    put(skull,head,765*k,aim,white*(.956f+.147f*note[Bend]),{309/765.f,341/436.f});
    float blink=.999f-.874f*span(73.61,73.93,74.09,74.373)-.671f*span(82,82.24,82.47,82.78);
    P iris=face(424+10*sin(t*1.171f),208+13*drop-7*note[Arc]);
    put(pupil,iris,119*k,aim,white,{.5,.5},1,1,blink);
    halo(iris+P{12*k,-17*k},7*k,ice,.286f+.482f*pulse[Chips]);
    // The whistle leaves the brass nose as two curls of sparks.
    for(int sign:{-1,1})for(int i=0;i<69;i++){
        float u=fmodf(hash1(i+98)*.999f+t*.692f,1.f);
        P g=face(687+254*u+29*u*cosf(9*u+t),224-81*sinf(pi*u)+sign*(8+38*u)
              +62*u*sinf(12*u-2*t+sign)+22*u*hash1(i+99));
        halo(g,(1+hash1(89+i)*2.63f)*k,sun,(1-u)*(.66f*note[Beam]+.629f*note[Bend]));
    }
    // Two road stripes have become jointed whiskers.
    for(int side:{-1,1}){
        P last=face(705,241+side*9);
        for(int i=1;i<=90;i++){
            float u=i/90.f;
            float a=4.51f*u-2.716f*t+side*.51f;
            P p=last;
            P pos=face(705+223*sinf(u*2.71f)+112*u*sinf(a),
                 241+side*(9+119*u)+104*u*sinf(a+1.664f)-39*u*note[Beam]);
            line(p,pos,3.43f*k,ink,.92);
            line(p,pos,1.75f*k,opal);
            if(!(i%6))halo(pos,3*k,sun,.624f);
            last=pos;
        }
    }
}
const int drops[]={2882,3650,4418,5234,5954,6722,9794};
P base(int i){return {562+65.f*i,523+35.f*sinf(pi*i/6)};}
P pearl(int i){
    float start=ticks(drops[i]),u=move(start,start+2.45);
    P p=tween(mouth,base(i),u);
    p.y-=101*sinf(pi*u);
    if(i==5){
        float lift=move(76.6875,81.146);
        p=tween(p,spine(2/13.f),lift);
        p.x+=173*sinf(lift*pi);
    }
    return p;
}
void windows(){
 // Catch the falling lanterns on one brass cord, not the background wall.
 P prev={};
 for(int j=0;j<=60;j++){
    float u=j/60.f;
    P p={562+390*u,486+35*sinf(pi*u)};
    float k=move(29.83+64*u,32.24+63*u)*(1-move(110,118));
    if(j)line(prev,p,1.174,opal,k);
    if(j%10==0){
        line(p,p+P{0,15},1.077f,amber,k);
        halo(p,2.731f,amber,k);
    }
    prev=p;
 }
 for(int i=0;i<7;i++){
    float a=ticks(drops[i]),e=(i==0?1.5f:i==5?2.25f:1.07f);
    float start=move(a-e,a-.006f),land=move(a+2.133,a+2.793);
    float lit=start*(1-(i==5?move(ticks(11378),ticks(11666)):move(110,118)));
    if(lit<=0)continue;
    P p=pearl(i);
    float rise=i==5?span(76,78,80,82):0;
    float w=(53+21*rise+9*note[Crease])*start;
    float twirl=.242f*sinf(2.57f*t+i)*(1-land+rise);
    if(i==5){
        P d=spine(1.65/13.f)-spine(2.35/13.f);
        float swivel=move(79,81.146);
        w+=(scaleD*96-w)*swivel;
        twirl+=swivel*atan2f(d.y,d.x);
        put(house,p,w*1.22f,twirl,white,{.5,.5},lit);
    }
    else put(lantern,p,w,twirl,white,{.5,.5},lit);
    halo(p,w*.239f,i==2?ice:sun,lit*(.44f+.49f*note[Tine]));
    for(int j=0;j<29;j++){
       float u=fmodf(hash1(j+14.f)+t*.772f,1.f),a=hash1(j+23.f)*2*pi+u;
       P h=p+spin({w*(.464f+.39f*u),0},a)+P{0,21*u*u};
       halo(h,.941f+1.33f*hash1(j+55.f),opal,lit*(1-u)*(.413f+note[Chips]));
    }
 }
}
void frame(){
    P here={636,327};view=here;z=1;
    auto cut=[](float a,float h,P p,float scale){
        float u=move(a,h);
        view=tween(view,p,u);z+=(scale-z)*u;
    };
    view=tween(box,player(0,-60),move(1,7.21));
    z=2.997f-1.731f*move(.051,7.142);
    cut(8.73,16.37,tween(chin,head,.592)+P{0,-13},1.404);
    cut(16.6,22.3,here,.968);
    cut(23.23,27.1,face(478,292),1.748);
    cut(29.91,32.62,tween(base(0),mouth,.53),1.42);
    cut(34.08,38.17,{671,326},.984);
    cut(45.93,51.66,player(56,-108),1.65);
    cut(53.91,59.16,here,.943);
    cut(62.05,67,face(480,302),1.834);
    cut(69.37,72.24,tween(base(5),mouth,.36),1.579);
    cut(75.53,77.38,pearl(5),2.178);
    cut(81.18,86.84,here,.961);
    cut(94,98.69,tween(chin,box,.31),1.563);
    cut(99.36,102.11,{675,328},1.044);
    cut(106.03,110.68,here,.946);
    cut(113.33,121.3,{695,256},2.184);
    cut(122.18,127.95,{731,278},1.34);
    pan=.012f*sinf(.6f*t)+.038f*note[Bend]+.063f*fly+.017f*note[Arc];
}
void hall(){
    float zx=1+.039f*sinf(t*.46f)+.153f*(z-1);
    float dx=(view.x-640)*.277f+21*sinf(.203f*t),dy=(view.y-360)*.361f;
    C tint={.921f+.161f*note[Span]+.148f*note[Sand],.924f+.142f*note[Tape],1+.157f*note[Far]};
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
        P h=from({float(i),float(j)});
        P d=spin({i-640.f,j-360.f},-pan*.5f)*(1/zx);
        float x=688+647*tanhf((d.x+dx)*.001644f),y=384+375*tanhf((d.y+dy)*.002965f);
        C c=market.get(x,y);
        float f=lor((h.x-637)*.0023f)*lor((h.y-173)*.0048f);
        c=c*tint+blue*(.253f*f);
        if(h.y>490){
            float glint=sin(h.y*2.189f+t+sin(.213f*h.x));
            float glow=lor((h.x-coat.x)*.008f)*lor((h.y-604)*.019f);
            c=c+sun*((.089f+.051f*glint)*glow);
        }
        pic[j*W+i]=c;
    }
    // Two inset rows of enamel reset into the road; centre pair
    // lead back into the very street in the paper map.
    for(int j:{-1,1}){
        P a={642.f+18*j,485},p=a;
        for(int i=1;i<=68;i++){
            float u=i/68.f;
            P q={642+j*(18+359*u)+34*sinf(5*u+t*.35f)*u,484+441*u};
            for(int k:{-1,1}){
                P off={(3+14*u)*k,0};
                line(p+off,q+off,2+6*u,ink,.487f);
                line(p+off,q+off,1+4*u,gold,.719f+.217f*kick);
            }
            p=q;
        }
        for(int i=0;i<3;i++){
            float u=fmodf(t*.113f+i*.333f,1.f);
            P q={640+j*(34+722*u),493+246*u};
            put(rail,q,312*u,j*.391f,white,{.5,.5},.551f*move(14,27)*s(1,.752,u));
        }
    }
    // Falling rain seen through the glass, high above the performers.
    for(int i=0;i<183;i++){
       float h=hash1(i+354),y=fmodf(hash1(i+47)*265+t*(113+56*h),265.f);
       float x=143+hash1(i+412)*992+.061f*y;
       line({x,y},{x+1.11f,y+18.25f},.471f,ice,h*.126f*s(260,117,y));
    }
    for(int i=0;i<56;i++){
        float u=hash1(i+1);
        float x=72+hash1(i+246)*1136;
        float y=40+fmodf(541*u+29*t,491.f);
        halo({x+11*sinf(t+i),y},1.74f+1.56f*u,snow,(.103f+.522f*note[Sand])*u);
    }
}
void reflect(){
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
        P a=from({float(i),float(j)});
        float q=a.y-594;
        if(q<=0)continue;
        float x=a.x+q*.029f*cosf(a.y*.71f+t*4);
        float w=4*sinf(a.y*2.51f+t*3)+2*sinf(a.y*1.71f+sin(.036f*x));
        P g=screen({x,594-q*1.884f+w});
        if(g.y<0||g.y>=H||g.x<0||g.x>=W)continue;
        C c=pic[int(g.y)*W+int(g.x)];
        float r=s(0,12,q)*s(244,64,q)*(.221f+.13f*note[Paper]+.064f*cosf(w));
        pic[j*W+i]=pic[j*W+i]+c*cool*r;
    }
}
void gate(){
 float opened=move(ticks(10994),ticks(11378))*(1-move(ticks(12122),127.61));
 float show=move(96.035,114);
 if(show<=.001)return;
 P p={695,246};
 float size=73+205*show,rot=-.182f*t;
 for(int i=-1;i<=1;i++){
    P a=at(p,0,83*i*show,-size*.325f);
    line({a.x,0},a,1,opal,.581f*show);
    P h=at(p,0,69*i*show,size*(.45f-.068f*abs(i)));
    put(dropper[i+1],h,42*show,.238f*sinf(2.48f*t+i)+.14f*note[Beam],white,{.5,.074},show);
 }
 halo(p,size*.235f,amber,show*.48f);
 put(rose,p,size,rot,white,{.5,.5},show);
 put(irisDoor,p,size*.502f*(1-opened),-rot*3,white,{.5,.5},show);
 for(int i=0;i<12;i++){
    float a=pi*i/6+rot;
    halo(at(p,a,size*.438f,0),5*show,sun,show*(.642f+.577f*note[Beam]));
 }
}
void portage(){
    float enter=move(ticks(11666),ticks(12073));
    if(enter==0)return;
    // The little room already travelling in the dragon's second scale
    // crosses the rose window; the heron waits on the far side.
    float leave=move(ticks(12073),128.86);
    float w=88+139*enter+297*leave;
    float phase=t*4.102f+.247f*pulse[Paper],swing=.216f+.79f*cosf(phase);
    P centre={691+152*enter-195*leave,246+74*enter+58*leave+13*sinf(phase)};
    float a=.084f-.157f*note[Beam]-.354f*leave;
    auto tr=[&](float x,float y){return at(centre,a,-(x-453)*w/1024,(y-368)*w/1024);};
    P joint=tr(387,345);
    float show=move(ticks(11666),122.36);
    put(pinions,joint+P{-w*.043f,-w*.031f},w*.731f,a-swing-.341f,cool,{.771f,.8f},show,-1,.791,.227f*sinf(phase));
    put(fen,centre,w,a,white,{453.f/1024,368.f/576},show,-1);
    halo(tr(676,108),w*.007f,gold,show*(.19f+note[Beam]));
    put(pinions,joint,w*.746f,a-swing,white,{.771f,.8f},show,-1,.69f+.274f*cosf(phase+.8f),.296f*sinf(phase));
    P beak=tr(962,142);
    float caught=move(ticks(11985),ticks(12073));
    float bob=leave*.29f*sinf(4*t);
    P tip=tween({695,246},beak,caught);
    float size=21+28*enter+59*leave;
    P light=at(tip,bob,0,size*.611f);
    line(tip,light,.936f,opal,show);
    put(house,light,size,bob,white,{.5,.5},show);
    halo(light,size*.287f,amber,show*(.231f+.201f*note[Far]));
}
void render(int f){
 t=f/31.f;b=f/15.f;pose();frame();hall();
 gate();
 if(b>121.52)copy(pic,pic+N,blur);
 procession();beast();windows();
 if(b>121.52){
    float o=move(121.52,122.23);
    for(int i=0;i<N;i++)pic[i]=mix(pic[i],blur[i],o);
 }
 musician();portage();reflect();
 finish();
}
int main(int argc,char**argv){
 load();
 for(int i=1;i<argc;i++)render(atoi(argv[i]));
 return 0;
}
