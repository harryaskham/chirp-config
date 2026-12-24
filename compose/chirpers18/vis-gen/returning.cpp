// The Returning. Hinges of paper and light. Reuse the articulated swift,
// stock, finishing pass and signal head from After You, never its score.
// The included program relies on the implicit return from main.
// It is renamed and never called.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main oldcrossing
#include "again.cpp"
#undef main
#pragma GCC diagnostic pop
struct Mip{
 Image levels[5];
 float width,height;
 void make(Image& im,float x,float y,float w,float h,int basis=1024){
    width=w;height=h;
    float r=im.w/float(basis);
    auto& tex=levels[0];
    tex.init(int(w*r),int(h*r));
    for(int j=0;j<tex.h;j++)for(int i=0;i<tex.w;i++)tex.at(i,j)=im.at(i+int(x*r),j+int(y*r));
    for(int k=1;k<5;k++){
       Image &z=levels[k-1],&a=levels[k];a.init(z.w/2,z.h/2);
       for(int j=0;j<a.h;j++)for(int i=0;i<a.w;i++)
          a.at(i,j)=(z.at(2*i,2*j)+z.at(2*i+1,2*j)+z.at(2*i,2*j+1)+z.at(2*i+1,2*j+1))*.25f;
    }
 }
 void read(int w,int h){
    Image im;readplate(im,w,h);make(im,0,0,1024,576);
 }
 Image& level(float w){int i=0;while(i<4&&levels[i].w>w*1.637f)i++;return levels[i];}
}book,house[4],balcony,tree[2],hedge,pendant,home[4];
Image first;
Mip bus,moth[2],coin;
float z,theta,t,drift,raise,span,flyby,swing,glow,booklet,wake,fan,green,amber,last;
P eye,crown;
const C pearl{255,227,174};
float arc(float a,float b){return sinf(pi*ramp(a,b,beat));}
float motion(float a,float b,float c,float d){
 return ramp(a,b,beat)*ramp(d,c,beat);
}
P show(P p){return P{640,360}+((p-eye)*z).rotate(theta);}
P local(float x,float y){return show(crown+P{x,y});}
void print(Mip& m,P pos,float width,float depth,float rot,float light=1,float opacity=1,
           P pin={.5,.5},float skew=0){
 if(width<1||abs(depth)<.9f||opacity<.002f)return;
 auto& a=m.level(width*min(1.f,sqrtf(abs(depth/width*m.width/m.height))));
 P u=P{width,0}.rotate(rot),v=P{skew,depth}.rotate(rot);
 float det=u.det(v);
 P mid=pos+u*(.5f-pin.x)+v*(.5f-pin.y);
 float rx=.5f*(abs(u.x)+abs(v.x))+1,ry=.5f*(abs(u.y)+abs(v.y))+1;
 int l=max(0,int(mid.x-rx)),r=min(W,int(mid.x+rx+1));
 for(int j=max(0,int(mid.y-ry));j<min(H,int(mid.y+ry+1));j++)
 for(int i=l;i<r;i++){
    P q={i-pos.x,j-pos.y};
    float x=q.det(v)/det+pin.x,y=u.det(q)/det+pin.y;
    if(x<0||x>=1||y<0||y>=1)continue;
    C c=a.get(x*a.w-.5f,y*a.h-.5f);
    auto& o=film.at(i,j);
    o=o*(1-c.a*opacity)+c*(light*opacity);
 }
}
struct Fold{
 float c,b,late,span,lit,turn,latch,drop;
 P sill,window;
}fold[4];
float timing(int lane,int tick){
 for(auto q:notes)if(q.part==lane&&abs(q.t*96-tick)<.01f)return q.t;
 return 900;
}
float value(int lane,int tick){
 for(auto q:notes)if(q.part==lane&&abs(q.t*96-tick)<.01f)return q.v;
 return 0;
}
void expose(int frame){
 hear(frame/15.f);t=frame/27.f;
 green=ramp(0,.22f,beat-timing(Wire,7297));
 amber=ramp(0,.27f,beat-timing(Wire,6961))*(1-green);
 last=ramp(0,.384f,beat-timing(Light,7328));
 drift=sin(.811f*t)*21+15*ring(Intake);
 raise=ramp(2.3f,15.91f,beat);
 swing=.041f*sin(t*.583f)+.022f*ring(Rock)-.017f*ring(Iris);
 span=1136+32*ring(Bloom);
 wake=ring(Thumb)+hit(Heel)*.361f;
 fan=ramp(2,11,beat);
 crown={640+drift,784-raise*314+13*sinf(t*1.148f)+5*wake};
 P focus=crown+P{0,-126};
 z=1.013f;
 float begin=ramp(0,15.76f,beat);
 float skim=arc(0,15.76f);
 focus=mix(P{604+95*sinf(t*.842f),306+51*skim},focus,begin);
 z+=.932f*skim;
 int ca[]={Tip,Tip,Paper,Light},ba[]={Paper,Tip,Tip,Light};
 int trail[]={2228,3692,5187,6961};
 for(int k=0;k<4;k++){
   auto& g=fold[k];
   int start=1536*(k+1),ticks=50-8*k;
   int ct=start+146,bt=start+224;
   float at=timing(ca[k],ct),answer=timing(ba[k],bt);
   g.c=timing(Vessel,ct+ticks);g.b=timing(Vessel,bt+ticks);
   g.late=timing(k==3?Wire:Vessel,trail[k]);
   g.span=ticks/96.f;
   float elapsed=max(0.f,beat-g.c);
   g.turn=(ramp(.0f,.542f,elapsed)+.103f*sinf(9*elapsed)*expf(-elapsed*1.394f))*
       sat(value(ca[k],ct)*4);
   g.latch=ramp(0,.311f,beat-g.b)*sat(value(ba[k],bt)*4);
   g.drop=ramp(0,.876f,beat-g.late);
   g.lit=motion(at,g.c,g.b,g.b+.8f)+.44f*motion(answer,g.b,g.b+.35f,g.b+.792f);
   g.sill=crown+P{(k-1.5f)*217+(k>1?28:-28),-23.f+(k==0||k==3?-6:18)};
   g.window=g.sill+P{0,-142};
   float close=motion(at-3.062f,at+1.04f,k==3?68.51f:g.late+.36f,k==3?72.15f:g.late+5.711f);
   float bias=k==0?1.17f:k==1?1.615f:k==2?.96f:1.49f;
   focus=mix(focus,g.window+P{45*cosf(k*2.1f),-29+36*arc(g.c,g.c+6)},close*.849f);
   z+=bias*close;
   released[k]=g.latch;
 }
 float ride=motion(23.2f,24.921f,29.78f,32.691f);
 float sail=motion(38.45f,39.984f,44.561f,47.24f);
 float over=motion(54.18f,56,60.664f,63.25f);
 focus=mix(focus,crown+P{-373+559*ramp(23.2f,33.71f,beat),-18},ride);
 focus=mix(focus,fold[1].window+P{24,-38},sail);
 focus=mix(focus,fold[2].window+P{98,-121},over*.88f);
 z+=(2.26f-z)*ride+(1.878f-z)*sail+(1.654f-z)*over;
 float final=ramp(77.17f,79.933f,beat);
 float signal=motion(68.49f,72.496f,75.62f,77.44f);
 z+=signal*.82f;
 focus=mix(focus,crown+P{3,-118},signal);
 // Camera enters through the cut-out, the inversion of the 01 shot.
 // Express its screen coordinates in terms of units on the page.
 float arrive=ramp(76.04f,78.18f,beat);
 float magnify=327.36f/(172.455f*.16834f);
 P aim=fold[3].sill+P{0,-.495f*288};
 eye=mix(focus,aim,arrive);
 z=expf(logf(z)*(1-final)+final*logf(magnify));
 theta=swing*(1-final)-.1266f*final;
 eye=eye-(P{51.6f,-65.4f}*(final/z)).rotate(-theta);
 glow=ring(Light)*.28f+ring(Paper)*.439f+.41f*ring(Vessel);
 flyby=ramp(0,15.1f,beat);
 booklet=ramp(77.11f,79.88f,beat);
}
void sunrise(){
 float mag=1.046f+.083f*(z-1);
 float energy=.736f+.16f*ring(Wrist)+.143f*ring(Wash)+.134f*ring(Intake);
 float shift=sin(t*.37f)*8;
 for(int j=0;j<H;j++){
    float y=384+(j-360)/mag+shift;
    float wet=ramp(434,502,y);
    float flutter=wet*(.862f+1.61f*hit(Wood)+3*hit(Brush)+.63f*wake);
    for(int i=0;i<W;i++){
       float x=688+(i-640)/mag+(eye.x-640)*.071f;
       float r=sinf(.247f*y+.019f*x+beat*2.4f);
       C c=art[0][0].get(x+r*flutter,y+.336f*flutter*r);
       float key=ramp(141,233,c.r)*ramp(19,117,c.r-c.b);
       film.at(i,j)=c*energy+gold*(key*(.153f+.464f*ring(Box)+.32f*hit(Fret)));
    }
 }
 for(int j=0;j<319;j++){
    float s=hash1(j+1);
    P pt={fmodf(2431*hash1(j*7)+t*(11+19*s),1376)-48,
          791-fmodf(799*hash1(j*23)+t*(13+29*s),845)};
    spark(film,pt,.741f+1.714f*s,pearl*(.081f+.26f*hit(Brush)+.37f*hit(Paper)+.078f*sinf(t*3+j)));
 }
}
void garden(){
 P at=show(crown);
 float width=span*z;
 print(book,at,width,width*.5625f,theta,.884f+.119f*ring(Thumb)+.081f*hit(Wood));
 for(int i=0;i<4;i++){
    float r=fold[i].drop;
    if(r<.01f)continue;
    float x=-442+i*295.f;
    P p=local(x,-49);
    print(tree[i%2],p,161*z,298*z*r,theta+.061f*sinf(2*t+i),.934f,1,{.5,.95});
 }
}
void facade(int i){
 auto p=fold[i];float open=p.turn;
 float c=cosf(pi*.5f*open),r=sinf(pi*.5f*open);
 float h=288*z*(.114f*c+r),w=226*z;
 float skew=c*51*z*(i>=2?-1:1);
 P foot=show(p.sill);
 if(open<=0){
    pool(film,foot,z*41,gold*(p.lit*.48f));
    return;
 }
 print(house[i],foot,w,h,theta,.484f+.479f*open+.181f*p.lit,1,{.5,550/576.f},skew);
 P pane=foot+P{-.495f*skew,-.495f*h}.rotate(theta);
 float bright=.914f+.171f*ring(Bloom)+.196f*p.lit+.119f*hit(Wood);
 float step=ramp(p.b-.116f,p.b+.371f,beat)*p.latch;
 if(step>.001f){
    float l=step*(i==3?.921f:1);
    print(home[i],pane,121*z*l,.235f*h,theta,bright,step,{.5,.5},skew*.235f);
    if(i==3&&step>.99f){
       float mag=327.36f/(172.455f*.16834f);
       float ratio=mag/z;
       float rot=-theta-.1266f;
       float co=cosf(rot)*ratio,sn=sinf(rot)*ratio;
       int r=int(72*z);
       for(int y=max(0,int(pane.y)-r);y<min(H,int(pane.y)+r);y++)
       for(int x=max(0,int(pane.x)-r);x<min(W,int(pane.x)+r);x++){
          float u=691.6f+co*(x-pane.x)-sn*(y-pane.y);
          float v=294.6f+sn*(x-pane.x)+co*(y-pane.y);
          if(u<0||v<0||u>1279||v>719)continue;
          float edge=min({u,1279-u,v,719-v});
          float a=ramp(0,133*(1-booklet)+.221f,edge);
          auto& px=film.at(x,y);
          px=mix(px,first.get(u,v)*(.87f+.113f*booklet),a);
       }
    }
 }
 for(int side:{-1,1}){
    P corner=pane+P{side*61*z,0}.rotate(theta);
    spark(film,corner,2.166f*z,pearl*(p.lit+.48f*hit(Fret)));
 }
 pool(film,pane,79*z,gold*(.11f*step+.16f*p.lit));
 // Rain from the gutters hangs on Print, and falls on the long C.
 if(i<3){
    float d=beat-p.late;
    if(d>0&&d<4.11f){
       for(int k=0;k<58;k++){
          float u=d-1.29f*hash1(k+13);
          if(u<0)continue;
          float x=(k%2?1:-1)*(101+31*hash1(k+5)*u);
          P q=show(p.sill+P{x,-189+82*u*u});
          spark(film,q,z*(.94f+hash1(k*3)),cold*(ramp(2.31f,.39f,u)*(.59f+.32f*hit(Brush))));
       }
    }
 }
}
void gate(){
 float bridge=fold[1].drop;
 if(bridge>.01f){
    P p=local(0,88);
    print(balcony,p,158*z,198*z*bridge,theta,1,1,{.5,.982f});
    for(int i:{1,-1})pool(film,p+P{63.f*i*z,-143*z*bridge}.rotate(theta),26*z,gold*(.237f+.417f*ring(Thumb)));
 }
 for(int i=0;i<4;i++){
    float r=fold[i].drop;
    P p=show(fold[i].sill+P{0,53});
    print(hedge,p,208*z,44*z*r,theta,.924f,1,{.5,.962f});
    P treeAt=p+P{(i%2?89.f:-89.f)*z,-16*z}.rotate(theta);
    float open=ramp(0,.778f,r);
    print(tree[i%2],treeAt,68*z,99*z*open,theta+.048f*sinf(t*2+i),.994f,1,{.5,.916f});
 }
}

