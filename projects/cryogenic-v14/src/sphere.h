// Broken armillary. Segmented polished crystal fins, meridians, inset glass
// studs. Independent axial phase and ballistic displacement. A partial ring
// survives the break.
void shell(float t, float turn, float open, float debris) {
  auto crown = [&](int j, int count, float r, float a, float b, float ph) {
    for (int i = 0; i < count; i++) {
      int seed = 398 * j + 13 * i;
      float noise = rnd(seed + 5), phase = i * TAU / count + ph;
      float drift = open * (.13f + .86f * noise);
      float sep = drift * 1.05f;
      V offset = {.0, .0, drift * (rnd(seed + 28) - .5f)};
      auto rotatec = [&](V v) { return v.rx(a).ry(b); };
      auto turnn = [&](V v) {
        return rotatec(v.rx(drift * 3.1f).ry(-drift * 3.5f).rz(phase));
      };
      V pivot = rotatec((V{r + sep, 0, 0} + offset).rz(phase));
      auto pt = [&](float rad, float u, float z = 0.f) {
        return pivot + turnn(V{rad, 0, z}.rz(TAU / count * u) - V{r, 0, 0});
      };
      bool tooth = (i % 4 == 0);
      float w = j == 0 ? (tooth ? .165f : .094f) : .031f;
      if (j == 3)
        w = .13f + noise * .19f;
      float z = j == 3 ? .072f : .019f;
      int side = j == 3 ? (i % 2 ? 5 : 4) : 1;
      auto face = [&](V x, V y, V m, V n, int mat, float k) {
        V nor = (y - x).cross(n - x).norm();
        quad(proj(x, nor, .94f), proj(y, nor, .18f), proj(m, nor, .6f),
             proj(n, nor, .99f), k, mat);
      };
      int sub = j == 0 ? 2 : 4;
      for (int l = 0; l < sub; l++) {
        float s = (l / (float)sub - .5f) * .93f,
              h = ((l + 1.f) / sub - .5f) * .93f;
        V A = pt(r, s), B = pt(r, h), C = pt(r + w, h), D = pt(r + w, s);
        V E = pt(r + w * .24f, s, z), F = pt(r + w * .24f, h, z),
          G = pt(r + w * .74f, h, z), H = pt(r + w * .74f, s, z);
        face(A, B, F, E, 1, .8f);
        face(E, F, G, H, side, .78f);
        face(H, G, C, D, tooth ? 4 : 0, 1.f);
        face(A, D, C, B, side, .85f);
        if (l == 0)
          face(A, E, H, D, 0, .78f);
        if (l == sub - 1)
          face(B, C, G, F, 0, .86f);
      }
      if (j == 0) {
        tube(pt(r - .04f, 0), pt(r - (tooth ? .13f : .061f), 0), .0025, .0022,
             1);
        if (tooth)
          bead(pt(r - .14f, 0), .013, 2, 6);
      }
      if (j == 3) {
        jewel(pt(r - .06f, 0, .002f), .027f, .13f, phase, .3f, t + phase, 5);
      }
    }
  };
  crown(0, 96, .962f, .32f, turn * .43f, t * .26f);
  crown(1, 18, 1.19f, 1.37f, turn * .65f, -t * .33f);
  crown(2, 36, .791f, -.86f, -turn * .71f, t * .39f);
  crown(3, 26, .49f, turn * .26f, .68f + turn * .6f, -turn * .41f);
  for (int j = 0; j < 9; j++) {
    V prev;
    float radius = .46f + j * .092f + .25f * open;
    for (int i = 0; i <= 128; i++) {
      float a = i * TAU / 128;
      V p = V{radius * cosf(a), radius * sinf(a), 0}
                .rx(.95f + j * .246f)
                .ry(turn * .71f + j * .43f);
      float g = (j % 3 ? .0013f : .0032f);
      if (i > 0 && (!j || i < 120 - j * 4))
        tube(prev, p, g, g, 1);
      if (i % 43 == 0)
        bead(p, g * 5, 2, 6);
      prev = p;
    }
  }
  bead({}, .056f, 2, 24);
  for (int i = 0; i < 120; i++) {
    float a = rnd(i + 17) * TAU, r = .46f + rnd(i + 10) * 1.19f + open * .76f;
    V p = V{r, .07f * sinf(a * 3 + t), (rnd(i + 135) - .42f) * (.75f + debris)}
              .rz(a + .095f * t);
    float l = (.011f + .096f * sq(rnd(106 + i))) * debris;
    jewel(p, .145f * l, l, a + open * 3, .83f + t * .61f, t * .61f + i,
          i % 3 ? 0 : 4);
  }
}
