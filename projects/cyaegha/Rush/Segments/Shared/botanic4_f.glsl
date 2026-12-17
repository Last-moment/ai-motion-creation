in vec3 world;in vec3 normal;in vec3 tex;flat in int kind;
uniform vec4 polish;
out vec4 frag;
void main(){
 float i=tex.z;float r=tex.x;float v=tex.y*2.-1.;
 vec3 V=normalize(vec3(-world.xy,-3.51-world.z));
 vec3 N=normalize(normal);
 if(dot(V,N)<0.)N=-N;
 vec3 L=normalize(vec3(-.68,.843,.511));
 float view=dot(N,V);
 float diff=.51+.49*dot(L,N);
 float soft=pow(1.-view,2.4);
 vec3 garnet=vec3(.218,.067,.124);
 vec3 indigo=vec3(.085,.032,.124);
 vec3 icewhite=vec3(1.12,1.107,1.173);
 vec3 gold=vec3(1.162,.822,.415);
 vec3 c;
 if(kind==0){
  float grain=noise(vec2(v*173.,r*97.)+32.719*i);
  float f=v*(6.23+1.67*r)-.547*sin(2.67*r+.44*i)+.25*noise(vec2(v*5.,i));
  float lines=pow(.5+.5*cos(f*6.283),11.)*sm(.07,.34,r)*sm(.987,.247,r);
  float darken=.192*lines+.067*pow(1.-abs(v),9.)+grain*.037;
  vec3 outer=mix(vec3(1.034,.689,.703),vec3(1.092,.964,.928),diff);
  vec3 centre=mix(garnet,vec3(.772,.318,.407),diff);
  float a=sm(.017,.629+.197*sin(i*4.06),r+.12*diff-.124*abs(v));
  c=mix(centre,outer,a);
  c*=1.-darken;
  float petalShadow=(.68+.32*sm(-.16,.366,v+.83-.718*sm(.32,.06,r)));
  c*=petalShadow;
  c+=mix(vec3(.22,.065,.146),vec3(.19,.292,.237),diff)*soft;
  float e=min(min((1.-abs(v))*.49,(1.-r)*1.98),r);
  float lk=sm(.023+fwidth(e),.0,e);
  c=mix(c,indigo,lk*.656);
  c+=vec3(.113,.094,.072)*sm(.037,.017,e)*a;
  c+=vec3(.2,.095,.19)*.416*pow(diff,4.);
  c+=vec3(.094,.186,.186)*sm(-.16,-.749,world.x);
 }else if(kind==1){
  float silk=.062*pow(.5+.5*cos(v*32.+r*4.),6.);
  c=mix(vec3(.031,.026,.112),vec3(.169,.394,.454),diff);
  c+=mint*sm(.964,.996,abs(v))*.42+ice*silk;
  c+=soft*vec3(.21,.24,.39);
 }else if(kind==2){
  c=mix(indigo,garnet,.776*diff);
 }else if(kind==3){
  c=mix(vec3(.477,.132,.17),vec3(.978,.66,.462),diff*.9);
 }else if(kind==4){
  c=mix(garnet,gold,.346+.623*diff);
  c+=icewhite*(.841*sm(.743,.911,diff)+soft*.713);
 }else {
  c=mix(vec3(.074,.026,.133),vec3(.519,.067,.192),diff);
  c+=gold*sm(.855,.94,diff)*.977;
 }
 float sun=sm(.036,1.,.667*world.y-.75*world.x);
 c+=sun*.42*vec3(1.,.876,.838);
 c*=mix(vec3(.916,.902,1.011),vec3(1.014,.985,.96),diff);
 c=mix(c,vec3(.89,.867,1.13),polish.y);
 c*=polish.x;
 frag=vec4(c,1.);
}