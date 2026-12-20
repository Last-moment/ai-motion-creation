// Compile this translation unit separately. It shares the actual vertex calculations
// but writes the projected points out before the raster pass.
#define RECORD_PINS
static float *anchor_buffer;
#include "ice.cpp"
extern "C" void pins(float *buffer, float x, float y, float r,
    float X, float Y, float Z, float t, float fold, float split) {
  anchor_buffer=buffer;
  cx=x; cy=y;scale=r; rx=X;ry=Y;rz=Z;
  butterfly(t,fold,split,0);
}
