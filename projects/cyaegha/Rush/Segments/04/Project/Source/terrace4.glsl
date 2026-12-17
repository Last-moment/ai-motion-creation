// A small physical circle of confusion sits on top of the shutter integration.
in vec2 uv;
out vec4 frag;
uniform sampler2D railing;
uniform vec4 stop;
uniform vec2 jitter;
void main(){
 vec2 p=pt(uv);
 float h=stop.y;
 float hex=sin((p.x-p.y*.519)*3.141+1.744)*.114;
 float top=sm(.0,1.,h);
 float blur=stop.x*(.943+.181*length(p));
 vec4 c=textureLod(railing,uv,blur);
 vec4 bloom=textureLod(railing,uv,blur+.916);
 c=mix(c,bloom,.376*stop.w);
 float a=sm(-.033,1.192,h*2.+.34*p.y+.26*hex-.214);
 c.rgb+=vec3(.179,.061,.024)*sm(.418,.03,abs(.284-a))*a*c.a;
 frag=c*(1.-a);
}