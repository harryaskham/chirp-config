// The Night Post. 06v9. 15 frames per beat. Borrow just the articulated fox,
// optics and paper of Counterstep, not its tempo, steps or stage.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main old_counterstep_cli
#include "counterstep.cpp"
#undef main
#pragma GCC diagnostic pop
Image frame,rims,seal,lamp;
enum {M_SAND=11,M_BEAM,M_ARC,M_CREASE};
float drop1,rise1,drop2,rise2,half,reverseAt,drum,sky,split,citySpeed,crank,heat,down,shift,deep;
float upper,lower;
P centre;
float scale,pitch,theta;
float cue(int part,int midi,float after,float fallback){
 for(auto n:notes)if(n.p==part&&n.pitch==midi&&n.onset>after)return n.onset;
 return fallback;
}
void conduct(int f){
 b=f/15.f;t=f/31.f;
 tap=drive(LINE,.217,.61);tug=drive(RUBBER,.187,.72);breath=drive(NEAR,.127,.571);
 answer=drive(FAR,.13,.71);air=drive(TINE,.287,.78);sway=drive(TAPE,.415,.677);
 hush=drive(SPAN,.181,.661);heel=drive(STEP,.061,.336,.19);
 paper=drive(PAPER,.082,.347);lip=drive(LIP,.091,.366);chips=drive(CHIPS,.057,.28);
 sand=drive(M_SAND,.113,.338);flute=drive(M_BEAM,.144,.52);crease=drive(M_CREASE,.087,.361);
 upper=drive(M_ARC,.127,.651);
 drop1=cue(M_CREASE,60,36,3650/96.f);rise1=cue(M_BEAM,73,37,3698/96.f);
 drop2=cue(M_CREASE,60,52,5186/96.f);half=cue(M_CREASE,61,54,5210/96.f);rise2=cue(M_ARC,73,54,5234/96.f);
 reverseAt=cue(SPAN,0,65,6673/96.f);
 float a=s(0,9,b),wide=s(9,19,b),lean=s(21,29,b),echo=s(29,36,b),look=s(40,48,b);
 float side=s(48,54,b),run=s(55,63,b),lift=s(reverseAt,reverseAt+10,b),close=s(80,92,b);
 float press=s(drop1,rise1,b)*s(rise1+1.6f,rise1,b);
 down=s(drop2,rise2,b)*s(rise2+1.6f,rise2,b);
 shift=s(half,64,b);deep=s(drop2-.7f,rise2,b)*s(64,58,b);
 split=s(reverseAt-4,reverseAt+3,b);sky=lift;
 drum=0;
 for(auto n:notes)if(n.p==STEP)drum+=.081f*s(n.onset,n.onset+.71f,b);
 theta=1.923f*t+drum+.062f*tap;
 crank=theta*.483f+.16f*heel;
 citySpeed=theta*48;
 water=616-177*a-71*wide+141*lean-169*echo-62*look-15*side+74*run+211*lift+86*close;
 scale=1.941f-1.273f*a-.194f*wide+.368f*lean-.401f*echo-.061f*look+.051f*side-.059f*run+.166f*lift+.182f*close;
 pitch=.005f*cosf(1.351f*t)+.019f*answer-.017f*heel+.075f*press+.092f*down-.081f*lift+.044f*hush;
 centre={534+413*(1-a)-75*wide-146*lean+171*echo+138*look-148*side+66*run-21*lift-83*close+42*sinf(.593f*t),
         water-2*heel-301*scale-77*lift+51*close-19*hush+4.86f*sin(1.672f*t)};
 heat=.251f*paper+.277f*sand+.442f*chips+.171f*tap;
 lower=press+down;
}
P local(float x,float y){
 return centre+spin({x-512,y-227},pitch)*scale;
}
void project(Image& tex,P p,float w,float a,C tint,float value=1,int reverse=1){
 float ratio=tex.w/w,cs=cosf(a)*ratio,sn=sinf(a)*ratio;
 float h=w*tex.h/tex.w;
 float rx=(w*abs(cosf(a))+h*abs(sinf(a)))*.5f;
 float ry=(h*abs(cosf(a))+w*abs(sinf(a)))*.5f;
 for(int j=max(0,int(p.y-ry));j<min(H,int(p.y+ry+1));j++)
 for(int i=max(0,int(p.x-rx));i<min(W,int(p.x+rx+1));i++){
    float x=tex.w*.5f+cs*(i-p.x)+sn*(j-p.y);
    float y=tex.h*.5f+(cs*(j-p.y)-sn*(i-p.x))*reverse;
    if(x<.5f||y<.5f||x>tex.w-1.5f||y>tex.h-1.5f)continue;
    float alpha;C c=tex.get(x,y,&alpha);
    if(alpha<=.001f)continue;
    if(ratio>1.87f){
       float f=.238f*ratio,weight=0;C sum{};
       for(float u:{-f,f})for(float v:{-f,f}){
         float m;C d=tex.get(x+u,y+v,&m);
         sum=sum+d*m;weight+=m;
       }
       c=mix(c,sum*(1/max(weight,.001f)),.816f);
       alpha=.25f*weight;
    }
    float hot=s(114,248,c.r)*s(81,221,c.g);
    C lit=c*tint+opal*(hot*heat*.32f);
    auto& o=pic[j*W+i];o=mix(o,lit,value*alpha);
 }
}
void bar(P a,P e,float r,C c,float value=1){
 auto d=e-a;
 float den=sq(d.x)+sq(d.y)+1e-4f;
 for(int j=max(0,int(min(a.y,e.y)-r-2));j<min(H,int(max(a.y,e.y)+r+2));j++)
 for(int i=max(0,int(min(a.x,e.x)-r-2));i<min(W,int(max(a.x,e.x)+r+2));i++){
    float f=sat(((i-a.x)*d.x+(j-a.y)*d.y)/den);
    float u=hypotf(i-a.x-d.x*f,j-a.y-d.y*f);
    auto& o=pic[j*W+i];o=mix(o,c,value*s(r+.64f,r-.421f,u));
 }
}
void parcelFox(){
 P perch=local(807,95+3*heel);
 x0=perch.x;Y0=perch.y;z=scale*.846f;
 angle=pitch+.047f*cosf(t*1.83f)-.128f*upper;
 head=.091f*sinf(t*1.41f)-.18f*flute+.214f*crease;
 ear=legs=stern=sail=1;flick=.361f+.151f*sinf(t*3.11f)+.21f*heel;
 base=Y0+22*z;run=.31f;pace=3.5f*t;walk=.31f*breath;
 model();
 for(int i=0;i<N;i++)if(opacity[i])pic[i]=mix(pic[i],dye[i],opacity[i]);
 P glow=local(841,16);
 disk(glow.x,glow.y,11*scale,sun,.237f+.277f*answer,2.131f);
}
void bike(){
 for(float x:{253.f,758.f}){
    P hub=local(x,382);
    project(rims,hub,scale*320,theta+pitch,C{.93,.924,.951});
    for(int i=0;i<6;i++){
       P pin=hub+spin({119,0},theta+i*pi/3)*scale;
       disk(pin.x,pin.y,2.38f*scale,ice,.31f+chips,1.137f);
    }
 }
 P axle=local(477,389),d=spin({88,0},crank+pitch)*scale;
 for(int j:{-1,1}){
    if(j==1){
       parcelFox();
       project(frame,local(512,288),1024*scale,pitch,C{1,.927,.86});
    }
    P end=axle+d*j;
    bar(axle,end,6.44f*scale,C{85,52,32});
    bar(axle,end,3.14f*scale,C{229,190,116});
    bar(end-P{27*scale,0},end+P{27*scale,0},6.13f*scale,black);
    bar(end-P{23*scale,0},end+P{23*scale,0},3.107f*scale,opal);
    disk(end.x,end.y,4.73f*scale,sun,.491f*heel,1.61f);
 }
 disk(axle.x,axle.y,8*scale,opal,.674f,1.432f);
 P lamp=local(938,201),rear=local(85,156);
 disk(lamp.x,lamp.y,26*scale,sun,.81f+flute*.461f,2.53f);
 disk(rear.x,rear.y,19*scale,C{245,53,19},.94f+tap,1.62f);
 for(int i=max(0,int(lamp.x));i<W;i++){
    float d=i-lamp.x,h=18*scale+.213f*d;
    float intensity=lor(d/(326*scale))*(.12f+.213f*air+.117f*answer);
    for(int j=max(0,int(lamp.y-h));j<min(H,int(lamp.y+h+1));j++){
       float u=abs(j-lamp.y-pitch*d)/h;
       pic[j*W+i]=pic[j*W+i]+opal*(intensity*s(1,.13,u));
    }
 }
}
void mews(){
 float sc=.613f+.128f*scale+.291f*sky;
 float line=water-44+231*sky,travel=citySpeed;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float py=649+(y-line)/sc;
    float u=fmodf(x/sc+travel+441,1518);
    auto& o=pic[y*W+x];
    if(py<651){
       C c=bay.get(u+5,max(0.f,py));
       if(u<51)c=mix(bay.get(u+1523,max(0.f,py)),c,s(.1f,49,u));
       float v=s(121,216,c.r)*s(83,148,c.g);
       o=c*(.789f+.139f*sway+.066f*tap)+opal*(v*(.237f+.211f*answer));
       if(py<64)o=mix(o,C{10,19,46},s(64,-9,py));
    }else{
       float a=(x+citySpeed*3)*.282f;
       float grain=hash1(floorf(a)*173+floorf(y*.831f));
       float h=max(s(4.71,2.71,abs(y-water+21)),s(4.71,2.71,abs(y-water+8)));
       float crack=.63f+.37f*sin(.83f*x+t*26.71f+y*.171f);
       o=C{32,37,57}*(.547f+grain*.754f)+gold*(h*(.91f+.278f*breath)*(.484f+.469f*grain+.199f*crack));
    }
 }
 for(int k=0;k<146;k++){
    float x=1110-fmodf(k*116.743f+citySpeed*.156f,1188.f);
    float y=hash1(k+.316f)*315;
    disk(x,y,.81f+hash1(k+.613f),ice,(.11f+.14f*chips)*sky,1.31f);
 }
 for(int i=0;i<2;i++){
    float x=1260-fmodf((citySpeed*1.618f+i*1211.f+317),2422.f);
    float h=water-22+112*sky;
    float width=234+31*scale;
    project(lamp,{x,h-width*.971f},width,0,C{.728,.729,.854});
    disk(x,h-1.62f*width,25,sun,.33f+.21f*paper,2.441f);
 }
}

