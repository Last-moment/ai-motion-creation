in vec3 vert,norm;
in vec4 meta; in mat4 pose;
uniform vec3 eye;
uniform mat3 view;
uniform vec4 lens,tune;
out vec3 ray,world,normal;
out vec4 info;
flat out vec3 params3;
void main(){
 vec3 p=(pose*vec4(vert,1.)).xyz;
 params3=vec3(pose[0][3],pose[1][3],pose[2][3]);
 p.xy*=1.+tune.z*1.82;
 vec3 v=view*(p-eye);
 ray=v;world=p;
 normal=mat3(pose)*norm;
 info=meta;
 gl_Position=vec4((lens.x*v.xy+lens.yz*v.z)*vec2(1.125,2.),v.z*1.00068-.097,v.z);
}