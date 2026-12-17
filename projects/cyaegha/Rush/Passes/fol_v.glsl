in vec3 pos;
in vec3 normal;
in vec2 coord;
in vec4 data;
uniform vec3 camera;
uniform mat3 w2c;
uniform vec4 optics;
uniform vec4 score;
flat out vec4 mat;
out vec2 tex;
out vec3 world;
out vec3 ori;
out float distanceZ;
void main(){
 float t=optics.x;
 float seed=data.z;
 int style=int(data.x+.5);
 vec3 P=pos;
 vec3 N=normal;
 float smudge=0.;
 if(style<10||style>16){
   if(style==4 ||style==20|| style==5 || style==6){
     // A falling stream. Each cluster shares its centre and phase.
     vec3 d=vec3(.63*cos(seed*13.+.053*t),.558*sin(.041*t+seed*54.),.748*sin(.073*t+seed*13.));
     P+=d;
     if(style==4)P.z+=.519*((coord.x-.5)*sin(seed*19.+t*.105));
   }else if(style==2 || style==3){
     // A free cord flexes slightly; its roots still run along the chancel.
     P.xy+=vec2(.261*cos(.038*t+.16*P.z),.232*sin(.023*t+.143*P.z));
   }
 }else{
   float h=t-288.;
   float v=coord.y;
   float row=data.w;
   float c=sin(.041*h+1.5*row);
   float r=length(P.xy);
   float turn=.0;
   if(style==10 || style==11){
     turn=(.0081+.0021*row)*h*(mod(row,2.)<.5?1.:-.831)+.082*c+.033*v*cos(.119*h+.47*r);
     P.xy*=1.+(.039*score.y+.037*cos(.057*h-.631*row))*v;
     P.z+=(.627*c+.328*sin(.086*h+1.125*seed)+.39*score.y)*v*v;
   }else if(style==15){
     turn=h*(seed>.5?-.019:.014)+.289*sin(h*.038+5.*seed);P.z+=cos(.032*h+seed*15.);
   }else if(style==16){
     turn=-.0069*h+.138*c; P.z+=1.64*sin(.04*h);
   }else{
     turn=-.013*h+.024*c;
     if(style>12)P.xy*=1.+.078*sin(.061*h+7.*seed)*min(1.,max(0.,(P.z-1.32)*.57));
   }
   P.xy=R(turn)*P.xy;
   N.xy=R(turn)*N.xy;
 }
 vec3 v=w2c*(P-camera);
 world=P;distanceZ=v.z;ori=N;tex=coord;mat=data;
 vec2 xy=v.xy*optics.y+v.z*optics.zw;
 gl_Position=vec4(xy*vec2(1.125,2.),v.z*1.000258-.083,v.z);
}