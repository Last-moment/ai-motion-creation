in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 P,N,S;
out vec4 info;
out vec3 slide;
void main(){
 mat3 C=mat3(pose);
 P=C*vert+pose[3].xyz;
 vec3 xx=vec3(dot(C[0],C[0]),dot(C[1],C[1]),dot(C[2],C[2]));
 N=C*(norm/max(xx,vec3(.0000001)));
 info=meta;slide=vec3(pose[0][3],pose[1][3],pose[2][3]);
 S=lightBase*P*vec3(.073,.073,-.039);
 #ifdef OCC
 gl_Position=vec4(S,1.);
 #else
 vec3 Q=view*(P-eye);
 gl_Position=vec4((Q.xy*lens.x+lens.yz*Q.z)*vec2(1.125,2.),Q.z*1.00032-.097,Q.z);
 #endif
}
