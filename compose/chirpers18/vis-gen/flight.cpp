// Inside Lane / Houses under the wing. Software camera, deterministic random
// access. All durations and camera keys in quarter notes of the song; no wall
// clock.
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
Image art[7][4], film, echo, soft, blur;
enum {
  Wrist,
  Light,
  Intake,
  Bloom,
  Iris,
  Long,
  Thread,
  Valve,
  Under,
  Step,
  Paper,
  Sand,
  Thumb,
  Heel,
  Parts
};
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
        pool(im, bend(p), size * .046f,
             gold * (.09f + .44f * ping + .28f * strength));
      }
    }
  };
  wing(false);
  skin(im, {size, strength, 1, 0, 3}, body);
  wing(true);
  spark(im, body({1176, 329}), 4 * z,
        C{224, 250, 255} * (.27f + sound[Intake].hit * 1.8f));
  pool(im, body({956, 386}), 59 * z, gold * (.1f + strength * .58f));
}
struct Fly {
  P pos;
  float span, bank, angle;
};
P rear(Image &im, Fly a, float ghost, float delay) {
  float stage = sin(beat * .64f);
  auto place = [&](P p) {
    float x = (p.x - 688) / 635, side = fabsf(x);
    float y = (p.y - 338) / 635;
    float wrist = stroke(side, delay);
    float lift = .06f + .1f * stage + 1.38f * wrist;
    float s = ramp(.07f, .65f, side);
    float projected = x * (1 - .34f * lift * lift * s);
    float tail = ramp(.14f, .52f, y) * ramp(.28f, .09f, side);
    float depth = y * a.angle - lift * side * .7f;
    depth += tail * .073f * cosf(beat * 3 - delay) + s * .065f * wrist;
    return a.pos + (P{projected, depth} * (a.span * .5f)).rotate(a.bank);
  };
  skin(im, {a.span, sound[Iris].hold + .64f * sound[Light].hit, 1, ghost, 5},
       place);
  if (a.span > 74) {
    for (P p : {P{585, 315}, P{651, 362}, P{727, 372}, P{789, 317}})
      pool(im, place(p), a.span * .06f,
           gold * (.08f + .35f * sound[Iris].hit + .21f * sound[Light].hit));
  }
  return place({688, 604});
}

