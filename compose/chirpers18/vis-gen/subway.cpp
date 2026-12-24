// The Southern Deep. 03v9, beats 140..230. Reuse the optics, moving
// whale and ten original controls of Sounding. The beat clock never resets.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main old_sea_cli
#include "sounding.cpp"
#undef main
#pragma GCC diagnostic pop
constexpr int BREATH=10,PANE=11,HUSH=12,VAPOUR=13;
constexpr float pi=3.14159265f;
Bitmap train,glass,station,coral;
float breath,drop,brush,steam,axle,velvet,wipe1,wipe2,joint1,joint2,start,arch,dive;
struct P{
 float x,y;
 P operator+(P q)const{return {x+q.x,y+q.y};}
 P operator-(P q)const{return {x-q.x,y-q.y};}
 P operator*(float w)const{return {x*w,y*w};}
 P rot(float a)const{return {x*cosf(a)-y*sinf(a),x*sinf(a)+y*cosf(a)};}
};
void beam(P a,P e,float r,V c,float gain=1){
 auto d=e-a;
 int n=int(max(abs(d.x),abs(d.y)))+1;
 if(gain<=0||n>4500)return;
 for(int j=0;j<=n;j++){
   P p=a+d*(float(j)/n);
   if(p.x< -r-1||p.x>=W+r+1||p.y< -r-1||p.y>=H+r+1)continue;
   for(int y=max(0,int(p.y-r-1));y<min(H,int(p.y+r+2));y++)
   for(int x=max(0,int(p.x-r-1));x<min(W,int(p.x+r+2));x++){
     auto& o=frame[y*W+x];o=mix(o,c,gain*s(r+.692f,r-.413f,hypotf(x-p.x,y-p.y)));
   }
 }
}
void plate(Bitmap &tex,P at,float width,float roll,V tint,float amount=1){
 float z=tex.w/width,cs=cosf(roll)*z,sn=sinf(roll)*z;
 float rx=(width*.5f)*(abs(cosf(roll))+abs(sinf(roll))*tex.h/tex.w);
 float ry=(width*.5f)*(abs(sinf(roll))+abs(cosf(roll))*tex.h/tex.w);
 for(int j=max(0,int(at.y-ry));j<min(H,int(at.y+ry+1));j++)
 for(int i=max(0,int(at.x-rx));i<min(W,int(at.x+rx+1));i++){
    float x=tex.w*.5f+cs*(i-at.x)+sn*(j-at.y),y=tex.h*.5f-sn*(i-at.x)+cs*(j-at.y);
    if(x<0||y<0||x>tex.w-1||y>tex.h-1)continue;
    // Travel the wheel rims while the coach body remains rigid.
    if(&tex==&train&&y>427){
       float cx=(x<576?-1:1)*(fabsf(x-576)>269.3f?330.84f:207.84f)+576;
       float dx=x-cx,dy=y-484.25f;
       if(dx*dx+dy*dy<44*44){
           float f=(t-joint2)*9.11f;
           x=cx+dx*cosf(f)+dy*sinf(f);y=484.25f+dy*cosf(f)-dx*sinf(f);
       }
    }
    float alpha;V c=tex.get(x,y,&alpha);
    if(alpha<.005)continue;
    float lit=s(139,210,c.r)*s(80,173,c.g);
    V m=c*tint+amber*(lit*(.093f*rail+.177f*lamp+.217f*drop));
    auto& o=frame[j*W+i];o=mix(o,m,alpha*amount);
 }
}
float next(int k,float since){
 for(int j=0;j<total;j++)if(notes[j].part==k&&notes[j].a*.6f>since)return notes[j].a*.6f;
 return 88;
}
void listen(){
 wipe1=next(WIPER,18);wipe2=next(WIPER,24);
 joint1=next(RAIL,18);joint2=next(RAIL,24);
 start=next(WHEEL,27);
 arch=next(RAIL,37);
 dive=next(VAPOUR,43);
 breath=env(BREATH,.21,.78,.79);drop=env(PANE,.074,.53,.39);
 brush=env(HUSH,.047,.38,.33);steam=env(VAPOUR,.31,.906,.957);
 velvet=env(VELOUR,.449,.864,.921);axle=env(AXLE,.144,.819,.43);
}
void blade(P base,float a,float len,float power){
 P d=P{0,1}.rot(a),n=P{1,0}.rot(a);
 P pivot=base+d*len;
 P low=pivot-d*(len*.522f),high=pivot+d*(len*.573f);
 beam(base,pivot,5.34f,V{17,19,21},power);
 beam(base+n*2.1,pivot+n*2.1,1.714f,V{181,103,39},power);
 beam(low,high,8.31f,V{9,23,28},power);
 beam(low+n*3,high+n*3,1.48f,V{88,131,143},power);
 for(int j:{-1,1}){
   P u=pivot+n*9,v=pivot+d*(len*.36f*j);
   beam(u,v,2.71f,V{78,51,26},power);
   disk(v.x,v.y,2.18f,sun,0,power*1.68f);
 }
 disk(pivot.x,pivot.y,6.4f,amber,1,power*2.17f);
}
float bed(float u){
 return 296+89*sq((u-540)/430)+18*sinf(.71f*t+u*.003f)+11*shiver;
}
void crossover(){
 whalex+=62*s(18.01f,joint2,t)-47*s(joint2,start,t);
 whaley+=19*s(19,23,t)-26*s(23.2f,29,t);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++)frame[j*W+i]=world(i,j);
 float first=s(wipe1,joint1,t),second=s(wipe2,joint2,t);
 float draw=512-548*tanf(clamp(1.615f-3.23f*first,-1.f,1.f));
 float strength=s(wipe1,wipe1+.331f,t);
 float wake=s(joint1,joint1+.614f,t);
 float pitch=.63f+.27f*lane[3];
 if(strength>.001){
   for(int x=0;x<W&&x<draw;x++){
     float y=bed(x);
     float depth=s(146,221,x)*s(962,835,x);
     int step=int(y);
     float l=halo((x-151-302*(t-joint1))/47);
     for(int j=max(0,step-1);j<min(H,step+16);j++){
        float q=j-y;
        auto& o=frame[j*W+x];
        float a=max(s(3,1,abs(q-1)),s(3,1,abs(q-12)));
        if(q>2&&q<12&&x%21<5)o=mix(o,V{63,53,31},wake*.79f);
        V c=amber*(pitch+.846f*rail+.517f*l+.235f*cosf(.23f*x))+ice*(.24f*depth);
        o=mix(o,c,a*strength);
     }
     if(x%69==0)disk(x,y,3.62f,sun,1,strength*(1.78f+.62f*lane[2]));
   }
 }
 // The carriage first rides the whale. Close on its brass porthole, not a dissolve.
 if(t>=joint2){
   float u=s(joint2,start-.983f,t);
   float v=s(start-1.31f,start+.13f,t);
   float z=181+302*u+2680*v*v;
   float x=-119+591*u-.365f*z*v;
   float cx=x+.365f*z*v;
   float ang=atanf((bed(cx+12)-bed(cx-12))/24)*(1-v);
   P centre={x,(bed(cx)+6+.0000231f*sq(181+302*u)-z*.1841f)*(1-v)+v*(288-104*v)};
   plate(train,centre,z,ang,V{1,.974,.922});
   auto light=[&](float x,float y){return centre+P{x*z,y*z}.rot(ang);};
   for(float q:{-.06f,.014f}){
     P p=light(.427f,q);
     disk(p.x,p.y,z*.022f,sun,1,2.61f+drop);
   }
   P p=light(.366f,0);
   disk(p.x,p.y,z*.029f,ice,1,1.44f*drop+v*.58f);
   for(int n=0;n<28;n++){
     float a=frac(n*.0813f+t*.451f);
     P at=light(.025f-.278f*a,-.208f-.245f*a+.023f*sinf(t*2.1f+n));
     disk(at.x,at.y,1+z*.018f*a,ice,1,.834f*(1-a)*s(joint2+.441f,joint2+1.371f,t));
   }
 }
 if(t<joint2+.31f){
   float angle=1.615f-3.23f*first+3.23f*second;
   blade({512,-208},angle,537,.96f);
 }
 grain();
}

