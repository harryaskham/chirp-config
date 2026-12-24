// The Lending Library. First 48 beats of Inside Lane v10.
// Reuse the exact mesh, optics, water and random-access exposure of bars 13-24.
// flight.cpp defines a CLI too; only compile its functions here.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main old_study_main
#include "flight.cpp"
#undef main
#pragma GCC diagnostic pop
struct Plate:Image{
  void load(int width,int height){
    init(width,height);
    vector<unsigned char> buf(w*h*4);
    if(!cin.read((char*)buf.data(),buf.size()))throw runtime_error("plate");
    int n=0;
    for(auto &p:data){
      p={float(buf[n]),float(buf[n+1]),float(buf[n+2]),buf[n+3]/255.f};
      n+=4;
    }
  }
} books[5],maple,detail;
float hold(int id){return sound[id].hold;}
float hit(int id){return sound[id].hit;}
float bell(float u){return 1/(1+u*u);}
float cue(int id,int ordinal){
  for(auto n:notes)if(n.part==id&&ordinal--==0)return n.t;
  return 99;
}
float carryOn,catchAt,releaseAt,turn,wide,hoist,depart,wrap,hand,whisper;
P rosette,centre,bird,locket;
float z,scaleRoom,tilt,bodySize,slope;
P board(float x,float y){return rosette+P{x*z,y*z}.rotate(tilt);}
P shelf(float x,float y){return centre+P{x*scaleRoom,y*scaleRoom}.rotate(slope);}
P pen(float x,float y){return bird+P{(x-886)*bodySize/1245,(y-367)*bodySize/1245}.rotate(turn);}
void camera(){
  carryOn=cue(Long,0);catchAt=cue(Iris,0);releaseAt=cue(Thread,0);
  float pluck=cue(Thumb,2);
  hand=ramp(pluck,carryOn,beat);
  hoist=ramp(carryOn,catchAt+4,beat);
  float reach=ramp(carryOn,catchAt,beat);
  wide=ramp(cue(Bloom,0),carryOn+.8f,beat);
  depart=ramp(releaseAt+3,45.8f,beat);
  wrap=ramp(releaseAt,releaseAt+4.25f,beat);
  float open=ramp(-.33f,8,beat);
  float close=ramp(27.1f,34,beat);
  float hover=ramp(catchAt,31,beat);
  whisper=hold(Intake);
  z=328-139*open-121*wide-24*reach;
  tilt=-.127f+.087f*open+.085f*wide+.037f*sinf(beat*.27f)+.011f*hold(Under);
  rosette={692-92*open+173*wide+35*hoist,304+52*open+25*wide+745*hoist+4*hit(Step)};

  bodySize=328+154*hover+533*close-660*depart;
  turn=.079f*cosf(beat*.694f)-.12f*whisper-.064f*hover;
  bird={-244+987*ramp(19.14f,catchAt+1,beat)+82*close+1470*depart,212+22*sinf(beat*.64f)+74*close+62*depart+bodySize*.046f*stroke(.21f)};
  if(beat>45.89f){
    float d=beat-48;
    bird={100+603*ramp(-1,5,d)+29*d-336*ramp(0,-2.11f,d),312-56*cosf(d*.71f)+42*sinf(d*.95f)};
    bodySize=401;turn=.08f*cosf(d*.7f)-.11f*whisper;
  }
  locket=pen(956,386);
  scaleRoom=z*(1-.247f*reach)+34*close;

  auto base=board(0,-.03f);
  centre={base.x-110*reach+63*close+31*sinf(beat*.71f)*reach,base.y-648*hoist-43*reach+28*hover+44*close+5*hit(Paper)};
  centre.y-=36*close;
  centre=mix(centre,locket,wrap);
  scaleRoom=mix(scaleRoom,.0076f*bodySize,wrap);
  slope=mix(tilt,.084f*sinf(beat*.649f)+.035f*hold(Valve),reach);
  slope=mix(slope,turn,wrap);
}
void line(P,P,float,C,float);
void readingRoom(){
  if(beat>41)return;
  float z=scaleRoom;
  int r=int(2.58f*z);
  float co=cosf(slope),sn=sinf(slope);
  float lod=clamp(log2f(158/z),0.f,3.999f);
  int k=int(lod);float d=1.f/(1<<k);
  float window=hold(Bloom)*.49f+.31f*hold(Long);
  float flame=.461f+.644f*hold(Thumb)+.19f*hit(Wrist)+.431f*hold(Thread)+.432f*hold(Iris);
  for(int j=max(0,int(centre.y)-r);j<min(H,int(centre.y)+r);j++)
  for(int i=max(0,int(centre.x)-r);i<min(W,int(centre.x)+r);i++){
    float u=((i-centre.x)*co+(j-centre.y)*sn)/z;
    float v=((j-centre.y)*co-(i-centre.x)*sn)/z;
    float x=(576+u*172.455f)*d,y=(324+v*172.455f)*d;
    if(y<.5f||y>648*d-.5f)continue;
    C a=books[k].get(x-.5f,y-.5f),b=books[k+1].get(x*.5f-.5f,y*.5f-.5f);
    C c=mix(a,b,lod-k);
    if(c.a<.001f)continue;
    float pane=ramp(140,199,c.b)*ramp(.65f,.51f,fabsf(u));
    float lamp=bell((u-.943f)*1.79f)*bell((v+.031f)*1.73f);
    float bath=bell((u+.51f)*2)*bell((v-.291f)*1.6f);
    c=c*(.791f+.163f*hold(Long)+flame*lamp*.51f+.24f*hit(Light)*bath);
    if(pane>.002f){
      C sky=art[1][0].get(732+u*418+beat*4,463+v*259);
      c=mix(c,sky*(.729f+.23f*window)+C{16,33,61},pane*.88f);
    }
    c+=gold*(c.a*(.123f*lamp*flame+.093f*window*bath+.331f*wrap));
    auto &out=film.at(i,j);
    out=out*(1-c.a)+c;
  }
  pool(film,shelf(.94f,-.045f),z*.97f,gold*(.192f*flame));
  spark(film,shelf(.94f,.055f),z*.039f,gold*(.581f+.25f*whisper));
  // A page turns in the empty chair, curling over its spine from the fore edge.
  if(z>47){
    float on=ramp(.01f,2.3f,beat)*ramp(7.6f,3.51f,beat);
    for(int i=0;i<67;i++){
      float q=i/66.f;
      float angle=pi*(1-ramp(.01f,6.7f,beat))+.12f+.38f*on*(1-q);
      P at=shelf(-.163f+.398f*q*cosf(angle),.88f-.388f*q*sinf(angle)-.052f*on*sinf(q*pi));
      for(int j=0;j<27;j++){
        P at2=at+P{j*z*.0074f,-j*z*.0049f}.rotate(slope);
        float m=j>4&&j<23&&i%4==0&&i>11&&i<61?.33f:.92f;
        line(at2,at2,1.493f,C{237,207,147}*(.764f*m),(.28f+.721f*on)*ramp(7,3,beat));
      }
    }
  }
}
void wood(){
  if(rosette.y-z*9>H)return;
  float co=cosf(tilt),sn=sinf(tilt),macro=ramp(58,119,z);
  float blink=hit(Wrist)+hit(Light);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float u=((x-rosette.x)*co+(y-rosette.y)*sn)/z;
    float v=((y-rosette.y)*co-(x-rosette.x)*sn)/z;
    if(fabsf(v)>8.93f||u < -15.96f)continue;
    C c=maple.get(768+48*u,432+48*v);
    float m=macro*ramp(3.16f,2.73f,abs(v))*ramp(5.64f,5.31f,abs(u));
    if(m>0)c=mix(c,detail.get(676+119.014f*u,380+119.014f*v),m);
    if(c.a<.001f)continue;
    float r=sqrtf(u*u+v*v);
    float inset=ramp(2.68f,2.96f,r);
    float shine=bell((u+2.9f-1.431f*sinf(.441f*beat)+v*.24f)*1.4f);
    float shell=bell((r-3.54f)*4.3f)*bell((v-2*cosf(beat*1.28f))*1.01f);
    float flame=bell((u-.917f)*1.561f)*bell(v*.85f)*(1-inset);
    auto &o=film.at(x,y);
    c=c*(.862f+.093f*hold(Thumb)+.15f*hold(Bloom));
    c+=gold*(c.a*(.14f*shine*inset+.32f*flame+blink*shell*.68f));
    o=o*(1-c.a)+c;
  }
}
void line(P a,P b,float width,C color,float alpha){
  int n=1+int(max(abs(b.x-a.x),abs(b.y-a.y)));
  for(int k=0;k<=n;k++){
    P p=mix(a,b,k/float(n));
    for(int j=max(0,int(p.y-width-1));j<min(H,int(p.y+width+2));j++)
    for(int i=max(0,int(p.x-width-1));i<min(W,int(p.x+width+2));i++){
      float m=ramp(width+.817f,width-.381f,hypotf(i-p.x,j-p.y));
      C &o=film.at(i,j);o=mix(o,color,alpha*m);
    }
  }
}
void strings(){
  float open=ramp(0,10,beat);
  for(int k=0;k<6;k++){
    bool A=k==1;
    if(beat>30&&!A)continue;
    float fade=A?ramp(39.66f,37.01f,beat):ramp(28,21,beat);
    P a=board(-8.641f,(k-2.5f)*.326f),b=board(17.67f,(k-2.5f)*.326f);
    P left=shelf(-1.766f,-1.716f),right=shelf(1.766f,-1.716f);
    float live=0,phase=0;
    for(auto n:notes){
      if(n.part!=Thumb&&n.part!=Wrist)continue;
      int index=n.part==Thumb?(n.key=='A'?1:0):(n.key=='E'?5:n.key=='A'?2:n.key=='C'?3:4);
      if(index!=k)continue;
      float age=beat-n.t;
      if(age<0||age>2.104f)continue;
      float g=n.v*expf(-2.46f*age);
      live+=g;phase+=g*sinf(24*age);
    }
    float reach=ramp(carryOn,catchAt,beat);
    float holdOn=A?hold(Long):0;
    P fork=mix(shelf(0,-2.181f),pen(974,406),ramp(cue(Valve,0)-1.42f,catchAt+.23f,beat));
    P prev{};
    for(int j=0;j<=384;j++){
      float h=j/384.f,u=-8.641f+h*26.311f;
      float gap=ramp(7.32f,1.49f,abs(u));
      float d=1.243f+.152f*open+.137f*hand;
      float y=(k-2.5f)*.326f+(k<3?-d:d)*gap;
      P p=board(u,y);
      if(A){
        float tieIn=ramp(11.3f,carryOn,beat);
        float bend=ramp(-8.64f,-1.76f,u)*ramp(11.58f,1.76f,u);
        P q=u < -1.76f ? mix(a,left,ramp(-8.64,-1.76,u)) : u>1.76f ? mix(right,b,ramp(1.76,17.67,u)) : mix(left,right,(u+1.76f)/3.52f);
        if(abs(u)<1.76f)q=mix(q,fork,(1-abs(u)/1.76f)*reach);
        p=mix(p,q,tieIn);
        p.y+=(1-bend)*34*reach;
      }
      float amp=live+.71f*holdOn;
      float wave=sinf(phase*4+u*4.713f-beat*9.2f);
      p.y+=gap*z*.076f*(phase*sinf(6*pi*h)+wave*amp*.31f);
      float r=z*(.0052f+.00112f*k)+.267f;
      if(A)r+=reach*.761f;
      float glint=bell((h-fmodf(beat*.46f+k*.17f,1.08f))*36);
      float alpha=fade;
      if(A&&fabsf(u)>1.76f)alpha*=ramp(1,.24f,reach);
      if(j>0&&alpha>.005f&&max(p.y,prev.y)>-11&&min(p.y,prev.y)<H+11){
        C col=(k<3?gold:C{193,216,239})*(.686f+amp*.726f+.627f*glint+.1f*wave);
        line(prev,p,r+.79f,C{21,14,12},alpha*.463f);
        line(prev,p,r,col,alpha);
        if(amp>0)pool(film,p,r*6,col*(.054f*amp*alpha));
      }
      prev=p;
    }
  }
}

