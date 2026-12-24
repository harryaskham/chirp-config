// After you. Green Again. Same feather rig, meshes and finishing stock as flight.cpp.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
constexpr int W = 1280, H = 720;
constexpr float pi = 3.14159265f;
float sat(float x) { return clamp(x, 0.f, 1.f); }
float ease(float x) {
  x = sat(x);
  return x * x * (3 - 2 * x);
}
float ramp(float a, float b, float x) { return ease((x - a) / (b - a)); }
float hash1(unsigned x) {
  x *= 0x9e3779b9u;
  x ^= x >> 16;
  x *= 0x21f0aaad;
  x ^= x >> 15;
  return (x & 0xffffff) / 16777216.f;
}
struct P {
  float x, y;
  P operator+(P q) const { return {x + q.x, y + q.y}; }
  P operator-(P q) const { return {x - q.x, y - q.y}; }
  P operator*(float a) const { return {x * a, y * a}; }
  P rotate(float a) const {
    return {x * cosf(a) - y * sinf(a), x * sinf(a) + y * cosf(a)};
  }
  float det(P q) const { return x * q.y - y * q.x; }
};
struct C {
  float r, g, b, a = 0;
  C operator+(C d) const { return {r + d.r, g + d.g, b + d.b, a + d.a}; }
  C operator-(C d) const { return {r - d.r, g - d.g, b - d.b, a - d.a}; }
  C operator*(float x) const { return {r * x, g * x, b * x, a * x}; }
  void operator+=(C d) { *this = *this + d; }
};
template <class T> T mix(T a, T b, float x) { return a + (b - a) * x; }
const C gold{255, 166, 54}, cold{105, 199, 255};
struct Image {
  int w = 0, h = 0;
  vector<C> data;
  C &at(int x, int y) { return data[y * w + x]; }
  void init(int x, int y) {
    w = x;
    h = y;
    data.resize(x * y);
  }
  void read(int level) {
    init(1376 >> level, 768 >> level);
    vector<unsigned char> buf(w * h * 4);
    if (!cin.read((char *)buf.data(), buf.size()))
      throw runtime_error("texture");
    int i = 0;
    for (auto &c : data) {
      c = {float(buf[i]), float(buf[i + 1]), float(buf[i + 2]),
           buf[i + 3] / 255.f};
      i += 4;
    }
  }
  C get(float x, float y) const {
    x = clamp(x, 0.f, w - 1.001f);
    y = clamp(y, 0.f, h - 1.001f);
    int i = int(x), j = int(y);
    auto p = data.data() + i + j * w;
    return mix(mix(p[0], p[1], x - i), mix(p[w], p[w + 1], x - i), y - j);
  }
};
Image art[5][4], film, echo, soft, blur, lamps, homes;
enum {Wrist, Vessel, Wire, Light, Bloom, Wood, Thumb, Heel, Brush, Fret, Intake, Wash, Paper, Box, Glow, Rock, Tip, Iris, Parts};
struct Note {
  int part;
  float t, d, v;
  int key;
};
vector<Note> notes;
float beat;
float entry(int voice, float from, float until) {
  for (auto n : notes)
    if (n.part == voice && n.t >= from && n.t < until)
      return n.t;
  return 1e5f;
}
struct Voice {
  float age = 100, hit = 0, hold = 0;
  int key = 0;
};
Voice sound[Parts];
void hear(float t) {
  beat = t;
  fill_n(sound, Parts, Voice{});
  for (auto n : notes) {
    float age = t - n.t;
    if (age < 0)
      continue;
    Voice &s = sound[n.part];
    s.age = age;
    s.key = n.key;
    s.hit = n.v * expf(-age * 3.6f);
    s.hold = n.v * ramp(0, .16, age) * expf(-max(0.f, age - n.d) * 2.7f);
  }
}
void pool(Image &im, P pos, float radius, C color) {
  if (radius < .3f)
    return;
  float q = 1 / (radius * radius);
  for (int j = max(0, int(pos.y - radius));
       j <= min(im.h - 1, int(pos.y + radius)); j++) {
    float v = (j - pos.y) * (j - pos.y);
    for (int i = max(0, int(pos.x - radius));
         i <= min(im.w - 1, int(pos.x + radius)); i++) {
      float s = max(0.f, 1 - q * (v + (i - pos.x) * (i - pos.x)));
      im.at(i, j) += color * (s * s * s);
    }
  }
}
void spark(Image &im, P p, float r, C c) {
  pool(im, p, 9 * r, c * .083f);
  pool(im, p, 2.4f * r, c * .34f);
  pool(im, p, r, c);
}
float released[4];
struct Vertex {
  P point, uv;
};
// Bend each flight feather with the wrist, delaying the force out to its tip.
// Rasterise premultiplied mip levels so the cutout never fringes against the
// sky.
struct Glaze {
  float size, lit, shade, spirit;
  int part;
};
void tri(Image &dst, Vertex a, Vertex b, Vertex c, Glaze g) {
  P v = b.point - a.point, w = c.point - a.point;
  float d = v.det(w);
  if (fabsf(d) < .0001f)
    return;
  int l = max(0, int(floorf(min({a.point.x, b.point.x, c.point.x}))));
  int r = min(dst.w - 1, int(ceilf(max({a.point.x, b.point.x, c.point.x}))));
  int t = max(0, int(floorf(min({a.point.y, b.point.y, c.point.y}))));
  int bot = min(dst.h - 1, int(ceilf(max({a.point.y, b.point.y, c.point.y}))));
  int m = clamp(int(log2f(1400.f / g.size) + .2f), 0, 3);
  const auto &tex = art[g.part][m];
  P ab = b.uv - a.uv, ac = c.uv - a.uv;
  float scale = 1.f / (1 << m);
  for (int y = t; y <= bot; y++)
    for (int x = l; x <= r; x++) {
      P p = P{float(x), float(y)} - a.point;
      float i = p.det(w) / d, j = v.det(p) / d;
      if (i < 0 || j < 0 || i + j > 1)
        continue;
      P uv = a.uv + ab * i + ac * j;
      C col = tex.get((uv.x + .5f) * scale - .5f, (uv.y + .5f) * scale - .5f);
      if (col.a < .001f)
        continue;
      float alpha = col.a;
      float warm = sat((col.r - col.b - 46) * .016f);
      float lane = ramp(150, 440, uv.y) * ramp(620, 470, uv.y);
      float wave =
          sat(1 - fabsf(uv.x / 1376.f - (.8f - sound[Light].age * .64f)) * 5);
      col =
          col * g.shade + gold * (warm * (.25f + lane * (g.lit + wave * .95f)));
      // Each printed answer extinguishes a small set of windows on the wing.
      float release=released[int(clamp((1260-uv.x)/152,0.f,3.f))];
      col=mix(col,C{18,29,39},warm*release);
      if (g.spirit > 0) {
        float f = sat(col.b / 139);
        C ghost = mix(C{180, 49, 17}, C{255, 173, 55}, f) * alpha;
        col = mix(col, ghost + col * .26f, g.spirit);
      }
      auto &out = dst.at(x, y);
      out = out * (1 - alpha) + col;
    }
}
template <class Deform> void skin(Image &im, Glaze g, Deform fn) {
  constexpr int X = 40, Y = 12;
  Vertex q[Y + 1][X + 1];
  for (int j = 0; j <= Y; j++)
    for (int i = 0; i <= X; i++) {
      P u{1376.f * i / X, 768.f * j / Y};
      q[j][i] = {fn(u), u};
      if (i && j) {
        auto a = q[j - 1][i - 1], b = q[j - 1][i], c = q[j][i], d = q[j][i - 1];
        tri(im, a, b, c, g);
        tri(im, a, d, c, g);
      }
    }
}
// Each pluck starts a powered stroke and two diminishing recovery strokes.
// At the end of the energy packet the joint rests in a long glide.
float stroke(float span, float delay = 0) {
  float a = 0;
  for (auto n : notes)
    if (n.part == Wrist) {
      float u = beat - n.t - span * .105f - delay;
      if (u > 0 && u < 1.8f)
        a += n.v * sinf(u * 11.5f) * expf(-1.92f * u) * ramp(1.8f, 1.2f, u);
    }
  return a;
}
void profile(Image &im, P anchor, float size, float tilt) {
  float z = size / 1245;
  float strength = sound[Light].hit + sound[Iris].hold * .9f;
  auto body = [&](P p) {
    P a = p - P{886, 367};
    a.y += ramp(530, 60, p.x) * sin(beat * 2.7f) * 33;
    return anchor + (a * z).rotate(tilt);
  };
  auto wing = [&](bool near) {
    float f = near ? 1.f : .91f;
    auto bend = [&](P p) {
      float s = (1280 - p.x) / 1240;
      float flap = stroke(s), bend = stroke(s, .082f);
      float lift = (near ? .52f : .72f) + flap * 1.20f + .06f * sinf(beat);
      float height = lift * s + (.16f + .59f * (flap - bend)) * s * (1 - s);
      float breadth = (p.y - 355) / 1240.f;
      float back = (.27f + .29f * s + .11f * bend) * s;
      float skew = (near ? -.13f : .12f) * s;
      float dx = -back - breadth * .84f + skew;
      float dy = -height * .83f + breadth * (.36f + .14f * lift);
      P root = body(near ? P{902, 350} : P{930, 292});
      return root + (P{dx, dy} * (f * size)).rotate(tilt);
    };
    skin(im, {size, strength, near ? 1.f : .63f, 0, 4}, bend);
    if (near) {
      for (auto p : {P{730, 281}, P{805, 320}, P{929, 331}, P{1110, 335},
                     P{1137, 360}}) {
        float ping = sat(1 - fabsf((1137 - p.x) / 520 - sound[Light].age) * 3);
        pool(im, bend(p), size * .046f*ramp(12,10,beat),
             gold * (.09f + .44f * ping + .28f * strength));
      }
    }
  };
  wing(false);
  skin(im, {size, strength, 1, 0, 3}, body);
  wing(true);
  spark(im, body({1176, 329}), 4 * z,
        C{224, 250, 255} * (.27f + sound[Intake].hit * 1.8f));
  pool(im, body({956, 386}), 59 * z, gold * (.1f + strength * .58f)*ramp(12,10,beat));
}
unsigned char grade(float x) {
  // Preserve light colours in the shoulder.
  if (x > 218)
    x = 218 + 37 * (x - 218) / (x - 181);
  return (unsigned char)clamp(x + .5f, 0.f, 255.f);
}
void finish(int index) {
  int s = W / 4, h = H / 4;
  for (int j = 0; j < h; j++)
    for (int i = 0; i < s; i++) {
      C sum{};
      for (int y = 4 * j; y < 4 * j + 4; y++)
        for (int x = 4 * i; x < 4 * i + 4; x++) {
          C c = film.at(x, y);
          float hot = sat((max(c.r, c.b) - 181) / 111);
          sum += c * (hot * hot);
        }
      soft.at(i, j) = sum * (1 / 16.f);
    }
  for (int pass = 0; pass < 4; pass++) {
    int r = pass < 2 ? 3 : 6;
    for (int y = 0; y < h; y++)
      for (int x = 0; x < s; x++) {
        C c{};
        for (int j = -r; j <= r; j++)
          c += pass % 2 ? blur.at(x, clamp(y + j, 0, h - 1))
                        : soft.at(clamp(x + j, 0, s - 1), y);
        (pass % 2 ? soft : blur).at(x, y) = c * (1.f / (r * 2 + 1));
      }
  }
  static unsigned char rgb[H * W * 3];
  for (int j = 0; j < H; j++)
    for (int i = 0; i < W; i++) {
      int k = j * W + i;
      C c = film.at(i, j), glow = soft.get(i * .25f, j * .25f);
      float u = (i - 640) / 640.f, v = (j - 360) / 360.f;
      float z = u * u + v * v;
      float grain = (hash1(k * 103u + index * 97u) - .5f) * 4.6f;
      c = (c + glow * .23f) * (1.018f - .089f * z * z) + C{grain, grain, grain};
      rgb[3 * k] = grade(c.r);
      rgb[3 * k + 1] = grade(c.g);
      rgb[3 * k + 2] = grade(c.b);
    }
  cout.write((char *)rgb, sizeof rgb);
}
void readplate(Image &a,int w,int h){
 a.init(w,h);
 vector<unsigned char> v(w*h*4);
 if(!cin.read((char*)v.data(),v.size()))throw runtime_error("short plate");
 int i=0;
 for(C& c:a.data){c={float(v[i]),float(v[i+1]),float(v[i+2]),v[i+3]/255.f};i+=4;}
}
float sq(float x){return x*x;}
float hit(int part){return sound[part].hit;}
float ring(int part){return sound[part].hold;}
float on(int part,int k){
 int i=0;
 for(auto n:notes)if(n.part==part&&n.t>=0&&i++==k)return n.t;
 throw runtime_error("missing cue");
}
float intensity(int part,int k){
 int i=0;
 for(auto n:notes)if(n.part==part&&n.t>=0&&i++==k)return n.v;
 return 0;
}
P small(float x,float y){
 return P{640,360}+(P{x,y}-P{493+beat*24.71f,388+15*cosf(beat*.41f)})*1.39f;
}
void crates(){
 // Printed answers come down into the same row. The order of these
 // windows is the direction of the first flight, not ascending pitch.
 constexpr float px[]={213,467,641,911};
 int room[]={2,5,1,0};
 for(int j=0;j<4;j++){
   float at=on(Light,j),dt=beat-at;
   P dest=small(px[j],483);
   P start={354+46*at,233+31*cosf(at)};
   float age=ramp(.02,2.94,dt);
   P q=mix(start,dest,age);
   q.y+=sinf(age*pi)*118;
   q.x-=sinf(age*pi)*16;
   float breadth=28+213*ramp(.012,1.18,dt)*(1-ramp(1.99,2.971,dt));
   float h=breadth*.75f;
   // Hold the window dark until the frame arrives.
   for(int x=max(0,int(dest.x-26));x<min(W,int(dest.x+26));x++)
   for(int y=max(0,int(dest.y-53));y<min(H,int(dest.y+53));y++){
      auto& p=film.at(x,y);
      p=mix(p,C{12,22,32},(.93f-.88f*ramp(2.69,3.03,dt))*ramp(29,20,fabsf(x-dest.x))*ramp(55,44,fabsf(y-dest.y)));
   }
   if(dt<-.06f)continue;
   float op=ramp(-.04,.24,dt)*ramp(3.06,2.82,dt);
   float rot=sinf(age*pi)*.337f*(j%2?1:-1);
   int id=room[j];
   for(int y=max(0,int(q.y-breadth));y<min(H,int(q.y+breadth));y++)
   for(int x=max(0,int(q.x-breadth));x<min(W,int(q.x+breadth));x++){
       P r=P{x-q.x,y-q.y}.rotate(rot);
       float u=r.x/breadth,v=r.y/h;
       if(fabsf(u)>.48f||fabsf(v)>.516f)continue;
       C c=homes.get(416*(id%3)+208+416*u,351*(id/3)+175+331*v);
       auto& p=film.at(x,y);
       p=p*(1-c.a*op)+c*(op*1.47f);
   }
   float flare=intensity(Light,j)*ramp(.17,1.18,dt)*ramp(2.5,1.41,dt);
   pool(film,q,breadth*.91f,gold*(.291f*flare));
   for(int z=0;z<9;z++){
       float u=hash1(z*7+11*j);
       P p=q+P{breadth*(u-.5f)*1.13f,h*(hash1(321*z)-.48f)-22*dt};
       spark(film,p,1.81f,gold*(flare*1.63f));
   }
   pool(film,dest,108,gold*(ramp(2.71,2.91,dt)*ramp(4.18,2.49,dt)*.439));
 }
}
void parcels(){
 auto& src=art[1][0];
 float lift=.961f+.052f*ring(Bloom)+.08f*ring(Iris);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float u=493+beat*24.71f+(x-640)/1.39f,v=388+15*cosf(beat*.41f)+(y-360)/1.39f;
   film.at(x,y)=src.get(u,v)*lift;
 }
 crates();
 for(int i=0;i<50;i++){
    float x=fmodf(hash1(i*31)*W+W*2-59*beat,W);
    float y=107+.39f*H*hash1(i*911)+21*sinf(beat*1.612f+i*13.f);
    pool(film,{x,y},2.71f+2*hash1(i),gold*(.099f+.68f*hit(Fret)+.46f*hit(Paper)));
 }
 float drift=ramp(9.7,15.08,beat);
 P centre={354+beat*46+drift*541,241+26*cosf(beat*.9f)+7*hit(Heel)+11*ring(Vessel)};
 float span=457+51*sinf(.317f*beat)+46*ring(Wire);
 profile(film,centre,span,-.077f+.087f*sinf(beat*.796f));
}
struct Camera{
 float z,x,y;
 P px(float u,float v){return {(u-x)*z+640,(v-y)*z+360};}
};
void oldroad(Camera c,float turn,float wait){
 float warmth=ring(Bloom)*.039f+ring(Intake)*.021f;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   float u=c.x+(x-640)/c.z,v=c.y+(y-360)/c.z;
   float wet=ramp(506,661,v);
   float h=wet*(.33f+hit(Wood)*2.41f+hit(Brush)*2.67f+.682f*ring(Thumb));
   float g=sinf(.39f*v+.022f*u+beat*2.16f);
   C k=art[0][0].get(u+h*g,v+.591f*h*sinf(.17f*v-.046f*u));
   if(u>229&&u<322&&v>170&&v<346){
      // The new, larger three-aspect head occludes the original top lantern.
      k=mix(k,art[0][0].get(222,v),ramp(236,249,u)*ramp(333,320,u)*ramp(177,193,v)*ramp(346,324,v));
   }
   if(u>501&&u<528&&v>390&&v<416){
      float q=ramp(11,4,hypotf(u-517,v-401));
      k=mix(k,C{16,26,31},q*(turn+.38f*wait));
   }
   if(u>225&&u<344&&v>579){
      float dx=u-282+h*2.39f*g;
      float spec=expf(-sq(dx/(3+(v-580)*.111f)))*ramp(585,648,v)*(.57f+.271f*g+.114f*sinf(v*.743f-u*.012f+beat*1.7f));
      k+=mix(C{219,54,8}+gold*wait,C{21,183,118},turn)*(.81f*spec);
   }
   if(u>491&&u<530&&v>560&&v<664){
      float a=ramp(19,4,fabsf(u-517+h*g))*ramp(568,586,v)*ramp(646,604,v);
      if(k.r>k.g+8) k=mix(k,C{36,k.g+24,k.r*.73f},a*turn);
      k+=C{0,192,131}*(.22f*turn*a*(.74f+.357f*g));
   }
   film.at(x,y)=k*(.961f+warmth);
 }
}
const C mint={22,255,151};
void fresnel(Camera c,float turn,float wait,float last){
 float zoom=.216f*c.z;
 P centre=c.px(282,258);
 int x1=max(0,int(centre.x-260*zoom)),x2=min(W,int(centre.x+300*zoom));
 int y1=max(0,int(centre.y-496*zoom)),y2=min(H,int(centre.y+522*zoom));
 C lampshade[]={C{273,53,14},C{255,153,9},mint};
 float power[]={1-turn,wait,turn};
 for(int y=y1;y<y2;y++)for(int x=x1;x<x2;x++){
    float a=(x-centre.x)/zoom,g=(y-centre.y)/zoom;
    C k=lamps.get(259.6459f+a,495.47683f+g);
    if(k.a<.001)continue;
    int j=g<-137?0:g<137?1:2;
    float v=g+274.7425f*(1-j),r=sqrtf(sq(a)+sq(v));
    if(r<102){
        float lit=ramp(101,91,r);
        float bead=cosf(a*.881f+.318f)*cosf(v*.881f);
        float groove=cosf(.838f*r)*ramp(1.41,.24,zoom);
        float spec=lit*(.915f+.164f*groove+.113f*bead*ramp(.29,.67,zoom)+.121f*ramp(92,31,r));
        k+=lampshade[j]*(power[j]*spec);
        k+=C{214,231,187}*(sq(spec*.516f)*power[j]);
        P ix={208+1.816f*a,175+1.673f*v};
        C mir=homes.get(ix.x+(j==0?416:0),ix.y+(j==1?351:0));
        k+=mir*(lit*(1-power[j])*(j==0?.21f:.723f)*ramp(32,19,beat));
    }
    auto& p=film.at(x,y);p=p*(1-k.a)+k;
 }
 for(int i=0;i<3;i++){
    P p=centre+P{0,274.74f*zoom*(i-1)};
    pool(film,p,zoom*334,lampshade[i]*(.48f*power[i]));
    pool(film,p,zoom*811,lampshade[i]*(.063f*power[i]));
 }
 P q=c.px(517,411);
 spark(film,q,c.z*5,mint*(1.31f*turn));
 spark(film,c.px(517,406),c.z*4,gold*(1.24f*wait));
 pool(film,c.px(1212,391),c.z*48,gold*(last*.27f));
}
void leave(){
 // Pass once along the crossing, then be completely still from the last
 // wind repeat. The amber and green take the two final wire attacks.
 float turn=ramp(on(Wire,2),on(Wire,2)+.177f,beat)*sat(2.2f*intensity(Wire,2));
 float wait=ramp(on(Wire,1),on(Wire,1)+.16f,beat)*(1-turn);
 float last=ramp(on(Light,9),on(Light,9)+.38f,beat);
 float u=ramp(16,32,beat);
 Camera c{expf(logf(3.17f)*(1-u))+u*.012f,406+282*u,263+121*u};
 // Keep the paper surround out of view.
 c.x=max(c.x,28+640/c.z);
 c.y=max(c.y,19+360/c.z);
 oldroad(c,turn,wait);
 float sky=hit(Paper)*.61f+hit(Rock)*.186f;
 for(int j=0;j<12;j++){
    float v=(beat-16)/22;
    float x=217+695*v+268*hash1(j*123);
    float y=219-116*sinf(v*2.46f)+54*hash1(j+47);
    P q=c.px(x,y);
    float a=ramp(38,34,beat);
    if(a>0&&q.x<W+70){
       float w=a*(9+4.74f*hash1(j+23))*c.z;
       float phase=cosf(j*1.7f+beat*8.1f);
       for(int k=-int(w);k<int(w);k++){
          float r=k/w;
          int m=int(q.x+k),n=int(q.y+fabsf(r)*w*(phase*.345f+.26f*fabsf(r)));
          if(m>0&&m<W&&n>1&&n<H){
             film.at(m,n)=mix(film.at(m,n),C{23,20,29},a);
             if(abs(k)<.5f*w)film.at(m,n-1)=mix(film.at(m,n-1),C{23,20,29},a*.74f);
          }
       }
    }
 }
 fresnel(c,turn,wait,last);
 for(int i=0;i<4;i++){
    float at=on(Light,4+i),d=beat-at;
    if(d<0||d>3)continue;
    float z=ramp(0,2.61,d);
    P p=c.px(339+i*71+24*sinf(pi*z),201-55*sinf(pi*z)+196*z);
    for(int j=0;j<24;j++){
       float a=hash1(j+46)*2*pi;
       float r=(4+hash1(j)*24)*c.z;
       P q=p+P{r*cosf(a)*sinf(pi*z),r*sinf(a)*sinf(pi*z)+2*j};
       spark(film,q,c.z*(.79f+.57f*hash1(j+2)),gold*(.73f*ramp(.08,.42,d)*ramp(2.89,2.11,d)));
    }
 }
 for(int j=0;j<49;j++){
    float x=325+781*hash1(j*43);
    float y=84+292*hash1(j*12);
    spark(film,c.px(x,y),c.z*(.95f+hash1(j)),gold*(sky*1.15f));
 }
 // A low pass over the viewer, becoming a speck on the far side.
 float f=ramp(16,37.8f,beat);
 float size=631*powf(1-f,1.43f)+15;
 P pos={-206+f*1487,414-273*sinf(f*2.941f)+22*sinf(beat*1.23f)};
 if(beat<38)profile(film,pos,size,-.43f+.84f*f);
 P w=c.px(1210,390);
 for(int j=max(0,int(w.y-18*c.z));j<min(H,int(w.y+18*c.z));j++)
 for(int i=max(0,int(w.x-6*c.z));i<min(W,int(w.x+6*c.z));i++){
    float dx=(i-w.x)/c.z,dy=(j-w.y)/c.z;
    auto& p=film.at(i,j);
    float alpha=ramp(17,14,fabsf(dy))*ramp(5.5f,4.6f,fabsf(dx))*ramp(.32f,1.3f,fabsf(dy))*(.83f+.14f*sinf(dx*2.09f));
    p=mix(p,C{255,164,62},alpha*last*min(1.14f,intensity(Light,9)*3.42f));
 }
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int count=0;if(!(cin>>count)||!count)return 2;
 for(int i=0;i<count;i++){
    Note n{};
    if(!(cin>>n.part>>n.t>>n.d>>n.v>>n.key)||n.part<0||n.part>=Parts)return 3;
    notes.push_back(n);
 }
 if(cin.get()!='\n')return 4;
 for(int i:{0,1,3,4})for(int j=0;j<(i>1?4:1);j++)art[i][j].read(j);
 readplate(lamps,560,1019);readplate(homes,1248,702);
 film.init(W,H);soft.init(W/4,H/4);blur.init(W/4,H/4);
 for(int j=1;j<argc;j++){
   int f=stoi(argv[j]);hear(f/15.f);
   for(int m=0;m<4;m++)released[m]=ramp(on(Light,m),on(Light,m)+.39f,beat);
   if(f<240)parcels();else leave();
   finish(f);
 }
}
