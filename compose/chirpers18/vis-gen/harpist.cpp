// The Harpist. A hanging garden at the towpath; bring the Lamplighter
// moth back in a different register. 05v9 d1, beats [96,228).
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main old_lamp_cli
#include "lucent.cpp"
#undef main
#pragma GCC diagnostic pop
Image wood,bells,spider,pond,sheen,bankBlur;
struct P{
 float x,y;
 P operator+(P q)const{return {x+q.x,y+q.y};}
 P operator-(P q)const{return {x-q.x,y-q.y};}
 P operator*(float a)const{return {x*a,y*a};}
 P rot(float a)const{return {x*cosf(a)-y*sinf(a),x*sinf(a)+y*cosf(a)};}
};
P at(P a,P c,float f){return a+(c-a)*f;}
float z,focus,drift,late,reach,force,jerk,wind,loose,silent;
float stop[2],flute[2],attack[2],settle,sky;
P track,head;
P screen(P a){return (a-track)*z+P{512,288};}
float hit(int part,float lo,float fallback){
 for(auto n:notes)if(n.p==part&&n.onset>=lo&&n.pitch==2)return n.onset;
 return fallback;
}
float excite[11],amplitude[11],dust[11],phase[11],pluck[11];
float bend(int i,float v){
 float l=sin(pi*v);
 float pull=(i==2?force:0);
 float shape=1-fabsf(v-.52f)*1.972f;
 return l*(sin(phase[i]+v*9.417f)*amplitude[i]+3.74f*sin(2*t+i)*wind)
    +shape*(-5*pluck[i]+pull)+.76f*l*sin(i*1.31f+t*.72f);
}
P stringAt(int j,float v){
 float x=442+j*32,top=125+62*sinf(.421f*j)-3*j,bottom=439-13*sq((x-581)/164);
 return {x+bend(j,v),top+v*(bottom-top)};
}
void music(int k){
 clockwork(k);canal=b>=85.285f;
 attack[0]=hit(POST,13,14.56f);attack[1]=hit(POST,62,64.31f);
 stop[0]=hit(WAKE,16,17.03f);stop[1]=hit(WAKE,66,66.53f);
 flute[0]=hit(KITE,17,17.5075f);flute[1]=hit(KITE,67,67.27f);
 settle=hit(KITE,126,127.785f);
 float prev=s(1.31f,11,b),open=s(17,30,b),slide=s(30,43,b),macro=s(45,54,b);
 float duet=s(54,63,b),free=s(flute[1],79,b),shore=s(80,94,b);
 silent=s(96,109,b);
 late=s(110,124,b);
 wind=.27f+.43f*echo+.38f*rush;
 drift=3.51f*sinf(t*.71f)+.663f*boot+.571f*reed;
 focus=s(40,50,b)*s(64,53,b);
 loose=s(56.56f,67.27f,b);
 sky=s(24,49,b);
 z=2.56f-.91f*prev-.793f*open+.382f*slide+1.41f*macro-1.626f*duet
   +.463f*free-.509f*shore+.494f*late+.046f*plink;
 track={563-175*prev+111*open+86*slide+17*macro-107*duet+179*free-162*shore-161*late,
        268+24*prev+6*open-96*slide+23*macro+58*duet-116*free+133*shore+4*late};
 track.x+=7*sinf(.48f*t)+2*thread;
 track.y+=drift;
 head={302+17*sinf(t*.617f)+10*bass+12*tooth,325+6*cosf(t*1.117f)+7*boot-14*tooth-9*snap+26*silent-25*late};
 reach=force=jerk=0;
 for(int i=0;i<2;i++){
    float p=attack[i],f=flute[i],bow=stop[i];
    float pull=s(p-.61f,p+.22f,b)*s(f+.184f,f,b);
    float stroke=s(bow,f,b);
    float tension=(i?1.f:-1.f)*(13+23*stroke)*pull;
    force+=tension;
    jerk+=s(0,.066,b-f)*expf(-max(0.f,b-f)*1.91f)*sinf((b-f)*27)*(i?-1:1);
    reach+=pull;
 }
 for(int i=0;i<11;i++){
   amplitude[i]=dust[i]=pluck[i]=excite[i]=0;
   phase[i]=t*(14+i*1.17f);
 }
 for(auto n:notes){
    float u=b-n.onset;
    if(u<0||u>=n.hold+5.1f||n.pitch<0)continue;
    int i=(n.pitch+((n.p==KITE||n.p==FAR)?4:0))%11;
    float f=n.vel*s(0,.063f,u)*expf(-max(0.f,u-n.hold*.456f)/.697f);
    amplitude[i]+=f*(n.p==PAWL?9:3.7f);
    excite[i]+=f;
    if(n.p==POST||n.p==PAWL)pluck[i]+=f;
    if(n.p==KITE||n.p==WAKE)dust[i]+=f;
 }
 amplitude[2]+=jerk*11;
 if(b>settle)head.y-=26*s(settle,settle+1.72f,b);
}
void scenery(){
 float u0=149-32*sinf(.143f*t)+.193f*track.x,rate=1.02f-.102f*(z-1);
 for(int y=0;y<H;y++){
    float v=54+rate*.794f*y+.184f*track.y;
    for(int x=0;x<W;x++){
       float u=u0+x*rate;
       float wet=s(371,419,v);
       float q=wet*(1+.683f*wave+.639f*bass);
       float a=u+q*2.17f*sinf(.092f*v+.022f*u+2.41f*t);
       float d=v+q*1.883f*sinf(.173f*v+.016f*u+3.11f*t);
       C c=sheen.get(a,d)*C{.521,.711,.874};
       C e=bankBlur.get(a+82,d);
       float bright=s(153,244,c.r);
       pic[y*W+x]=mix(c+opal*(bright*.227f),e*1.221f,sky)*(.861f+.164f*air);
    }
 }
 for(int k=0;k<32;k++){
    float h=hash1(k*1.163f);
    float x=1117*h-116+64*cosf(k+.104f*t),y=57+357*hash1(k+.613f)+7*sin(.922f*t+k);
    disk(x,y,5+21*h,k%4?opal:ice,(.044f+.138f*plink+.114f*air)*sq(sinf(k+t*.67f)),.81f);
 }
}
void plate(Image& im,P pos,float width,float a,C hue,bool actor=false){
 float scale=im.w/width,co=cosf(a)*scale,si=sinf(a)*scale;
 float h=width*im.h/im.w;
 float rx=width*.5f+abs(sinf(a))*h*.5f,ry=h*.5f+abs(sinf(a))*width*.5f;
 float blink=0;
 if(actor)for(float k:{12.3f,28.41f,42.34f,62.17f,70.26f,92.44f,107.03f,125.17f})
   blink+=s(.34f,.046f,abs(b-k));
 for(int y=max(0,int(pos.y-ry));y<min(H,int(pos.y+ry+1));y++)
 for(int x=max(0,int(pos.x-rx));x<min(W,int(pos.x+rx+1));x++){
    float u=im.w*.5f+co*(x-pos.x)+si*(y-pos.y),v=im.h*.5f-si*(x-pos.x)+co*(y-pos.y);
    if(u<1||v<1||u>im.w-2||v>im.h-2)continue;
    if(actor){
       float eye=s(94,72,hypotf(min(abs(u-546),abs(u-704)),v-261));
       u-=(7*cosf(.743f*t)+9*reach)*eye;v+=eye*((v-261)*blink*3.17f+11*late+6*plink);
       float m=powf(sat((v-349)/108),2)*s(426,293,u);
       v+=m*12.31f*sinf(.031f*u+t*4.1f+thread);
       u-=s(372,131,u)*s(338,412,v)*17*sinf(3.72f*t+v*.029f);
    }
    float alpha;
    C c=im.get(u,v,&alpha);
    if(alpha<.004f)continue;
    float value=s(121,201,c.r);
    if(&im==&wood||&im==&bells)alpha*=s(0,33,min(min(u,im.w-u),im.h-v));
    auto& o=pic[y*W+x];o=mix(o,c*hue+opal*(value*(.073f+.16f*chain+.081f*echo)),alpha);
 }
}
void limb(P a,P b,float w,C c){
 a=screen(a);b=screen(b);
 w*=z;
 if(min(a.x,b.x)>W+w||max(a.x,b.x)<-w||min(a.y,b.y)>H+w||max(a.y,b.y)<-w)return;
 auto d=b-a;
 float len=sq(d.x)+sq(d.y)+.00011f;
 for(int j=max(0,int(min(a.y,b.y)-w-1));j<min(H,int(max(a.y,b.y)+w+2));j++)
 for(int i=max(0,int(min(a.x,b.x)-w-1));i<min(W,int(max(a.x,b.x)+w+2));i++){
    float along=sat(((i-a.x)*d.x+(j-a.y)*d.y)/len);
    float dx=i-a.x-along*d.x,dy=j-a.y-along*d.y;
    float rad=hypotf(dx,dy);
    if(rad>w+1)continue;
    float glow=lor((dy+dx*.61f+w*.49f)/(w*.22f));
    auto& o=pic[j*W+i];o=mix(o,c*(1-.28f*rad/w)+gold*(.329f*glow),s(w+.72f,w-.47f,rad));
 }
}
void paw(P a,P u,P end,float size){
 C fawn{126,58,29},dark{47,25,32};
 limb(a,u,size,dark);
 limb(at(a,u,.25f),at(a,u,.531f),size+.17f,fawn);
 limb(at(a,u,.363f),at(a,u,.426f),size+.39f,opal);
 limb(u,end,size*.711f,dark);
 limb(at(u,end,.16f),at(u,end,.317f),size*.827f,fawn);
 limb(u,u,size*1.21f,fawn);
 limb(end,end,size*.87f,opal);
}
void sit(){
 for(int i=0;i<4;i++){
    float f=sin(t*2.1f+i*1.72f);
    float x=213+48*i, y=446-i*13+3.31f*f;
    P joint={x-43+7*boot,322+9*f+21*i};
    paw(head+P{-29.f+i*13,11},joint,{x,y},6.3f);
 }
 for(int i=0;i<2;i++){
    P shoulder=head+P{-38.f,11.f};
    P knee={187+27.f*i,251+31.f*i+10*reed-7*thread};
    paw(shoulder,knee,{127+11.f*i,383+18.f*i+11*cosf(t+i)},4.76f);
 }
 plate(spider,screen(head),297*z,-.071f+.031f*cosf(t*2.61f)-.147f*reach-.074f*plink+.199f*silent,C{1.043,.971,.983},true);
 for(int i:{1,0}){
   int j=i?0:2;
   P end=stringAt(j,i?.817f:.52f);
   float release=s(flute[0],flute[0]+.7,b)*s(attack[1],attack[1]-1.24f,b);
   if(!i)end.x-=release*(34+24*reed);
   end.y+=i?-14*thread:-18*jerk;
   P knee=head+P{109+13.f*i+9*tooth,i?71.f:22.f-55*reach-26*echo};
   paw(head+P{67,24},knee,end,5.44f);
   if(!i){auto p=screen(end);disk(p.x,p.y,z*4,ice,.216f+.293f*tooth,2.14f);}
 }
}

