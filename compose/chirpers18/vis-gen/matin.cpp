// The Conductors. Clockwork theatre for a passing upper deck. 02v10.
// Read the Ring ends, not a quantised pulse: all four dovetail, even the shortest B.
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
}coach,cast,waterfront,toy;
enum Part{FELT,LEFT,CHORD,CURRENT,AIR,INTAKE,RING,STEP,WOOD,HUSH,FINE,KEY,AFTER,DRAUGHT,FILM,STUB,CARBON,RIDE,HELD};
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






struct P {
 float x,y;
 P operator+(P r)const{return {x+r.x,y+r.y};}
 P operator-(P r)const{return {x-r.x,y-r.y};}
 P operator*(float a)const{return {x*a,y*a};}
 P rotate(float a)const{return {x*cosf(a)-y*sinf(a),y*cosf(a)+x*sinf(a)};}
 float len()const{return hypotf(x,y);}
};
P between(P a,P b,float m){return a+(b-a)*m;}
P screen;
float zoom,roll,scroll,stock,F[19],R[4],D[4],cut[4],stress,lift,link,land,shutter;
P lens(P a){return screen+(a-P{512,288}).rotate(roll)*zoom;}
void spot(P p,float r,C c,float gain,float glow=0){
 p=lens(p);disk(p.x,p.y,r*zoom,c,gain,glow);
}
float pulse(float t,float r,float d,float end){return s(0,r,t)*s(end,d,t);}
void cue(int f){
 b=f/15.f;t=f/28.f;
 for(int i=0;i<19;i++)F[i]=drive(i,.127,.527);
 F[STEP]=drive(STEP,.083,.369,.314);
 F[KEY]=drive(KEY,.044,.262);
 F[FINE]=drive(FINE,.051,.21);
 for(int i=0;i<4;i++)R[i]=D[i]=cut[i]=99;
 int n=0;
 for(auto a:notes)if(a.p==HELD&&n<4){
    R[n]=a.onset;
    for(auto q:notes)if(q.p==RING&&q.onset==a.onset)cut[n]=q.onset+q.hold;
    for(auto q:notes)if(q.p==DRAUGHT&&q.pitch==a.pitch+12&&q.onset>a.onset&&q.onset<a.onset+4){D[n]=q.onset;break;}
    ++n;
 }
 float open=s(.08,6.54,b),low=s(15.99,21,b),high=s(22.51,26,b),pair=s(29.37,32,b);
 float close=s(47.17,54.74,b),wide=s(56.12,61.81,b),bow=s(66,72,b);
 float h=pulse(b-R[2],.76,2.29,4.48);
 zoom=1.916f-.874f*open+.481f*low+.216f*high-.665f*pair+.27f*h+.451f*close-.494f*wide+.362f*bow;
 screen={512+395*(1-open)+202*low-381*high+179*pair-51*h+26*close+3.3f*F[LEFT],
         288+84*(1-open)+71*low+25*high-96*pair+48*close-51*wide+34*bow+3.2f*F[STEP]};
 roll=.061f*(open-1)+.0081f*sinf(t*1.13f)+.024f*F[RIDE]-.009f*F[HUSH]+.047f*h;
 stock=0;
 for(auto a:notes)if(a.p==STUB||a.p==CARBON)stock+=(a.p==STUB?41:28)*s(0,.47,b-a.onset);
 scroll=18.21f*t+1.71f*F[CURRENT]+11*sin(t*.54f);
 stress=lift=0;
 for(int k=0;k<4;k++){
   stress+=s(R[k]-.17f,R[k]+.345f,b)*s(cut[k]+.51f,cut[k],b);
   lift+=pulse(b-D[k],.47f,.83f,2.146f);
 }
 link=s(R[3]-.356f,D[3]+.151f,b)*s(66.41f,63.12,b);
 land=s(63.14,67.2,b);
 shutter=pulse(b-15.97f,.617f,1.03f,3.36f)+pulse(b-46.9f,.72f,1.31f,2.643f);
}
void glass(){
 float cs=cosf(roll)/zoom,sn=sinf(roll)/zoom;
 float glaze=.873f+.073f*F[CURRENT]+.12f*F[AIR];
 for(int j=0;j<H;j++){
   float y=j-screen.y;
   for(int i=0;i<W;i++){
     float x=i-screen.x,u=512+cs*x+sn*y,v=288+cs*y-sn*x;
     float a;
     float du=u,dv=v;
     if(v>478){
       float d=u<512?-1:1;
       float x=u-512-337.216f*d,y=v-523.584f;
       float mask=s(2641,1731,x*x+y*y);
       if(mask>0){
         float angle=-stock/52.f;
         du+=mask*(x*cosf(angle)+y*sinf(angle)-x);
         dv+=mask*(y*cosf(angle)-x*sinf(angle)-y);
       }
     }
     if(v<164&&v>47){
       float ax=fabsf(u-512);
       float offset=min(fabsf(ax-349.5f),fabsf(ax-240.83f));
       float hinge=s(41,27,offset)*s(47,121,v)*s(164,142,v);
       du+=hinge*(8.1f*sinf(2.76f*t+.012f*ax)+6.11f*F[RIDE]+3.33f*F[LEFT]);
     }
     C panel=coach.get(du*1.34375f,dv*1.34375f,&a);
     float drift=v*.011f+b*.077f;
     C c=waterfront.get(73+u*.852f+scroll,68+v*.92f+6*sinf(drift));
     float lamp=s(129,214,c.r);
     c=c*(.567f+.216f*F[AIR]+.097f*F[AFTER])+C{2,11,24}+gold*(lamp*(.27f+.19f*F[FELT]));
     float street=lor((u-1051+fmodf(114*t+121,1287))/29);
     c=c+sun*(street*(.019f+.23f*lor((v-251)/64)));
     c=c*(1-.67f*shutter);
     pic[j*W+i]=mix(c,panel*glaze,a);
   }
 }
 // Fine spatter remains with the glass. A few heavy drops keep elongated
 // reflections as they run vertically against the motion of the buildings.
 for(int i=0;i<689;i++){
   float u=162+hash1(71+i)*692,r=hash1(841+i);
   float q=fmodf(hash1(i+311)*434+t*(.814f+31*r*r*r*r*r),434);
   float y=53+q;
   if(y<79||y>451)continue;
   P p=lens({u+.911f*sinf(y*.19f+i),y});
   float w=(.47f+1.63f*r*r*r)*zoom;
   float shine=.107f+F[FINE]*.38f+F[HUSH]*.136f;
   disk(p.x,p.y,w,ice,shine,0);
   if(r>.924f){
      disk(p.x-.76f*w,p.y+.53f*w,w*.47f,sun,shine*1.87f,1.89f);
      for(int k=0;k<9;k++)disk(p.x,p.y-k*w*.73f,.521f*w,ice,shine*(1-k*.107f)*.41f);
   }
 }
 for(float u:{364.f,660.f}){
   spot({u,16},38,sun,.173f+.17f*F[WOOD],2.3f);
 }
}
constexpr float ground=453;
void tape(){
 float cs=cosf(roll)/zoom,sn=sinf(roll)/zoom;
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   float x=i-screen.x,y=j-screen.y;
   float u=cs*x+sn*y,v=288+cs*y-sn*x-ground;
   if(v< -17||v>127||abs(u)>374)continue;
   float edge=max(0.f,fabsf(u)-289);
   v-=.0101f*edge*edge;
   if(v< -12||v>41)continue;
   float q=remainderf(u+stock,133.f);
   float tooth=fabsf(remainderf(q,7.f));
   float fold=abs(q);
   float shine=.931f-.17f*s(0,41,edge)+.21f*F[STUB]*lor(q/51);
   if(v>1)shine*=.839f-.122f*s(19,41,v);
   float colour=s(63,66,fold)*s(2.83f,1.83f,abs(remainderf(v,7.f)));
   float hole=1;
   for(int k:{-1,1}){
     float h=hypotf(q-k*49,v-18);
     hole*=s(3.77,4.89,h);
     if(h>6&&h<7.3)colour+=.76f;
   }
   if(v>38-tooth*.447f)continue;
   float motif=abs(remainderf(q,9.f));
   if((abs(v-4)<.8f||abs(v-32)<.8f)&&motif>1.31f)colour=.87f;
   if(fold<35&&v>9&&v<28){
      float rosette=hypotf(q,v-18);
      if(abs(rosette-7)<1||abs(abs(v-18)-1.34f-.143f*fold)<.91f||rosette<2)colour=.883f;
   }
   C paper=mix(C{248,194,121},C{108,50,42},sat(colour))*shine;
   auto& o=pic[j*W+i];
   o=mix(o,paper,hole);
 }
}
void piece(int id,int role,P at,float w,float h,float angle,C tint){
 P p=lens(at);float a=angle+roll;
 int tile=role*8+id;
 float cx=144+(tile%4)*288,cy=144+(tile/4)*288;
 float radius=.67f*hypotf(w,h)*zoom;
 float k=225/(w*zoom),l=225/(h*zoom),cs=cosf(a),sn=sinf(a);
 for(int j=max(0,int(p.y-radius));j<min(H,int(p.y+radius)+1);j++)
 for(int i=max(0,int(p.x-radius));i<min(W,int(p.x+radius)+1);i++){
   float u=((i-p.x)*cs+(j-p.y)*sn)*k,v=((j-p.y)*cs-(i-p.x)*sn)*l;
   if(fabsf(u)>141||fabsf(v)>141)continue;
   float alpha;
   C c=cast.get(cx+u,cy+v,&alpha);
   if(alpha<.003f)continue;
   auto& o=pic[j*W+i];o=mix(o,c*tint,alpha);
 }
}
void bone(int tile,int role,P a,P b,float width,C tint){
 auto d=b-a;
 piece(tile,role,(a+b)*.5f,width,d.len()/.64f,atan2f(-d.x,d.y),tint);
}
P bend(P a,P b,float length,float sign){
 auto d=b-a;
 float r=max(1.f,d.len());
 float off=min(.86f*length,sqrtf(max(0.f,length*length-.25f*r*r)));
 return (a+b)*.5f+P{d.y,-d.x}*(sign*off/r);
}
struct Actor{
 P hip,waist,head,knob,foot[2],hand[2],elbow[2],knee[2],shoulder[2],thigh[2];
 int role;
 float side,lean,nod,join,spin,raise,glove,focus;
};
Actor pose(int who){
 Actor a{};a.role=who;
 float dir=a.side=who?-1:1;
 float ready=s(2.38f,6.73f,b);
 float jump=0,turn=0,swing=0;
 for(int i=0;i<4;i++){
   float dt=b-D[i];
   float arc=pulse(dt,.59,.751f,2.046f);
   if(i==0)jump+=arc*(who?49:7);
   if(i==1){jump+=arc*(who?39:21);turn+=s(0,2.13f,dt);}
   if(i==2)swing+=arc;
   if(i==3)jump+=arc*(who?34:23);
 }
 float follow=who?F[DRAUGHT]:F[RING];
 float wait=who?stress:lift;
 float bow=pulse(b-67.27f,.943f,2.733f,4.661f);
 float weight=F[STEP]+.31f*F[LEFT];
 float lane=172-27*ready+31*s(15,18,b)-37*s(21,25,b)+35*s(31,34,b)-26*s(37,40,b)-23*link+29*land;
 float footwork=0,walk=0,skip=0;
 for(auto n:notes)if(n.p==STEP){
    float dt=b-n.onset;
    float q=s(-1.4f,0,dt);
    footwork+=q;
    skip+=pulse(dt+1.35f,.576f,.689f,1.35f);
    walk+=pulse(dt,.324f,.629f,1.183f)*n.vel;
 }
 float rhythm=sin(pi*footwork);
 float arch=who?F[DRAUGHT]:F[HELD];
 float x=512-dir*lane+9*cosf(pi*footwork)+dir*15*arch+28*swing;
 float y=ground-122+20*weight+17*wait-8*follow+24*swing+14*bow-jump;
 a.hip={x,y};
 a.lean=dir*(.041f+.099f*weight+.166f*wait-.18f*follow+.413f*bow)+swing*.306f+.077f*sinf(b*1.79f);
 a.waist=a.hip+P{0,-37}.rotate(a.lean);
 a.head=a.waist+P{0,-73}.rotate(a.lean);
 a.nod=a.lean+dir*(.21f*wait-.291f*arch+.26f*F[WOOD]-.146f*F[INTAKE]+.223f*bow);
 a.knob=a.waist+P{-dir*55,-8}.rotate(a.lean);
 a.spin=.66f*b+2.13f*footwork+3*F[KEY];
 a.focus=follow+.39f*F[CHORD];
 a.raise=arch;
 a.join=link;
 a.glove=.5f+.5f*cosf(2*pi*turn);
 for(int k=0;k<2;k++){
   float d=(k?1.f:-1.f)*dir;
   a.thigh[k]=a.hip+P{d*17,-7}.rotate(a.lean);
   float step=s(0,.41f,rhythm*(k?1:-1))*skip;
   float toe=31+27*step+11*F[RIDE]+19*swing;
   a.foot[k]={x+d*toe-9*cosf(pi*footwork)+d*7*walk,ground-10-38*step-jump*(k?.857f:1.15f)-9*swing};
   a.knee[k]=bend(a.thigh[k],a.foot[k],61,dir*(k?1:-1));
   a.shoulder[k]=a.waist+P{d*34,-15}.rotate(a.lean);
   float high=k?1.37f*arch+.623f*follow:1.41f*lift+.5f*F[FELT];
   float reach=49+43*high+19*wait+9*sinf(b*1.811f);
   float wave=53-108*high+13*wait+13*F[WOOD]+26*bow;
   if(k)wave-=who?51*stress:0;
   P end=a.shoulder[k]+P{reach*d,wave};
   if(k)end=between(end,{512-dir*48,289+17*sinf(t*2.31f)-jump*.46f},link);
   else end=between(end,{x+d*118,y-36-73*F[CHORD]},link);
   auto dist=end-a.shoulder[k];
   end=a.shoulder[k]+dist*min(1.f,124/max(1.f,dist.len()));
   a.hand[k]=end;
   a.elbow[k]=bend(a.shoulder[k],a.hand[k],58,-d);
 }
 return a;
}

