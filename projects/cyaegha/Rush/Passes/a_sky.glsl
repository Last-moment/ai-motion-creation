in vec2 uv;
out vec4 frag;
uniform vec2 jitter;
uniform vec4 field;
uniform vec4 music;
uniform vec3 inks[8];
float l(float x,float w){return sm(w+.00061,w-.00061,abs(x));}
void main(){
 vec2 p=pt(uv)-jitter;
 float u=field.w;
 vec2 q=R(-field.z)*(p-field.xy);
 float r=length(q),a=atan(q.y,q.x);
 vec3 c=inks[0];
 if(music.y<.5){
  float disk=.251+.038*sin(.063*u);
  float d=length(q-vec2(.074,.123));
  float rings=max(l(d-disk-.028,.0011),l(d-disk-.042,.0006));
  c=mix(inks[0],inks[2],.39*sm(.279,-.535,q.y));
  c=mix(c,inks[4],.21*exp(-1.89*r));
  c=mix(c,inks[4],.968*sm(disk+.001,disk-.001,d));
  c=mix(c,inks[3],.643*rings);
  c+=inks[3]*(.124*music.x+.075)*exp(-7.*abs(d-disk));
  float mu=atan(q.y-.123,q.x-.074);
  c=mix(c,inks[3],.215*l(sin(mu*117.+.14),.107)*sm(disk,disk+.122,d));
 }else if(music.y<1.5){
  c=mix(inks[0],inks[1],.36*sm(.237,.91,r));
  c+=inks[7]*(.013+.11*music.x)*exp(-5.6*r);
 }else{
  c=mix(inks[0],inks[7],.216*sm(.83,.16,r));
  c+=.164*inks[5]*exp(-5.7*r);
 }
 frag=vec4(c,1.);
}