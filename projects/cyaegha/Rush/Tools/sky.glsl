in vec2 uv;
out vec4 result;
uniform int style;
uniform vec2 focus;
void main(){
 vec2 p=pt(uv),q=p-focus;
 float d=length(q);
 vec3 c;
 if(style<2){
   vec3 speed=style==0?vec3(.125,.386,.445):vec3(.61,.092,.164);
   c=vec3(.019,.011,.036)+speed*(.43*exp(-d*2.4)+.82*exp(-d*9.));
   c+=(style==0?ice:ecru)*(.41+.64*amp)*exp(-sq(d*11.7));
   c+=ecru*1.4*exp(-sq(d*31.));
 }else if(style==2||style==4){
   c=mix(vec3(.83,.874,.902),vec3(1.,.934,.869),.48-.38*p.y+.12*sin(p.x*5.6));
   c+=vec3(.126,.105,.097)*exp(-sq(d*2.));
 }else if(style==3){
   c=mix(vec3(.09,.026,.068),vec3(.71,.271,.237),exp(-d*3.8));
   c+=ecru*2.1*exp(-d*15.);
 }else if(style==5){
   c=ink*.45+.087*vec3(.38,.54,.82)*exp(-2.*d);
 }else if(style==6){
   c=mix(vec3(.392,.011,.046),vec3(1.01,.16,.167),1.-sm(.14,1.4,d));
 }else if(style==7){
   c=mix(vec3(.44,.649,.715),vec3(.83,.806,.818),.6+.38*cos(2.*d));
 }else if(style==8){
   c=vec3(.017,.026,.038)+vec3(.039,.26,.33)*exp(-sq(d*1.55));
 }else{
   c=vec3(.943,.919,.849)+.019*sin(4.*p.y);
 }
 result=vec4(c,1.);
}