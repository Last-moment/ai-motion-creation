out vec3 world;out vec3 normal;out vec3 tex;
flat out int kind;
uniform vec4 place;     // x, y, diameter, roll
uniform vec4 lean;      // tilt around x/y, openness, time
uniform vec4 loD;       // subdiv U,V,part,instance seed
uniform vec4 sensor;    // lens offset, raster jitter
uniform float focal;
mat3 Y(float a){return mat3(cos(a),0.,-sin(a),0.,1.,0.,sin(a),0.,cos(a));}
mat3 X(float a){return mat3(1.,0.,0.,0.,cos(a),sin(a),0.,-sin(a),cos(a));}
vec3 bulb(vec2 co,vec3 scale,vec3 pivot){
 float ang=co.x*TAU;float h=co.y*PI;
 return pivot+scale*vec3(cos(ang)*sin(h),sin(ang)*sin(h),cos(h));
}
vec3 flower(vec2 inp,float i){
 float u=inp.x,v=inp.y*2.-1.;
 float q=lean.z, h=lean.w, seed=i+loD.w;
 float ran=hash(vec2(seed,3.61));
 float a=i*1.256637+1.123+.05*sin(i*3.946);
 vec3 p;
 if(loD.z<1.5){
  float c=clamp(u,.00005,.99995);
  float arc=pow(max(.0,sin(pow(c,1.31)*PI)),.496);
  float width=arc*(.471+.062*ran);
  float reach=c*(.896+.092*ran)+.021;
  reach*=1.-.067*sq(v)-.052*exp(-sq(v*4.79))*u*u*u*u;
  reach+=.009*(sin(9.1*v+seed*3.1)+.34*sin(26.*v+seed))*u*u*u;
  float line=cos(i*2.86+h*.017);
  float expand=(1.-q)*.308;
  reach*=1.-.055*abs(line)*u;
  float Y=v*width-.063*c*c;
  float r=length(vec2(reach,Y));
  float lift=-.067-(.439+expand)*r*r+.208*pow(r,5.);
  float wave=.019*sin(v*5.14+seed*1.3)*u*u+.007*sin(v*14.2+i)*u*u*u;
  float curl=.031*sin(c*4.55+2.11*seed+.483*h)*c*c-.048*v*v*arc;
  p=vec3(reach,Y,lift+curl+wave+.263*v*arc+.027*line*c);
  if(loD.z>.5){
   p=vec3(.723*reach+.113,.337*v*width,.156+.134*c-.231*c*c+.092*v*arc);
   a+=.493;
  }
  p.xy=R(a)*p.xy;
 }else if(loD.z<2.5){
  p=bulb(inp,vec3(.133,.133,.097),vec3(0.,0.,-.113));
 }else if(loD.z<4.5){
  float bend=.066+.182*ran;
  float tall=.18+.109*hash(vec2(14.52,seed));
  float b=i*2.399963+.1*sin(seed)+.073*sin(h*.149+seed);
  vec3 base=vec3(.083,0.,-.137);
  vec3 tip=vec3(.044+bend,.021*ran,-tall);
  if(loD.z<3.5){
   float theta=inp.y*TAU;
   p=mix(base,tip,u);
   p.x-=.025*sin(u*PI);
   p.xy+=.00361*vec2(sin(theta),cos(theta));
  }else{p=bulb(inp,vec3(.013,.009,.0085)*(.717+ran*.57),tip);}
  p.xy=R(b)*p.xy;
 }else{
  float b=i*2.399963;
  float rad=.013*sqrt(i);
  vec3 pivot=vec3(cos(b)*rad,sin(b)*rad,-.112-.094*sqrt(max(.0,1.-sq(rad/.138))));
  p=bulb(inp,vec3(.0091,.0091,.0144),pivot);
 }
 return p;
}
void main(){
 int count=int(loD.x);
 int n=gl_VertexID;
 int tri=n%6, quad=n/6;
 float col=float(quad%count+int(tri==1||tri==4||tri==5))/loD.x;
 float row=float(quad/count+int(tri==2||tri==3||tri==5))/loD.y;
 float i=float(gl_InstanceID);
 vec2 c=vec2(col,row);
 vec3 p=flower(c,i);
 vec3 a=flower(c+vec2(.002,0.),i)-flower(c-vec2(.002,0.),i);
 vec3 b=flower(c+vec2(0.,.002),i)-flower(c-vec2(0.,.002),i);
 vec3 N=cross(a,b);N/=max(.000000012,length(N));
 mat3 m=Y(lean.y)*X(lean.x);
 world=m*p;world.xy=R(place.w)*world.xy;
 normal=m*N;normal.xy=R(place.w)*normal.xy;
 float depth=3.51+world.z;
 float z=.5*place.z*3.51;
 vec2 pos=world.xy*z/depth+place.xy+sensor.xy*(world.z-focal)/depth+sensor.zw;
 gl_Position=vec4(pos*vec2(1.125,2.)*depth,depth*.999-.175,depth);
 tex=vec3(c,i);kind=int(loD.z);
}