// The near side of the street. Camera in the outside lane. Slide the window
// mesh past the bird; the harmonic answer catches one handful of panes at a
// time.
void terrace(bool close) {
  float b = beat - (close ? 8 : 0);
  float zoom = close ? 2.01f + .05f * b : 1.27f + .02f * b;
  float x0 = 41 + ((close ? 1220 : 1245) - W / zoom) * (b / 8);
  float y0 = close ? 346 - 50 * ramp(1, 7, b) : 351 - 65 * ramp(0, 8, b);
  float roll = .046f * cosf(b * .52f);
  float key = (sound[Iris].key - 'A') * .086f + .24f;
  float shine = .16f + sound[Long].hold * .1f;
  for (int y = 0; y < H; y++) {
    float v = y0 + y / zoom;
    for (int x = 0; x < W; x++) {
      float u = x0 + x / zoom;
      float sky = ramp(343, 250, v);
      float tx = u - (x0 - 41) * .18f * sky * ramp(289, 195, v);
      C col = art[1][0].get(tx, v + roll * (x - 640) / zoom);
      float window = sat((col.r - col.b - 15) / 110) * ramp(425, 470, v);
      float on = sat(1 - fabsf(x / 1280.f - key) * 2.2f);
      float breath = sound[Iris].hold * on;
      float strength = shine + breath * .86f + .22f * sound[Light].hit;
      film.at(x, y) = col * (.69f + .3f * sky + window * strength) +
                      C{9, 15, 26} + gold * (window * (.09f + breath * .68f));
    }
  }
}
// On each bass entry the puddle takes a new depth. Two traveling wave fronts
// advance separately. Glass notes hit the surface at their pitch positions.
void water(int line, float flow, float opacity) {
  float t = beat;
  for (int y = line; y < H; y++) {
    float z = (y - line) / float(H - line);
    float wave = sin(y * .27f + flow * 5) * .32f + sinf(17 * z + flow) * .63f +
                 sinf(y * .78f - t * 3) * .24f;
    float dy =
        wave * (.35f + z * 4.8f) + sinf(y * .12f - t) * sound[Under].hit * 3;
    float dx = sinf(y * .1f + t) * z * 2.f;
    for (int x = 0; x < W; x++) {
      float n = sinf(x * .021f + y * .061f + t * 2);
      C col = echo.get(x + dx + z * wave * n * 6, y + dy * (.4f + n));
      film.at(x, y) =
          mix(film.at(x, y), col, opacity * ramp(line, line + 7, y));
    }
  }
}
void rings(int line, float fade) {
  for (auto n : notes) {
    if (n.part != Light && n.part != Step && n.part != Paper && n.part != Heel)
      continue;
    float age = beat - n.t;
    if (age < 0 || age > 2.8f)
      continue;
    bool large = n.part == Step;
    float x = W * (.22f + hash1(217 * int(n.t * 100) + n.key) * .56f);
    float y = line + (H - line) * (.14f + .45f * hash1(n.key + int(17 * n.t)) +
                                   .095f * age);
    if (beat < 8)
      x -= age * 64;
    float r = (large ? 158 : 91) * sqrtf(age);
    float power = fade * ramp(2.8f, .05f, age) * n.v;
    if (!large)
      spark(film, {x, y - age * 24}, 4.f, gold * power);
    for (int j = max(line, int(y - r * .2f - 3));
         j < min(H, int(y + r * .2f + 3)); j++) {
      float v = (j - y) * 5.3f;
      for (int i = max(1, int(x - r - 4)); i < min(W - 1, int(x + r + 5));
           i++) {
        float u = i - x, dist = sqrtf(u * u + v * v), s = dist - r;
        if (s > 4 || s < -32)
          continue;
        float a = 1 - fabsf(s) / 4;
        float light = sat(a) + .4f * sat(1 - fabsf(s + 15.f) / 5);
        auto &pixel = film.at(i, j);
        pixel += (large ? cold : gold) *
                 (power * light * (.43f + .21f * sinf(u * .093f)));
      }
    }
  }
}
// Out of focus uprights pass much faster than the lit houses.
void post(float x, float y, float scale) {
  if (x < -400 || x > W + 400)
    return;
  float r = scale * 44;
  for (int i = max(0, int(x - 3 * r)); i < min(W, int(x + 3 * r)); i++) {
    float a = fabsf(i - x) / r;
    for (int j = 0; j < H; j++) {
      float h = (j - y) / r;
      float mask = ramp(1, .37, a) * ramp(-.45, .6, h);
      mask = max(mask, ramp(2.4, 1.25, sqrtf(a * a + h * h)));
      C &c = film.at(i, j);
      c = mix(c, C{8, 21, 26}, mask * .96f);
    }
  }
  pool(film, {x, y}, r * 6, gold * .32f);
  pool(film, {x, y}, r * 1.52f, gold * 2);
}
void home(float from) {
  float b = beat - from;
  float z = 1.07f + b * .113f;
  float u = 700 + 129 * ramp(-1, 5, b), v = 382 + 12 * sinf(b * 1.45f);
  float breath = sound[Valve].hold + sound[Intake].hit;
  for (int j = 0; j < H; j++)
    for (int i = 0; i < W; i++) {
      float x = u + (i - 640) / z, y = v + (j - 360) / z;
      float sail = sinf(x * .007f - b * 2.f) * ramp(950, 240, x);
      C c = art[6][0].get(x + sail * 7, y + sail * (14 + 24 * stroke(.58)));
      c += gold *
           (sat((c.r - c.b - 40) / 170.f) * (.16f + sound[Wrist].hit * .44f));
      film.at(i, j) = c;
    }
  for (int k = 0; k < 95; k++) {
    float s = k * .01f;
    P p{(1072 - u - 27 * s + 10 * sinf(s * 9 - b * 3) * s) * z + 640,
        (401 - v - s * 99) * z + 360};
    pool(film, p, (3 + s * 12) * z,
         C{232, 246, 255} * ((1 - s) * (.023f + .09f * breath)));
  }
  pool(film, {(1075 - u) * z + 640, (353 - v) * z + 360}, 260 * z,
       gold * (.08f + .21f * sound[Valve].hit));
}
void side() {
  float from = entry(Valve, 11, 13);
  if (beat >= from) {
    home(from);
    return;
  }
  bool close = beat >= 8;
  float b = close ? beat - 8 : beat;
  terrace(close);
  float wings = stroke(.22f);
  float w = close ? 982 - 262 * ramp(1, 7.5, b) : 401 + 64 * ramp(3, 7, b);
  float x =
      close ? 812 + 67 * sinf(b * .65f) : 100 + 603 * ramp(-1, 5, b) + 29 * b;
  float y = close ? 407 + 45 * cosf(b * .67f) - 73 * ramp(5, 8, b)
                  : 312 - 56 * cosf(b * .71f) + 42 * sinf(b * .95f);
  float tilt = .08f * cosf(b * .7f) - .11f * sound[Intake].hold;
  y += w * .056f * wings;
  if (!close) {
    // At first the reflection has only a little lateral slip.
    const int line = 457;
    profile(film, {x, y}, w, tilt);
    float split = sound[Iris].hold;
    for (int j = line; j < H; j++)
      for (int i = 0; i < W; i++) {
        C c = film.get(i + split * 53.f, 2 * line - j + split * 24.f);
        echo.at(i, j) = c * .67f + C{7, 24, 35} +
                        gold * (split * sat(.4f - c.r / 160) * .48f);
      }
    water(line, b, 1);
    rings(line, 1);
    for (int i = 0; i < 5; i++)
      pool(film, {x - w * .66f - i * 12, line + 15.f + i * 3}, 4,
           gold * (.6f - i * .09f));
    post(1510 - b * 387, 95, 1);
    post(1580 - (b - 5) * 390, 77, 1.38f);
  } else {
    profile(film, {x, y}, w, tilt);
    post(1620 - b * 688, 188, 1.52f);
    post(1500 - (b - 6) * 684, 130, 2.3f);
  }
}
// Two depth fields: the mirrored junction and, far beyond it, the estuary.
void junction(float t) {
  float zoom = 1.03f + .026f * t + .33f * ramp(10, 16, t);
  float tx = 687 + sin(t * .37f) * 31;
  float ty = 383 + 28 * sinf(t * .28f) + 87 * ramp(9, 16, t);
  float lean = .018f * sin(t * .54f);
  for (int j = 0; j < H; j++) {
    float h = ty + (j - 360) / zoom;
    float level = ramp(465, 250, h);
    float dist = 1 + .004f * t * level;
    for (int i = 0; i < W; i++) {
      float u = tx + (i - 640) * dist / zoom;
      float v = h + lean * (i - 640);
      float wind = ramp(310, 160, v);
      float sky = ramp(242, 458, u) * ramp(1120, 875, u);
      u += wind * sky * (t - 8) * 2.7f;
      C c = art[0][0].get(u, v);
      float spot = sat((c.r - c.b - 46) * .016f);
      c += gold * (spot * .5f * sound[Light].hit);
      film.at(i, j) = c;
    }
  }
  pool(film,
       {(274 - tx) * zoom + 640,
        (213 - ty) * zoom + 360 - lean * (274 - tx) * zoom},
       123, C{240, 63, 14} * (.42f + sound[Bloom].hold));
}
void sky(Image &im, float t) {
  // Hold the light in the gap still while both banks of roofs move past it.
  float s = 1.027f + .021f * (t + 4);
  float a = .026f * sinf(t * .38f), co = cosf(a), si = sinf(a);
  float pulse = sound[Long].hold * .28f + sound[Light].hit * .7f;
  for (int y = 0; y < H; y++)
    for (int x = 0; x < W; x++) {
      float u = x - 640, v = y - 360;
      float depth = ramp(114, 442, fabsf(v - u * .38f));
      float z = 1 + (s - 1) * (.39f + .61f * depth);
      float tx = 686 + (u * co + v * si) / z + 12 * sinf(t * .37f);
      float ty = 384 + (v * co - u * si) / z;
      C c = art[2][0].get(tx, ty);
      float window = sat((c.r - c.b - 37) / 92) * depth;
      im.at(x, y) = c + gold * (window * pulse);
    }
}
Fly course(float t) {
  if (t < 16) {
    float u = ramp(0, 9, t), v = ramp(9, 16, t);
    float x = 384 + 441 * u - 207 * v + 52 * sinf(t * .68f);
    float y = 248 + 98 * sinf(t * .32f) + 131 * v;
    float size = 579 - 386 * u + 180 * v;
    return {{x, y}, size, .33f * cosf(t * .48f) - .34f * v, .47f + .13f * u};
  }
  float z = t - 16;
  float x = 565 + 82 * sinf(z * .4f) + z * 5 - 104 * ramp(6, 15, z);
  float y = 413 - 146 * ramp(-1, 11, z) + 28 * sin(z * .8f);
  return {{x, y},
          381 - 220 * ramp(0, 9, z) - 86 * ramp(9, 18, z),
          -.27f * cosf(z * .53f),
          .62f};
}
Fly twin(float t, Fly a) {
  float z = t - 16;
  if (z < 0) {
    float move = ramp(6, 16, t);
    return {
        {a.pos.x + move * (-209 + 80 * sinf(t)), 944 - a.pos.y - 128 * move},
        a.span * (1 - .47f * move),
        -a.bank + .34f * move,
        -a.angle};
  }
  return {{410 + 190 * ramp(0, 14, z) + 60 * sinf(z * .52f),
           445 - 185 * ramp(0, 13, z) + 29 * sinf(z * .49f)},
          205 - 145 * ramp(0, 16, z),
          .28f * sinf(z * .57f),
          .49f};
}
// Threads retain the path, not copies of whole exposures. A tapering pen with
// a hot core, a displaced fine filament and individual firefly knots.
void seam(Image &layer, float t, bool second, float amount) {
  P last{};
  for (int k = 0; k <= 104; k++) {
    float u = k / 104.f;
    float past = t - u * 3.8f;
    Fly a = course(max(t >= 16 ? 16.f : 0.f, past));
    if (second)
      a = twin(max(t >= 16 ? 16.f : 0.f, past), a);
    P p = a.pos + P{0, a.span * a.angle * .21f}.rotate(a.bank);
    p.y += (second && t < 16 ? -1 : 1) * u * (246 + 35 * sinf(past * 1.45f));
    p.x += u * 46 * sinf(past * 1.8f);
    if (k) {
      int n = 1 + int(hypotf(p.x - last.x, p.y - last.y));
      for (int i = 0; i < n; i++) {
        P q = mix(last, p, i / float(n));
        float f = amount * (1 - u);
        pool(layer, q, 3.2f, gold * (f * .46f));
        pool(layer, q + P{12 * sinf(u * 17) * u, 0}, 1.7f,
             C{255, 227, 156} * f);
      }
    }
    last = p;
  }
}
void roof() {
  float t = beat - 16;
  if (t < 16) {
    junction(t);
    for (int y = 450; y < H; y++)
      for (int x = 0; x < W; x++)
        echo.at(x, y) = film.at(x, y);
    Fly a = course(t), b = twin(t, a);
    float first = entry(Iris, 16, 21) - 16, second = entry(Iris, 21, 26) - 16;
    float split = ramp(first, first + 1.27f, t) * .28f +
                  .72f * ramp(second, second + 4, t);
    b.pos.x = mix(a.pos.x, b.pos.x, split);
    b.pos.y = mix(944 - a.pos.y, b.pos.y, split);
    seam(film, t, false, .19f + sound[Thread].hold * .69f);
    rear(film, a, 0, 0);
    seam(echo, t, true, split * .63f);
    rear(echo, b, split, .32f * split);
    pool(echo, b.pos, b.span * .75f, gold * (.24f * split));
    water(451, t, 1);
    rings(455, 1);
    // An E from the thread opens the reflection. The waterline crosses
    // the lens on its decay. Do not flash the entire frame.
    if (t >= 10) {
      float gate = entry(Thread, 26, 31) - 16;
      float open = gate < 16 ? ramp(gate, 16, t) : 0;
      sky(echo, t - 16);
      for (int x = 0; x < W; x++) {
        float edge = 754 - 823 * open + 14 * sinf(x * .012f + t * 3) +
                     8 * sinf(x * .029f - t * 4);
        for (int y = max(0, int(edge - 30)); y < H; y++) {
          float v = y - edge;
          C &c = film.at(x, y);
          c = mix(c, echo.get(x, y + 10 * sinf(v * .19f) * ramp(70, 0, v)),
                  ramp(-23, 31, v));
          c += gold * (.27f * sat(1 - fabsf(v) * .05f));
        }
      }
      if (t >= 13 && open > 0) {
        Fly next = course(16), twin2 = twin(16, next);
        next.pos.y += 381 * ramp(16, 14, t);
        twin2.pos.y += 355 * ramp(16, 14, t);
        rear(film, twin2, 1, .32f);
        rear(film, next, 0, 0);
      }
    }
  } else {
    sky(film, t - 16);
    Fly a = course(t), b = twin(t, a);
    float wake = ramp(16, 19, t);
    seam(film, t, true, wake * (.46f + sound[Iris].hold * .48f));
    seam(film, t, false, wake * (.31f + sound[Light].hold * .56f));
    for (int i = 0; i < 32; i++) {
      float time = t - 16 - hash1(i) * 4.7f - 2;
      if (time < 0)
        continue;
      float dir = i % 2 ? -1 : 1;
      float x = 640 + dir * (737 - 510 * ramp(0, 11, time)) +
                120 * sinf(i * 37.f + time * .62f);
      float y = 420 + dir * (88 + 163 * hash1(i + 8) - time * 5) +
                59 * cosf(i * 9 + time * .66f);
      float sz = 14 + hash1(i + 79) * 44;
      rear(film, {{x, y}, sz, .5f * sinf(i + time * .52f), .48f},
           .28f * hash1(i + 104), hash1(i));
    }
    rear(film, b, 1, .32f);
    pool(film, b.pos, b.span * .68f, gold * .12f);
    rear(film, a, 0, 0);
  }
}

