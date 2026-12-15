#version 410 core
// All folds are in local 3-D. Project once after roll, yaw and screen angle.
in vec3 point;
in vec2 printed;
in float ink;
uniform vec4 box;              // px,py,page unit, camera distance
uniform vec3 orientation;
out vec3 P;
out vec2 tex;
flat out int stock;
noperspective out vec3 corner;
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
  stock=int(ink+.5);
  tex=printed;
  vec3 q=point;
  q.yz=turn(orientation.x)*q.yz;
  q.xz=turn(orientation.y)*q.xz;
  q.xy=turn(orientation.z)*q.xy;
  P=q;
  float w=box.w-q.z;
  vec2 vertex=box.xy-vec2(960,540);
  gl_Position=vec4((vertex*w+q.xy*box.z*box.w)/vec2(960,-540),w-.4,w);
  corner=vec3(0);corner[gl_VertexID%3]=1;
}