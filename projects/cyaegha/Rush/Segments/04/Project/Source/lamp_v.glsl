in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 xyz,local,n;
out vec4 info;
flat out vec3 ornament;
void main(){
 vec3 a=vert;
 vec3 w=(pose*vec4(a,1.)).xyz;
 vec3 v=view*(w-eye);
 xyz=w;
 local=a;
 n=mat3(pose)*norm;
 info=meta;
 ornament=vec3(pose[0][3],pose[1][3],pose[2][3]);
 gl_Position=vec4((v.xy*lens.x+lens.yz*v.z)*vec2(1.125,2.),v.z*1.00043-.029,v.z);
}