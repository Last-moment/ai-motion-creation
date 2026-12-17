in vec2 uv;
uniform vec2 jitter;
uniform vec4 key; // phase, drift, sky, strand
uniform vec3 base,shade,lit;
uniform vec4 tint; // centre, size and intensity
out vec4 frag;
void main(){
 vec2 p=pt(uv)-jitter;
 vec2 q=p-tint.xy;
 float drift=key.y;
 float x=p.x+.081*drift;
 float h=.031+key.w*p.x+.005*sin(6.*x);
 float l=sm(-.671,.602,.506*p.y-.714*p.x+.044*sin(6.1*p.y+key.x));
 float a=exp(-sq(length(q*vec2(.88,1.16))/tint.z));
 vec3 c=mix(base,shade,l);
 c=mix(c,lit,tint.w*a);
 float t=noise(p*178.+.617);
 c*=.987+.021*t;
 if(key.z<-.001){
  float horizon=sm(-.129,.639,p.y+.046-.057*p.x);
  vec3 c1=vec3(.932,.941,1.052);
  vec3 c2=vec3(.542,.878,.963);
  vec3 air=mix(c1,c2,horizon);
  air+=vec3(.119,.059,.025)*exp(-sq((p.y+.049)*6.047));
  air+=vec3(.145,.168,.078)*exp(-sq(length(p-vec2(.147,.023))*2.976));
  vec2 v=p*vec2(2.31,4.77)-.123*key.x;
  float shade=noise(v)+.571*noise(v*2.53)+.241*noise(v*5.73);
  air+=vec3(.117,.062,.037)*(shade-.874);
  c=mix(c,air,-key.z);
 }
 if(key.z>.001){
  float e=abs(p.y-h);
  float edge=sm(.0,.026,e);
  float mist=exp(-sq(e*11.35));
  float horizon=1.-sm(.0001,.0019,e);
  c=mix(c,mix(c,vec3(1.),.824*mist),key.z);
  c*=1.-.137*sm(.411,.12,p.y)*key.z*(.093+.624*(1.-edge));
  c+=vec3(.052,.03,.014)*horizon;
 }
 frag=vec4(c,1.);
}