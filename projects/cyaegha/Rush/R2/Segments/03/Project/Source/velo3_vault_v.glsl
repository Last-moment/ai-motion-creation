in vec3 vert,norm;
in vec4 meta; in mat4 shape;
uniform vec3 eye;
uniform mat3 view;
uniform vec4 lens,accent;
out vec3 ray,world,normal,local;
out vec4 info;
flat out vec3 seed;
void main(){
 vec3 p=(shape*vec4(vert,1.)).xyz;
 local=vert;
 seed=vec3(shape[0][3],shape[1][3],shape[2][3]);
 vec3 v=view*(p-eye);
 ray=v;world=p;
 normal=mat3(shape)*norm;
 info=meta;
 gl_Position=vec4((lens.x*v.xy+lens.yz*v.z)*vec2(1.125,2.),v.z*1.001-.09,v.z);
}