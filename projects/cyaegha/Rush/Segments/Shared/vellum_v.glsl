out vec3 V,N;
out vec4 seedUV;
uniform vec4 hub; // projected pivot, total length, roll
uniform vec4 wing; // pitch, bank, age, seed
uniform vec4 glass; // pupil, focus, world radius
uniform vec2 jitter;
uniform vec4 silk;
uniform vec2 detail;
mat3 X(float a){float c=cos(a),s=sin(a);return mat3(1,0,0,0,c,s,0,-s,c);}
mat3 Y(float b){float c=cos(b),s=sin(b);return mat3(c,0,-s,0,1,0,s,0,c);}
vec3 petal(float u,float v,float key){
 float x=clamp(u,.00001,.99999);
 float a=pow(max(0.,sin(PI*pow(x,1.428))),.485);
 float saddle=.032*cos(6.388*x+key)-.055*sin(key);
 float y=v*.369*a*(1.+v*.031-.072*cos(5.93*x-.45*v));
 float h=(x-.527)-x*x*x*(.077*exp(-sq(6.*(v+.04)))+.038*v*v);
 h+=.009*(sin(10.312*v+key)+.56*sin(17.61*v-key)+.231*sin(39.*v))*pow(x,5.);
 h-=.021*a*v*cos(key*17.);
 float z=-.161*y*2.3+.085*sin(4.69*x-.6)*a-.105*v*v*a;
 z+=.105*pow(max(.0,x),4.)+.024*cos(5.87*v+wing.z*1.7+key)*x*x;
 z+=.033*sin(wing.z+key+v*3.+u*2.)-.046*exp(-sq(v*3.16))*a;
 z+=.052*v*x*sin(wing.z*.68+x*4.);
 return vec3(h,y+saddle,z);
}
void main(){
 int tc=gl_VertexID%6;
 int q=gl_VertexID/6,cols=int(detail.x);
 float u=float(q%cols+int(tc==1||tc==4||tc==5))/detail.x;
 float v=float(q/cols+int(tc==2||tc==3||tc==5))/detail.y*2.-1.;
 vec3 p=petal(u,v,wing.w);
 vec3 x=petal(u+.001,v,wing.w)-petal(u-.001,v,wing.w);
 vec3 y=petal(u,v+.002,wing.w)-petal(u,v-.002,wing.w);
 vec3 n=normalize(cross(x,y));
 mat3 m=Y(wing.y)*X(wing.x);
 p=m*p;p.xy=R(hub.w)*p.xy;
 n=m*n;n.xy=R(hub.w)*n.xy;
 N=n;V=vec3(-p.xy,-2.4-p.z);
 float depth=2.4+p.z;
 vec2 spot=hub.xy+jitter+(2.4*hub.z*p.xy+glass.xy*(p.z-glass.z))/depth;
 gl_Position=vec4(spot*vec2(1.125,2.)*depth,depth*.978-.114*glass.w,depth);
 seedUV=vec4(u,v,wing.w,p.z);
}