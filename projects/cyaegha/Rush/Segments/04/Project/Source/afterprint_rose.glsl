in vec3 world;in vec3 normal;in vec3 tex;flat in int kind;
uniform vec4 polish; // gain, blush, angle, wet
out vec4 frag;
void main(){
 vec3 eye=normalize(vec3(-world.xy,-3.51-world.z));
 vec3 n=normalize(normal);
 if(dot(eye,n)<0.)n=-n;
 float i=tex.z;float u=tex.x;float v=tex.y*2.-1.;
 vec3 key=normalize(vec3(-.413,.731,.48));
 float gloss=pow(max(0.,dot(eye,reflect(-key,n))),7.);
 float L=.5+.5*dot(n,key);
 float veil=pow(1.-dot(n,eye),.91);
 vec3 wine=vec3(.211,.018,.131);
 vec3 berry=vec3(.806,.076,.238);
 vec3 petal=vec3(1.101,.349,.396);
 vec3 edge=vec3(1.15,.678,.543);
 vec3 gold=vec3(1.221,.833,.433);
 vec3 c;
 if(kind==0){
  float filaments=7.127*v+.637*sin(3.912*u+.448*i)+.376*sin(2.871*v+1.267*u);
  float seam=pow(.5+.5*cos(TAU*filaments),13.)*sm(.061,.391,u)*(1.-sm(.46,.974,u));
  float tint=sm(.0,.821,u+.096*v+.148*L);
  float rim=sm(.943,.999,u);
  float embossed=.529+.471*sin(.831*i+.728*u);
  c=mix(wine,mix(berry,petal,L),tint);
  c=mix(c,edge,.671*sm(.287,.814,L)*tint+.134*u*embossed);
  float h=min(.4*(1.-abs(v)),min(u,(1.-u)*1.6));
  c*=1.-.181*seam-.079*pow(1.-abs(v),4.)*(1.-u)+.039*(noise(vec2(v*171.,u*82.))-.5);
  c*=.778+.222*sm(-.106,.511,v+.731-.7*sm(.552,.142,u));
  c=mix(c,wine,sm(.021,.0,h)*.937);
  c+=edge*(.41*sm(.028,.02,h)+.124*gloss+.065*rim)*tint;
  c+=vec3(.048,.116,.143)*veil;
  c+=vec3(.147,.069,.069)*sm(.211,.994,world.y-.581*world.x)*tint;
 }else if(kind==1){
  float line=.074*pow(.5+.5*sin(v*41.+u*7.6),5.);
  c=mix(vec3(.017,.035,.108),vec3(.048,.371,.362),L);
  c+=vec3(.152,.623,.524)*(line+sm(.928,.997,abs(v))*.51);
 }else if(kind==2){
  c=mix(vec3(.037,.021,.086),wine,L);
 }else if(kind==3){
  c=mix(vec3(.291,.049,.139),vec3(1.013,.426,.296),L);
 }else if(kind==4){
  c=mix(edge,gold,.31+L*.56);
  c+=vec3(.718,.714,.642)*sm(.413,.85,L);
 }else{
  c=mix(vec3(.017,.07,.119),wine*1.51,L);
  c+=vec3(.041,.192,.174)*gloss;
 }
 c=mix(c,vec3(.977,.731,.756),polish.y);
 frag=vec4(polish.x*c,1.);
}