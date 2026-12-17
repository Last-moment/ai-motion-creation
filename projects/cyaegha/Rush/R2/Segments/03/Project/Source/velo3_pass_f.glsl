in vec3 ray,world,normal;
in vec4 info;flat in vec3 params3;
uniform vec3 eye;
uniform vec4 tune;
out vec4 frag;
float edge(float x,float w){float f=max(.00026,fwidth(x)*.48);return sm(w+f,w-f,abs(x));}
void main(){
 vec3 n=normalize(normal);
 vec3 v=normalize(eye-world);
 if(dot(n,v)<.0)n=-n;
 vec3 l=normalize(vec3(-.378,.371,-.811));
 vec3 b=normalize(vec3(.731,.239,.667));
 vec3 r=reflect(-v,n);
 float fres=pow(1.-abs(dot(n,v)),2.);
 float diffuse=.173+.763*max(.0,dot(n,l))+.327*max(.0,dot(n,b));
 float val=dot(r,vec3(.811,-.741,.466))+.22*sin(world.z*2.03-.021*tune.x);
 float stripe=.433*edge(val+.57,.063)+.226*edge(val+.461,.027)+.93*edge(val-.22,.044)+.44*edge(val-.347,.017)+.25*sm(.177,.014,abs(val-.511));
 float rim=.81*fres+.717*stripe;
 float pulse=tune.w*.379+params3.z*.722;
 float ink=params3.y;
 float day=tune.y;
 vec3 dark=vec3(.021,.022,.082);
 vec3 jade=vec3(.058,.446,.481);
 vec3 red=vec3(.679,.038,.164);
 vec3 shell=vec3(.926,.829,.711);
 vec3 metal=vec3(.886,.537,.331);
 vec3 water=vec3(.361,.871,.893);
 vec3 tint=mix(jade,red,ink);
 vec3 c=dark;
 int i=int(info.x+.3);
 float u=info.z,y=info.w;
 float accent=(1.+.316*sin(y*7.12+u*31.117));
 if(i==1){c=dark*(1.21+diffuse*.42)+.246*tint*rim;}
 else if(i==0||i==3){
  vec3 e=i==0?jade:red;
  c=mix(dark,e,.614*diffuse+.271*rim+.139*pulse)+mix(shell,water,ink)*.186*stripe;
 }else if(i==2||i==4){
  vec3 col=i==4?shell:metal;
  c=col*(.381*diffuse+.218+.362*rim)+mix(water,shell,ink)*(.629*stripe+.15*fres+.06*pulse);
 }else if(i==5){
  vec3 tip=mix(vec3(.931,.418,.411),vec3(1.143,.895,.776),ink);
  c=mix(vec3(.421,.034,.141),tip,sm(.091,.889,u+.053*abs(y)));
  c*=.58+.394*diffuse+.047*cos(28.11*y+.21*sin(u*6.118));
  c+=shell*(.211*rim+.211*sm(.84,1.,abs(y)))+.081*water*fres;
 }else if(i==6||i==9){
  c=mix(dark,mix(jade,water,.131),.213+.426*rim+.19*diffuse)+shell*.163*stripe;
 }else {
  float pu=fract(13.61*u)-.5;
  float w=abs(y);
  float warp=abs(.363*cos(TAU*pu)+.091);
  vec3 velvet=mix(vec3(.068,.064,.171),mix(tint,red,day*.713),.617);
  vec3 cloth=mix(dark,velvet,.344+.593*diffuse+.083*accent);
  c=cloth+.136*rim*mix(tint,water,.328);
  c+=.018*accent*sin(y*39.7+.144*world.z);
  float seam=.69*edge(w-.873,.027)+.62*edge(w-.786,.011);
  float flower=.584*edge(w-warp,.021)+.229*edge(w-warp-.21,.012)+.391*edge(w-.039,.019);
  if(i==8){
   flower=.294*edge(fract(7.218*u-w*.412)-.51,.03);
   c+=.233*water*fres+.139*red*edge(w-.416,.196);
  }
  c+=mix(shell,metal,.292)*clamp(seam+flower,.0,1.)*(.24+.318*diffuse);
  c+=mix(water,shell,ink)*(.072*stripe+.062*pulse);
 }
 float dz=length(ray);
 float fog=sm(2.,10.63,dz);
 float shade=.753+.353*sm(1.1,4.,dz);
 vec3 mist=mix(vec3(.017,.043,.118),vec3(.893,.693,.591),day);
 c*=shade*(.91+.11*day);
 c=mix(c,mist,fog*.841);
 vec2 xy=ray.xy/ray.z;
 float dist=length(xy);
 float alpha=sm(.254,.552,dist)*sm(12.15,8.29,dz);
 if(alpha<.024)discard;
 c=mix(mist,c,alpha);
 frag=vec4(c,1.);
}