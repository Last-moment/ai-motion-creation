in vec3 ray,world,normal,local;
in vec4 info;
flat in vec3 seed;
out vec4 frag;
uniform vec3 eye;
uniform vec4 accent,lens;
float etch(float x,float w){
 float f=max(.0006,fwidth(x)*.51);
 return sm(w+f,w-f,abs(x));
}
void main(){
 vec3 n=normalize(normal),v=normalize(eye-world);
 if(dot(n,v)<.0)n=-n;
 vec3 l=normalize(vec3(-.813,.386,.441));
 vec3 edgeL=normalize(vec3(.497,-.748,-.349));
 vec3 light=normalize(vec3(-world.xy,eye.z-world.z+4.14));
 vec3 r=reflect(-v,n);
 float f=clamp(1.-abs(dot(n,v)),.0,1.);
 float fres=f*f;
 float v0=dot(l,r)-.066*sin(local.z*9.15)+.021*cos(world.y*18.36);
 float w=.51*etch(v0-.449,.052)+.83*etch(v0-.711,.064)+.45*etch(v0-.776,.024)+.81*etch(v0+.78,.28);
 float diffuse=.163+.441*max(.0,dot(n,l))+.219*max(.0,dot(n,edgeL))+.22*max(.0,dot(n,light));
 float gleam=.183+.067*accent.x+.241*w+.284*seed.x;
 vec3 ink=vec3(.021,.017,.059);
 vec3 red=vec3(.748,.083,.147);
 vec3 jade=vec3(.034,.382,.411);
 vec3 brass=vec3(.833,.473,.237);
 vec3 ivory=vec3(1.039,.843,.583);
 vec3 cool=vec3(.376,.973,.826);
 vec3 trim=mix(cool,ivory,accent.y);
 int i=int(info.x+.35);
 vec3 c=ink;
 if(i==1||i==8||i==11){
   vec3 gold=i==1?brass:i==11?ivory:vec3(.481,.197,.128);
   c=gold*(.23+.716*diffuse+.551*fres+.082*accent.x);
   c+=mix(trim,ivory,.58)*(.114+.43*w)*gleam;
 }else if(i==6){
   c=jade*(.61+.311*diffuse)+cool*(.09+.29*accent.x+.411*fres+w*.469);
 }else if(i==4||i==10){
   c=mix(vec3(.283,.128,.142),ivory,diffuse*.73)+ivory*(.186*fres+.211*w);
 }else {
   vec3 d=i==3?jade:i==7?vec3(.408,.308,.103):i==5?red:i==2?vec3(.43,.134,.161):i==12?vec3(.148,.241,.381):vec3(.064,.045,.096);
   float age=.5+.5*sin(world.y*59.+local.z*1.14+world.x*471.);
   c=mix(ink,d,.77)*(.571+.608*diffuse+age*.058);
   c+=trim*(w*.059+.094*fres)+ivory*.059*etch(v0-.784,.08);
 }
 float dz=ray.z;
 float u=lens.x*length(ray.xy)/dz;
 float lift=sm(1.36,3.847,dz);
 c+=mix(vec3(.027,.043,.092),vec3(.13,.043,.062),accent.y)*(.53+lift);
 c*=info.y*(.718+.267*lift+.151*accent.x);
 float oc=sm(.391,.746,u)*sm(4.951,2.649,dz)*accent.z;
 if(oc<.003)discard;
 frag=vec4(c*oc,oc);
}