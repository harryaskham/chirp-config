// Counterstep. The runner and its reflection don't agree about who is walking.
// Folded paper rig from Paper Tide, egret from Landings. Keep the notes in
// score units: 96 ticks and 10^6 subdivisions, with the crossing at zero.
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
}bay,organ,ivory;
enum Part{LINE,RUBBER,NEAR,FAR,TINE,TAPE,SPAN,STEP,PAPER,LIP,CHIPS,BEAM,ROOF,FLOOR,SHADOW,GLIDE,GROUND,SOLE,COAT,DUST,TREAD};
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
float ground,head,flick,stride,sail,stern,ear,legs,run,pace,walk;
float base,x0,Y0,z,angle;
bool song;
float distanceX,wd,ledge,water,mag,slow,nap,mirror,hop,phase,flight,dy,stepDelay,under,velocity;
int beat;
vector<Note> steps;
float skey(int j){return j*212.f;}
float keyRise(int j){return 13*sinf(.918f*j)+9*cosf(1.913f*j);}
float keyY(int j){
 float u=b-steps[j].onset;
 return water+mag*(21+keyRise(j)+16*s(0,.28,u)*s(3.76,.55,u)-57*s(-4,-.83,u)*s(4.2,1.97,u));
}
void action(int i){
 t=(i-510)/34.f;song=i<510;b=song?t*124/60:t*136/60;
 tap=song?drive(LINE,.113,.47):drive(ROOF,.132,.59);
 breath=song?drive(NEAR,.134,.596):drive(FLOOR,.173,.606);
 answer=song?drive(FAR,.151,.56):drive(SHADOW,.092,.75);
 tug=song?drive(RUBBER,.178,.67):drive(GLIDE,.14,.71);
 air=song?drive(TINE,.22,.647):drive(GROUND,.13,.842);
 sway=song?drive(TAPE,.195,.76):drive(TREAD,.066,.22);
 hush=song?drive(SPAN,.261,.63):0;
 heel=song?drive(STEP,.087,.411,.311f):drive(SOLE,.059,.454,.34f);
 paper=song?drive(PAPER,.064,.31):drive(COAT,.061,.375);
 lip=song?drive(LIP,.061,.348):paper;
 chips=song?drive(CHIPS,.051,.33):drive(DUST,.033,.361);
 flute=song?drive(BEAM,.167,.764):tug;
 crease=answer;hit=sand=tick=0;
 beat=0;
 while(beat+1<int(steps.size())&&b>=steps[beat+1].onset)beat++;
 float next=beat+1<int(steps.size())?steps[beat+1].onset:49.f;
 float u=sat((b-steps[beat].onset)/(next-steps[beat].onset));
 phase=s(.069f,.95f,u);
 hop=sinf(phase*pi);
 float after=beat+phase;
 float entry=s(-14.671f,-4.512f,t);
 float track=s(-7.71f,-3.17f,t);
 float approach=s(-3.72f,-1.1f,t);
 float crossing=s(-1.526f,.00992f,t);
 float lift=s(-7.732f,-.153f,t);
 float wide=s(.057f,6.74f,t);
 float near=s(10.477f,17.843f,t);
 mirror=s(.05f,5.42f,t);
 flight=s(13.918f,17.072f,t);
 slow=s(-11.98,-4.36,t);
 // Last paper snaps give way to a long head turn on the five Beam notes.
 mag=1.154f+.52f*entry-.386f*approach-.421f*crossing-.222f*wide+.35f*near;
 water=394-35*slow-52*wide+32*near;
 float xlead=-354-916*(1-entry)+89*track;
 float world=xlead+(0-xlead)*crossing+212*after;
 x0=475+106*entry-241*track+143*crossing-86*wide+88*near+35*sinf(t*.712f);
 distanceX=world-x0/mag;
 ledge=(-161.f-distanceX)*mag;
 wd=water-35*mag;
 float left=keyY(beat),right=keyY(min(beat+1,int(steps.size()-1)));
 float first=left+(right-left)*phase;
 ground=wd+(first-wd)*crossing;
 stride=9.3f*entry+track+crossing+after;
 pace=stride*pi;
 run=.95f*(1-s(-8.201f,-3.617f,t))+.97f*crossing*(1-crossing)*4+hop;
 sail=stern=ear=legs=1;
 walk=cosf(2*pace);
 float up=sin(pi*crossing);
 float settling=heel*2.1f;
 z=.736f*mag;
 base=ground+mag*(9+8*crossing)+settling;
 Y0=base-z*(25+run*(19-9*walk)+109*up+68*hop);
 head=-.154f-.202f*breath+.191f*tap-.12f*answer-.202f*flute-.171f*hush+.231f*track-.11f*crossing;
 flick=.229f*sinf(1.696f*t)+.282f*sway+.254f*lip-.48f*lift+.184f*hop;
 angle=.146f*run*sinf(2*pace)-.283f*up*cosf(pi*crossing)-.183f*hop*cosf(phase*pi)+.027f*tug;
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


void skyline(){
 float pan=118+.13f*(distanceX+1840);
 int edge=clamp(int(water+3),0,H);
 for(int j=0;j<edge;j++)for(int i=0;i<W;i++){
   float x=pan+i*.886f,y=411+(j-water)*.974f;
   C c=bay.get(x,y);
   c=c*(.793f+.211f*air)+gold*(s(131,209,c.r)*(.114f+answer*.343f));
   pic[j*W+i]=c;
 }
}
void bridge(int layer){
 float q=layer?.337f:.659f;
 float r=layer?.42f:.819f;
 float sc=q*(.71f+.29f*mag);
 float period=sc*803;
 float x=fmodf(239-distanceX*r,period);
 float base=water+(layer?-11:2);
 float a=s(-14.3,-5.34,t);
 if(layer)x+=178;
 for(float mid=x-2*period;mid<W+period;mid+=period){
    float left=mid-472*sc,top=base-929*sc;
    if(mid< -446*sc||left>=W)continue;
    for(int j=max(0,int(top));j<min(H,int(base));j++)for(int i=max(0,int(left));i<min(W,int(mid+472*sc));i++){
       float u=(i-left)/sc,v=(j-top)/sc;
       float alpha;
       C c=organ.get(u,v,&alpha);
       if(alpha<.01)continue;
       float rose=s(76,36,hypotf(u-472,v-285));
       float foot=s(807,848,v)*s(917,862,v);
       float p=s(82,189,c.r);
       c=c*(.733f+.127f*air+.165f*breath);
       c=c+sun*(p*(rose*(flute+tap)+foot*(.441f+heel)+.12f*chips));
       if(layer)c=mix(c,C{27,43,77},.48f);
       auto& pixel=pic[j*W+i];
       pixel=mix(pixel,c,alpha*(layer?.87f:.994f));
    }
    if(!layer){
       float flash=song?flute:tap;
       disk(mid,top+285*sc,sc*42,opal,.07f+flash*.514f,2.41f);
       disk(mid,base-114*sc,sc*21,sun,.118f+.25f*heel,3.1f);
       for(int j=-4;j<=4;j++){
          float tx=mid+j*13.26f*sc,ty=base-sc*(131+18*abs(j)+191*(.64f+.271f*cosf(.6f*j)));
          disk(tx,ty,3.93f*sc,ice,.061f+.533f*(a*sway+.6f*breath),2.5f);
       }
    }
 }
}
void harbour(){
 skyline();bridge(1);bridge(0);
 int line=int(water);
 for(int j=line;j<H;j++)for(int i=0;i<W;i++){
    float y=j-water;
    float wave=sinf(.081f*i+.117f*y+1.626f*t)+.571f*sinf(.091f*i+.473f*y-t*1.26f);
    float q=hypotf(i-x0,3.663f*y);
    float swell=2.47f*sinf(.139f*q-7.34f*t)*s(331,21,q);
    int j1=clamp(int(water-1-y*.856f+(swell+wave*4)*s(0,73,y)),0,line-1);
    int i1=clamp(int(i+(.061f*y+1.44f)*wave+swell),0,W-1);
    C c=pic[j1*W+i1];
    float hot=s(107,213,c.r);
    pic[j*W+i]=mix(C{5,17,36},c,.591f-.23f*y/266)+opal*(hot*(.131f+.061f*wave));
 }
 // The double yellow stops abruptly at the flood edge.
 if(ledge>0){
    for(int j=max(0,int(wd));j<H;j++)for(int i=0;i<min(W,int(ledge+27*mag));i++){
       float u=i/mag+distanceX,v=(j-wd)/mag;
       float d=hash1(floorf(u*1.168f)+71*floorf(v*1.19f));
       float toe=min(1.f,v/89);
       float slant=ledge+27*toe*mag;
       if(i>slant)continue;
       float shine=.61f+.266f*sinf(.0314f*u+v*.047f)+.137f*cosf(.084f*u+v*.051f);
       float residue=lor((remainderf(u+3*sinf(v*.27f),327))/14);
       float seam=lor((v-72)/1.9f);
       C color=C{25,29,51}*(.69f+.572f*d)+blue*(.316f+.17f*sinf(.09f*u+.027f*v));
       color=color+opal*(.263f*shine*residue)+ice*(.132f*seam);
       if(v<68)color=color+opal*(s(.941f,1.0f,d)*.126f);
       float mark=min(fabsf(v-31),fabsf(v-54));
       color=mix(color,C{205,141,55}*(.731f+.24f*d),s(8,5,mark+.536f*sinf(u*.532f))*s(-.14f,.241f,d+.071f*sinf(.14f*u)));
       if(v>76){
          float line=fabsf(remainderf(u+6,143));
          float bolt=hypotf(line-9,v-91);
          float relief=lor((line-3)/1.4f);
          float rust=s(14,4,line)*s(76,98,v);
          color=C{24,34,49}*(.667f+.482f*d)*s(0,3,line);
          color=color+blue*(relief*.339f+.227f*lor((v-85)/1.26f))+gold*(rust*.114f);
          if(v<83)color=color+blue*.33f;
          if(bolt<6)color=mix(C{7,15,26},C{164,139,106},lor((bolt-3)*1.14f)*(.5f+.38f*cosf(v*.426f)));
          if(v>109){
             float row=floorf((v-110)/24),tile=abs(remainderf(u+row*39,73));
             float yv=abs(remainderf(v-110,24));
             float mortar=s(1,2.69,min(yv,tile));
             color=mix(C{7,12,24},C{45,33,41}*(.527f+.214f*d+.198f*cosf(floorf((u+row*39)/73)+row*.67f)),mortar);
             color=color+ice*(.079f*lor((yv-2)*1.24f));
          }
       }
       if(slant-i<9*mag)color=color*.51f;
       float waterline=s(127,163,v+3*sinf(.27f*u)+1.386f*cosf(.38f*v+.19f*u+t));
       color=mix(color,pic[j*W+i]*.679f,waterline);
       float shadow=lor((v-11)/5.2f)*s(134,88,fabsf(i-x0)/mag);
       color=color*(1-.64f*shadow);
       pic[j*W+i]=color;
    }
 }
}
void boards(){
 for(int j=0;j<int(steps.size());j++){
    float x=(skey(j)-distanceX)*mag;
    if(x< -130*mag||x>W+130*mag)continue;
    float y=keyY(j);
    float dt=b-steps[j].onset;
    float a=s(-6.66,-1.627,dt)*s(7.97,2.53,dt);
    float fall=s(.07f,1.937f,dt);
    float s1=mag*.371f;
    for(int v=max(0,int(y-4));v<min(H,int(y+122*mag));v++)
    for(int u=max(0,int(x-113*mag));u<min(W,int(x+113*mag));u++){
       float px=(u-x)/s1+296;
       float py=(v-y)/s1+72;
       if(px<=0||px>=591||py<0||py>=332)continue;
       float alpha;C c=ivory.get(px,py,&alpha);
       float halo=s(89,174,c.r);
       c=c*(.675f+.13f*breath+.182f*heel+.153f*fall)+sun*(halo*(.07f+.241f*answer));
       pic[v*W+u]=mix(pic[v*W+u],c,a*alpha*s(76,29,(v-water)/mag));
    }
    disk(x,y+18*mag,14*mag,opal,a*(.107f+.226f*heel),2.24f);
    float age=dt*.44117647f;
    if(age<0||age>2.842f)continue;
    for(int k=0;k<451;k++){
       float u=2*pi*k/450;
       float r=mag*(39+152*age);
       disk(x+r*cosf(u),water+(.144f*r)*sinf(u)+20*mag,1.291f,ice,s(2.82,.36,age)*(.123f+.08f*sinf(u*8-t)));
    }
 }
}

void underbird(){
 if(mirror<.01f)return;
 float m=mag*1.395f;
 auto leg=[&](float a,float v,float c,float h,float r,C col){
    float dx=c-a,dy=h-v;
    int len=int(hypotf(dx,dy)*m)+1;
    col=col*.821f+ice*(.054f+.137f*answer);
    for(int i=0;i<len;i++){
      float u=float(i)/len;
      float y=water+12-(v+dy*u)*m;
      float x=x0+(a+dx*u)*m+2.87f*sinf(y*.167f+2.187f*t)+1.21f*sin(.521f*y+.783f*t);
      float w=r*m;
      for(int j=max(0,int(y-w-1));j<min(H,int(y+w+2));j++)
      for(int k=max(0,int(x-w-1));k<min(W,int(x+w+2));k++){
         float f=s(w+.76f,w-.72f,hypotf(k-x,j-y));
         auto& p=pic[j*W+k];
         p=mix(p,col,mirror*f*(.511f+.191f*sinf(j*.311f+t*.92f)));
      }
    }
 };
 int pass=0;
 C dark={92,139,156};
 float u=phase,x=-14,z=-64-6*hop;
 for(int k=0;k<2;k++){
    float wave=cosf(phase*pi)*((beat+k)%2?1:-1);
    float tip=x+wave*33;
    float y=-16*hop*float((beat+k)%2);
    float knee=x+12*wave-7;
    leg(x,z,knee,-33,2.1f,C{156,115,72});
    leg(knee,-33,tip,y,1.47f,C{172,133,64});
    leg(tip-2,y,tip+16,y,1.311f,C{176,153,103});
 }
   for(int i=-42;i<27;i++){
      float h=i/42.f;
      float q=13.7f*sqrtf(sat(1-sq((i+5)/33.f)))*(1+.34*h);
      float v=z+h*h*8-4-h*6;
      leg(x+i,v-q,x+i,v+q,1,dark);
      if(!pass&&i>-31)leg(x+i,v-q,x+i+1,v-q,.671,C{141,124,83});
   }
   for(int i=0;i<9;i++)leg(x+6,z-12+i*1.01f,x-45+i*1.1,z+8+i*.61,1.42,C{17.f+i*2,33.f+i*4,48.f+i*6});
   float neck=x+23,tip=z-17,tx=x+38+7*hop,ty=z-53+5*sinf(u*3.14159f);
   leg(x+16,z-6,neck,tip,7.22,dark);
   for(int i=1;i<=20;i++){
      float a=i*.05f,v=a*a*(3-2*a);
      float hx=x+23+v*(tx-x-23)-6.5f*sinf(a*4.8f);
      float hy=z-17+a*(ty-z+17);
      leg(neck,tip,hx,hy,6.72f-3.11f*a,dark);
      if(!pass)leg(neck+5-a*2,tip,hx+5-a*2,hy,.55f,C{159,135,99});
      neck=hx;tip=hy;
   }
   leg(tx,ty-2,tx+11,ty-4,5.63,C{191,184,146});
   leg(tx+4,ty-6,tx-17,ty-4,1.23,C{12,24,41});
   leg(tx+8,ty-5,tx-17,ty-1,1.23,C{16,25,32});
   for(int i=0;i<13;i++){
     float q=hash1(i+.27f);
     leg(x+12-i*1.49,z-13+q*4,x-18-i*1.37,z+4+i*.47,.582f,C{57,89,112});
   }
   leg(tx+12,ty-4,tx+27,ty-2,1.97,C{163,94,35});
   leg(tx+12,ty-4,tx+40,ty,.87,C{232,164,81});

 disk(x0+(tx+10)*m,water+12-(ty-5)*m,1.44f*m,sun,1.076f*mirror,3.68f);
}
// A line of light follows the five last flute notes out into space.
void threads(){
 if(song&&b<-16)return;
 int n=0;
 for(auto q:notes)if(q.p==BEAM){
    float dt=t-q.onset*(60.f/124);
    float x=ledge+(54+71*n)*mag;
    float y=wd-mag*(29+8*n+31*sinf(.67f*t+n*.746f));
    float life=s(0,.181,dt)*s(2.16f,.023f,t);
    if(life>0){
       for(int j=0;j<181;j++){
          float u=j/180.f;
          float flicker=.43f+.293f*sinf(7.11f*t+u*3.78f);
          disk(x-mag*71*u,y+(29*u+8*sinf(pi*u))*mag,mag*.832f,opal,life*flicker*.34f);
       }
       disk(x,y,mag*2.44f,opal,life*(.721f+.314f*flute),3.76f);
       disk(x,water+(water-y)*.68f,mag*2.017f,gold,life*.381f,3.01f);
    }
    n++;
 }
}
void focus(){
 model();
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    int k=j*W+i;
    if(j>ground){
       float w=.62f*sinf(.077f*i+.371f*j+t)+.66f*cosf(j*.871f+2.56f*t);
       float d=j-ground;
       int v=clamp(int(ground-1.21f*d+3.11f*w),0,H-1);
       int u=clamp(int(i+(3.11f+.073f*d)*w),0,W-1);
       float a=opacity[v*W+u]*s(186,2,d)*(.431f+.125f*w)*(1-mirror);
       pic[k]=mix(pic[k],dye[v*W+u]*C{.88f,.78f,.72f},a);
    }
    pic[k]=mix(pic[k],dye[k],opacity[k]);
 }
 P q=screen({41,-92+7*run*sinf(2*pace)});
 disk(q.x,q.y,z*8.4f,sun,.174f+.29f*tap+.27f*flute,3.74f);
 for(int i=0;i<369;i++){
    float u=hash1(i*1.77f),v=hash1(i+.591f);
    float x=542+remainderf(u*1117-distanceX*(.381f+.173f*v),1154);
    float y=586-fmodf(736*v+(t+15)*(16*u+8),641);
    float alpha=(.076f+.276f*paper+.138f*chips+.26f*hush)*(.68f+.45f*sinf(i*.684f+t));
    disk(x,y,.52f+1.47f*u,u>.4f?opal:ice,alpha,2.31f);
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



 bay.read(1584,672);organ.read(944,944,4);ivory.read(592,333,4);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5){
   notes.push_back(n);
   if(n.p==SOLE)steps.push_back(n);
 }
 // Withholding the thumps removes their impulse, not the bridge itself.
 if(steps.empty()){
    for(float u:{.0225f,4.0225f,8.0225f,12.0225f,16.0225f,20.0225f,24.0225f,28.0225f,32.0225f,33.5625f,36.0225f,38.5425f,40.0225f,44.0225f,45.5625f})steps.push_back({SOLE,u,.41f,0,0});
 }
 for(int i=1;i<argc;i++){
    action(atoi(argv[i]));harbour();boards();underbird();threads();focus();finish();
 }
}
