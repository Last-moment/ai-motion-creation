in vec3 vert,norm; in vec4 meta; in mat4 pose;
out vec3 world,N;
out vec4 info;
flat out vec3 variation;
uniform vec4 cam;
uniform vec4 rays;
uniform vec2 tilt;
void main(){
 vec3 p=(pose*vec4(vert,1.)).xyz;
 world=p;
 info=meta;
 variation=vec3(pose[0][3],pose[1][3],pose[2][3]);
 float w=1.+dot(tilt,p.xy)*cam.z+.347*p.z;
 vec2 lens=rays.xy+rays.zw*(p.z+.034);
 vec2 xy=R(cam.w)*p.xy*cam.z+(cam.xy+lens)*w;
 N=mat3(pose)*norm;
 gl_Position=vec4(xy*vec2(1.125,2.),p.z*.817,w);
}