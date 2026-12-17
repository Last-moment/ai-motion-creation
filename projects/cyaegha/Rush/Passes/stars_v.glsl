uniform mat3 axes;
uniform vec3 eye;
uniform vec4 season; // clock, beat, path, bank
uniform vec4 moon;
uniform vec2 jitter;
uniform vec2 kinds;
out vec3 axis;
out vec3 w;
out vec4 coord;
flat out vec4 attribute0;
vec3 route(float z){
 return vec3(3.917*sin(z*.048+.268),2.674*cos(z*.069-.917),-z);
}
vec2 lane(float t,float a,float b){
 float theta=6.28*a+.0213*t+1.372*cos(.0317*t+a*23.423);
 float r=3.171+2.257*b+.591*cos(a*61.+.081*t+.006*season.x);
 return vec2(cos(theta)*1.191,sin(theta))*r;
}
void main(){
 float h=season.x;int id=int(kinds.x);
 float num=float(gl_InstanceID);
 float v=float(gl_VertexID/2)/kinds.y,s=gl_VertexID%2==0?-1.:1.;
 float a=hash(vec2(num+1.,22.931));
 float b=hash(vec2(1.784,num+.5179));
 float g=hash(vec2(num+.43,9.722));
 vec3 P;
 vec3 N;
 float z;
 float time=h*.031;
 float parameter=.0;
 float wide=.0;
 if(id==0){
  // Three open, independently pitched hoops circle each point along the track.
  float row=floor(num/3.);
  float side=mod(num,3.);
  a=hash(vec2(row,41.19));
  b=hash(vec2(39.571,row));
  g=hash(vec2(row,.732));
  z=1.441+row*9.146;
  float w0=sm(1.,51.,h);
  float A=3.622*a-.172+time*(.332+.712*b)*(a>.5?-1.:1.);
  float ang=TAU*v+A;
  float r=3.968+1.88*g;
  if(row<.5)r=1.387;
  float base=(side<.5?.352+.625*g:side<1.5?.059:.031);
  wide=base*(row<.5?.42:1.);
  float radius=r+wide*s+(side<.5?.0:side<1.5?1.15:-1.0);
  radius*=1.+.052*cos(3.*ang+2.*a)+.011*sin(14.*ang+.43*b);
  vec3 p=vec3(cos(ang)*radius*1.229,sin(ang)*radius,.0);
  vec3 n=vec3(.113*s*cos(ang),.113*s*sin(ang),1.);
  float alpha=(a-.5)*1.847;
  float beta=(b-.5)*2.334;
  p.xz=R(alpha)*p.xz;n.xz=R(alpha)*n.xz;
  p.yz=R(beta)*p.yz;n.yz=R(beta)*n.yz;
  p.xy=R(A)*p.xy;n.xy=R(A)*n.xy;
  P=route(z)+p;N=n;
  parameter=side;
 }else if(id==1){
  z=-4.09+192.*v;
  float width=.021+pow(g,5.)*.657;
  float odd=sign(b-.42);
  float group=floor(num/3.);
  float side=mod(num,3.);
  a=hash(vec2(group+.936,.782));
  b=hash(vec2(2.147,group-.219));
  g=hash(vec2(group,.393));
  float ang=z*.079+6.143*a+time*.369;
  vec3 q=route(z);
  vec2 core=lane(z,a,b);
  if(group<1.)core*=.71;
  vec3 d=normalize(vec3(cos(ang),sin(ang),.24*cos(time+g*13.7)));
  wide=side<.5?(g<.307?.081:.257):.017;
  float slip=(side<.5?.0:side<1.5?.337:-.365);
  P=q+vec3(core,0.)+d*(wide*s+slip)*(1.-.986*sm(.909,1.,v));
  vec3 T=route(z+.159)+vec3(lane(z+.159,a,b),.0)-q-vec3(core,0.);
  N=normalize(cross(T,d));
  parameter=side;
 }else if(id==2){
  // The trails curve through the same space as the camera, continuing past the far gate.
  float group=floor(num/4.);
  float side=mod(num,4.);
  float seed=hash(vec2(group+.851,3.58));
  float sweep=h*(.696+.876*seed)+29.*cos(3.224+group)*.17;
  z=season.z+58.67-sweep*.31+8.282*group+2.947*sin(.083*sweep+group)-v*(61.89+31.*seed);
  z+=19.*sm(126.,156.,h);
  float r=1.461+3.341*seed+1.17*sin(.041*z+group);
  float ang=1.783*group-.064*z+time*.557;
  vec3 d=vec3(cos(ang),sin(ang),.0);
  vec3 e=vec3(sin(ang),-cos(ang),.0);
  wide=.021+.031*(1.-seed)+.419*(v*v*v*v);
  float slip=(side-1.5)*(.179+.177*sin(.213*z+group));
  P=route(z)+d*(r+slip)+e*(s*wide);
  N=normalize(d);parameter=group;
 }else{
  z=221.*a-4.;
  float r=1.579+32.52*b*b;
  float th=TAU*g;
  float ga=hash(vec2(42.993,num+3.931));
  float size=.02+.111*pow(ga,13.);
  vec3 center=route(z)+vec3(r*cos(th),r*sin(th),.0);
  vec3 rel=axes*(center-eye);
  vec2 along=normalize(rel.xy+.0001);
  vec2 across=vec2(-along.y,along.x);
  float ld=max(.001,rel.z);
  float lengthwise=(.817+min(5.,4./ld))*size;
  float wa=max(size,.00134*ld);
  lengthwise=max(lengthwise,wa);
  P=center+transpose(axes)*vec3(along*(v*2.-1.)*lengthwise+across*s*wa,.0);
  N=vec3(.0,.0,1.);
  parameter=ga;
 }
 vec3 p=axes*(P-eye);
 axis=N;w=P;coord=vec4(v,s,z,p.z);
 attribute0=vec4(a,b,g,parameter);
 vec2 xy=p.xy*moon.x+jitter*p.z;
 gl_Position=vec4(xy*vec2(1.125,2.),1.000258*p.z-.054,p.z);
}