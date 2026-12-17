// Arclength parameterised moving film. The viewer moves through a helix of suspended memories.
out vec3 texco;
out vec3 eyePos;
out vec3 nor;
out float fadeZ;
flat out int number;
uniform vec4 rail;        // focus, flythrough, time, flare 
uniform vec4 pose;        // angle, yaw, pitch, depth 
uniform vec4 feel;        // bend, winding, length offset, taper
uniform vec4 centre;      // x,y,projection, passage
uniform vec4 jitter;
mat3 yawY(float a){return mat3(cos(a),0.,-sin(a),0.,1.,0.,sin(a),0.,cos(a));}
mat3 pitchX(float a){return mat3(1.,0.,0.,0.,cos(a),sin(a),0.,-sin(a),cos(a));}
vec3 centreline(float s, float spin, float seed, float b, float ro){
 float a=s/ro;
 float r=ro*(1.+.084*sin(a*2.0+seed+.486*spin));
 float v=sin(1.219*a+seed*.848+spin);
 return vec3(r*sin(a),.324*v+.069*s+s*.147*seed*.116,ro*(1.-cos(a))*b+.243*sin(2.*a+spin));
}
void main(){
 const int lengths=416;
 const int bands=5;
 int k=gl_VertexID;
 int tri=k%6, quad=k/6;
 float col=float(quad%lengths+int(tri==1||tri==4||tri==5))/float(lengths)-.5;
 float row=float(quad/lengths+int(tri==2||tri==3||tri==5))/float(bands)-.5;
 int i=gl_InstanceID;number=i;
 float seed=float(i);
 float sc=i==0?1.:.628+.83*hash(vec2(seed,3.11));
 float ro=i==0?feel.x:1.834+hash(vec2(seed+.614,1.14))*2.27;
 float spin=rail.z*.014+seed*2.346;
 float stride=i==0?5.022:7.29;
 float s=col*ro*stride;
 float damp=i==0?1.:.316+1.28*hash(vec2(seed,1.47));
 float bend=i==0?feel.y:(.555+.58*hash(vec2(2.179,seed)));
 vec3 m=centreline(s,spin,seed,bend,ro);
 if (i==0)m-=centreline(0.,spin,seed,bend,ro)*sm(236.,275.,rail.z);
 vec3 T=normalize(centreline(s+.008,spin,seed,bend,ro)-centreline(s-.008,spin,seed,bend,ro));
 vec3 N=normalize(cross(T,vec3(0.,1.,0.)));
 vec3 U=normalize(cross(N,T));
 float curl=(.145+.177*damp)*sin(s*.963+spin*1.43)+s*.076+seed*.361;
 vec3 B=cos(curl)*U+sin(curl)*N;
 vec3 perp=normalize(cross(T,B));
 vec3 pt0=m+row*sc*B+perp*row*row*.039*sc;
 float speed=i==0?1.:.39+damp*.23;
 float travel=rail.y*speed+float(i)*2.394+float((i+1)%2)*seed*1.34;
 texco=vec3(s/(1.342*sc)+.5+travel,.5-row,s);
 float y0=pose.y,p0=pose.z,r0=pose.x;
 vec3 tr=vec3(centre.xy,pose.w);
 if(i!=0){
  float level=floor((seed-1.)*.5);
  float side=(i%2==1?-1.:1.);
  tr.y=side*(1.433+level*.233)+.554*cos(seed+spin*1.242);
  tr.x=sin(2.4*seed+spin*.581)*(1.64+.481*level);
  tr.z+=1.218+1.12*level+.744*sin(spin*.715+seed);
  r0+=side*(.525+1.153*level)+.69*sin(1.34*spin);
  y0+=.855*sin(1.28*spin)+side*.149*level;
  p0+=.35*cos(.91*spin);
  if(i>=11){
   // Far, nearly complete turns of celluloid.
   tr=vec3(1.08*cos(spin),.731*sin(spin),7.+1.459*level+pose.w);
   y0+=1.41;p0+=1.06;
  }
 }
 mat3 Q=yawY(y0)*pitchX(p0);
 vec3 pos=Q*pt0;
 vec3 nn=Q*perp;
 vec3 off=tr;
 if(i!=0)off.xy=R(pose.x*.689)*off.xy;
 pos.xy=R(r0)*pos.xy;
 nn.xy=R(r0)*nn.xy;
 pos+=off;
 nor=nn;eyePos=pos;
 fadeZ=1.-sm(.394,.5,abs(col));
 pos.xy-=jitter.zw;
 vec2 xy=pos.xy*centre.z+(jitter.xy+jitter.zw*centre.z/max(.61,rail.x))*pos.z;
 gl_Position=vec4(xy*vec2(1.125,2.),pos.z*1.0015-.151,pos.z);
}