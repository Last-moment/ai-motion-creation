out vec4 kin;
out vec2 pt1;
uniform vec4 wind;uniform vec2 jitter;
void main(){
 int i=gl_InstanceID;
 float n=float(i)+wind.z*238.;
 float h=wind.x;
 float a=hash(vec2(n,3.6)),b=hash(vec2(n,1.2)),c=hash(vec2(n+33.,1.4));
 float z=(.128+c*.95);
 float close=wind.z;
 float seed=7.*n;
 float v=.00177+(.00032+.00091*a)*close;
 float x=mod(a*2.71-.001125*h/z+.101*sin(b*4.-.013*h+seed),2.61)-1.254;
 float y=mod(b*2.07+v*h/z+.068*cos(a*3.68+.05*h*z+seed),2.07)-.998;
 float angle=seed+h*(.046+.039*z)+sin(a*5.+.036*h)*.5;
 float stretch=.37+.66*abs(sin(b*8.43+.032*h));
 float size=mix(.00126+.00342*a,.011+.0274*b,close)/(.542+.817*z);
 vec2 p=vec2((gl_VertexID==1||gl_VertexID==3)?1.:-1.,(gl_VertexID>1)?1.:-1.);
 float orb=float(i%6!=0);
 pt1=p;
 vec2 vertex=vec2(x,y)+R(angle)*(p*size*vec2(1.,mix(stretch,1.,orb)))+jitter;
 kin=vec4(.611+.382*sin(a*2.73+.061*h+.43*n),b,z,orb);
 gl_Position=vec4(vertex*vec2(1.125,2.),.0,1.);
}