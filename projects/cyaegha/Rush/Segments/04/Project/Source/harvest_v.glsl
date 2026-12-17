in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 world,normal,trace,local;
out vec4 info;
flat out vec3 note;
vec3 fold(float s,float k,vec3 z){
 float a=mix(z.x,z.y,s);
 float index=abs(a)*.686;
 float L=6.011-.741*pow(index,2.)+.336*sin(PI*s);
 float h=mix(1.359,L,k);
 float f=sin(PI*s);
 float depth=-.037-.363*sq(h/6.15)+.166*f-.166*f*sq(k-.51)-.238*sq(k)*f;
 return vec3(sin(a)*h,cos(a)*h,depth);
}
void main(){
 info=meta;
 note=vec3(pose[0][3],pose[1][3],pose[2][3]);
 mat3 r=mat3(pose);
 vec3 p=vert;
 vec3 n=norm;
 if(meta.x==11.){
    p=fold(vert.x,vert.y,note);
    n=normalize(cross(fold(vert.x+.002,vert.y,note)-p,fold(vert.x,vert.y+.002,note)-p));
 }else if(meta.x==24.){
    float u=vert.x;float v=vert.y;
    float ph=v*6.7+F*.031+note.y;
    p=vec3(-.896*v+sin(ph)*v*.251,-2.85*v+.089*u*v,.091*cos(ph)*v)+vec3(.123*u,.0,.09*u*sin(ph));
    n=normalize(vec3(.19+.52*sin(ph),.093,.843));
 }
 local=p;
 world=r*p+pose[3].xyz;
 normal=r*(n/max(vec3(.000001),vec3(dot(r[0],r[0]),dot(r[1],r[1]),dot(r[2],r[2]))));
 trace=(lightFrame*(world-pivot))*vec3(1./extent,1./extent,-1./49.);
 #ifdef BEAM_DEPTH
 gl_Position=vec4(trace,1.);
 #else
 vec3 w=view*(world-eye);
 gl_Position=vec4((w.xy*lens.x+w.z*lens.yz)*vec2(1.125,2.),w.z*1.000154-.0431,w.z);
 #endif
}