// The dry clap breaks a few of the little window panes into falling lights.
// The subdivision sends much smaller sparks upwards, leaving rests empty.
void air() {
  for (auto n : notes) {
    float age = beat - n.t;
    if (age < 0 || age > 3)
      continue;
    bool paper = n.part == Paper, small = n.part == Sand;
    if (!paper && !small && n.part != Valve && n.part != Thumb)
      continue;
    int seed = abs(int(n.t * 8192)) + n.key * 17;
    int count = paper ? 52 : (small ? 8 : 16);
    P start;
    if (beat < 16)
      start = {beat < 8 ? 515.f : 702.f, beat < 8 ? 311.f : 396.f};
    else if (beat >= 32)
      start = twin(beat - 16, course(beat - 16)).pos;
    else
      start = {694, 462};
    if (small)
      start = {1280 * hash1(seed + 12), 485 + 149 * hash1(seed + 13)};
    if (n.part == Thumb)
      start = {807, 598};
    for (int i = 0; i < count; i++) {
      unsigned j = seed + i * 31;
      float speed = hash1(j) * 134, dx = (hash1(j + 4) - .5f) * 214;
      float depth = hash1(j + 15);
      float dt = age - depth * .37f;
      if (dt < 0)
        continue;
      float radius = 1.3f + depth * 4;
      float trail = beat < 16 ? -122.f : 0;
      P p = start + P{(dx + trail) * dt + 21 * sinf(i + dt * 3),
                      -dt * (speed + 35) + (paper ? 59 : 7) * dt * dt};
      float a = ramp(2.61f, .24f, dt) * n.v * (.72f + .28f * sinf(12 * dt + i));
      if (small)
        radius *= .7f;
      spark(film, p, radius, (i % 4 ? gold : cold) * (a * 1.47f));
    }
  }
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
int main(int argc, char **argv) {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int n;
  if (!(cin >> n) || !n || argc < 3)
    return 2;
  for (int i = 0; i < n; i++) {
    Note q{};
    if (!(cin >> q.part >> q.t >> q.d >> q.v >> q.key) || q.part < 0 ||
        q.part >= Parts)
      return 3;
    notes.push_back(q);
  }
  if (cin.get() != '\n')
    return 4;
  for (int i = 0; i < 7; i++)
    for (int j = 0; j < (i < 3 || i == 6 ? 1 : 4); j++)
      art[i][j].read(j);
  film.init(W, H);
  echo.init(W, H);
  soft.init(W / 4, H / 4);
  blur.init(W / 4, H / 4);
  float fpb = stof(argv[1]);
  for (int i = 2; i < argc; i++) {
    int k = stoi(argv[i]);
    hear(k / fpb);
    if (beat < 16)
      side();
    else
      roof();
    air();
    finish(k);
  }
}
