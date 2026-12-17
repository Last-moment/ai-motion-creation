in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
in vec4 flight,impulse,anchor;
out vec3 P,N,S,Q;
out vec4 info;
out vec3 seed;
uniform float extent;
void main(){
 mat3 M=mat3(pose);
 vec3 b=vert,normal=norm;
 float id=anchor.w;
 if(meta.x==15.){
   float u=meta.z,w=meta.w;
   float a=now*.109+id*27.41-u*8.67+w*.544;
   float d=.141*sin(a)+.076*sin(a*.519+w*3.17+.173*id);
   float r=.118*sin(now*.042+id*24.11-u*4.316);
   float fold=.041*sin(w*8.177+u*1.227+id*5.632)+.018*sin(w*19.243+u*3.114+id*4.77);
   b.z+=u*(d+r+.136)+fold*(.731+.269*u);
   b.x+=u*(r*.534+.041*sin(a+.231));
   b.y+=u*.027*sin(w*11.+a*1.442);
   normal=normalize(vec3(-(.317*cos(w*8.177+u*1.227+id*5.632)+.293*cos(w*19.243+u*3.114+id*4.77))-u*(.082*cos(a)+.197*cos(a*.519+w*3.17+.173*id)),(d+r+.267-u*(1.221*cos(a)+.419*cos(a*.519+w*3.17+.173*id)+.503*cos(now*.042+id*24.11-u*4.316))),1.));
 }
 vec3 scale=vec3(dot(M[0],M[0]),dot(M[1],M[1]),dot(M[2],M[2]));
 P=M*b+pose[3].xyz;
 N=M*(normal/max(scale,vec3(.0000001)));
 Q=P;
 float f=clamp((now-flight.x)/max(1.,flight.y),0.,1.);
 float s=f*f*(3.-2.*f);
 if(flight.x<300. && f>0.){
   float k=.156*pow(f,.741)+.844*s;
   vec3 v=P-anchor.xyz;
   mat2 a=R(flight.z*k);mat2 u=R(flight.w*k);mat2 g=R(impulse.w*k);
   v.yz=a*v.yz;N.yz=a*N.yz;
   v.zx=u*v.zx;N.zx=u*N.zx;
   v.xy=g*v.xy;N.xy=g*N.xy;
   P=anchor.xyz+v+k*impulse.xyz;
 }
 if(meta.x==11.){
   float phase=now*(.021+.016*id)+id*196.7;
   float age=now*.017+id*17.815;
   mat2 a=R(phase*1.817);mat2 b0=R(phase*2.71);
   vec3 q=P-pose[3].xyz;
   q.xz=a*q.xz;q.xy=b0*q.xy;
   N.xz=a*N.xz;N.xy=b0*N.xy;
   P=q+pose[3].xyz+vec3(.674*sin(age)+.079,1.271*sin(age*1.121)+.266,1.729*cos(age+.946));
 }
 if(meta.x==17.){
   float a=now*.013+id*19.712;
   P+=vec3(.275*sin(a*1.34),.414*cos(a*1.94),.521*sin(a*2.671));
 }
 info=meta;seed=vec3(id,s,pose[0][3]);
 S=(light*(P-origin))*vec3(1./extent,1./extent,-1./71.);
 #ifdef DEPTH_ONLY
 gl_Position=vec4(S,1.);
 #else
 vec3 V=view*(P-eye);
 gl_Position=vec4((V.xy*lens.x+lens.yz*V.z)*vec2(1.125,2.),V.z*1.000173-.037,V.z);
 #endif
}