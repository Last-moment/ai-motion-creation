#version 410 core
flat in vec3 ink;
flat in float order;
flat in vec2 code;
in vec2 local;
uniform vec3 ash,flame,tip;
out vec4 pixel;
void main(){
 float x=local.x;
 vec3 col=mix(ink,ash,.55*max(0.,.5-code.x*(x-.5)));
 float border=min(x,1.-x);
 col=mix(col,tip,.56*(1.-smoothstep(.018,.046,border)));
 float band=step(.82,fract(local.y*29.9))*step(.85,local.y);
 pixel=vec4(col*(1.-.31*band),code.y*(.94-.14*order));
}