void rain(int surface){
  // Sand becomes water on the varnish. One glint per falling lens.
  for(int i=0;i<161;i++){
    float r=hash1(i+721),t=hash1(i+332);
    float x=hash1(i+440)*1540-64-3.63f*beat;
    float y=fmodf(894*t+beat*(44+74*r),793)-63;
    if(y>surface)continue;
    float w=.81f+1.621f*r;
    float q=(.216f+.53f*hit(Sand)+.39f*hit(Paper))*ramp(48,45,beat);
    for(int j=0;j<9;j++)
      pool(film,{x+j*.461f,y-j*2.41f},w,(i%4?cold:gold)*(q*(1-j*.11f)));
  }
  for(auto n:notes)if(n.part==Heel||n.part==Paper||n.part==Step){
    float a=beat-n.t;
    if(a<0||a>2.1)continue;
    for(int i=0;i<19;i++){
      float q=hash1(i+int(99*n.t));
      float x=W*(.2f+.71f*hash1(int(n.t*320)))+a*(q-.5f)*161;
      float y=surface+33+(89*a-112*q-16)*a;
      spark(film,{x,y},.8f+2.131f*hash1(i+627),(i%2?cold:gold)*(n.v*ramp(2.09,.11,a)));
    }
  }
}
void flood(){
  float rise=ramp(cue(Thumb,1),carryOn+.611f,beat);
  float fly=ramp(carryOn,27,beat);
  int level=int(804-358*rise+171*fly-160*ramp(39,48,beat)-12*hit(Under)+8*sinf(beat*1.57f)*ramp(48,45,beat));
  level=min(719,level);
  for(int j=level;j<H;j++)for(int i=0;i<W;i++){
    float v=(j-level)/float(H-level);
    float slip=sinf(j*.437f+beat*2.65f)*5+1.7f*cosf(.72f*j-beat*4);
    C c=film.get(i+slip*v,2*level-j+v*slip*1.54f);
    float bands=sin(i*.011f+j*.17f+beat*.51f);
    C tint=mix(C{5,21,32},C{18,51,62},.56f+.29f*bands);
    echo.at(i,j)=mix(c*(.69f-.13f*v)+tint,film.get(i,2*level-j)*.67f+C{7,24,35},ramp(45,48,beat));
    if(j<level+7)film.at(i,j)=mix(film.at(i,j),C{83,138,161},.26f);
  }
  water(level,(beat-48)*.913f,1);rings(level,1);
  rain(level);
  // The wet sill drains. A drop carries a compressed image of the bright
  // rosette; stretch its reflected highlight on reaching the flood.
  for(int i=0;i<58;i++){
    float born=carryOn+1.55f+hash1(34+i)*6.11f;
    float age=beat-born;
    if(age<0||age>1.617f)continue;
    float x0=3.89f*(hash1(i+948)-.5f);
    P origin=shelf(x0,1.716f);
    P p=origin+P{age*(27*hash1(43+i)-12),143*age*age};
    float r=.94f+2.75f*hash1(713+i);
    float strength=ramp(1.615f,.776f,age);
    if(p.y<level){
      line(p,p-P{0,age*17+2},r*.47f,C{171,225,230},.563f*strength);
      spark(film,p,r,(i%3?cold:gold)*strength);
      pool(film,{p.x,level*2.f-p.y},r*2,cold*(.51f*strength));
    }else{
      float a=sat((p.y-level)/111);
      for(int k=-1;k<=1;k+=2)
        pool(film,{p.x+k*a*29,level+5+a*3},r*1.34f,cold*((1-a)*.981f));
    }
  }
}
void readFrame(int k){
  hear(k/11.25f);
  camera();
  float sky=ramp(13,26,beat)*ramp(46,35,beat);
  float home=ramp(46.472f,24.13f,beat);
  float zoom=1.27f-.195f*sky+.037f*home;
  float x0=41+home*(165-123*sky)+27*sinf(beat*.267f)*sky;
  float y0=351-221*sky-97*home*(1-sky);
  float roll=.046f*cosf((beat-48)*.52f);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    float u=x0+x/zoom;
    float v=y0+(y+roll*(x-640))/zoom;
    C c=art[1][0].get(u,min(742.f,v));
    float pane=sat((c.r-c.b-15)/110)*ramp(425,470,v);
    float thru=.21f*hold(Iris)+.18f*hit(Light);
    C out=c*(.69f+.3f*ramp(343,250,v)+pane*(.16f+thru))+C{9,15,26}+gold*(pane*(.09f+thru));
    film.at(x,y)=mix(out,C{51,81,96}*(.9f+.083f*sin(x*.02f)),ramp(719,744,v));
  }
  wood();
  if(beat>18)profile(film,bird,bodySize,turn);
  readingRoom();
  strings();
  for(int side:{-1,1}){
    float a=ramp(12.805f,carryOn,beat)*ramp(40,38,beat);
    spark(film,shelf(1.771f*side,-1.727f),scaleRoom*.079f,gold*(a*(hold(Long)+.29f)));
  }
  if(beat>catchAt&&beat<39.8f){
    float weight=hold(Thread)+.34f*hit(Valve)+.271f*hold(Iris);
    for(int i=0;i<38;i++){
      float a=i/37.f;
      P at=mix(centre,locket,a);
      at.x+=23*sinf(pi*a)*cosf(beat*3+a*6);
      spark(film,at,1.71f+1.47f*sinf(beat*6+a*17),gold*(weight*ramp(39.76f,39,beat)));
    }
  }
  flood();
  post(1670-449*(beat-39.6f),79,2.343f);
  if(beat>=46){
    // Exactly the same optical surface as the side-on shot, but no cut
    // to a second mix. At beat 48 the key light stays in its window.
    beat-=48;
    for(int j=457;j<H;j++)for(int i=0;i<W;i++)
      echo.at(i,j)=film.get(i,914-j)*.67f+C{7,24,35};
    water(457,beat,ramp(-2,0,beat));
    beat+=48;
  }
  post(1510-(beat-48)*387,95,1);
  finish(k);
}
// A tap on the varnish, not a clap: one convex moving window in the
// feather turns into a shower of tiny lenses. Each sees the reading room
// upside down. Bird-space coordinates on the first tap, sky-space on the
// other two. No extra pulse on the old Paper D3s.
vector<Note> knocks;
void bead(P where,float r,float strength,int book){
  if(r<1||strength<.001f)return;
  int k=clamp(int(log2f(234/r)),0,4);
  for(int j=max(0,int(where.y-r-2));j<min(H,int(where.y+r+2));j++)
  for(int i=max(0,int(where.x-r-2));i<min(W,int(where.x+r+2));i++){
    P uv=(P{float(i),float(j)}-where)*(1/r);
    float rr=uv.x*uv.x+uv.y*uv.y;
    if(rr>1.04f)continue;
    float f=sqrtf(max(0.f,1-rr)),fall=ramp(1,.93f,rr)*strength;
    C c=soft.get(i*.25f-r*uv.x*f*.48f,j*.25f-r*uv.y*f*.48f);
    float reflection=bell(29*(f-.416f));
    float glint=bell(16*(uv.x+.392f))*bell(33*(uv.y+.562f));
    auto& colour=film.at(i,j);
    C vitreous=c*.66f+C{11,32,51};
    if(book){
      float q=1.f/(1<<k);
      C shelf=books[k].get(q*(576-513*uv.x*(1.3f-f*.46f)),q*(324-493*uv.y*(1.3f-f*.46f)));
      vitreous=vitreous*(1-.94f*shelf.a)+shelf*(1.15f+.51f*hit(Intake));
    }
    vitreous+=gold*(reflection*(.61f-.47f*uv.y)+.21f*bell((uv.y-.53f)*4));
    vitreous+=cold*(.64f*bell(18*(f-.246f)))+C{246,248,207}*(2.414f*glint);
    colour=mix(colour,vitreous,fall);
  }
}
void knuckle(){
  for(auto n:knocks){
    float dt=beat-n.t;
    if(dt<0||dt>=2.761f)continue;
    for(int j=0;j<H/4;j++)for(int i=0;i<W/4;i++)soft.at(i,j)=film.at(i*4,j*4);
    P hook{};
    if(n.t<16){
      float b=beat-8;
      float w=982-262*ramp(1,7.5,b);
      hook=P{812+67*sinf(b*.65f),407+45*cosf(b*.67f)-73*ramp(5,8,b)+w*.056f*stroke(.22f)}+
        P{70,19}.rotate(.08f*cosf(b*.7f)-.11f*hold(Intake))*(w/1245);
    }else{
      auto a=course(beat-16);
      hook=n.t>39?twin(beat-16,a).pos:a.pos;
    }
    float arc=ramp(0,2.761f,dt);
    P at=hook+P{-(48+243*dt)*ramp(0,1.421f,dt),(n.t<16?1.f:-1.f)*sin(pi*arc)*133};
    float diameter=(n.t<16?87.f:59.f)*ramp(0,.611f,dt)*ramp(2.63f,1.014f,dt);
    spark(film,hook,8.21f,gold*(n.v*ramp(.81f,0,dt)*2));
    bead(at,diameter,ramp(2.72f,2,dt),1);
    for(int i=0;i<14;i++){
      float a=dt-.6f-hash1(161+i)*.72f;
      if(a<0)continue;
      float theta=i*2.39996f;
      float far=diameter+(61+90*hash1(i+3))*a;
      P p=at+P{far*cosf(theta),far*sinf(theta)+61*a*a};
      float power=ramp(0,.126f,a)*ramp(1.33f,.29f,a)*ramp(2.74f,2.01f,dt);
      bead(p,(4+13*hash1(43+i))*power,power,i%5==1);
    }
  }
}
int main(int argc,char **argv){
  ios::sync_with_stdio(false);cin.tie(nullptr);
  int n;if(!(cin>>n)||n<1)return 1;
  for(int i=0;i<n;i++){
    Note q{};if(!(cin>>q.part>>q.t>>q.d>>q.v>>q.key))return 2;
    if(q.part==Parts)knocks.push_back(q);else notes.push_back(q);
  }
  if(cin.get()!='\n')return 3;
  for(int i=0;i<7;i++)for(int j=0;j<(i<3||i==6?1:4);j++)art[i][j].read(j);
  for(int i=0;i<5;i++)books[i].load(1152>>i,648>>i);
  maple.load(1536,864);detail.load(1352,760);
  film.init(W,H);echo.init(W,H);soft.init(W/4,H/4);blur.init(W/4,H/4);
  vector<Note> second,first;
  for(auto q:notes){
    if(q.t<48)first.push_back(q);
    if(q.t+q.d>40){q.t-=48;second.push_back(q);}
  }
  for(auto &q:knocks)q.t-=48;
  for(int i=1;i<argc;i++){
    int k=stoi(argv[i]);
    notes=k<540?first:second;
    if(k<540){readFrame(k);continue;}
    hear((k-540)/11.25f);
    if(beat<16)side();else roof();
    air();knuckle();finish(k);
  }
}
