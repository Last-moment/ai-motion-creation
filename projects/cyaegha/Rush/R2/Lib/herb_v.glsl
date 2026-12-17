in vec3 vert,norm;
in vec4 meta;
in mat4 pose;
out vec3 pos,N,trace;
out vec4 info;
out float dist;
flat out vec3 dye;
vec3 leaves(vec2 xy,vec3 k){
 vec2 p=(xy-.5)*vec2(1.,-1.);
 float c=k.y*1.573;
 float a=k.x+F*.037;
 float z=p.x*c;
 vec3 v=vec3(p.x,p.y,.0);
 if(abs(c)>.001){v.x=sin(z)/c;v.z=(1.-cos(z))/c;}
 float depth=k.z;
 v.z+=depth*(.098*sin(4.31*p.x+1.33*p.y+a)+.083*sin(8.174*p.y-a*.772+1.4*p.x)
    +.038*sin(15.13*p.y+2.12*p.x+a*1.714));
 v.x+=depth*.063*sin(7.517*p.y+a+1.7*p.x);
 v.y+=depth*.02*sin(7.33*p.x+a-.22*p.y);
 return v;
}
vec3 streamer(vec2 uv,vec3 k){
 float angle=k.x+.728*sin(k.x*7.964+.871)+F*.00351;
 float t=uv.x;
 float a=angle+1.863*t+1.114*sin(4.637*t+F*.01641+1.45*k.x);
 float y=uv.y;
 float g=k.z;
 float width=(.801+.18*sin(t*PI)+.117*cos(a+F*.036))*g;
 float cap=sm(.0,.071,t)*sm(1.,.71,t);
 vec3 v=vec3(.712*sin(TAU*t+k.x+.0173*F)+.459*sin(4.313*t+k.x),.616*sin(5.117*t+1.412*k.x+.027*F)+.19*cos(13.31*t-.031*F),t-.5);
 v.xy*=k.y;
 v.xy+=R(a)*vec2(y,.028*sq(y))*width*cap;
 v.z+=.012*y*width*cos(a);
 return v;
}
vec3 safe3(vec3 p){return p/max(.00000000001,length(p));}
void main(){
 info=meta;
 vec3 q=vert;vec3 n=norm;
 int id=int(meta.x+.5);
 vec3 k=vec3(pose[0][3],pose[1][3],pose[2][3]);
 dye=k;
 if(id==8||id==9||id==10||id==17||id==18){
  q=leaves(vert.xy,k);
  n=safe3(cross(leaves(vert.xy+vec2(.001,.0),k)-q,leaves(vert.xy+vec2(.0,.001),k)-q));
 }else if(id==11||id==13||id==15){
  q=streamer(vert.xy,k);
  n=safe3(cross(streamer(vert.xy+vec2(.001,.0),k)-q,streamer(vert.xy+vec2(.0,.001),k)-q));
 }else if(id==7){
  q.z+=.116*sin(7.1*q.x+F*.041+k.x);
  q.xy+=.113*vec2(sin(F*.021+k.z),cos(F*.025+k.y));
 }
 mat3 M=mat3(pose);
 pos=M*q+pose[3].xyz;
 N=M*(n/max(vec3(.000001),vec3(dot(M[0],M[0]),dot(M[1],M[1]),dot(M[2],M[2]))));
 if(id<7){
  float wind=sin(pos.z*.87-F*.016+.719*cos(pos.x*.74))+.471*sin(F*.031+pos.z*.311+pos.x*.081);
  pos.x+=.067*wind;pos.y+=.042*wind;
 }
 trace=lift(pos);
 #ifdef DEPTH
 gl_Position=vec4(trace,1.);
 #else
 vec3 v=view*(pos-eye);
 dist=v.z;
 gl_Position=vec4((v.xy*lens.x+v.z*lens.yz)*vec2(1.125,2.),v.z*1.0005-.063,v.z);
 #endif
}