in vec2 uv;
out vec4 frag;
// The sky is projected onto a sphere once per renderer. No photographed sky.
float marble(vec2 p,int count,float falloff){
 float res=0.,a=.55;
 for(int i=0;i<count;++i){
  res+=a*(noise(p)-.5);
  p=mat2(1.724,1.257,-1.257,1.724)*p+vec2(-8.626,5.31);a*=falloff;
 }
 return res;
}
vec3 stars(vec2 p,float sz,float phase){
 vec2 t=p*sz;
 vec2 i=floor(t);
 float lum=hash(i*.063+phase*52.);
 float z=hash(i*3.234+.77);
 float f=hash(i.yx+23.);
 vec2 q=(fract(t)-.5)*1.3+vec2(hash(i.yx*7.),hash(i*.278))*.361-.18;
 float size=.012+.051*pow(z,11.);
 float d=length(q)/size;
 vec3 c=mix(vec3(.55,.79,1.),vec3(1.,.746,.867),f);
 return c*sm(.7,.999,lum)*(1.226*sm(1.8,.03,d)+.336*exp(-.681*d)+.038*exp(-.13*d));
}
void main(){
 vec2 p=(uv-.5)*vec2(2.133333,1.);
 vec2 z=p*4.4;
 float field=marble(z*1.06+vec2(11.,.41),7,.557);
 float cloud=marble(z*1.61+field*.684,9,.603);
 float inc=marble(z*2.114-vec2(1.22,.8)+cloud*.714,8,.597);
 float alt=p.y-.154*p.x+.057*cos(p.x*11.42+.77)+field*.19;
 float val=exp(-11.7*abs(alt+cloud*.08));
 float thin=exp(-27.4*abs(alt+.055+inc*.053));
 float mist=sm(-.264,.334,(field*.61+inc*.43+cloud*.61));
 float wind=sm(-.147,.42,cloud+field*.719+.28*val);
 float dust=sm(-.124,.291,inc-.28*field)*val;
 vec3 night=vec3(.012,.012,.058);
 vec3 c=night+mix(vec3(.009,.027,.107),vec3(.062,.043,.147),.5+.5*sin(13.114*p.x+3.778*field))*(.291+.67*wind);
 vec3 hue=mix(vec3(.342,.069,.429),vec3(.027,.342,.559),sm(-.31,.298,field-.15+.36*sin(6.376*p.x-.486)));
 c+=hue*(.201+.72*mist)*(.216*mist+1.141*val+.254*wind);
 c+=vec3(.709,.633,.92)*(.233*sm(.2,.52,cloud)*val+.228*thin*mist);
 c*=1.-.738*dust;
 c+=vec3(.451,.016,.124)*sm(.06,.42,-inc+field*.87)*(.08+.31*wind);
 c+=stars(p,193.,1.09)*(.184+.378*val);
 c+=stars(p,83.,.73)*(.122+.319*mist);
 c+=stars(p,43.,.21)*.537;
 frag=vec4(c,1.);
}