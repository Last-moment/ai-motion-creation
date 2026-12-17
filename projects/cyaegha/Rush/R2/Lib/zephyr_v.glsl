in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 pos,N,trace;
out vec4 info;
out float dist;
flat out vec3 dye;
vec3 cape(vec2 raw,vec3 k){
 float t=raw.x,w=raw.y;
 float a=.031*F+k.x+7.731*t;
 float b=k.x*1.1+6.117*t;
 float ang=.72*sin(a)+b+.46*cos(.013*F+k.x);
 float size=k.y*sm(.0,.134,t)*sm(1.,.79,t);
 vec2 p=vec2(1.03*sin(a)+.57*cos(b),.911*cos(.81*a)+.271*sin(2.23*a));
 p+=R(ang)*vec2(w,.117*sq(w)+.017*cos(13.*w+a))*size;
 return vec3(p,t-.5+.018*w*cos(a));
}
vec3 safe3(vec3 p){return p/max(.00000001,length(p));}
void main(){
 info=meta;
 int id=int(meta.x+.5);
 vec3 q=vert;
 vec3 n=norm;
 vec3 k=vec3(pose[0][3],pose[1][3],pose[2][3]);
 dye=k;
 if(id>=20){
   float a=k.x+F*(.132+.021*k.y);
   float angle=.579*sin(a)+.219*sin(a+.36)+.119;
   float b=sign(q.x);
   q.xy=R(b*angle)*(q.xy-vec2(.068*b,.017))+vec2(.068*b,.017);
   n.xy=R(b*angle)*n.xy;
   q.y+=.084*cos(a+.073)*smoothstep(.33,1.,abs(vert.x));
 }else if(id==8){
   q=cape(meta.zw,k);
   n=safe3(cross(cape(meta.zw+vec2(.001,.0),k)-q,cape(meta.zw+vec2(.0,.001),k)-q));
 }else if(id==7){
   q.z+=.11*sin(4.3*q.x+F*.046+k.x);
 }
 mat3 M=mat3(pose);
 pos=M*q+pose[3].xyz;
 N=M*(n/max(vec3(.00001),vec3(dot(M[0],M[0]),dot(M[1],M[1]),dot(M[2],M[2]))));
 trace=lift(pos);
 #ifdef DEPTH
 gl_Position=vec4(trace,1.);
 #else
 vec3 v=view*(pos-eye);
 dist=v.z;
 gl_Position=vec4((v.xy*lens.x+v.z*lens.yz)*vec2(1.125,2.),v.z*1.0005-.063,v.z);
 #endif
}