void jewel(P pos,float width,float a,float brightness,int i){
 print(pendant,pos,width,width*.5625f,a,brightness);
 P mid=pos+P{0,-.009f*width}.rotate(a);
 float r=width*.104f;
 auto& h=home[i].level(r*2);
 if(r<1)return;
 for(int j=max(0,int(mid.y-r-1));j<min(H,int(mid.y+r+1));j++)
 for(int l=max(0,int(mid.x-r-1));l<min(W,int(mid.x+r+1));l++){
    float x=(l-mid.x)/r,y=(j-mid.y)/r;
    float d=sq(x)+sq(y);if(d>1)continue;
    float lens=sqrtf(1-d);
    C col=h.get(h.w*(.5f+x*(.47f-.176f*lens)),h.h*(.5f+y*(.46f-.144f*lens)));
    float q=x+y+.89f+.109f*sin(t*3.71f);
    film.at(l,j)=col*brightness+cold*(.31f/(1+sq(q*13))+.21f*(1-lens));
 }
 spark(film,mid+P{-.42f*r,-.644f*r},.093f*r,pearl*(.89f+.57f*hit(Light)));
}
void messenger(){
 // An unbroken approach; the little ring contains the last room, not
 // a copy of the street. Turn the point of view around at the gutter.
 if(beat>16.31f)return;
 float f=flyby;
 float size=586+117*arc(0,11)-351*f;
 P p={758-14*beat+1162*ramp(10,16.31f,beat),342+48*sinf(beat*.641f)-224*f};
 float rot=-.119f+.184f*sinf(.718f*t);
 profile(film,p,size,rot);
 float r=ramp(10,15.94f,beat);
 P bell=p+P{.067f*size,.177f*size}.rotate(rot+.34f*sinf(beat));
 P pos=mix(bell,show(fold[0].window),r);
 pos.y-=91*sin(pi*r);
 jewel(pos,(.651f*size)*(1-r)+128*r,.13f*cosf(beat*1.11f),1.041f+glow,0);
}
void deliver(){
 for(int i=0;i<4;i++){
    Fold f=fold[i];
    float rel=beat-f.c;
    if(rel<-6||rel>3.86f)continue;
    float pass=ramp(f.c-4.463f,f.c+3.29f,beat);
    P focus=show(f.window);
    float size=(168+191*sinf(pass*pi))*powf(z,.284f);
    P up=focus+P{1776*pass-873,-158+59*sinf(pass*4.83f)};
    if(i>0)profile(film,up,size,-.241f+.554f*pass);
    float fall=ramp(-f.span,0,rel);
    float answer=ramp(f.b-f.span,f.b,beat);
    float lower=i==0?0:1;
    float flick=f.c-f.span;
    float light=motion(flick-.8f,flick,f.b+.021f,f.b+.498f);
    P start=i?up+P{.06f,.151f}*size:focus;
    float first=ramp(16.305f,17.292f,beat);
    if(i==0){
       if(beat<16.31f)continue;
       start=focus+P{-87*z,-69*z}*first;
    }
    P pin=focus+P{0,-34*z*lower};
    P end=mix(pin,focus,answer);
    P q=mix(start,end,fall);
    q.y-=67*z*sin(pi*fall);
    float r=(1-f.latch)*(128+32*light)*(.374f+.626f*z);
    if(r>1)jewel(q,r,-.273f*sinf(beat*1.346f)*(1-answer),.988f+glow,i);
    for(int k=0;k<62;k++){
       float u=hash1(k*19),a=2*pi*hash1(k*31+71);
       float d=beat-f.b-u*.443f;
       if(d<=0||d>2.742f)continue;
       P speck=focus+P{cosf(a)*(44+73*u)*d,sinf(a)*62*d+21*d*d}*z;
       spark(film,speck,z*(1.07f+u),mix(cold,gold,u)*(.682f*ramp(2.563f,.27f,d)));
    }
 }
}
// Three longer C echoes turn into small, independent stories in the street.
void callers(){
 float start=fold[0].late;
 float d=beat-start;
 if(d>0&&d<11){
    float u=ramp(0,10.61f,d);
    float rise=ramp(0,1.31f,d);
    float a=rise*ramp(10.976f,9,d);
    float x=-412+629*u;
    float v=abs(x)/(span*.461f);
    float y=(90-78*powf(max(0.f,sinf(pi*v)),.53f)-31*v)*span/1024-11+1.33f*sinf(17*d)-3*hit(Heel);
    P foot=local(x,y);
    float tilt=theta+(x<0?1:-1)*.241f*cosf(pi*v)+.022f*sinf(17*d);
    float w=141*z*a;
    if(w>2){
       for(int k=0;k<31;k++){
          P pt=foot+P{(k-15)*.024f*w,-.014f*w}.rotate(tilt);
          spark(film,pt,.99f*z,pearl*(.09f+.291f*hit(Wood)));
       }
    }
    print(bus,foot,w,w*.5625f,tilt,1,1,{.5,.836f});
    P light=foot+P{.372f*w,-.09f*w}.rotate(tilt);
    spark(film,light,2.3f*z*a,pearl*(.67f+.39f*ring(Wrist)));
    for(int j=0;j<34;j++){
       float phase=fmodf(d*.733f+.0773f*j,1.f);
       P smoke=foot+P{(-52-54*phase)*z,(-25-81*phase+11*sinf(j))*z};
       pool(film,smoke,z*(4+phase*13),cold*(.066f*a*(1-phase)));
    }
 }
 d=beat-fold[1].late;
 if(d>0&&d<10.114f){
    float u=ramp(0,9.91f,d);
    float flap=.114f+.886f*abs(cosf(d*5.8f+.31f*ring(Rock)));
    float a=ramp(0,.87f,d);
    float w=(73+194*u+1021*powf(u,4.2f))*a*z;
    P where=show(fold[1].window+P{103*sinf(u*6.711f)+1764*powf(u,5),-114*sinf(pi*u)+29*sinf(d*1.638f)});
    float yaw=.317f*cosf(d*.949f);
    for(int j=0;j<2;j++){
       float g=(j?1.f:-1.f);
       print(moth[j],where,w*.5f*flap,w*.5625f,yaw+g*(1-flap)*.394f,1.036f,1,{1.f-j,.428f});
    }
    spark(film,where,w*.041f,pearl*(.377f+hit(Brush)));
    for(int j=0;j<76;j++){
       float p=hash1(j+918),k=fmodf(p+d*.567f,1.f);
       P z1=where+P{w*.393f*(hash1(j*28)-.5f),k*w*.568f};
       spark(film,z1,1.392f*z*a,pearl*(.419f*(1-k)));
    }
 }
 d=beat-fold[2].late;
 if(d>0&&d<10.06f){
    float u=ramp(0,9.9f,d);
    float a=ramp(0,.953f,d)*ramp(9.91f,8.241f,d);
    float w=z*(79+82*sinf(u*pi))*a;
    P pos=show(fold[2].window+P{(u-.162f)*341,-157*sinf(u*pi)-96*u-23*sinf(d*pi)});
    float face=.051f+.949f*abs(cosf(u*pi*3));
    print(coin,pos,w*face,w,theta+.16f*cosf(t),.988f+.131f*hit(Wood));
    spark(film,pos+P{w*face*.311f,-.223f*w},w*.077f,pearl*(.127f+.413f*ring(Vessel)));
    for(int k=0;k<14;k++){
       float p=fmodf(.444f*d+hash1(k),1.f);
       P star=pos+P{-p*w,(p*p-.29f*hash1(k+2))*w};
       spark(film,star,z*2*a,pearl*(1-p)*.477f);
    }
 }
}
void head(){
 // A working miniature of the light from After You grows from the fold.
 float up=ramp(64.71f,71.568f,beat);
 if(up<=.01f||beat>78.4f)return;
 P pos=local(0,30-176*up);
 float s=.269f*z*up;
 float x=pos.x,y=pos.y;
 for(int j=max(0,int(y+411*s));j<min(H,int(y+616*s));j++)
 for(int i=max(0,int(x-21*s));i<min(W,int(x+21*s));i++)film.at(i,j)=C{25,31,39}*(1+.376f*sinf((i-x)*.211f));
 Camera c{s/.216f,282-(x-640)*.216f/s,258-(y-360)*.216f/s};
 fresnel(c,green,amber,last);
}
void reflection(){
 float surface=584+11*sinf(t*1.81f)+5*wake;
 if(beat>15&&z>1.5f)return;
 float alpha=beat<15?1:ramp(1.5f,1.173f,z);
 for(int j=int(surface);j<H;j++)for(int i=0;i<W;i++){
    float depth=j-surface;
    float phase=.731f*j+.018f*i+3*t+.251f*sin(.64f*i);
    float v=(.38f+2.733f*hit(Brush)+1.119f*wake)*sinf(phase);
    float fade=ramp(167,0,depth)*alpha;
    float y=clamp(surface-1-depth*.861f+v,0.f,surface-1);
    C col=film.get(i+v*(.4f+.036f*depth),y);
    C& p=film.at(i,j);
    p=mix(p,col*.739f,fade*.697f)+pearl*(.061f*fade*sq(sinf(phase)));
 }
}
void flight(){
 float clock=beat;
 for(int j=0;j<17;j++){
    float u=hash1(j*41);
    float x=1497*ramp(3+u*3,18+8*u,clock)-140;
    if(clock>24)x=1497*ramp(46+u*13,61+u*15,clock)-140;
    float y=148+84*sinf(clock*.268f+u*.69f)+86*hash1(j+99);
    float w=7+u*12;
    for(int k=-int(w);k<=int(w);k++){
       float f=abs(k)/w;
       int m=x+k,n=y+f*w*(.392f*f-.851f*cosf(t*7.142f+j));
       if(m>=0&&m<W&&n>0&&n<H){
          film.at(m,n)=C{29,42,54};film.at(m,n-1)=mix(film.at(m,n-1),C{41,52,58},1-f);
       }
    }
 }
}
void match(int f){
 // The source is the first RGB picture before compression, including
 // the empty chair. Nothing from the opening audio is repeated.
 float q=ramp(79.76f,79.9333333f,beat);
 if(q>.003f){
    for(int j=0;j<H;j++)for(int i=0;i<W;i++){
       float e=1-.003f*(1-q);
       P u=P{(i-640)*e,(j-360)*e}.rotate(.0004f*(1-q));
       C c=first.get(u.x+640,u.y+360);
       film.at(i,j)=mix(film.at(i,j),c,q);
    }
 }
 if(f==1199){
    for(auto c:first.data){cout.put(char((unsigned char)c.r));cout.put(char((unsigned char)c.g));cout.put(char((unsigned char)c.b));}
 }else finish(f);
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 for(int i:{0,1,3,4})for(int j=0;j<(i>1?4:1);j++)art[i][j].read(j);
 readplate(lamps,560,1019);readplate(homes,1248,702);
 book.read(1536,864);
 for(int i=0;i<2;i++){
    Image g;readplate(g,1056,594);
    for(int j=0;j<2;j++)house[2*i+j].make(g,j*512+30,0,452,576);
 }
 Image h;readplate(h,1152,648);
 tree[0].make(h,8,7,292,329);tree[1].make(h,722,7,292,329);
 balcony.make(h,381,0,262,331);hedge.make(h,0,384,1024,184);
 pendant.read(1136,639);
 home[0].make(homes,442,51,361,231,1248);
 home[1].make(homes,866,51,346,239,1248);
 home[2].make(homes,869,392,336,246,1248);
 Image l;readplate(l,1152,648);
 home[3].make(l,245,132,662,394,1152);
 bus.read(704,396);
 Image d;readplate(d,1152,648);
 for(int j=0;j<2;j++)moth[j].make(d,j*512,0,512,576);
 Image penny;readplate(penny,864,864);coin.make(penny,0,0,864,864,864);
 first.init(W,H);
 vector<unsigned char> pixels(W*H*3);
 if(!cin.read((char*)pixels.data(),pixels.size()))return 4;
 int k=0;for(auto& c:first.data){c={float(pixels[k]),float(pixels[k+1]),float(pixels[k+2]),1};k+=3;}
 Note n;while(cin>>n.part>>n.t>>n.d>>n.v>>n.key)notes.push_back(n);
 film.init(W,H);soft.init(W/4,H/4);blur.init(W/4,H/4);
 for(int j=1;j<argc;j++){
    int f=stoi(argv[j]);expose(f);
    sunrise();flight();garden();
    for(int i=0;i<4;i++)facade(i);
    head();gate();messenger();deliver();callers();reflection();match(f);
 }
 return 0;
}
