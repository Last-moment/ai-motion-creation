#version 410 core
flat in vec3 root;
in vec2 stamp;
flat in float visible;
flat in float index;
uniform vec3 paper,notice,hot;
out vec4 col;
void main(){
   vec2 p=stamp;
   float line=1.-smoothstep(.014,.088,abs(p.y+.18*p.x*p.x));
   vec2 fan=p+vec2(.43,.031);
   float a=atan(fan.y,fan.x);
   float r=length(vec2(1.68,.77)*fan);
   float f=step(.46,cos(19.*a));
   float floret=max(line,f*(1.-smoothstep(.52,.65,r))*smoothstep(.021,.071,r));
   float k=1.-smoothstep(.046,.049,abs(p.y)*.51+abs(p.x)*.085);
   if(index>73.)floret=max(k,line*.81);
   vec3 tint=mix(notice,paper,step(.31,root.y));
   if(root.z>.94)tint=hot;
   col=vec4(tint,visible*floret*(.58+.42*clamp(root.x*.7+.63,0.,1.)));
}