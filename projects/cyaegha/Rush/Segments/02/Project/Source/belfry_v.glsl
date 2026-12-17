
in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 P,N,W;
out vec4 info;
out vec2 phrase;
uniform vec3 pivot;
uniform float extent;
void main(){
 P=(pose*vec4(vert,1.)).xyz;
 mat3 r=mat3(pose);
 N=r*(norm/max(vec3(.00000001),vec3(dot(r[0],r[0]),dot(r[1],r[1]),dot(r[2],r[2]))));
 info=meta;phrase=vec2(pose[0][3],pose[1][3]);
 if(meta.x==69.)P.xz+=meta.w*meta.w*vec2(.31*sin(F*.061+meta.w*5.4+P.y),.342*cos(F*.077+meta.w*5.1+P.x));
 W=(sbase*(P-pivot))*vec3(1./extent,1./extent,-1./54.);
 #ifdef LIGHT_PASS
 gl_Position=vec4(W,1.);
 #else
 vec3 V=view*(P-eye);
 gl_Position=vec4((V.xy*lens.x+V.z*lens.yz)*vec2(1.125,2.),V.z*1.0003-.073,V.z);
 #endif
}
