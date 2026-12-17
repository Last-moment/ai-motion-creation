in vec3 pos;
in vec3 normal;
in vec2 coord;
in vec4 data;
uniform vec3 eye;
uniform mat3 orient;
uniform vec4 optic;
uniform vec4 music;
flat out vec4 obj;
out vec3 world;
out vec3 N;
out vec2 tx;
out float depth;
vec3 axis(float z){return vec3(1.831*sin(z*.087+.76),1.093*cos(z*.066-.29),-z);}
void main(){
 vec3 P=pos;vec3 n=normal;
 float f=optic.x;
 int id=int(data.x+.5);
 float g=data.z;
 if(id==16){
  P.y+=.421*sin(g*42.+.103*f);
  P.x+=.796*cos(g*72.+.047*f);
 }else if(id==15){
  P.z+=coord.y*.315*cos(g*21.+.147*f+5.33*coord.y);
 }else if(id>=10 && id<=13){
  vec3 ref=axis(data.w);
  vec3 p=P-ref;
  float a=sign(g-.54)*(.0091+.0116*g)*(f-432.)+.83*g+.21*sin(g*51.+.027*f);
  float b=.182*sin(g*12.32+f*.029);
  mat2 r=R(a),r1=R(b);
  p.xy=r*p.xy;n.xy=r*n.xy;
  p.yz=r1*p.yz;n.yz=r1*n.yz;
  P=ref+p;
  // Centre offsets for rotating hoops that otherwise graze the camera or a bevel.
  if(abs(data.w-165.)<.1&&abs(g-.0875)<.0013) P.xy+=vec2(1.232,.209);
  if(abs(data.w-21.)<.1&&abs(g-.009)<.0013) P.xy+=vec2(1.478,-.612);
  if(abs(data.w-93.)<.1&&abs(g-.507)<.0013) P.xy+=vec2(.816,.579);
  if(abs(data.w-93.)<.1&&abs(g-.917)<.0013) P.xy+=vec2(.23,.554);
 }else if(id==3){
  P.y+=.28*coord.y*sin(f*.147-coord.y*7.+13.*g);
 }else if(id>=6 && id<10){
  vec2 v=vec2(sin(-.026*P.z-.121*f+49.*g),cos(.033*P.z+.097*f+17.*g));
  P.xy+=.058*v;
 }
 vec3 p=orient*(P-eye);
 world=P;N=n;obj=data;tx=coord;depth=p.z;
 vec2 h=p.xy*optic.y+optic.zw*p.z;
 gl_Position=vec4(h*vec2(1.125,2.),1.000271*p.z-.083,p.z);
}