in vec2 uv;
uniform vec4 season;
uniform vec4 score;
uniform vec2 jitter;
uniform vec3 dye[9];
out vec4 frag;
void main(){
 vec2 p=pt(uv)-jitter;
 vec3 c=dye[0];
 vec2 o=p-season.xy;
 float r=length(o);
 float theta=atan(o.y,o.x);
 float t=season.z;
 if(season.w<.5){
   vec2 a=R(.12*sin(t*.038))*p;
   float bright=1.-sm(.012,1.24,r);
   c=mix(c,dye[3],.102*bright);
   c=mix(c,dye[1],.162*sm(-.08,.863,-a.y+.11*a.x));
   // A second sheet of colour, fixed behind the long blades.
   float io=sm(-.327,.451,a.x-.121*cos(a.y*5.+t*.041));
   c=mix(c,dye[2],.106*io);
 }else{
   float a=sm(.031,1.642,r);
   c=mix(dye[0],dye[1],.16+.681*a);
   c+=dye[3]*.076*(.51+.4*cos(.075*t+8.*theta));
 }
 frag=vec4(c,1.);
}