in vec2 uv;
in vec2 xy;
out vec4 frag;
uniform sampler2D photo;
uniform vec3 shadow,warm,cool;
uniform vec4 surfaceE;   // intensity, life, veil, alpha
uniform vec4 ribbon;     // highlight angle, sheen offset, trace alpha, phase
uniform vec4 crop;       // curved reveal angle and thresholds, exposure width
uniform vec4 spatial;    // silhouette offset x, y, rim width, rim intensity
uniform vec4 geo;
uniform vec4 poster;    // spot print, selective chroma, break point, density

float coverage(vec2 t){
 return texture(photo,t).a*sm(.502,.496,max(abs(t.x-.5),abs(t.y-.5)));
}
void main(){
 vec2 p=pt(gl_FragCoord.xy/res);
 vec2 u=R(crop.x)*p;
 float point=u.y+.186*u.x*u.x+.033*sin(4.17*u.x+.993*ribbon.w);
 float on=sm(crop.y-crop.w,crop.y,point)*sm(crop.z+crop.w,crop.z,point);
 if(on<.001)discard;
 vec4 raw=texture(photo,uv);
 float alpha=raw.a;
 vec2 shift=spatial.xy/max(abs(geo.zw),vec2(.03));
 float trace=coverage(uv-shift)*ribbon.z;
 if(alpha+trace<.0002)discard;
 vec3 src=raw.rgb/max(raw.a,.004);
 float value=dot(src,vec3(.217,.687,.096));
 float hi=sm(.25,.968,value);
 vec2 q=R(ribbon.x)*p;
 float grad=q.x+.24*q.y*q.y+.056*sin(7.*q.y+.23*ribbon.w)-ribbon.y;
 float satin=exp(-sq(grad*4.51));
 float line=exp(-sq(grad*47.86));
 vec3 c=mix(shadow,cool,sm(.083,.91,value));
 c=mix(c,warm,.476*sq(hi)+.179*satin);
 vec3 art=(src-.42)*1.086+.428;
 art+=.096*shadow*(1.-hi);
 art*=mix(vec3(.981,.981,1.046),vec3(1.037,.987,.958),.331+.619*hi);
 if(poster.x>.001){
  float pigment=smoothstep(.071,.855,value);
  float level=mix(pigment,pow(pigment,.647),.5);
  float v=clamp(value*1.057-poster.w,.0,1.);
  float tread=smoothstep(.024,.544,v);
  float thread=smoothstep(poster.z-.04,poster.z+.13,v);
  vec3 dyes=mix(shadow,warm,.342*tread+.537*sm(.176,.537,v));
  dyes=mix(dyes,cool,.61*thread+.36*sm(poster.z-.143,.969,v));
  float hatch=cos((p.x+.32*p.y)*483.+v*4.1);
  dyes*=1.+.084*hatch*(1.-level);
  float cyan=sm(.088,.246,min(src.g,src.b*1.219)-src.r);
  vec3 lo=mix(dyes,art,mix(.191,.097,level));
  c=mix(c,mix(lo,mix(vec3(.005,.347,.286),vec3(.518,1.416,1.286),level),cyan*poster.y),poster.x);
 }
 if(poster.z<-.002){
  float d=clamp(1.-value-poster.w,.0,1.);
  vec3 photoR=mix(shadow,warm,smoothstep(.163,.549,d));
  photoR=mix(photoR,cool,.611*sm(-poster.z-.081,-poster.z+.043,d)+.391*sm(.428,.837,d));
  float hatch=cos((p.x-.72*p.y)*513.+d*5.1);
  photoR*=.996+.092*hatch*sm(.22,.49,d);
  c=mix(shadow,photoR,poster.x);
 }
 c=mix(c,art,surfaceE.y);
 float edge=1.-coverage(uv+spatial.z*vec2(.74,-.92)/geo.zw);
 float seam=1.-coverage(uv+spatial.z*vec2(-.76,.339)/geo.zw);
 vec3 cg=mix(cool,warm,satin+.146*hi);
 c+=cg*(.142*satin+.089*line)*surfaceE.z*mix(.237,1.,hi);
 c+=mix(cool,warm,.79)*edge*spatial.w;
 c+=cool*.428*seam*spatial.w;
 c*=surfaceE.x;
 vec3 silk=mix(warm,cool,sm(-.36,.713,p.y+.21*p.x))*(.788+.138*satin);
 vec3 fin=c*alpha+silk*trace*(1.-alpha);
 float a=alpha+trace*(1.-alpha);
 frag=vec4(fin,a)*on*surfaceE.w;
}