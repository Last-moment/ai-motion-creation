// Glyph material in the type carriage's local space. Premultiplied BGRA in/out.
// Small deterministic pits stay on the emulsion. Only the light rig travels.
#include <algorithm>
#include <cmath>
#include <cstdint>
namespace {
inline float sq(float x){return x*x;}
inline float sat(float a){return std::clamp(a,0.f,1.f);}
inline float smooth(float x){float s=sat(x);return s*s*(3.f-2.f*s);}
inline float hash(int x,int y){
    uint32_t s=uint32_t(x)*2747636419u+uint32_t(y)*2654435761u;
    s=(s^(s>>16))*2246822519u;s=(s^(s>>13))*3266489917u;
    return ((s^(s>>16))&65535u)/65535.f-.5f;
}
}
extern "C" void frost(uint8_t *pix,const uint8_t *field,uint8_t *spec,int w,int h,
     float sc,float cx,float cy,float width,float cap,float sweep,float t,float amount){
   int step=std::max(1,int(1.55f*sc+.5f));
   for(int j=0;j<h;j++){
      float y=(j/sc-cy)/cap;
      float tooth=8*hash(87,j);
      for(int i=0;i<w;i++){
         int idx=j*w+i;
         auto *b=pix+4*idx;
         if(!b[3])continue;
         float a=b[3]/255.f,x=(i/sc-cx)/width;
         float nx=(field[j*w+std::max(0,i-step)]-field[j*w+std::min(w-1,i+step)])*(1/168.f);
         float ny=(field[std::max(0,j-step)*w+i]-field[std::min(h-1,j+step)*w+i])*(1/168.f);
         float bevel=std::min(1.f,(nx*nx+ny*ny)*1.8f);
         float rim=-nx*.66f-ny*.94f;
         float v=y+.22f*x+.084f*sinf(6.6f*x+.043f*t)+.052f*ny;
         float u=x-.17f*y*cap/width-sweep;
         // Cold sky, tight milled horizon, shadow band, ice at the foot.
         float line=-.017f+.038f*cosf(.09f*t);
         float base=221.f+32.f*cosf((v+.13f)*9.f)-135.f*smooth((v-line)*31.f)
                   +143.f*smooth(3.0f*(v-line)) +39.f*expf(-sq((v-line+.017f)*37.f));
         float hot=expf(-sq(u*11.f)), blade=expf(-sq((u+.017f)*89.f));
         float iridescence=.5f+.5f*sinf(17.f*x-6.3f*v+.023f*t);
         float grain=tooth+29.f*hash(i,j)+8*hash(i/3,j/2)+6*hash((i+j/8)/17,j);
         float value=base+grain +83.f*hot+55.f*blade-20.f*expf(-sq((u-.102f)*28.f))
                  +bevel*(-28.f+132.f*rim);
         float blue=1.f-smooth((value-130.f)/123.f);
         float ink[3]={value+56.f*blue+6.f,value+blue*(21.f+14.f*iridescence),value-blue*(15.f+14.f*iridescence)};
         for(int k=0;k<3;k++){
            float z=(1-amount)*b[k]+amount*a*std::clamp(ink[k],0.f,255.f);
            b[k]=uint8_t(std::clamp(z+.5f,0.f,255.f));
         }
         spec[idx]=uint8_t(b[3]*sat(.045f+.17f*smooth((value-207.f)/41.f)+.73f*hot+.21f*blade+.62f*sat(rim)));
      }
   }
}
