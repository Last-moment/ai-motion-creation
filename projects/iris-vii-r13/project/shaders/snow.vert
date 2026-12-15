#version 410 core
in vec2 letter;
in vec2 bird;
in vec2 name;
out vec2 UV;
flat out vec3 color;
flat out float alpha;
flat out int kind;
uniform vec3 paper,extra,rose;
uniform vec4 flight;           // time, independent dispersal, in, out
uniform vec4 plate;            // x,y,width,height
uniform vec4 dims;             // size, opacity, airmail / script, typographic lean
uint hash(uint k){k^=k>>16u;k*=0x7feb352du;k^=k>>15u;k*=0x846ca68bu;k^=k>>16u;return k;}
float random(uint n){return float(hash(n)>>8u)/16777216.;}
mat2 tr(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
   uint num=uint(gl_InstanceID);
   float a=random(num+917u),b=random(num+8261u),c=random(num+236573u),j=random(num+217827u),h=random(num+33096u);
   int group=int(dims.z+.01);
   vec2 corner=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
   UV=corner;
   vec2 target=group==2?name:group==1?bird:letter;
   vec2 xy=(target-.5)*plate.zw;
   if(group==2)xy=tr(-.10472)*xy;
   xy.x+=dims.w*xy.y;
   vec2 end=plate.xy+xy;
   float t=flight.x;
   float r=6.283185*(a+.06);
   float u=smoothstep(.08*b+.1*target.x,.79+.16*c,flight.z);
   float v=smoothstep(.13*a+.33*target.x,.84+.16*h,flight.w);
   u=1.-pow(1.-u,1.037);
   float z=(.96*h-.37);
   vec2 from=vec2(960.,540.)+vec2(891.*cos(r),560.*sin(r))*(.41+b*.69);
   if(group==0){
      // The lower edge is a moving press. Do not respawn the grains.
      from+=vec2(-125.+c*317.,258.*sin(6.28*a+1.45*t));
   }else{
      from=vec2(960.,540.)+vec2((a-.5)*2054.,(b-.5)*1375.);
   }
   vec2 v0=vec2(121.8*(a-.6),-744.*b-11.)*u*(1.-u)*3.4;
   vec2 p=mix(from,end,u)+v0;
   vec2 leave=group==0?vec2(-16.+69.*sin(16.*target.y+2.*t)-c*366.,774.*(.74+h)+242.*a):
       vec2(1369.*(c-.21),583.*(b-.67)-147.*sin(8.*c));
   if(group==2)leave=vec2(1578.,254.)-end+vec2(71.*(c-.5),93.*(a-.5));
   p+=leave*v+v*(1.-v)*vec2(231.*sin(t*2.21+11.*target.x),-253.-158.*cos(17.*target.y));
   p+=flight.y*vec2(7.*sin(5.*t+a*31.),24.*cos(4.*t+j*73.))*(.63+1.5*b);
   float dist=1.-z*(1.-u+.7*v);
   vec2 size=dims.x*vec2(.8+.51*c,.86+.83*a+v*4.)*(1.-.53*max(1.-u,v));
   float ksize=step(.992,b);
   size*=1.+(1.-u+v)*ksize*3.;
   color=mix(paper,mix(extra,rose,step(.67,j)),.21+.72*step(.80,c));
   alpha=dims.y*mix(.65,1.,c);
   if(group==2)alpha*=1.-smoothstep(.89,.99,v);
   kind=int(mod(float(num),11.));
   vec2 shift=tr(.72*c+.29*sin(t*2.+r)+1.5*v)*corner*size;
   gl_Position=vec4((p-vec2(960.,540.)+shift)/vec2(960.,-540.),dist-.02,dist);
}