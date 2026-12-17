in vec4 kin;in vec2 pt1;out vec4 frag;
uniform vec4 wind;
void main(){
 float alpha;
 vec3 c;
 if(kin.w>.5){
  float r=length(pt1);
  float halo=exp(-sq((r-.696)*9.1));
  c=mix(vec3(.775,.93,1.14),vec3(1.241,1.12,.865),kin.y);
  alpha=(sm(.88,.0,r)+.276*halo)*mix(.82,.312,wind.z);
 }else{
  vec2 q=pt1;
  q.x+=.186*(q.y*q.y-.51)-.072*cos(4.*q.y);
  float d=length(q);
  c=mix(vec3(1.12,.811,.801),vec3(.831,.929,1.112),kin.y*1.292);
  c=mix(c,vec3(.972,.534,.604),sm(.61,-.99,q.x)*.53);
  alpha=sm(1.,.48,d)*.877;
 }
 alpha=clamp(alpha*wind.y*kin.x,0.,1.);
 frag=vec4(c*alpha,alpha);
}