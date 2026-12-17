// Live deformations in paper space. No scaling of the portrait itself.
uniform vec4 position;       // optical centre, width and height
uniform vec4 attitude;       // roll, yaw, pitch, curl
uniform vec4 press;          // curl angle, focal distance, 2-D lens sample
uniform vec2 jitter;
out vec2 st;
out vec3 normal;
out float depth;
void main(){
 int q=gl_VertexID;
 int a=q/6;
 int j=q%6;
 float i=float(a%32)+float(j==1||j==4||j==5);
 float k=float(a/32)+float(j==2||j==3||j==5);
 st=vec2(i/32.,k/36.);
 vec2 p=(st-.5)*vec2(position.z/position.w,-1.);
 vec2 bent=R(press.x)*p;
 float phi=bent.x*attitude.w;
 float x=bent.x;
 float z=.0;
 if(abs(attitude.w)>.001){
   x=sin(phi)/attitude.w;
   z=(1.-cos(phi))/attitude.w;
 }
 vec3 v=vec3(R(-press.x)*vec2(x,bent.y),z);
 vec3 n=vec3(R(-press.x)*vec2(-sin(phi),0.),cos(phi));
 v.xz=R(attitude.y)*v.xz;
 v.yz=R(attitude.z)*v.yz;
 v.xy=R(attitude.x)*v.xy;
 n.xz=R(attitude.y)*n.xz;
 n.yz=R(attitude.z)*n.yz;
 n.xy=R(attitude.x)*n.xy;
 v*=position.w;
 float dist=max(.266,1.+v.z*.462);
 normal=n;depth=dist;
 vec2 lens=(dist-press.y)*press.zw;
 vec2 pos=v.xy+(position.xy+jitter)*dist+lens;
 gl_Position=vec4(pos*vec2(1.125,2.),.0,dist);
}