in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 xyz,V,N,Q;
out vec4 part;
flat out vec3 charge;
void main(){
  part=meta;
  charge=vec3(pose[0][3],pose[1][3],pose[2][3]);
  mat3 R0=mat3(pose);
  vec3 x=vert;
  vec3 no=norm;
  if(meta.x==9.||meta.x==10.||meta.x==2.||meta.x==1.){
    float span=charge.z;
    if(span>.5&&span<1.5){
      float s=x.z/1.88;
      float h=charge.y*.52*s;
      float p=charge.y*s;
      x.yz=R(-h)*x.yz;
      no.yz=R(-p)*no.yz;
    }
  }
  xyz=x;
  V=(pose*vec4(x,1.)).xyz;
  N=R0*(no/max(vec3(.00000001),vec3(dot(R0[0],R0[0]),dot(R0[1],R0[1]),dot(R0[2],R0[2]))));
  Q=(sbase*(V-pivot))*vec3(1./extent,1./extent,-1./13.);
 #ifdef LAMP_PASS
  gl_Position=vec4(Q,1.);
 #else
  vec3 P=view*(V-eye);
  gl_Position=vec4((P.xy*lens.x+P.z*lens.yz)*vec2(1.125,2.),P.z*1.00028-.036,P.z);
 #endif
}
