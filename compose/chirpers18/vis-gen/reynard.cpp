// The Fold · a paper boat and a fox are the same wet sheet.
// World units are millimetres on the road; the two clocks meet on B flat.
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
}street,leaf;
enum Part{POST,KITE,FAR,ROPE,BANK,REED,FOOT,STONE,CHAIN,LINE,RUBBER,NEAR,REPLY,TINE,TAPE,STEP,PAPER,LIP,CHIPS,SAND,ARC,CREASE};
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



float tap,breath,answer,tug,air,sway,hush,hit,tick,heel,paper,lip,chips,sand,flute,crease;
float scroll,bend,ground,head,flick,stride,sail,stern,ear,legs,run,skate,pace,walk,yaw,travel,clockhand;
float base,x0,Y0,z,stretch,angle,waterlevel;
bool song;
int f;
void clockwork(int i){
 f=i;t=(i-465)/31.f;song=i<465;b=song?t*2.2f:t*124/60;
 tap=song?drive(POST,.14,.713):drive(LINE,.093,.39);
 breath=song?drive(KITE,.151,.627):drive(NEAR,.094,.571);
 answer=song?drive(FAR,.107,.73):drive(REPLY,.104,.671);
 tug=song?drive(ROPE,.132,.71):drive(RUBBER,.11,.919);
 air=song?drive(BANK,.31,.97):drive(TINE,.137,.58);
 sway=song?drive(REED,.12,.38):drive(TAPE,.197,.61);
 hush=song?drive(FOOT,.103,.93):0;
 hit=song?drive(STONE,.052,.48):0;
 tick=song?drive(CHAIN,.052,.37):0;
 heel=song?0:drive(STEP,.042,.452,.316);
 paper=song?0:drive(PAPER,.039,.357);
 lip=song?0:drive(LIP,.039,.48);
 chips=song?0:drive(CHIPS,.03,.291);
 sand=song?0:drive(SAND,.059,.45);
 flute=song?0:drive(ARC,.096,.58);
 crease=song?0:drive(CREASE,.117,.51);
 // A separate fold on each entry: keel, stern, ears, legs, then the first stride.
 float a=song?-33:b;
 bend=s(4.844f,8.11f,a);
 sail=s(11.020833f,12.124f,a);
 stern=s(11.04f,16.02f,a);
 ear=s(12.84f,16.821f,a);
 legs=s(16.82f,19.02f,a);
 run=s(19.02f,21.0f,a);
 float buoy=s(-15,-3.164f,t);
 float meet=s(-2.711f,-.4829f,t);
 float look=s(-.091f,3.145f,t);
 float reach=s(3.514f,5.324f,t);
 float low=s(10.627f,17.526f,t);
 stride=0;float previous=19.02f;
 if(!song)for(auto n:notes)if(n.p==STEP&&n.onset>19.02f){
    stride+=sat((b-previous)/(n.onset-previous));
    previous=n.onset;
 }
 if(a>previous)stride+=(a-previous)*.548f;
 pace=stride*pi;
 walk=cosf(2*pace);
 travel=stride*119.1f;
 float leap=s(42.852,44.715,a)*s(47.672f,44.714f,a);
 scroll=77+buoy*359+look*173+travel*.733f;
 x0=318+194*buoy-64*look+36*reach-61*low+run*(travel*.244f-45+39*cosf(.144f*t)) +76*leap;
 base=392+33*look-21*reach-34*low;
 float pad=s(-1.22f,-.484f,t)*s(.092f,1.15f,t);
 ground=base+3.411f*hush+3.873f*tug+2*heel+3.991f*sinf(t*1.376f);
 waterlevel=ground+6;
 z=1.074f+.861f*buoy-.809f*look+.493f*reach-.401f*legs-.287f*low+.122f*leap;
 Y0=ground-z*(24*legs+(1-legs)*(4*sinf(t*1.681f)+6*tap)+run*(13-11*walk)+56*leap);
 yaw=.037f*sinf(t*1.837f)+.055f*hit-.036f*tick+.067f*meet*(1-look)+.041f*pad;
 angle=yaw*(1-legs)+run*(.071f*sinf(2*pace)-.153f*leap);
 head=.063f*sinf(t*.98f)+.121f*tap-.159f*breath-.089f*answer-.214f*flute;
 flick=(.163f*sinf(t*2.13f)-.19f*lip+.284f*crease+.161f*sway)*stern;
}
struct P{
 float x,y;
 P operator+(P q)const{return {x+q.x,y+q.y};}
 P operator-(P q)const{return {x-q.x,y-q.y};}
 P operator*(float a)const{return {x*a,y*a};}
};
P tween(P a,P b,float u){return a+(b-a)*u;}
P spin(P a,float w){return {a.x*cosf(w)-a.y*sinf(w),a.x*sinf(w)+a.y*cosf(w)};}
P screen(P p){return P{x0,Y0}+spin(p,angle)*z;}
C dye[N];float opacity[N];
const C paperwhite{241,216,169},flax{194,138,75},vermilion{227,69,22},red{128,30,19},umber{69,24,23},black{23,17,25};
float cross(P a,P b){return a.x*b.y-a.y*b.x;}
void facet(P p,P q,P r,C color,float hot=0){
 P a=screen(p),b=screen(q),c=screen(r),d=b-a,e=c-a;
 float area=cross(d,e);if(fabsf(area)<.41f)return;
 float lum=.881f+.129f*(e.x+d.y)/(1+hypotf(e.x+d.y,d.x+e.y));
 float h=sqrtf(fabsf(area));
 float printing=s(12,45,h)*s(114,199,color.r)*s(124,183,color.g);
 float faceHue=.516f;
 float sn=sinf(.73f*faceHue),cs=cosf(.73f*faceHue);
 float dx=fabsf(area)/max(1.f,hypotf(e.x,e.y));
 float dy=fabsf(area)/max(1.f,hypotf(d.x,d.y));
 float dz=fabsf(area)/max(1.f,hypotf(d.x-e.x,d.y-e.y));
 int i0=max(0,int(min({a.x,b.x,c.x})-1)),i1=min(W,int(max({a.x,b.x,c.x})+2));
 int j0=max(0,int(min({a.y,b.y,c.y})-1)),j1=min(H,int(max({a.y,b.y,c.y})+2));
 for(int j=j0;j<j1;j++)for(int i=i0;i<i1;i++){
    P dif=P{float(i),float(j)}-a;
    float u=cross(dif,e)/area,v=cross(d,dif)/area,w=1-u-v;
    float edge=min({u*dx,v*dy,w*dz});
    if(edge<-.69f)continue;
    int k=j*W+i;
    float alpha=s(-.69f,.523f,edge);
    float stain=sin(39*u+6*v+t*.042f)*cosf(32*v+7*w);
    float grain=hash1(floorf(u*h)*37+floorf(v*h)*.466f);
    float streak=s(.2f,.732f,sinf(u*512+19*v)*sinf(v*34));
    float crease=s(1.63f,.04f,edge);
    C tone=color*((lum+.226f*w+.108f*v+.038f*stain+.132f*(grain-.65f)+.026f*streak-.183f*crease)*(.753f+.107f*air+.154f*breath));
    float halo=lor((i-x0+32*z)/(64*z))*lor((j-Y0+49*z)/(41*z));
    tone=tone+sun*(halo*(.087f+.095f*tap)+hot)+opal*(.168f*crease*(.38f+.61f*sway));
    if(printing>0&&hot==0){
       // A washed-out network of routes on the original paper, folded with the sheet.
       float x=(u*cs+v*sn)*h/z,y=(v*cs-u*sn)*h/z;
       float local=x+clamp(y,-13.f,12.f);
       float channel=remainderf(local-11,54);
       float train=remainderf(y+clamp(x-17,0.f,19.f),37);
       float dot=hypotf(channel,remainderf(y-4,17));
       float ruled=min(fabsf(remainderf(x,5)),fabsf(remainderf(y,5)));
       tone=mix(tone,blue,printing*.117f*s(.37,0,ruled));
       tone=mix(tone,C{4,59,61},printing*(.49f*s(1.114,.223,fabsf(channel))+.19f*s(2.7,2.1,dot)));
       tone=mix(tone,red,printing*.48f*s(1.01,.27,fabsf(train)));
       tone=mix(tone,paperwhite,printing*.871f*s(1.336,.718,dot));
    }
    dye[k]=mix(dye[k],tone,alpha);
    opacity[k]=max(opacity[k],alpha);
 }
}
void pleat(P p,P q,P r,P end,C one,C two){
 facet(p,q,r,one);facet(p,r,end,two);
}
void model(){
 fill(opacity,opacity+N,0.f);fill(dye,dye+N,C{});
 float spring=run*sinf(2*pace);
 float earTilt=.089f*lip+.141f*crease+.051f*flute;
 float crouch=35*legs;
 P rear={-62,-34-crouch-6*spring},shoulder={57,-42-crouch+7*spring};
 P belly={9,-8-crouch+4*spring};
 P back={-11,-62-crouch+11*run*walk};
 P tail=tween(P{-141,-49},rear+P{-80,-21},stern);
 P high=tween(P{-68,-38},tail+spin({-36,-34},flick),stern);
 P bottom=tween(P{-92,-17},tail+spin({-26,21},flick),stern);
 P tip=tween(P{-141,-49},tail+spin({-119,-47-18*spring},flick),stern);
 P mark=tween(high,tip,.476f);
 P low=tween(bottom,tip,.461f);
 P seam=tween(high,bottom,.584f);
 if(stern>0){
   P root=rear+P{16,-4},mid=tween(seam,tip,.39f);
   pleat(root,high,seam,bottom,vermilion,red);
   facet(high,mark,seam,vermilion*1.18f);facet(bottom,seam,low,red*.841f);
   facet(seam,mark,mid,vermilion);facet(seam,mid,low,red);
   facet(tip,mid,mark,paperwhite);facet(tip,low,mid,flax);
 }
 // The feet fold down out of the four corners of the hull. The two
 // pairs extend in counterphase with asymmetric hock and wrist bends.
 auto paw=[&](bool front,bool near){
    P hip=front?shoulder:rear;
    float u=pace+(front?0:pi)+(near?0:pi);
    float a=cosf(u)*run,h=max(0.f,sinf(u))*run;
    float dy=(base-Y0)/z;
    float length=48*a+(front?9:-12);
    float y=dy-28*h-(near?0:5);
    y=min(32.f,y);
    P toe=tween({hip.x,0},P{hip.x+length,y},legs);
    P joint=tween(hip,toe,.519f)+P{(front?-13:27)*legs,5};
    P shin=tween(joint,toe,.492f)+P{(front?5:-18)*legs,-2};
    float tint=near?1:.534f;
    P one=hip+P{-19,-2},two=hip+P{19,-7};
    P wrist=joint+P{8,-2},ankle=shin+P{6,1};
    pleat(one,two,wrist,joint-P{11,0},vermilion*tint,red*tint);
    pleat(joint-P{11,0},wrist,ankle,shin-P{7,0},red*tint,umber*tint);
    pleat(shin-P{7,0},ankle,toe+P{4,0},toe-P{5,0},umber*tint,black);
    facet(toe-P{4,7},toe+P{15,1},toe-P{6,0},black);
 };
 if(legs>0){paw(true,false);paw(false,false);}
 P nose=tween({143,-49},shoulder+spin({121,-23},head),sail);
 P crown=tween({1,-118},shoulder+spin({43,-86},head),sail);
 P brow=tween({30,-78},shoulder+spin({76,-62},head),sail);
 P cheek=tween({66,-31},shoulder+spin({42,-11},head),sail);
 P brow2=tween({25,-82},shoulder+spin({26,-68},head),sail);
 P nape=tween({-12,-50},shoulder+spin({-13,-44},head),sail);
 P sternum=tween({67,-16},shoulder+P{37,27},sail);
 P keel=tween({-79,1},rear+P{-15,25},stern);
 P rearTip=tween({-143,-49},rear+P{-24,-16},stern);
 P bow=tween({82,1},shoulder+P{1,26},sail);
 P ridge=tween({2,-39},back,sail);
 // The inside is rust-coloured; the pale outside comes back at the cheeks and tail.
 P mid=tween({-5,-69},belly,sail);
 C orange=mix(paperwhite,vermilion,sail),warm=mix(flax,red,stern);
 facet(rearTip,mid,keel,red);
 facet(mid,nose,bow,red);
 facet(keel,bow,mid,flax);
 facet(rearTip,crown,nape,flax);
 if(ear>0){
   P farEar=tween(brow,crown+spin(P{16,-32},-.209f+earTilt),ear);
   facet(nape,farEar,brow,red);
   facet(crown,farEar,brow,umber);
 }
 facet(nape,crown,brow,orange);
 facet(nape,brow,cheek,flax);
 facet(cheek,brow,nose,orange);
 facet(cheek,nose,sternum,paperwhite);
 facet(shoulder,cheek,sternum,flax);
 facet(nape,shoulder,cheek,mix(umber,red,sail));
 if(ear>0){
   P root=tween(nape,brow2,.271f);
   P top=tween(root,root+spin({-14,-59},earTilt-.19f),ear);
   facet(root,top,brow2,vermilion);facet(root,top,nape,red);
   facet(tween(root,brow2,.218f),tween(root,top,.842f),tween(root,brow2,.812f),umber);
 }
 facet(ridge,shoulder,nape,orange);
 facet(rearTip,ridge,nape,warm);
 facet(rearTip,belly,ridge,orange);
 facet(ridge,belly,shoulder,vermilion);
 facet(belly,sternum,shoulder,paperwhite);
 facet(belly,bow,sternum,flax);
 facet(keel,bow,belly,warm);
 if(legs>0){paw(false,true);paw(true,true);}
 P prow=tween(nose,shoulder,stern);
 P port=tween({-7,-33},belly,sail);
 facet(rearTip,keel,port,orange);
 facet(port,keel,tween(bow,belly,sail),mix(flax,red,sail));
 facet(port,bow,prow,mix(paperwhite,orange,sail));
 if(sail<1){
    // The dark red reverse is seen in the open hull.
    P left=tween(rearTip,port,sail),right=tween(nose,port,sail);
    P rim=tween({0,-32},port,sail);
    facet(left,tween({-2,-74},port,sail),rim,umber);
    facet(right,tween({-2,-74},port,sail),rim,red);
    P peak=tween({0,-117},brow2,sail);
    facet(tween({-79,-39},port,sail),peak,port,paperwhite);
    facet(peak,port,tween({72,-39},port,sail),flax);
    facet(left,tween(keel,port,sail),rim,paperwhite*.844f);
    facet(right,tween(bow,port,sail),rim,flax*.824f);
 }
 if(ear>.03f){
    P eye=tween(brow,cheek,.447f)+P{3,-1};
    facet(eye+P{-8,-5}*ear,eye+P{6,0}*ear,eye+P{-2,4}*ear,black);
    facet(eye+P{-2,-2}*ear,eye+P{0,-1}*ear,eye+P{-1,1}*ear,opal,.842f);
    facet(nose,tween(nose,brow,.193f*ear),tween(nose,cheek,.121f*ear),black);
    for(int k=0;k<3;k++){
       P a=tween(nose,cheek,.404f)+P{0,3.f*k};
       facet(a,a+P{0,1.1f},a+P{-33.f,4.f*k-1.f},umber);
    }
 }
 // One lit window creased into the prow becomes the life in the fox's chest.
 P heart=tween({32,-21},shoulder-P{16,15},legs);
 float w=9-2*legs;
 P frame=heart-P{w+2,w+2};
 pleat(frame,frame+P{w*2+3,0},frame+P{2*w+3,2*w+3},frame+P{0,2*w+3},umber,red);
 for(int i=0;i<2;i++)for(int j=0;j<2;j++){
    P p=heart+P{(i-1)*w,(j-1)*w};
    facet(p,p+P{w-1,0},p+P{0,w-1},paperwhite,.763f);
    facet(p+P{w-1,0},p+P{w-1,w-1},p+P{0,w-1},opal,.733f);
 }
}
void avenue(){
 float reveal=s(-.118f,2.769f,t);
 float lens=.411f-.146f*s(-14.88f,-3.84f,t)+.487f*reveal-.226f*s(3.845f,6.021f,t)+.374f*s(7.878f,13.026f,t);
 float verge=-51+316*reveal-117*s(4,6,t)+206*s(9.97f,17.23f,t);
 float offsetX=48+.431f*(scroll-travel*.733f)+.1431f*travel;
 float shoulder=abs(sinf(.613f*t))*.17f;
 for(int y=0;y<H;y++){
    float v=445+(y-verge)*lens*(.642f+.402f*s(7.841f,16.66f,t));
    float wet=s(449,474,v);
    float puddle=sin(y*.256f+2.46f*t)+.445f*sinf(.741f*y+3.639f*t);
    for(int x=0;x<W;x++){
       float u=offsetX+x*lens;
       float a=.083f*x+.531f*y+1.21f*t;
       float w=sinf(a)+.613f*sinf(1.627f*a+.043f*y);
       float dist=hypotf(x-x0,3.417f*(y-ground));
       float ripple=wet*(1.093f+1.36f*tug+1.3f*hit)*s(389,73,dist)*sinf(dist*.162f-7*t);
       float bend=wet*(.321f+.246f*breath+.266f*air);
       u+=bend*(2.37f*w+1.933f*puddle)+ripple*2;
       u=clamp(u,1.f,1582.f);
       float yy=v+wet*(.843f*w+1.08f*puddle)+ripple*1.24f;
       C m=street.get(u,yy);
       float hot=s(114,221,m.r);
       m=m*(.735f+.164f*air+.053f*shoulder)+sun*(hot*(.08f+.31f*answer+.123f*breath));
       m=m+blue*(wet*(.178f+.137f*sway));
       // Two raised lines of worn paint resolve out of reflected light.
       for(int j=0;j<2;j++){
          float yp=ground+31+j*28+(x-512)*.034f-s(-1,6,t)*13;
          float h=y-yp+1.06f*w;
          if(fabsf(h)>16||reveal<=0)continue;
          float grain=hash1(floorf(x+scroll)*.173f+floorf(h/2)*51);
          float silt=s(11,7.8f,fabsf(h)+3*grain)*s(.038f,.211f,grain);
          C ochre=mix(C{157,91,23},opal,.264f+.27f*grain+.167f*heel)+sun*(.19f*hot);
          m=mix(m,ochre,reveal*silt*(.64f+.128f*grain));
       }
       float shade=s(1,.0f,sq((x-x0)/(191*z))+sq((y-ground)/(26*z)));
       pic[y*W+x]=m*(1-.551f*shade);
    }
 }
}
void put(){
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    int n=j*W+i;
    if(j>ground){
       float w=.62f*sinf(.077f*i+.371f*j+t)+.66f*cosf(j*.871f+2.56f*t);
       float d=j-ground;
       int v=clamp(int(ground-1.251f*d+3.11f*w),0,H-1);
       int u=clamp(int(i+(3.11f+.073f*d)*w),0,W-1);
       float a=opacity[v*W+u]*s(197,21,d)*(.479f+.111f*w);
       pic[n]=mix(pic[n],dye[v*W+u]*C{.88f,.78f,.72f},a);
    }
    pic[n]=mix(pic[n],dye[n],opacity[n]);
 }
 P q=screen(tween({32,-21},{41,-57-35*legs+7*run*sinf(2*pace)},legs));
 disk(q.x,q.y,z*8.4f,sun,.133f+.127f*tap+.17f*flute,2.71f);
}
void leaves(float x,float y,float z,float angle,bool front){
 float extent=z*407;
 if(x-extent>W||x+extent<0)return;
 float co=cosf(angle)/z,si=sinf(angle)/z;
 for(int j=max(0,int(y-extent));j<min(H,int(y+extent));j++)
 for(int i=max(0,int(x-extent));i<min(W,int(x+extent));i++){
    float u=(i-x)*co+(j-y)*si+360;
    float v=(j-y)*co-(i-x)*si+202;
    if(u<0||u>718||v<0||v>403)continue;
    float a;
    C c=leaf.get(u,v,&a);
    auto& p=pic[j*W+i];
    float shine=s(133,247,c.b);
    c=c*C{.847,.766,.718}+ice*(shine*.24f);
    if(front)c=c*night;
    p=mix(p,c,a);
 }
}
void rings(){
 for(auto n:notes){
    if(song?n.p!=STONE&&n.p!=REED&&n.p!=FOOT:n.p!=STEP&&n.p!=CHIPS&&n.p!=PAPER)continue;
    float d=(b-n.onset)*(song?60/132.f:60/124.f);
    if(d<=0||d>1.12f)continue;
    float strength=n.vel*s(1.11f,.126f,d);
    float x=x0+z*(n.p==STEP?76*cosf(3.29f*n.onset):327*(hash1(n.onset)-.41f))-d*(36+run*132);
    float y=ground+(hash1(n.onset*1.41f)-.31f)*36;
    for(int i=0;i<221;i++){
      float a=2*pi*i/220;
      float r=23+117*d;
      disk(x+r*cosf(a),y+.127f*r*sinf(a),1.216f,ice,strength*(.273f+.17f*sinf(8*a+1.43f*t)));
    }
    if(song)continue;
    for(int j=0;j<37;j++){
       float dx=d*277*(hash1(j+.47f)-.521f);
       float dy=541*d*d-(117+244*hash1(j*.733f))*d;
       if(dy<0)disk(x+dx,y+dy,1.414f*(.57f+hash1(j)),j%3?ice:gold,strength*(.521f+chips+heel),1.74f);
    }
 }
}
void rain(){
 for(int i=0;i<429;i++){
    float h=hash1(i*7.993f);
    float a=hash1(i*81.4136f);
    float y=fmodf(a*781+(t+15)*(206+443*h),651)-40;
    float x=1071-fmodf(1119*h+(t+15)*53+scroll*.714f,1142);
    for(int j=0;j<7;j++){
       float r=j*h;
       disk(x+.246f*r,y-r,.484f+h*.561f,ice,(.043f+.17f*h+.117f*sand+.063f*paper)*s(6.91,0,j));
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


 street.read(1584,672);leaf.read(720,405,4);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){
    clockwork(atoi(argv[i]));
    avenue();rings();
    leaves(724-.741f*scroll,ground+8, .296f*z,.159f+.12f*sinf(t*.73f),false);
    leaves(1344-scroll,ground-84,.197f,-.4f,false);
    leaves(1694-scroll,ground-65,.268f,.27f,false);
    model();put();rain();
    // Two out-of-focus rain-soaked stalks whip by as the curb widens.
    for(int n=0;n<2;n++){
       float stem=1012+(n?946:0)-travel*1.93f;
       if(stem<-320||stem>1222||run<.82f)continue;
       for(int y=288;y<H;y++){
          float line=stem+112*sinf(.006f*(y-371)+n);
          for(int x=max(0,int(line-33));x<min(W,int(line+33));x++){
             float a=s(31,0,fabsf(x-line))*s(311,477,y);
             pic[y*W+x]=mix(pic[y*W+x],C{21,14,37}+gold*(.224f*s(11,0,fabsf(x-line-9))),.62f*a);
          }
       }
    }
    leaves(306-1.27f*scroll,524,.817f,-.29f,true);
    leaves(1736-1.27f*scroll,532,.668f,.232f,true);
    finish();
 }
}
