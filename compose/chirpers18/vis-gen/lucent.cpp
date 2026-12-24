// The Lamplighter: the tick leaves the chain. Beats [144,216), 132 BPM.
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
}cabinet,cog,mist,moon;
enum Part {POST,PAWL,KITE,FAR,ROPE,BANK,REED,WAKE,FOOT,SWEEP,STONE,LEATHER,SLEEVE,CHAIN};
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



float tooth,ratchet,plink,echo,thread,air,reed,wave,bass,rush,chip,boot,snap,chain,catchup,indexing,flutter;
float mx,my,span,bank,fold,X,Y,mag,bearing,nightfall,sequence;
bool canal;
void clockwork(int f){
 b=f/15.f;t=f/33.f;canal=f>=720;
 tooth=drive(POST,.12,.5);
 ratchet=drive(PAWL,.08,.17,.167f);
 plink=drive(KITE,.13,.7);
 echo=drive(FAR,.091,.37);
 thread=drive(ROPE,.19,.633);
 air=drive(BANK,.296,.821);
 reed=drive(REED,.094,.335);
 wave=drive(WAKE,.196,.622);
 bass=drive(FOOT,.087,.54);
 rush=drive(SWEEP,.153,.936);
 chip=drive(STONE,.098,.451);
 boot=drive(LEATHER,.061,.421,.37f);
 snap=drive(SLEEVE,.043,.305);
 chain=drive(CHAIN,.057,.217);
 // Accumulate individual teeth, not a metronome. The loose pin
 // moves only when a note actually inherits one of the vanished ticks.
 catchup=indexing=flutter=sequence=0;
 for(auto n:notes){
    float dt=b-n.onset;if(dt<=0)continue;
    if(n.p==CHAIN)indexing+=s(0,.21,dt);
    if(n.p==PAWL){
       sequence+=s(0,n.hold,dt);
       if(n.onset<48)catchup+=s(0,.34,dt);
       flutter+=n.vel*s(0,.135,dt)*s(n.hold*1.27,n.hold*.47,dt);
    }
 }
 float offer=s(7.64f,19.73f,b);
 float release=s(32.56f,46.475f,b);
 float advance=s(.04f,8.56f,b);
 mag=1.52f+.673f*advance-1.261f*offer+.638f*release;
 X=496-(391+236*advance-137*offer+263*release)*mag;
 Y=281-(329-104*advance+92*offer+16*release)*mag+2.527f*boot;
 bearing=(indexing+catchup)*pi/18;
 mx=X+mag*(750+52*release+9*sinf(t*.764f));
 my=Y+mag*(338+4*chip+2*boot-27*release);
 span=mag*(.227f+.057f*offer+.202f*release);
 bank=-.355f+.169f*offer+.181f*release+.047f*ratchet;
 fold=.258f+.102f*catchup+.189f*release+.242f*flutter+.067f*thread;
 nightfall=s(67.21f,68.791f,b);
 if(canal){
    float u=b-48,near=s(0,7.93,u),draw=s(8.2,19,u);
    mx=576-118*near+135*draw+29*sinf(.514f*u);
    my=269+46*sinf(.821f*u)-84*draw+16*wave-29*flutter;
    span=.687f-.289f*near-.263f*draw+.025f*wave;
    bank=-.152f*cosf(.492f*u)+.217f*sinf(.96f*u);
    fold=.753f+.191f*sinf(2.131f*u+.11f*plink)-.64f*flutter;
 }
}
float xp(float x){return X+x*mag;}
float yp(float y){return Y+y*mag;}
void train(float cx,float cy,float r,float a,float light){
 float x=xp(cx),y=yp(cy),w=r*mag,scale=400/w;
 float u=cosf(a)*scale,v=sinf(a)*scale;
 for(int j=max(0,int(y-w));j<min(H,int(y+w+1));j++)
 for(int i=max(0,int(x-w));i<min(W,int(x+w+1));i++){
    float du=i-x,dv=j-y;
    if(du*du+dv*dv>w*w)continue;
    float alpha;
    C c=cog.get(400+du*u+dv*v,400+dv*u-du*v,&alpha);
    if(alpha<.023f)continue;
    float h=lor((du-dv*.46f-.271f*w*cosf(.873f*t))/(w*.17f));
    c=c*(.518f+light*.298f+.347f*h)+opal*(s(128,227,c.r)*h*(.172f+chain*.39f));
    auto& d=pic[j*W+i];d=mix(d,c,alpha);
 }
}
// A link seen face-on or edge-on. Two steel pins run along each rim.
void link(float x,float y,float angle,int k,float amount){
 x=xp(x);y=yp(y);
 float c=cosf(angle)/mag,d=sinf(angle)/mag;
 float r=(k%2?7.7f:4.3f);
 for(int j=max(0,int(y-17*mag));j<min(H,int(y+17*mag+1));j++)
 for(int i=max(0,int(x-17*mag));i<min(W,int(x+17*mag+1));i++){
   float u=(i-x)*c+(j-y)*d,v=(j-y)*c-(i-x)*d;
   float a=hypotf(max(fabsf(u)-6.4f,0.f),v)-r;
   if(fabsf(a)>4.93f)continue;
   float glint=lor((a+v*.179f+.117f*u)*1.26f);
   float alpha=s(3.61,2.69,fabsf(a));
   C m=mix(C{19,15,21},C{171,157,141},.241f+.162f*cosf(v*.6f))+sun*(glint*(.427f+.549f*amount));
   auto& p=pic[j*W+i];
   p=mix(p,m,alpha);
 }
}
void chaincase(){
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   float x=(i-X)/mag,y=(j-Y)/mag;
   C c=cabinet.get(x,y);
   float v=lor((x-y*.542f-316-102*sinf(.43f*t))/148);
   float shadow=lor((hypotf(x-416,y-325)-218)/26);
   float exposure=.354f+.212f*air+.38f*v+.061f*boot-.184f*shadow;
   pic[j*W+i]=c*exposure+blue*(.041f+.161f*thread)+opal*(v*echo*.236f);
 }
 train(280,583,114,-bearing*2,thread);
 train(842,512,162,bearing*1.43f,bass);
 train(1037,203,131,-bearing*1.77f+.172f,chip);
 train(688,69,113,-bearing*2,reed);
 train(426,313,266,bearing,plink);
 // The roller chain wraps the big wheel, moving one pitch for each
 // attack. At the break, the last four links take their light away.
 for(int k=-28;k<76;k++){
    float a=(k-fmodf((indexing+catchup)*2,2.f))*pi/36;
    float x=426-241*sinf(a),y=313-241*cosf(a),dir=pi-a;
    if(a<0){x=426-241*a;y=72;dir=0;}
    if(a>pi){x=426+241*(a-pi);y=554;dir=0;}
    link(x,y,dir,k,chain+boot);
 }
 // Sliding gold detent, counterweighted at the bottom. The moth sits over its pivot.
 float dx=22*ratchet-7*tooth,dy=18*flutter+3*chip;
 for(int k=0;k<175;k++){
    float u=k/174.f,x=xp(651+91*u+dx*(1-u)),y=yp(269+84*u+dy*(1-u));
    disk(x,y,(5.81f-1.2f*u)*mag,opal,.034f+.082f*ratchet,.33f);
 }
 disk(xp(659+dx),yp(272+dy),8.63f*mag,sun,.43f+1.1f*ratchet,3.76f);
 for(auto n:notes)if(n.p==PAWL){
    float f=(b-n.onset)/n.hold;
    if(f<0||f>1.16)continue;
    for(int j=0;j<35;j++){
       float r=sat(f-j*.0057f);
       float u=xp(653+dx)*(1-r)+mx*r;
       float v=yp(269+dy)*(1-r)+my*r-24*mag*sinf(pi*r);
       disk(u,v,(j?1.05f:3.24f)*mag,sun,(1-j/35.f)*s(1.16,.97,f),3.4f);
    }
 }
}
float homeX,homeY;
void water(){
 float withdrawal=s(47.996,69.3,b);
 float sc=.856f+.541f*withdrawal;
 float left=621-558*withdrawal;
 float top=92-53*withdrawal;
 homeX=(631-left)/sc;homeY=(201-top)/(.881f+.14f*withdrawal);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
   float u=left+i*sc,v=top+j*(.881f+.14f*withdrawal);
   float wet=s(309,386,v)*s(128,373,u)*s(1358,1148,u);
   float dist=hypotf(u-747,2.9f*(v-513));
   float ripple=sinf(.069f*dist-3.31f*t);
   float w=wet*(.257f+.83f*wave+.76f*rush+.544f*bass);
   float dx=sin(.087f*v+.012f*u+t*.629f)+.77f*ripple;
   float dy=sin(.186f*v+.011f*u+1.781f*t)+.3f*sinf(.06f*u-t)+.214f*ripple;
   C c=mist.get(u+2.619f*w*dx,v+2.283f*w*dy);
   float brighten=s(118,234,c.r)*(.131f+tooth*.467f);
   float shine=lor((u-710)/39)*wet*s(389,441,v);
   c=c*(.98f+.252f*air)+gold*(brighten+shine*(.112f+.139f*dy+.31f*wave));
   // A dark upstairs window, recovered in the reflection before its glass.
   float pane=s(9.519f,7.591f,fabsf(u-630))*s(17.3f,15.77f,fabsf(v-200-.24f*(u-630)));
   float frame=(fabsf(u-630)<.91f||fabsf(v-199)<1.27f)?.18f:1;
   c=mix(c,opal,pane*nightfall*frame*.898f);
   float glimmer=s(61.063,63.432,b)*lor((u-631+4.84f*dx)/7.1f)*lor((v-431)/38);
   c=c+sun*(glimmer*(.861f+.315f*dy));
   pic[j*W+i]=c;
 }
 disk(homeX,(201-top)/(.881f+.14f*withdrawal),11,opal,nightfall*.102f,4.07f);
 for(auto n:notes)if(n.p==PAWL&&n.onset>48){
    float age=(b-n.onset)/2.2f;
    if(age<0||age>4.28)continue;
    for(int ring=0;ring<3;ring++){
       float r=146*(age-.177f*ring);
       if(r<3)continue;
       for(int i=0;i<681;i++){
          float a=2*pi*i/680;
          float x=(757+r*cosf(a)-left)/sc;
          float y=(509+r*.217f*sinf(a)-top)/(.881f+.14f*withdrawal);
          disk(x,y,1.043f,mix(ice,gold,ring*.38f),s(4.29,.16,age)*(.157f+.13f*sinf(15*a+t)));
       }
    }
 }
}
void insect(float cx,float cy,float width,float theta,float flap,bool reflection){
 float co=cosf(theta),si=sinf(theta);
 float extent=width*649;
 if(width<.017)return;
 float shear=.166f*sinf(1.327f*t);
 float house=sequence*.132f;
 for(int j=max(0,int(cy-extent));j<min(H,int(cy+extent)+1);j++)
 for(int i=max(0,int(cx-extent));i<min(W,int(cx+extent)+1);i++){
    float dx=(i-cx)/width,dy=(j-cy)/width;
    if(reflection){
       dx+=5.9f*sinf(.516f*j+.009f*i+t);
       dy=-dy*1.48f+11*sinf(.056f*i+.548f*j-2*t);
    }
    float u=co*dx+si*dy,v=co*dy-si*dx;
    if(fabsf(v)>391)continue;
    float sp=s(69,-42,v);
    float k=flap+shear*(u<0?1:-1)*.37f;
    k=clamp(k+.031f*sp+.064f*sin(.013f*v+.73f*t),.094f,1.03f);
    float w=fabsf(u);
    float mask=s(42,96,w)*max(s(143,207,w),s(-179,-48,v+w*.21f));
    float du=max(0.f,w-49);
    u+=mask*(u<0?-1:1)*du*(1/k-1);
    if(fabsf(u)>554)continue;
    v+=mask*(1-k)*(.23f*du+13*sinf(u*.013f+3*t));
    if(v<=-309||v>=312)continue;
    float alpha;C c=moon.get(u+576,v+324,&alpha);
    if(width<.534f){
       float weight=0;C sum{};
       float radius=.31f/width;
       for(float j:{-radius,radius})for(float i:{-radius,radius}){
           float a;C q=moon.get(u+576+i,v+324+j,&a);
           weight+=a;sum=sum+q*a;
       }
       float f=s(.534f,.18f,width);
       alpha+=f*(weight*.25f-alpha);
       c=mix(c,sum*(1/max(.001f,weight)),f);
    }
    if(alpha<.008)continue;
    float dark=s(148,44,c.r)*s(174,32,c.g);
    float edge=s(32,72,w);
    float gleam=lor((fabsf(u)+v*.317f-254-266*sinf(t*1.686f+chain*.226f))/39);
    float pupil=lor((v+124)/31)*lor((fabsf(u)-273)/51);
    float lit=s(113,216,c.r)*s(88,204,c.g);
    float amber=s(29,19,fabsf(u))*s(42,30,fabsf(v+16));
    float luma=(.579f+.284f*k+.14f*plink+edge*.184f*wave+.143f*flutter);
    c=c*luma+sun*(pupil*(ratchet*.73f+flutter*.776f)+gleam*(.044f+.284f*tooth+.073f*air));
    c=c+ice*(edge*lit*(.078f+.31f*reed)) + gold*(amber*(.141f+.46f*house+.388f*ratchet));
    if(!canal)c=c*C{1,.924f,.856f};
    if(reflection){
      c=c*C{.783f,.857f,.907f};alpha*=.324f+.108f*sinf(.784f*j+.021f*i+t);
    }else{
      alpha*=1-(1-dark)*edge*(.181f+.043f*plink);
    }
    auto& d=pic[j*W+i];d=mix(d,c,alpha);
 }
 disk(cx+si*15*width,cy-co*15*width,26*width,opal,reflection?.07f:.117f+.37f*flutter+.096f*house,2.11f);
}
void deck(){
 if(canal)water();else chaincase();
 if(canal){
    insect(mx+3,841-my-.72f*(b-48),span,-bank,fold,true);
    // A small star goes home by the long route through the canal.
    float f=s(60.73,68.71,b);
    float start=s(60.719,61.097,b);
    float a=1-f;
    for(int i=0;i<59;i++){
       float r=sat(f-i*.0037f);
       float x=mx*(1-r)+homeX*r+94*sinf(pi*r);
       float y=my*(1-r)+homeY*r+221*sinf(pi*r)*(.65f+.36f*sinf(pi*r));
       disk(x,y,i?1.384f:4.51f,sun,start*(i?.072f:.764f)*(1-i/59.f)*(.72f+.38f*a),2.7f);
    }
 }else{
    for(int j=0;j<374;j++){
      float x=mx+span*391*cosf(j*.0168f);
      float y=my+span*223*sinf(j*.0168f);
      if(x<0||x>=W||y<0||y>=H)continue;
      disk(x,y,1.28f*mag,opal,.13f*echo);
    }
 }
 insect(mx,my,span,bank,fold,false);
 for(int i=0;i<521;i++){
    float h=hash1(i+821.78f);
    float x=1104-fmodf(1184*h+(5.66f+hash1(i*5.27f)*27)*t,1184);
    float y=625-fmodf(682*hash1(i*4.26f)+(7.632f+11*h)*t,682);
    float phase=.5f+.49f*sinf(i+1.711f*t);
    disk(x,y,.631f+h*1.67f,canal&&i%3?ice:opal,phase*phase*(.112f+snap*.511f+chip*.477f+echo*.24f+.278f*reed),1.413f);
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


 cabinet.read(1216,684);cog.read(800,800,4);mist.read(1584,672);moon.read(1152,648,4);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 if(notes.empty())abort();
 for(int i=1;i<argc;i++){
    clockwork(atoi(argv[i]));deck();finish();
 }
}