void rain(P p,float r,float glow,bool gear=false){
 if(p.x< -r||p.x>=W+r||p.y< -r||p.y>=H+r)return;
 float power=.19f+.21f*glow;
 for(int j=max(0,int(p.y-r-2));j<min(H,int(p.y+r+2));j++)
 for(int i=max(0,int(p.x-r-2));i<min(W,int(p.x+r+2));i++){
    float u=(i-p.x)/r,v=(j-p.y)/r,q=u*u+v*v;
    if(q>1.04f)continue;
    C c=mix(pond.get(791-417*u,373-311*v),mist.get(868-456*u,339-291*v),sky);
    if(gear){
        float a;P pin=P{u*387,v*387}.rot(.47f+bearing);
        C m=cog.get(400+pin.x,400+pin.y,&a);
        c=mix(c,m,.78f*a);
    }
    float glint=lor(89*(sq(u+.39f)+sq(v+.473f)))+lor(116*(sq(u-.39f)+sq(v-.513f)));
    auto &o=pic[j*W+i];o=mix(o,c*.81f+ice*(.463f*lor((q-.831f)*12)+glint*1.18f)+opal*(power*sq(q)),.831f*s(1.041f,.846f,q));
 }
 disk(p.x,p.y,r,ice,.028f*glow,1.38f);
}
void harp(){
 plate(wood,screen({512,288}),1024*z,0,C{1.011,.946,.883});
 for(int i=0;i<11;i++){
    P top=screen(stringAt(i,0)),end=screen(stringAt(i,1));
    float len=end.y-top.y;
    for(int y=max(0,int(top.y));y<min(H,int(end.y+1));y++){
       float v=(y-top.y)/len;
       float x=screen(stringAt(i,v)).x;
       float light=lor((v-.596f-.376f*cosf(i+1.84f*t))/ .053f);
       float w=(i==2?1.2f:.69f)*z;
       for(int k=max(0,int(x-w-2));k<min(W,int(x+w+3));k++){
         float d=abs(k-x);
         C c=i==2?opal:ice;
         auto& o=pic[y*W+k];
         o=mix(o,c*(.87f+.211f*light+.32f*excite[i]),s(w+.791f,w-.574f,d)*(.572f+.298f*sat(excite[i])));
       }
    }
    disk(top.x,top.y,6*z,gold,.57f*excite[i],2.73f);
    disk(end.x,end.y,6*z,ice,.49f*dust[i],2.41f);
    for(int k=0;k<4;k++){
       float u=.12f+.21f*k+hash1(41*i+k)*.137f+.051f*sinf(.53f*t+i*3.9f);
       float r=1.51f+hash1(i*7+k)*3.33f;
       rain(screen(stringAt(i,u)),r*z,.51f+chain);
    }
 }
 // The long, nearly still pull visible for the whole duration of Wake.
 for(int i=0;i<2;i++){
    float first=stop[i],last=flute[i];
    float u=s(first,last,b),e=s(attack[i],first,b)*s(last+1.41f,last,b);
    if(e<=0)continue;
    for(int j=0;j<23;j++){
       float f=sat(u-j*.016f);
       P p=screen(stringAt(2,.52f-.47f*f));
       disk(p.x,p.y,z*(j?1.69f:6.117f),j?ice:sun,e*(j?.097f:.86f),2.13f);
    }
 }
}
void carry(){
 // A moth clings to the pair of harp pins at first. The second D lifts
 // her by the abdomen and she carries the note off into the canal.
 float approach=s(23,41,b),fall=s(45,attack[1],b);
 float take=s(flute[1],78,b);
 float tug=s(attack[1],stop[1],b)*s(flute[1]+.69f,flute[1],b);
 float spin=s(67.27f,73,b);
 float show=s(18,32,b);
 P rest=stringAt(6,.27f);
 P fly=at(rest+P{34,-121+119*approach},P{674,278},fall);
 fly.x+=13*sinf(t*1.872f)+46*tug;
 fly.y-=28*flutter+14*wave;
 fly=at(fly,{659+129*cosf(1.191f*t),161+52*sinf(2.45f*t)},take);
 P pos=screen(fly);
 float soon=s(79,85.285f,b);
 pos=at(pos,{669,188},soon);
 float size=z*(.129f+.068f*approach+.167f*fall+.098f*take)*show;
 size+=(.481f-size)*soon;
 float theta=-.241f+.331f*sin(t*1.476f)+.621f*tug;
 float wing=.382f+.25f*loose+.421f*flutter+.077f*chain+.16f*sin(t*3.177f)+.23f*spin*sinf(14*t);
 theta+=(.224f*sinf(1.41f*t)-theta)*soon;
 wing+=(.671f+.31f*sinf(6*t+ratchet)-wing)*soon;
 float taut=s(48,57,b)*s(69,flute[1],b);
 if(taut>0){
    P a=screen(stringAt(2,.52f));
    P end=pos+P{0,166*size}.rot(theta);
    for(int j=0;j<475;j++){
       float u=j/474.f;
       P f=at(a,end,u);
       f.y+=(1-tug)*27*z*sinf(pi*u)+2*jerk*sinf(16*u);
       disk(f.x,f.y,z*.91f,opal,.194f*taut);
    }
 }
 if(show>0){
    insect(pos.x,pos.y,size,theta,wing,false);
    disk(pos.x,pos.y,21*size,sun,flutter+.071f,2.771f);
 }
 // Reflected mechanism within a bead at the very start and again in
 // extreme closeup on the first Pawl pluck.
 float zoom=s(0,9,b);
 P hero=screen(stringAt(4,.528f));
 rain(hero,(33-17*zoom+13*tooth)*z,1+thread);
 P lens=screen(stringAt(7,.61f));
 rain(lens,(11+22*focus+3*chip)*z,echo+plink,true);
}
void pollen(){
 for(int i=0;i<317;i++){
    float m=hash1(i*91.71f);
    float x=1128-fmodf(1421*hash1(i*.336f)+t*(7+21*m),1226);
    float y=622-fmodf(hash1(i+516)*769+t*(9+18*m),694);
    float a=sq(.53f+.447f*cosf(i+1.717f*t));
    disk(x,y,.36f+1.297f*m,i%2?opal:ice,a*(.21f+.372f*snap+.246f*chip+.171f*reed),1.41f);
 }
}
void longshore(){
 // Into the Lamplighter's world. Keep the new Pawl plucks and flute
 // centred on their new positions and reunite the two over the reeds.
 float u=b-85.285f,old=b;
 b=old-48;
 t=b/2.2f;canal=true;nightfall=s(66,69,b);
 auto original=notes;
 for(auto& n:notes)n.onset-=48;
 water();
 notes.swap(original);
 b=old;t=old/2.2f;
 float shrink=s(84,101,b),left=s(95,114,b),returning=s(113,settle,b);
 float x=587+82*cosf(.438f*u)-89*left+148*returning;
 float y=189+51*sinf(.417f*u)-14*wave-24*flutter+117*left-29*returning;
 float scale=.48f-.312f*shrink+.068f*returning;
 float angle=.224f*sinf(1.41f*t)+.21f*flutter;
 float wing=.671f+.31f*sin(6*t+ratchet)+.137f*flutter;
 insect(x+12,779-y,scale,-angle,wing,true);

 float frame=s(95,114,b);
 if(frame>0){
    
    z=1.006f+.071f*returning;
    track={648+(1-frame)*462-134*returning,-204+499*frame+13*returning};
    head={304+5*boot,329-35*s(settle,settle+1.79f,b)};
    harp();
    sit();
    plate(bells,{512,949-658*frame+3*reed},1118,.013f*cosf(t),C{.81,.812,.896});
    P start=screen(head+P{47,-28});
    float light=s(settle-1,settle,b);
    // A strand is played from the other end now. Set it ringing until
    // the flute gives the D back to E flat at the garden gate.
    if(light>0){
       float d=s(settle,settle+2.9525f,b);
       for(int k=0;k<541;k++){
          float g=k/540.f;
          P q=at({x,y},start,g);
          q.y-=95*sinf(pi*g)-6*sinf(g*17-9*t)*sin(pi*g)*d;
          disk(q.x,q.y,.93,ice,.188f*light*s(1,.74,d));
       }
       disk(start.x,start.y,8,opal,d*.46f,3);
    }
    for(int k=0;k<49;k++){
       float r=sat(s(settle,settle+2.9525f,b)-.0047f*k);
       P q=at({x,y},start,r);q.y-=95*sinf(pi*r);
       disk(q.x,q.y,k?1.77f:6,sun,light*(k?.074f:.73f),1.731f);
    }
 }
 insect(x,y,scale,angle,wing,false);
}
int main(int argc,char**argv){
 mist.read(1584,672);bankBlur.read(1584,672);moon.read(1152,648,4);cog.read(800,800,4);
 wood.read(1280,720,4);bells.read(1104,621,4);spider.read(1024,576,4);
 pond.read(1376,768);sheen.read(1376,768);
 Note n;while(scanf("%d%f%f%f%d",&n.p,&n.onset,&n.hold,&n.vel,&n.pitch)==5)notes.push_back(n);
 for(int i=1;i<argc;i++){
   music(atoi(argv[i]));
   if(b<85.285f){
     scenery();harp();sit();carry();
     plate(bells,screen({512+4*sinf(.719f*t),284}),max(1328.f,1131*z),.014f*sinf(t*.941f),C{.99,.916,.897});
   }else longshore();
   pollen();finish();
 }
}