C street[N];
void below(){
 float line=water;
 if(line>H)return;
 float dx=242*shift+718*split;
 // Reproject through the puddle. Ride off the edge of the image rather
 // than wrap; the other bicycle continues on a separate bearing.
 float lift=max(0.f,536-water);
 copy(pic,pic+N,street);
 water+=lift;centre.y+=lift;
 centre.x-=dx;
 pitch-=.096f*shift;
 citySpeed+=129*shift;
 mews();bike();
 water=line;centre.y-=lift;centre.x+=dx;pitch+=.096f*shift;citySpeed-=129*shift;
 for(int y=max(0,int(line));y<H;y++){
    float d=y-line;
    float r=sin(.237f*y+3.54f*t)+.7f*cosf(y*.561f-1.934f*t);
    for(int x=0;x<W;x++){
       float h=sin(.022f*x+.017f*d+1.763f*t);
       float u=x+(3.3f*r+2.31f*h)*(.561f+.77f*lip+.56f*tug)+shift*2*sinf(t+4*h);
       float v=line+lift-d*(1.104f-.14f*deep)+(r+1.6f*h)*(.477f+1.69f*chips+1.686f*crease);
       int i=clamp(int(u),0,W-2),j=clamp(int(v),0,H-2);
       int k=j*W+i;
       float a=sat(u-i),c=sat(v-j);
       C from=mix(mix(pic[k],pic[k+1],a),mix(pic[k+W],pic[k+W+1],a),c);
       C tint=mix(C{.54,.614,.796},C{.917,.83,.809},.71f*deep+.25f*upper);
       float gleam=lor((d-4)/4)*(.19f+.087f*h+.093f*r);
       street[y*W+x]=from*tint+ice*(.026f+.016f*r+.029f*sand)+opal*gleam;
    }
 }
 copy(street,street+N,pic);
}
void message(P pos,float w,float angle,float strength,bool flying){
 if(strength<=.001f||pos.x< -w||pos.x>W+w||pos.y< -w||pos.y>H+w)return;
 if(flying){
   float beat=.53f+.463f*sinf(t*10.1f+pos.x*.0041f);
   for(int side:{-1,1})for(int j=0;j<5;j++){
     P start=pos+spin({side*w*.249f,w*(j*.041f-.121f)},angle);
     P joint=start+spin({side*w*.192f,w*(j*.019f-beat*.269f)},angle);
     P end=joint+spin({side*w*(.317f-.051f*j),w*(.073f-beat*.362f)},angle);
     C plume=mix(C{242,188,104},ice,.151f*j);
     bar(start,joint,w*.036f,plume,strength*.917f);
     bar(joint,end,w*.027f,plume,strength*.917f);
     bar(joint,end,w*.0081f,gold,strength*.82f);
     disk(end.x,end.y,w*.029f,opal,strength*.281f,1.61f);
   }
 }
 project(seal,pos,w,angle,C{1.01,.936,.846},strength);
 disk(pos.x,pos.y,.166f*w,sun,.091f*strength,1.82f);
}
void pass(int i){
 float cut=i?drop2:drop1,answer=i?rise2:rise1;
 float u=s(cut-4.93f,cut,b),v=s(cut,answer,b),out=s(answer,answer+5.21,b);
 float q=s(cut-4.95f,cut-4.31f,b)*s(answer+5.19f,answer+3.71f,b);
 if(q<.001)return;
 float sign=i?1:-1;
 P from=local(223,76);
 if(i){from.y=2*water-from.y;from.x-=shift*129;}
 P cross={521+31*sinf(.611f*b)+69*i,water};
 P away={939-i*878.f,water+sign*229};
 P at=tween(from,cross,u);
 at.y+=sign*97*sinf(pi*u);
 at.y-=sign*51*sinf(pi*v);
 at.x+=42*v;
 float extra=i?s(half,half+.18f,b):0;
 at.x-=29*extra;
 at=tween(at,away,out);
 at.y-=sign*76*sinf(pi*out);
 float size=(47+77*u+34*lower-82*out)*(.96f+.18f*extra);
 message(at,size,.23f*cosf(t*3.7f)+sign*pi*(u+v),q,true);
 if(v>0){
   for(int m=0;m<3;m++){
     float age=b-cut-.186f*m;
     if(age<=0||age>3)continue;
     float r=age*123;
     for(int j=0;j<457;j++){
       float a=j*2*pi/456;
       float x=cross.x+r*cosf(a),y=water+r*.127f*sinf(a)+1.11f*sinf(.416f*x+t);
       disk(x,y,1.04f,m?ice:opal,.36f*s(2.731f,0,age));
     }
   }
 }
}
void spray(){
 if(water>566)return;
 for(int j:{253,758}){
    P foot=local(j,529);
    float lim=s(57,21,abs(foot.y-water));
    for(int n=0;n<133;n++){
       float v=hash1(n+486),u=t*(1.63f+.311f*v)+n*1.741f;
       u-=floorf(u);
       float height=(26+44*heel+23*paper)*v;
       float x=foot.x+6*scale-u*(34+92*hash1(n+93));
       float y=water-3-4*u*(1-u)*height;
       disk(x,y,.71f+1.23f*v,n%3?ice:sun,lim*(1-u)*(.291f+.413f*heel),1.3f);
    }
 }
}
void migration(){
 spray();
 for(auto n:notes){
    if(n.onset<67||(n.p!=SPAN&&n.p!=M_ARC&&n.p!=FAR&&n.p!=M_BEAM))continue;
    float dt=b-n.onset;
    if(dt<0||dt>24)continue;
    float power=s(0,.751f,dt)*s(24,17,dt);
    float u=s(0,19,dt),k=hash1(n.onset+.67f);
    P from=local(231,94);
    P pos=tween(from,{1174+528*k,96+403*k},u);
    pos.y-=sin(pi*u)*(115+221*k)+54*sinf(2.646f*t+k*7.61f)*u;
    pos.x+=sin(pi*u)*sin(t*.671f+7*k)*121;
    message(pos,(41+82*k)*(.416f+.63f*u),.272f*cosf(t*3.113f+4*k),power,true);
 }
 for(int j=0;j<227;j++){
    float m=hash1(j+.73f);
    float x=1107-fmodf(1841*hash1(j+.117f)+t*(51+77*m),1221);
    float y=fmodf(987*hash1(j+.803f)+t*(63+151*m),646)-23;
    float g=.17f+.31f*sand+.33f*chips;
    bar({x,y},{x-3.13f*m,y+4.87f*m},.317f+.563f*m,ice,g);
 }
}
int main(int argc,char**argv){
 bay.read(1584,672);frame.read(1504,846,4);rims.read(640,640,4);
 seal.read(544,306,4);lamp.read(544,1088,4);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int i=1;i<argc;i++){
    conduct(atoi(argv[i]));mews();bike();below();pass(0);pass(1);migration();finish();
 }
}
