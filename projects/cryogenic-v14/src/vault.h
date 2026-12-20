// A helical corridor of fracture faces. Eye at +Z, each row recedes in -Z.
// All vertices move in camera space. The aperture is handled by the graphic
// pass.
void vault(float t, float walk, float open, float energy) {
  auto slab = [&](V p, V a, V b, V d, int m) {
    V z = p - a - b - d;
    auto tile = [&](V q, V u, V v, int mat, float k) {
      V n = u.cross(v).norm();
      quad(proj(q, n, .75), proj(q + u, n, .72), proj(q + u + v, n, .04),
           proj(q + v, n, .32), k, mat);
    };
    a = a * 2;
    b = b * 2;
    d = d * 2;
    tile(z + d, a, b, m, .94f);
    tile(z, a, d, 1, .45f);
    tile(z + b, a, d, m, .23f);
    tile(z, b, d, 1, .36f);
    tile(z + a, b, d, 5, .52f);
    tile(z, b, a, 1, .24f);
  };
  for (int j = 0; j < 21; j++) {
    float h = -.72f * j + walk;
    float r = 1.09f + .145f * cosf(.64f * j + .85 * t) + .8f * open;
    if (h > 2.9f)
      continue;
    float phase = .088f * j + .022f * j * j + .09f * sinf(t * .45);
    V center = {.32f * sinf(j * .42f + t * .6f),
                .27f * cosf(t * .56f + j * .28f), h};
    V prev;
    for (int i = 0; i <= 88; i++) {
      float a = TAU * i / 88 + phase;
      V p = center + V{r, 0, 0}.rz(a);
      if (i && (i + j * 3) % 22 > 2)
        tube(prev, p, (j % 3 ? .0034f : .006f), .0039f, 1);
      if (i % 4 == 0) {
        V u = {cosf(a), sinf(a), 0};
        tube(p, p - u * (i % 16 ? .025f : .073f), .0032f, .0025f, 2);
      }
      prev = p;
    }
    for (int i = 0; i < 37; i++) {
      int k = 1003 * j + 13 * i + 2;
      float a = phase + TAU * i / 37.f;
      V u = {cosf(a), sinf(a), 0}, v = {-sinf(a), cosf(a), 0};
      float l = .16f + .42f * rnd(k + 3) + .85f * sq(rnd(k + 4));
      float in = r + .028f + .35f * sq(rnd(k)) + .3f * rnd(k + 6) * open;
      float w = .005f + .085f * sq(rnd(k + 2));
      V p = center + u * (in + .5 * l) + V{0, 0, -.28f * rnd(k + 5)};
      if (i % 3 == 0 || rnd(k + 1) < .75f)
        slab(p, u * (l * .5f), v * w,
             V{.02f * open, 0, .04f + .31f * rnd(k + 7)}, (i + j) % 2 ? 4 : 1);
      if (i % 3 == 0)
        tube(center + u * (in - .014f),
             center + u * (in - .014f) + V{0, 0, -1.36f}, .0021f, .0035f, 4);
      if (i % 11 == 0)
        jewel(p - u * (l * .5f + .055f), .018f, .085f, a + .12f, .1f, t, 2);
    }
  }
}
