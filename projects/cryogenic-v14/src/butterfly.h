// Four independently hinged, cut-crystal wings. Vertices are in thorax space.
// Both surfaces, the thin edge, spar and tapered veins move with their facet.
void butterfly(float t, float fold, float split, float motes) {
  static const V upper[] = {
      {.022, .063, 0}, {.115, .244, 0},  {.34, .478, 0},   {.586, .658, 0},
      {.834, .781, 0}, {1.047, .814, 0}, {1.012, .608, 0}, {.932, .445, 0},
      {.938, .398, 0}, {.823, .238, 0},  {.836, .188, 0},  {.697, .074, 0},
      {.535, .010, 0}, {.27, -.038, 0},  {.024, -.035, 0}};
  static const V lower[] = {
      {.03, -.039, 0},  {.25, -.02, 0},   {.574, -.008, 0}, {.678, -.043, 0},
      {.727, -.141, 0}, {.691, -.228, 0}, {.699, -.301, 0}, {.573, -.387, 0},
      {.551, -.473, 0}, {.436, -.481, 0}, {.316, -.689, 0}, {.29, -.483, 0},
      {.166, -.428, 0}, {.106, -.293, 0}, {.034, -.149, 0}};
  for (int s : {-1, 1}) {
    for (int wing = 0; wing < 2; wing++) {
      auto points = wing ? lower : upper;
      V heart = wing ? V{.317, -.237, .074} : V{.432, .222, .124};
      const float hinge =
          fold * (wing ? .79f : 1.f) + .052f * sinf(3 * t + .6f * s + wing);
      auto flex = [&](V a) {
        a.z += (wing ? -.045f : .03f) * a.x +
               .05f * a.x * a.x * sinf(7 * t + 1.6f * a.x + wing);
        a.x *= s;
        return a.ry(-s * hinge);
      };
      for (int i = 0; i < 15; i++) {
        int key = 23 * (s + 2) + i + wing * 177;
        V a = points[i], b = points[(i + 1) % 15];
        a.z = .023f * sinf(i * TAU / 5);
        b.z = .023f * sinf((i + 1) * TAU / 5);
        V axis = flex((a + b + heart) * .3333333f);
        V shift = (axis.norm() * (.3f + 1.17f * rnd(key + 44)) +
                   V{rnd(key + 22) - .5f, rnd(key + 52) - .5f,
                     (rnd(key) - .35f) * 1.39f}) *
                  split;
        auto M = [&](V q) {
          return axis + shift +
                 (flex(q) - axis)
                     .ry(split * (rnd(2 * key) - .5f) * 6)
                     .rz(split * (rnd(3 * key) - .5f) * 5);
        };
#ifdef RECORD_PINS
        V screen = proj(M(a), V{0,0,1}).p;
        const int idx = ((s > 0 ? 30 : 0)+15*wing+i)*3;
        anchor_buffer[idx] = screen.x;
        anchor_buffer[idx+1] = screen.y;
        anchor_buffer[idx+2] = screen.z;
        continue;
#endif
        auto facet = [&](V x, V y, V z, int mat, float edge) {
          V n = (y - x).cross(z - x).norm();
          tri(proj(x, n, .15f), proj(y, n, edge), proj(z, n, edge), .9f, mat);
        };
        for (int side : {-1, 1}) {
          V p = heart;
          p.z *= side;
          V l = mix(p, a, .63f + .09f * cosf(i * TAU / 3));
          V r = mix(p, b, .63f + .09f * cosf((i + 1) * TAU / 3));
          l.z += side * .032f;
          r.z += side * .032f;
          V x = M(a), y = M(b), A = M(l), B = M(r), P = M(p),
            C = M(mix(p, (l + r) * .5f, .43f) + V{0, 0, side * .012f});
          facet(P, A, C, i % 3 == 2 ? 0 : 4, .38f);
          facet(P, C, B, i % 2 == 1 ? 4 : 5, .43f);
          facet(C, A, B, i % 3 == 1 ? 5 : 4, .75f);
          facet(A, x, y, i % 3 ? 4 : 0, 1);
          facet(A, y, B, i % 4 ? 0 : 5, .54f);
          tube(P, A, .004, .0018, 1);
          tube(A, x, .0021, .0014, 1);
          if (i % 2 == 1)
            bead(A, .009, 2, 6);
        }
        tube(M(a), M(b), .004, .003, 1);
        if (i == 5 || i == 10)
          bead(M(a), .013, 2, 9);
      }
    }
#ifdef RECORD_PINS
    continue;
#endif
    V tip{0, .106, .019};
    for (int i = 1; i <= 22; i++) {
      float p = i / 22.f;
      V q = {s * (.07f * p + .13f * p * p), .112f + .36f * p - .095f * p * p,
             .045f + .1f * p};
      tube(tip, q, .0049f - .003f * p, .0048f - .003f * p, 1);
      tip = q;
    }
    bead(tip, .012, 2, 9);
  }
#ifdef RECORD_PINS
  return;
#endif
  jewel({0, -.104, 0}, .044, .599, PI / 2, 0, .3 + t * .48, 1);
  for (int i = 0; i < 11; i++)
    bead({0, .136f - .046f * i, .023f},
         (.031f + .017f * sinf(PI * i / 10)) * (1 - .041f * i), i == 2 ? 2 : 1,
         10);
  bead({0, .054, .062}, .04, 2);
  for (int i = 0; i < 86; i++) {
    float a = i * 2.399963f + t * (.16f + .24f * rnd(i)), k = rnd(i + 256),
          d = .41f + rnd(i + 445) * 1.16f + split * .4f;
    V p = V{d, 0, rnd(i + 59) * 1.6f - .84f}.rz(a);
    if (i % 4)
      jewel(p, motes * (.002f + .019f * k * k), motes * (.02f + .162f * k * k),
            a + .34f * t, a + t * .55f, t * .63f, i % 2 ? 4 : 1);
    else
      bead(p, motes * (.004f + .019f * k * k), 2, 7);
  }
}
