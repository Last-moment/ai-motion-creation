in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
uniform mat3 view;
uniform vec3 eye;
uniform vec4 lens;
uniform float bend;
out vec3 N,P,V;
out vec4 M;
vec4 curve(float z){
 return vec4(2.32*sin(.131*z+.43)+.93*sin(.063*z),1.43*cos(.174*z)-.78*sin(.061*z),.30392*cos(.131*z+.43)+.05859*cos(.063*z),-.24882*sin(.174*z)-.04758*cos(.061*z));}
void main(){
 vec3 p=(pose*vec4(vert,1.)).xyz;
 mat3 rm=mat3(pose);
 vec3 n=rm*(norm/vec3(dot(rm[0],rm[0]),dot(rm[1],rm[1]),dot(rm[2],rm[2])));
 if(bend>.5){vec4 c=curve(p.z);p.xy+=c.xy;n.z-=dot(c.zw,n.xy);}
 P=p;N=n;M=meta;
 V=view*(p-eye);
 gl_Position=vec4((V.xy*lens.x+V.z*lens.yz)*vec2(1.125,2.),V.z*1.00016-.045,V.z);
}