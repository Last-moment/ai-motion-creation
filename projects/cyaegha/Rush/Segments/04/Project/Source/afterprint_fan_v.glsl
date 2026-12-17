// A bundle of drawn silks accompanies the focus rather than the frame.
uniform vec4 A,B;    // cubic
uniform vec4 shape;  // thick, spread, width oscillation, phase
uniform vec4 timing; // seed, tail, head, layer count
uniform vec4 sensor; // raster offset, pupil
uniform vec4 space;  // parallax, depth, radius, seed
out vec4 uv; out vec3 warp;
vec2 cubic(vec2 a,vec2 b,vec2 c,vec2 d,float r){
 float k=1.-r;
 return k*k*k*a+3.*k*r*(b*k+c*r)+d*r*r*r;
}
vec2 tangent(vec2 a,vec2 b,vec2 c,vec2 d,float r){
 float k=1.-r; 
 return 3.*(k*k*(b-a)+2.*k*r*(c-b)+r*r*(d-c));
}
void main(){
 float X=float(gl_VertexID/2)/88.,Y=2.*float(gl_VertexID%2)-1.;
 float i=float(gl_InstanceID),seed=timing.x;
 float k=hash(vec2(i+seed,11.66));
 float lag=hash(vec2(i+316.,seed));
 float shift=(i+.5)/timing.w-.5;
 float twist=hash(vec2(i+seed,8.36))-.5;
 float expand=mix(.68,1.23,lag);
 float r=mix(timing.y,timing.z,X);
 float w=shape.x;
 if(i>.5){
   w*=.173+2.14*pow(k,6.);
   if(i>1.5&&mod(i,6.)<.5)w*=.13;
 }
 float bend=shape.y*shift;
 vec2 minp=A.xy+vec2(.34,1.)*bend*.597;
 vec2 endp=B.zw+vec2(.21+twist,.617)*bend;
 vec2 con1=A.zw+vec2(.62*twist,1.)*bend*(1.92+.54*sin(shape.w+shift*8.));
 vec2 con2=B.xy+vec2(twist+.036,.83*sin(4.*k+shape.w))*shape.y;
 if(i<.5){minp=A.xy;endp=B.zw;con1=A.zw;con2=B.xy;}
 vec2 p=cubic(minp,con1,con2,endp,r);
 vec2 dp=tangent(minp,con1,con2,endp,r);
 float f=sqrt(max(.0,4.*X*(1.-X)));
 float t=cos(shape.w+6.31*r+lag*3.18);
 float angle=mix(.92,.144+.856*abs(t),shape.z);
 float thick=w*angle*pow(f,1.36)*(.59+.5*r);
 vec2 n=normalize(vec2(-dp.y,dp.x));
 float bound=max(thick,.89/res.y);
 float z=.793+space.x+space.y*cos(5.24*r+shape.w+twist);
 vec2 x=p+n*Y*bound+sensor.xy+sensor.zw*z;
 gl_Position=vec4(x*vec2(1.125,2.),0.,1.);
 uv=vec4(r,Y,f,thick/bound);
 warp=vec3(t,k,i);
}