void act(Actor a){
 int n=a.role;float d=a.side;
 float tint=.901f+.153f*a.focus+.113f*F[CARBON];
 C skin=C{1,.988,.933}*tint;
 for(int i=0;i<2;i++){
   auto f=a.foot[i];
   for(int k=-28;k<=28;k++){
     P q=lens({f.x+k,ground+2});
     int x=int(q.x),y=int(q.y);
     for(int v=max(0,y-3);v<min(H,y+4);v++)if(x>=0&&x<W)pic[v*W+x]=pic[v*W+x]*(1-.443f*s(29,0,fabsf(k))*s(80,0,ground-f.y));
   }
 }
 piece(2,n,a.knob,114*d,114*(.49f+.51f*fabsf(cosf(a.spin))),a.lean+.21f*sinf(a.spin),skin);
 for(int k=0;k<2;k++){
   C tint=skin*(k?1:.741f);
   bone(6,n,a.thigh[k],a.knee[k],94*d,tint);
   bone(7,n,a.knee[k],a.foot[k],94*d,tint);
 }
 auto arm=[&](int k){
   bone(4,n,a.shoulder[k],a.elbow[k],91*d,skin);
   bone(5,n,a.elbow[k],a.hand[k],92*d,skin);
 };
 arm(0);
 piece(0,n,a.waist,96*d*(.563f+.437f*a.glove),96,a.lean,skin);
 piece(1,n,a.head,104*d*(.741f+.259f*a.glove),104,a.nod,skin);
 for(int k:{-1,1}){
   auto eye=a.head+P{(7.49f+k*12.42f)*d,-1}.rotate(a.nod);
   spot(eye,2.77f,n?ice:opal,.121f+.33f*a.focus,1.79f);
   auto pupil=lens(eye+P{d*1.28f,.442f});
   float z=zoom*2.05f;
   for(int j=max(0,int(pupil.y-z-1));j<min(H,int(pupil.y+z+2));j++)
   for(int i=max(0,int(pupil.x-z-1));i<min(W,int(pupil.x+z+2));i++){
      float m=s(z+.67f,z-.31f,hypotf(i-pupil.x,j-pupil.y));
      auto& c=pic[j*W+i];c=mix(c,C{12,11,20},m*.91f);
   }
 }
 arm(1);
 spot(a.waist+P{-22*d,-7}.rotate(a.lean),5,n?ice:gold,.26f+.926f*F[KEY],2.983f);
}
void parcel(P p,float scale,float angle,float flip){
 auto pos=lens(p);
 float co=cosf(angle+roll),sn=sinf(angle+roll),size=scale*zoom;
 int r=int(.59f*size);
 for(int j=max(0,int(pos.y)-r);j<min(H,int(pos.y)+r);j++)for(int i=max(0,int(pos.x)-r);i<min(W,int(pos.x)+r);i++){
    float dx=i-pos.x,dy=j-pos.y;
    float x=(dx*co+dy*sn)*704/(size*flip)+352,y=(-dx*sn+dy*co)*704/size+198;
    if(x<1||y<1||x>=703||y>=395)continue;
    float a;C c=toy.get(x,y,&a);
    auto& o=pic[j*W+i];o=mix(o,c*(1.09f+.23f*F[CARBON]),a);
 }
}
void exchange(Actor a,Actor z){
 for(int k=0;k<4;k++){
   float on=R[k],to=D[k];
   if(b<on-.44f||b>to+(k==3?9.52f:4.11f)||to>82)continue;
   P l=a.hand[1],r=z.hand[1];
   float u=s(on,to,b),age=b-to;
   P p=between(l,r,u);
   float curve=sinf(pi*u);
   float active=s(on-.43f,on+.26f,b)*s(4.11,2.145,age);
   p.y-=23+curve*(88-15*k)+13*s(0,1,age);
   p.y=max(p.y,91.f+6*k);
   p.x+=age>0?-11*sinf(age*2.13f):0;
   
   float size=active*(87+17*curve+9*k);
   if(k==3){
     active=s(on-.38f,to+.35f,b)*s(9.42f,7.88f,age);
     size=active*(144+22*s(1.43f,4.86f,age));
     p=(l+r)*.5f-P{0,22+78*s(3.31f,7.88f,age)};
   }
   if(size>1)parcel(p,size,k==3?.044f*sinf(b*2):.192f*cosf(pi*u)-.067f+age*.021f,k%2?-1:1);
   spot({p.x,p.y+size*.142f},size*.074f,gold,active*(.377f+F[FILM]),3.512f);
   for(int i=0;i<54;i++){
     float q=i/53.f;
     P v=between(l,r,q);
     v.y-=22+sinf(q*pi)*(104-14*k);
     float power=active*s(u,u-.33f,q)*s(.46f,.041f,age)*(k==3?.0f:1.f);
     spot(v,1.17f+.47f*F[FILM],opal,power*.814f,.86f);
   }
 }
}
// The last exchange is played four octaves smaller: the passengers
// in the toy are our swifts. Open each pair of wings from a different pane.
void swifts(Actor red,Actor blueActor){
 float origin=D[3];
 if(b<origin+3)return;
 P base=(red.hand[1]+blueActor.hand[1])*.5f;
 for(int k=0;k<9;k++){
    float dt=b-origin-3.66f-.516f*k;
    if(dt<0||dt>9)continue;
    float side=k%2?1.f:-1.f;
    float span=(16+12*hash1(k+71))*s(0,.676f,dt);
    float a=s(0,.31f,dt)*s(8.41f,5.87f,dt);
    float h=dt*(31+13*hash1(k+1));
    P p=between(base,P{512,255},s(0,1.11,dt))+P{(k%4-1.5f)*21+side*dt*(34+49*hash1(k+3)),-62-h+8*sinf(2*dt+k)};
    for(int j=-28;j<=28;j++){
      float f=j/28.f,u=abs(f);
      float wing=sinf(9.47f*dt+k);
      P v=p+P{span*f,span*(-.41f*sinf(pi*u)+u*.39f*wing)};
      spot(v,.89f+1.21f*(1-u),j%3?opal:ice,a*.553f);
    }
    spot(p,2.36f,opal,a*(1+F[FILM]),2.114f);
 }
}
void flecks(){
 for(auto n:notes)if(n.p==FILM||n.p==CARBON||n.p==AFTER){
   float age=b-n.onset;
   if(age<0||age>3.741f)continue;
   int seed=int(733*n.onset);
   float x=169+662*hash1(seed+14);
   for(int k=0;k<23;k++){
     float u=hash1(seed+k),v=hash1(seed+k+177);
     float py=ground-age*(71+193*v)+age*age*44;
     float px=x+age*(u-.5f)*121+19*cosf(3*age+u*3);
     if(py>ground)continue;
     spot({px,py},1+2.72f*v,n.p==CARBON?ice:gold,s(3.741f,.71f,age)*(.61f+.27f*cosf(13*age+k)),.98f);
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
 coach.read(1376,774,4);cast.read(1152,1152,4);waterfront.read(1584,672);toy.read(704,396,4);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int i=1;i<argc;i++){
   cue(atoi(argv[i]));glass();tape();
   Actor a=pose(0),z=pose(1);
   act(a);act(z);exchange(a,z);swifts(a,z);flecks();finish();
 }
}
