in vec3 vert; in mat4 pose;
void main(){
 vec3 p=(pose*vec4(vert,1.)).xyz;
 gl_Position=vec4(shadowUV(p)*2.-1.,1.);
}