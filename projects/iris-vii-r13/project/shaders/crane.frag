#version 410 core
in vec3 cell;
uniform float moment;
out vec4 result;
void main(){
   vec3 u=vec3(cell.xy,1.-cell.x-cell.y);
   vec3 d=u/max(fwidth(u),vec3(.00001));
   float dist=min(d.x,min(d.y,d.z));
   float edge=1.-smoothstep(.26,.93,dist);
   float k=floor(cell.z+.5);
   vec3 ink=mix(vec3(.019,.06,.106),vec3(.016,.149,.146),.12+.82*mod(k,2.));
   vec3 thread=vec3(.247,.922,.788);
   float l=clamp((moment-13.)*.027,0.,1.);
   float shine=exp(-pow(abs(moment-22.-k*.26)/1.46,2.));
   ink=mix(ink,vec3(.021,.254,.347),l*.55);
   ink+=vec3(.109,.143,.065)*shine;
   ink=mix(ink,mix(thread,vec3(1.,.952,.786),l+shine*(1.-l)),edge*.81);
   result=vec4(ink,smoothstep(-19.,-13.,moment));
}
