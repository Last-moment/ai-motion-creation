// Parametric ice flower, studio reflections and perspective z-buffer.
// Camera on +Z. Material encodes three-chromatic studio reflection, absorption
// and a polished rim.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
constexpr float PI = 3.14159265359f, TAU = 2 * PI;
inline float cl(float x) { return max(0.f, min(1.f, x)); }
inline float sq(float x) { return x * x; }
inline float sm(float x) {
  x = cl(x);
  return x * x * (3 - 2 * x);
}
inline float rnd(int i) {
  uint32_t a = uint32_t(i) * 747796405u + 2891336453u;
  a = ((a >> ((a >> 28u) + 4u)) ^ a) * 277803737u;
  return ((a >> 22u) ^ a) * 2.32830643654e-10f;
}
struct V {
  float x = 0, y = 0, z = 0;
  V operator+(V b) const { return {x + b.x, y + b.y, z + b.z}; }
  V operator-(V b) const { return {x - b.x, y - b.y, z - b.z}; }
  V operator*(float a) const { return {x * a, y * a, z * a}; }
  V operator*(V b) const { return {x * b.x, y * b.y, z * b.z}; }
  float dp(V b) const { return x * b.x + y * b.y + z * b.z; }
  V cross(V b) const {
    return {y * b.z - z * b.y, z * b.x - x * b.z, x * b.y - y * b.x};
  }
  V norm() const { return *this * (1.f / sqrtf(dp(*this) + 1e-20f)); }
  V rz(float a) const {
    float s = sin(a), c = cos(a);
    return {x * c - y * s, x * s + y * c, z};
  }
  V ry(float a) const {
    float s = sin(a), c = cos(a);
    return {x * c + z * s, y, z * c - x * s};
  }
  V rx(float a) const {
    float s = sin(a), c = cos(a);
    return {x, y * c - z * s, y * s + z * c};
  }
};
V mix(V a, V b, float t) { return a + (b - a) * t; }
constexpr V WHITE{1, 1, 1}, BLUE{.07, .19, .87}, CYAN{.12, .88, 1};
float box(float a, float x, float r, float f) {
  return sm((r - abs(x - a)) / f);
}
V studio(V d) {
  float h = d.y + .21f * d.x + .09f * d.z, u = d.x + .135f * d.z;
  V c = mix({.006, .014, .052}, {.46, .588, .81}, sm(h * .91f + .13f));
  c = mix(c, {.87, .93, 1.04}, sm(-h * 2.1f - 1.f));
  c = mix(c, BLUE, sm(.35f - 3.5f * abs(h + .37f)) * .9f);
  c = mix(c, {.015, .029, .095}, box(-.55, u, .26, .16) * .92f);
  c = mix(c, BLUE * .38, box(.46, h, .18, .05f) * .92f);
  c = c +
      V{.74, .92, 1.05} *
          (box(.35f, h, .153f, .12f) * box(.17f, u, .91f, .15f) * 1.4f) +
      WHITE * (box(.855f, h, .105f, .057f) * 2.7f) +
      WHITE * (box(-.343f, h, .035f, .018f) * 2.0f) +
      V{.45, .86, 1.28} * (box(-.28f, h, .016f, .012f) * 1.2f) +
      V{.67, .95, 1.3} * (box(-.63f, u, .09f, .07f) * 1.4f) +
      V{.97, .97, 1.12} *
          (box(.745f, u, .132f, .067f) * box(.08f, h, .869f, .58f) * 1.86f) +
      V{1.05, .72, .60} *
          (box(-.47f, u, .036f, .023f) * box(.25f, h, .78f, .36f)) +
      V{.11, .36, .89} * (box(-.12f, u, .2f, .18f) * box(.16f, h, .45f, .23f));
  c = c + WHITE * (3.5f * sm((d.dp({-.63, .47, .62}) - .962f) * 40));
  return c;
}
static const int N = 448;
static V studioMap[6][N * N];
static bool ready = false;
void init() {
  if (ready)
    return;
  for (int k = 0; k < 6; k++)
    for (int y = 0; y < N; y++)
      for (int x = 0; x < N; x++) {
        float X = (x + .5f) * 2 / N - 1, Y = (y + .5f) * 2 / N - 1,
              L = (k & 1) ? -1 : 1;
        V d = k < 2 ? V{L, X, Y} : k < 4 ? V{X, L, Y} : V{X, Y, L};
        studioMap[k][y * N + x] = studio(d.norm());
      }
  ready = true;
}
inline V env(V d) {
  float ax = abs(d.x), ay = abs(d.y), az = abs(d.z), x, y, z;
  int f;
  if (ax > ay && ax > az)
    x = d.y, y = d.z, z = ax, f = d.x < 0;
  else if (ay > az)
    x = d.x, y = d.z, z = ay, f = 2 + (d.y < 0);
  else
    x = d.x, y = d.y, z = az, f = 4 + (d.z < 0);
  float inv = (N * .5f - .6f) / z;
  return studioMap[f][int(y * inv + N * .5f) * N + int(x * inv + N * .5f)];
}
struct Vertex {
  V p, n;
  float rim = 0;
};
struct Pix {
  float z;
  uint8_t r, g, b, a;
};
int W, H, AA;
float cx, cy, scale, rx, ry, rz, dist = 4.3f, hilite;
vector<Pix> pixels;
V rotate(V p) { return p.rz(rz).ry(ry).rx(rx); }
Vertex proj(V p, V n, float r = 0) {
  p = rotate(p);
  float z = dist / (dist - p.z);
  return {{cx + p.x * scale * z, cy - p.y * scale * z, z}, rotate(n), r};
}
inline uint8_t ch(float x) { return (uint8_t)(cl(x) * 255 + .5f); }
inline V shade(V n, V ray, float edge, float ao, int mat, float rel) {
  n = n.norm();
  float cosi = n.dp(ray);
  if (cosi < 0)
    n = n * (-1), cosi = -cosi;
  V r = n * (2 * cosi) - ray;
  V l = env(r);
  V ref = env(V{r.x * .73f + n.y * .76f, -r.y + .09f, r.z * .7f - n.x * .47f});
  float ir = 1 - cosi;
  float fres = sq(ir) * ir;
  float core = sm(1.f - rel * 4.7f);
  V c;
  if (mat == 1) { // small chrome fittings
    c = l * V{.88, .96, 1.f} + V{.015, .035, .095};
  } else if (mat == 2) { // inner pearl
    c = l * .49f + mix(BLUE, V{.76, .98, 1.1}, sq(cosi)) * 1.1f +
        WHITE * sq(cosi * cosi) * hilite;
  } else if (mat == 4 || mat == 5) {
    V tint = mat == 4 ? V{.19, .65, 1.17} : V{.44, .94, 1.22};
    c = l * tint * 1.07f + ref * V{.065, .17, .39} + V{.004, .055, .234} +
        V{.2, .63, .87} *
            (.51f * edge * edge * (.19f + sq(r.z)) + .12f * hilite);
    c = c + V{.19, .30, .77} * sq(ir);
    if (mat == 5)
      c = c + V{.08, .38, .42} * (.46f + fres);
  } else if (mat == 3) {
    c = l * .52f + V{.2, .54, 1} * (.4f + hilite);
  } else {
    float e = cl(abs(edge));
    V tint = mix(V{.33, .53, .98}, V{.917, .96, 1.06}, ao);
    c = l * tint * (.82f + .22f * fres) +
        ref * V{.089, .139, .257} * (1 - cosi * .42f);
    c = c + V{.008, .016, .072} * (1.05f - .55f * ao) +
        V{.04, .28, .82} * (sq(ir) * .56f);
    c = c + V{.19, .47, .64} * sq(e) * (.24f + abs(r.z)) +
        V{.34, .8, 1.2} * (core * hilite);
    float rainbow = (ref.x - ref.z) * .13f;
    c = c + V{rainbow, 0, -rainbow} * e;
  }
  c = c + V{.74, .90, 1.0f} * (fres * .65f + hilite * core * core * .19f);
  float v = c.dp({.27f, .58f, .15f});
  return mix(c, WHITE * v, .27f) * V{.91f, .88f, .86f};
}
void tri(Vertex a, Vertex b, Vertex c, float ao, int mat) {
  float x = a.p.x, y = a.p.y;
  int x0 = max(0, (int)floor(min({x, b.p.x, c.p.x}))),
      x1 = min(W, (int)ceil(max({x, b.p.x, c.p.x})));
  int y0 = max(0, (int)floor(min({y, b.p.y, c.p.y}))),
      y1 = min(H, (int)ceil(max({y, b.p.y, c.p.y})));
  if (x1 <= x0 || y1 <= y0)
    return;
  V d = b.p - a.p, e = c.p - a.p;
  float l = d.x * e.y - d.y * e.x;
  if (abs(l) < .00001f)
    return;
  float du = e.y / l, dv = -d.y / l, fu = -e.x / l, fv = d.x / l;
  for (int j = y0; j < y1; j++) {
    float u = du * (x0 + .5f - x) + fu * (j + .5f - y),
          v = dv * (x0 + .5f - x) + fv * (j + .5f - y);
    Pix *P = pixels.data() + j * W + x0;
    for (int i = x0; i < x1; i++, u += du, v += dv, P++) {
      if (u < -.0001f || v < -.0001f || u + v > 1.0001f)
        continue;
      float z = a.p.z + d.z * u + e.z * v;
      if (z <= P->z)
        continue;
      float X = (cx - i - .5f) / scale, Y = (j + .5f - cy) / scale;
      V ray = V{X, Y, dist}.norm();
      V nn = a.n * (1 - u - v) + b.n * u + c.n * v;
      float rim = a.rim * (1 - u - v) + b.rim * u + c.rim * v;
      V s = shade(nn, ray, rim, ao, mat, sqrt(X * X + Y * Y));
      *P = {z, ch(s.x), ch(s.y), ch(s.z), 255};
    }
  }
}
void quad(Vertex a, Vertex b, Vertex c, Vertex d, float ao, int m = 0) {
  tri(a, b, c, ao, m);
  tri(a, c, d, ao, m);
}
void bead(V p, float R, int mat = 1, int B = 12) {
  Vertex line[80], a, b;
  for (int j = 0; j <= B; j++) {
    for (int i = 0; i <= B * 2; i++) {
      V n = V{1, 0, 0}.ry(i * PI / B).rz(0);
      float q = j * PI / B;
      n = {n.x * sinf(q), cosf(q), n.z * sinf(q)};
      Vertex t = proj(p + n * R, n);
      if (i && j)
        quad(a, line[i], t, b, 1, mat);
      a = line[i];
      line[i] = b = t;
    }
  }
}
struct Leaf {
  float length, width, bend, tilt, angle, twist, root, sep, spin, roll;
  V shift;
  V at(float t, float w, float dv = 0) {
    float peak = powf(max(0.f, sinf(t * PI)), .82f),
          en = peak * (1.29f - .72f * t) + .001f;
    float b = twist * (.04f + 1.2f * t - .58f * t * t) * 2 + roll;
    float x = root + length * (t - .022f * t * t * t);
    float y = width * en * w;
    float z = width * en *
              (.17f - .20f * abs(w) + .41f * w * w +
               .070f * cosf(11 * w + 3 * t) - .14f * abs(w * w * w) + dv);
    float zz = bend * length * (t * t * t - .77f * t * t - .18f * t);
    V v =
        V{0, y, z}.rx(b) + V{x, .064f * length * twist * sinf(t * PI) * t, zz};
    V o = {root + length * .5f, 0, 0};
    v = (v - o).rx(spin * .27f).rz(spin).ry(spin * .6f) + o;
    return (v.ry(-tilt) + V{sep, 0, 0}).rz(angle) + shift;
  }
  void build(float spec, int L = 26, int K = 12) {
    Vertex grid[50][33];
    for (int i = 0; i <= L; i++) {
      float t = i / (float)L;
      for (int j = 0; j <= K; j++) {
        float w = 2.f * j / K - 1;
        V p = at(t, w);
        V n = (at(t + .002, w) - at(t - .002, w))
                  .cross(at(t, w + .002) - at(t, w - .002))
                  .norm();
        float rim = j == 0 || j == K ? 1.f : j == K / 2 ? .57f : 0.f;
        grid[i][j] = {p, n, rim};
      }
    }
    for (int i = 0; i < L; i++)
      for (int j = 0; j < K; j++) {
        Vertex A = grid[i][j], B = grid[i + 1][j], C = grid[i + 1][j + 1],
               D = grid[i][j + 1];
        V fac = (B.p - A.p).cross(D.p - A.p).norm();
        auto cut = [&](Vertex v) {
          return proj(v.p, mix(v.n, fac, .41f), v.rim);
        };
        quad(cut(A), cut(B), cut(C), cut(D), spec);
        if ((j == 0 || j == K - 1) && width > .022f) {
          Vertex u = j == 0 ? A : D, v = j == 0 ? B : C;
          V s = u.n * (width * .102f), h = v.n * (width * .102f);
          V n = (v.p - u.p).cross(s + h).norm();
          quad(proj(u.p, n, 1), proj(v.p, n, 1), proj(v.p - h, n, .3),
               proj(u.p - s, n, .3), .89f);
        }
      }
  }
};
void tube(V p, V q, float a, float b, int m) {
  V D = (p - q).norm(), E = D.cross({.23, .51, .74}).norm(),
    F = E.cross(D).norm();
  Vertex x, y;
  for (int i = 0; i <= 6; i++) {
    V n = E * cosf(i * TAU / 6) + F * sinf(i * TAU / 6);
    Vertex u = proj(p + n * a, n), v = proj(q + n * b, n);
    if (i)
      quad(x, y, v, u, 1, m);
    x = u;
    y = v;
  }
}
void jewel(V p, float r, float l, float a, float b, float roll, int mat) {
  auto R = [&](V d) { return d.rx(roll).ry(b).rz(a); };
  V A = p + R({-l * .54f, 0, 0}), B = p + R({l * .46f, 0, 0});
  V prev = {};
  for (int i = 0; i <= 6; i++) {
    V u = p + R({l * .066f, r * cosf(i * TAU / 6), r * sinf(i * TAU / 6)});
    if (i) {
      V n = (prev - A).cross(u - A).norm(), m = (prev - B).cross(u - B).norm();
      tri(proj(A, n, 1), proj(prev, n), proj(u, n), .65f, mat);
      tri(proj(B, m, 1), proj(prev, m), proj(u, m), .95f, mat);
    }
    prev = u;
  }
}
void flower(float t, float open, float split, float scatter, float rings) {
  float u = open;
  int offs = 0;
  // Separate whorls, with fine metal filaments following the petal bases.
  for (int k = 0; k < 4; k++) {
    int lim = (int[]){6, 6, 6, 12}[k];
    for (int i = 0; i < lim; i++) {
      int seed = (offs + i + 4) * 103;
      float r = rnd(seed), f = rnd(seed + 1), g = rnd(seed + 2);
      float a = TAU * i / lim + (float[]){0, .51f, .16f, .21f}[k] +
                .04f * (r - .5f) + .07f * sinf(t * .82f + k);
      float h = (float[]){.99f, .76f, .62f, .42f}[k] * (.93f + .12f * r);
      float wid = (float[]){.168f, .115f, .111f, .051f}[k] * (.9f + .22f * f);
      float tilt =
          (1 - u) * 1.5f +
          u * ((float[]){-.24f, .14f, .42f, .68f}[k] + .18f * (g - .5f)) +
          .048f * cosf(t + a * 2);
      float dr = split * ((1.04f + r * .49f) - .12f * k);
      float dyn = sin(t * .58f + g * 6.28f);
      V ofs =
          V{.07f * dr * dyn, (r - .5f) * dr * .69f, (g - .5f) * dr * 1.6f}.rz(
              a);
      Leaf pet = {h,
                  wid,
                  .88f + .36f * f + .30f * dyn,
                  tilt,
                  a,
                  (f - .5f) * 1.1f - .34f + .31f * dyn,
                  .039f,
                  dr,
                  dr * (r - .37f) * 5.f,
                  .19f * dyn + .22f * (g - .5f),
                  ofs};
      pet.build(.45f + .5f * g);
      if (k <= 2) {
        for (int side : {-1, 1}) {
          V prev = pet.at(.03, side);
          for (int j = 1; j <= 16; j++) {
            V p = pet.at(.03f + j * .06f, side);
            tube(prev, p, .00155f, .00155f, 1);
            prev = p;
          }
        }
        if (k == 1) {
          V p = pet.at(.96, 0), q = p + (p - pet.at(.86, 0)) * 2.3f;
          tube(p, q, .0038f, .0009f, 1);
          bead(q, .011f, 1, 6);
        }
      }
    }
    offs += lim;
  }
  for (int i = 0; i < 24; i++) {
    int seed = 1000 + i * 7;
    float a = i * TAU / 24 + t * .04f, r = rnd(seed), g = rnd(seed + 1);
    V start = V{.041f, .008f, .054f}.rz(a);
    V end =
        V{.105f + r * .118f + split * .36f, 0, .135f + .24f * g}.rz(a + .41f);
    tube(start, end, .0045f, .0014f, 1);
    bead(end, .006f + r * .013f, i % 4 ? 1 : 3, 7);
  }
  bead({0, 0, .14f}, .106f, 2, 30);
  for (int i = 0; i < 66; i++) {
    int seed = 45128 + i * 17;
    float a = i * TAU / 66. + .05f * sinf(t + seed), r = rnd(seed),
          g = rnd(seed + 1), f = rnd(seed + 2);
    float h = .43f + r * .51f + scatter * (.12f + .86f * f) +
              split * (.26f + g * .55f);
    V p =
        V{h, 0, (.7f + scatter * .88f) * (g - .5f) + .14f * sinf(t * .54f + i)}
            .rz(a);
    if (i % 3)
      jewel(p, (.003f + .021f * f * f) * (.51f + scatter),
            (.03f + .205f * f * f) * (.4f + scatter), a + .24f * t * r - .24f,
            a + t * .5f, g * 36 + t * .4f, i % 5 == 0);
    else
      bead(p, (.002f + .022f * r * r * r) * (.71f + scatter * .68f),
           i % 4 ? 1 : 2, 7);
  }
  if (rings > .02)
    for (int j = 0; j < 3; j++) {
      V q{};
      for (int i = 0; i <= 196; i++) {
        float phi = i * TAU / 196 + .05f * t,
              r = (.76f + j * .064f) * (1 + split * .64f);
        V p = V{r, 0, 0}
                  .rz(phi)
                  .rx(.3f + j * .44f + .18f * sinf(.6f * t))
                  .ry(-.23f * j)
                  .rz(j * .98f + .16f * t);
        float w = rings * (j == 2 ? .0024f : .0014f);
        if (i)
          tube(q, p, w, w, 1);
        if (i % 49 == 0)
          bead(p, w * 6, 1, 6);
        q = p;
      }
    }
}
#include "butterfly.h"
#include "sphere.h"
#include "vault.h"
extern "C" void render(uint8_t *dst, int width, int height, int ss, float x,
                       float y, float radius, float ax, float ay, float az,
                       float t, float open, float split, float scatter,
                       float rings, float pulse) {
  init();
  W = width * ss;
  H = height * ss;
  AA = ss;
  cx = x * ss;
  cy = y * ss;
  scale = radius * ss;
  rx = ax;
  ry = ay;
  rz = az;
  hilite = pulse;
  pixels.resize(W * H);
  fill(pixels.begin(), pixels.end(), Pix{});
  if (rings < -2.5f) vault(t,open,split,scatter);
  else if (rings < -1.5f) shell(t,open,split,scatter);
  else if (rings < 0)
    butterfly(t, open, split, scatter);
  else
    flower(t, open, split, scatter, rings);
  for (int y = 0; y < height; y++)
    for (int x = 0; x < width; x++) {
      int R = 0, G = 0, B = 0, A = 0;
      for (int v = 0; v < AA; v++)
        for (int u = 0; u < AA; u++) {
          Pix p = pixels[(y * AA + v) * W + x * AA + u];
          R += p.r;
          G += p.g;
          B += p.b;
          A += p.a;
        }
      int n = AA * AA;
      *dst++ = R / n;
      *dst++ = G / n;
      *dst++ = B / n;
      *dst++ = A / n;
    }
}