float bank,run,flow,roll,turn,bank2;
P vp;
float curve(float v){return bank*4*v*(1-v)+bank2*v*v;}
P along(float v,float side){
 return {vp.x+curve(v)+v*side, vp.y+304*v};
}
void sleepers(){
 // Inverse depth. Turn the line at the sound; don't shake the camera for each sleeper.
 for(int j=max(0,int(vp.y));j<H;j++){
   float v=max(.002f,(j-vp.y)/304);
   float xc=vp.x+curve(v);
   float feel=s(.022,.124,v);
   float tick=frac(4.76f/v+flow);
   float shade=.49f+.347f*rail+.151f*roadbeat;
   float z=s(.124f,.27f,v);
   for(int x=max(0,int(xc-271*v));x<min(W,int(xc+271*v+1));x++){
      float u=abs((x-xc)/v);
      auto& pixel=frame[j*W+x];
      if(u<219){
         float slat=s(.34,.273,tick)*s(.013,.053,tick)*z;
         V dark=V{21,24,29}+V{73,47,21}*(slat*(.61f+.25f*cosf(u*.61f)));
         if(abs(u-167)<5.7f&&abs(tick-.16f)<.072f)dark=sun*.71f;
         pixel=mix(pixel,dark,feel*(.42f+.47f*slat));
      }
      float rail=abs(u-143);
      if(rail<19){
         V c=V{29,31,41}+ice*(s(13,4,rail)*.61f)+sun*(s(7,1,abs(u-138))*shade);
         pixel=mix(pixel,c,feel*s(19,13,rail));
      }
      if(abs(u-226)<3)pixel=pixel+amber*(.719f*feel);
   }
 }
 for(int k=0;k<12;k++){
   float v=1.39f/(1+k+frac(-flow*.173f));
   for(int j:{-1,1}){
     P at=along(v,233*j);
     float glow=.87f+1.2f*lamp+.51f*axle;
     beam(at,at+P{0,-52*v},v*3.93f,V{17,35,41},.961f);
     disk(at.x,at.y-54*v,1.731f+6*v,sun,1,glow*1.863f);
   }
 }
}
void city(){
 run=t-start;
 float h=s(arch-.226f,arch+6.11f,t);
 roll=.044f*sinf(.841f*run)+pi*h;
 float speed=6.17f;
 flow=speed*run+.611f*axle-.66f*shiver;
 turn=s(start,arch,t);
 bank=53*sinf(run*.849f)+28*breath-14*rail;
 bank2=-31*sinf(run*.433f)-38*turn+23*brush;
 vp={515+68*sinf(run*.478f)-31*breath,246+17*cosf(.722f*run)+6*roadbeat-13*steam};
 float z=1.21f+.023f*run+.52f*s(arch-1,arch+2,t)+.149f*s(dive-1,dive+3,t);
 float cs=cosf(roll)/z,sn=sinf(roll)/z;
 for(int j=0;j<H;j++){
   float y=j-vp.y;
   for(int i=0;i<W;i++){
      float x=i-vp.x;
      float u=512+cs*x+sn*y,v=717+cs*y-sn*x;
      float distort=1.63f*sinf(.061f*u+run*2.1f)+.747f*sinf(.0131f*v-t*2);
      V c=coral.get(u+distort,v+.72f*distort);
      float window=s(123,183,c.r)*s(72,154,c.g);
      float ripple=.52f+.31f*cosf(.027f*u+.019f*v+t*1.634f);
      float shaft=halo((u-421+21*sinf(t*.628f)-v*.253f)/27);
      frame[j*W+i]=c*(.84f+.18f*velvet+.067f*breath)+amber*(window*(.153f+.57f*lamp))+
         ice*(.147f*shaft+.047f*ripple+.171f*steam*halo(y/71));
   }
 }
 // Two rows of trackside lamps turn with the submerged streets.
 for(int k=0;k<13;k++){
   float q=frac(run*.113f+k*.1618f);
   float m=.12f/max(.035f,1.07f-q);
   for(int j:{-1,1}){
     P v=vp+P{j*428*m,(-166+81*sinf(k*1.71f))*m}.rot(roll);
     disk(v.x,v.y,2+13*m,k%2?amber:ice,1,(.77f+.55f*streak)*s(0,.15,q));
   }
 }
 float path=clip((t-(dive-.531f))/8.06f);
 if(path>0){
   float w=41+151/(1.021f-path);
   // The streets roll over. The platform and the oncoming sleepers
   // remain in the car's gravity field.
   float alpha=s(0,.237,path);
   float stopDepth=w/1620;
   P stop=vp+P{curve(min(1.f,stopDepth))*s(1.311f,.691f,stopDepth),-.015f*w};
   float q=w/18;
   for(float side:{-1.f,1.f}){
     for(float dx:{3.86f,5.91f,8.07f}){
       P at=stop+P{side*dx*q,3.62f*q};
       beam(at,at+P{0,6*q},.19f*q,V{24,31,38},alpha);
       beam(at+P{q*.132f,0},at+P{q*.132f,q*5.951f},.031f*q,V{173,108,43},alpha);
     }
     P ledge=stop+P{side*.17f*w,.211f*w};
     beam(ledge,ledge+P{side*.29f*w,0},.019f*w,V{35,29,34},alpha);
   }
   plate(station,stop,w,0,V{.777f,.867f,.927f},alpha);
   for(int j:{-1,1}){
      if(w>2681)break;
      P p=stop+P{j*.216f*w,.016f*w};
      disk(p.x,p.y,.031f*w,amber,1,path*1.31f);
   }
 }
 sleepers();
}
void jellies(){
 // A small shoal of rooms crossing the right of way; pulsing bells and
 // separately delayed trailing tentacles, with a square of light inside.
 for(int k=0;k<9;k++){
    float age=run-2.461f-k*1.331f;
    float u=age/9.745f;
    if(u<=0||u>1)continue;
    float power=s(0,.137,u)*s(1,.813,u);
    float radius=(21+11*cosf(k*1.473f))*(1+.2f*breath);
    float phase=age*4.017f+k;
    float x=1205-1421*u+21*sinf(phase*.64f);
    float y=213+67*cosf(2.13f*k)-74*u+16*sinf(phase)+12*steam;
    float w=radius*(.93f+.14f*sinf(phase));
    V c=k%3?ice:sun;
    for(int q=-3;q<=3;q++){
      P prev={x+q*.273f*w,y};
      for(int j=1;j<22;j++){
        float h=j/21.f;
        P end={prev.x+1.17f*h+.76f*sinf(phase-8*h+q*.64f),y+radius*h*(1.6f+.53f*sinf(4.16f*q+k))};
        beam(prev,end,.54f,c,.43f*power*(1-h));
        prev=end;
      }
    }
    for(int j=max(0,int(y-radius*1.44f));j<min(H,int(y+4));j++)for(int i=max(0,int(x-w-2));i<min(W,int(x+w+2));i++){
       float u=(i-x)/w,v=(j-y)/(radius*1.18f),a=sq(u)+sq(v);
       if(a>1.17f||v>.011f+.076f*cosf(u*14))continue;
       auto& pixel=frame[j*W+i];
       V col=c*(.51f+.6f*halo((a-.88f)*14)+.31f*sq(sinf(u*13)));
       if(abs(u)<.246f&&abs(v+.352f)<.202f)col=(abs(u)<.035f||abs(v+.353f)<.03f)?V{79,47,35}:sun*1.37f;
       pixel=mix(pixel,col,power*s(1.12,.86,a)*.759f);
    }
    disk(x,y-radius*.41f,radius*.561f,amber,1,power*(.624f+bell));
 }
}
void condensation(){
 for(int k=0;k<278;k++){
   auto d=beads[k];
   float x=512+d.x*.71f;
   float y=55+414*frac(d.y*.00231f+run*(.0136f+.003f*d.r));
   float r=(.48f+.241f*d.r)*(.973f+.37f*drop);
   float strength=.721f+.171f*bell;
   // Phase the clearing by the actual angle to the pivot.
   float angle=atan2f(512-x,y-38);
   for(int j=0;j<total;j++){
     auto n=notes[j];
     if(n.part!=WIPER||n.a*.6f<start)continue;
     float age=b-n.a-.795f*(1.561f-angle)/2.69f;
     if(age>0&&age<2.6f)strength*=s(.18f,2.56f,age);
   }
   if(strength<.01f)continue;
   disk(x,y,r,ice,1,strength*.761f);
   disk(x+.33f*r,y+.462f*r,r*.48f,sun,0,strength*1.99f);
 }
}
// Each Vapour attack releases a pocket of air from a side valve.
// A bubble samples a second, inverted patch of the underwater street.
void valves(){
 for(int j=0;j<total;j++)if(notes[j].part==VAPOUR){
    float age=t-notes[j].a*.6f;
    if(age<0||age>4.92f)continue;
    float x0=notes[j].n==4?856:162;
    for(int i=0;i<35;i++){
       float f=frac(381.8921f*(i+35));
       float q=age-.87f*f;
       if(q<0)continue;
       float rad=1.32f+12*sq(frac(i*13.713f))*(.77f+.144f*q);
       float u=x0+q*(x0>512?-69:69)+sin(5*q+i)*21+97*(f-.5f);
       float v=471-q*(92+91*f);
       float alpha=s(0,.234,q)*s(4.3f,2.976f,q);
       if(v< -rad-2||alpha<=0)continue;
       for(int y=max(0,int(v-rad-2));y<min(H,int(v+rad+2));y++)
       for(int x=max(0,int(u-rad-2));x<min(W,int(u+rad+2));x++){
          float r=(x-u)/rad,h=(y-v)/rad,a=sq(r)+sq(h);
          if(a>1.17f)continue;
          V c=coral.get(512-r*318,621-h*316);
          float edge=halo((a-.794f)*18);
          c=c*.71f+ice*(edge*.71f)+sun*(halo((sq(r+.391f)+sq(h+.51f))*57));
          auto &o=frame[y*W+x];o=mix(o,c,alpha*s(1.14,.891,a)*.693f);
       }
    }
 }
}
void controls(){
 float shake=3.01f*roadbeat;
 plate(glass,{512,288+shake},1024,0,V{.957f,.981f,1.024f});
 for(int side:{-1,1}){
   P centre={512+337.28f*side,494+shake};
   float a=-1.516f+2.176f*(side<0?axle+.47f*roadbeat:steam+.71f*breath)+.124f*sin(t*4.21f);
   P end=centre+P{0,-37}.rot(a);
   beam(centre,end,2.041f,V{96,24,17});
   disk(centre.x,centre.y,4.6f,sun,1,1.41f);
   for(int k=0;k<3;k++)disk(512+side*(417+24.9f*k),507+shake,6.4f,k==2?ice:amber,1,.673f+2*lane[k]);
 }
 float a=1.575f;
 for(int j=0;j<total;j++){
   auto n=notes[j];float dt=b-n.a;
   if(n.part==WIPER&&n.a*.6>start&&dt>0&&dt<2.33f)a-=2.69f*s(0,.79f,dt)*s(2.31f,1.26f,dt);
 }
 blade({512,38+shake},a,242,.903f);
 P pin=P{512,38+shake};
 disk(pin.x,pin.y,9,amber,1,1.086f);
}
void display(int num){
 if(num<432){draw(num);return;}
 cues(num/24.f);listen();
 if(t<start)crossover();
 else{city();jellies();grain();valves();condensation();controls();}
 for(int i=0;i<N;i++){
   auto c=frame[i];lightmap[i]=c*(s(132,258,c.r+.18*c.g)*.5);
 }
 // two-pass, linear lens glow
 constexpr int radius2=11;
 for(int j=0;j<H;j++){
    V sum={};
    for(int i=-radius2;i<W;i++){
       if(i+radius2<W)sum=sum+lightmap[j*W+i+radius2];
       if(i>radius2)sum=sum+lightmap[j*W+i-radius2-1]*-1;
       if(i>=0)after[j*W+i]=sum*(1.f/(2*radius2+1));
    }
 }
 static unsigned char dst[3*N];
 for(int x=0;x<W;++x){
   V sum={};
   for(int y=-radius2;y<H;y++){
    if(y+radius2<H)sum=sum+after[(y+radius2)*W+x];
    if(y>radius2)sum=sum+after[(y-radius2-1)*W+x]*-1;
    if(y<0)continue;
    int i=x+y*W;
    float fall=1.077-.199*(sq((x-512)/517.f)+sq((y-288)/312.f));
    float noise=frac(786.431f*frac((x+.42f)*.06711f+y*.00583715f))-.5;
    V c=(frame[i]+sum*(1.f/32))*fall;
    auto rgb=[&](float a){if(a>181)a=181+74*(1-1.f/(1+(a-181)/74));return (unsigned char)clamp(a+noise*3+.5f,0.f,255.f);};
    dst[3*i]=rgb(c.r);dst[3*i+1]=rgb(c.g);dst[3*i+2]=rgb(c.b);
   }
 }
 if(fwrite(dst,1,3*N,stdout)!=3*N)exit(2);
}
int main(int argc,char**argv){
 road.load();smoke.load();dream.load();swimmer.load(1376,768,4);
 train.load(1152,648,4);glass.load(1216,684,4);station.load(1248,702,4);coral.load(1024,1024,3);
 if(scanf("%d",&total)!=1||total<=0||total>512)abort();
 for(int j=0;j<total;++j){
   auto& n=notes[j];if(scanf("%d%f%f%f%f",&n.part,&n.a,&n.d,&n.v,&n.n)!=5)abort();
 }
 for(int i=0;i<1242;i++){
    Drop d={(rnd()-.56f)*1260,(rnd()-.5f)*1180,1.4f+powf(rnd(),7)*17,rnd(),.85f+.6f*rnd(),rnd()*6.28f};
    beads.push_back(d);
 }
 for(int j=1;j<argc;j++)display(atoi(argv[j]));
}
