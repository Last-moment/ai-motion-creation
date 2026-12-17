in vec2 uv;out vec4 frag;
uniform sampler2D brass;
uniform vec4 frame;
uniform vec4 metal;
void main(){
 vec2 p=(pt(uv)-frame.xy);
 vec2 q=R(-frame.w)*p/frame.z;
 float r=length(p);
 float t=metal.x;float a=atan(q.y,q.x);
 float v=.051*sin(a*5.-.36)+.018*sin(10.*a+.441);
 float bound=.003+(.25+.902*t*t)*t;
 float lace=mix(.0,.84,sm(.05,.27,r))*v;
 float zone=r+lace+.027*noise(q*9.)+.011*noise(q*48.);
 float ph=sm(-.042,.063,bound-zone)*sm(.0,.136,t);
 float glint=(1.-sm(.0,.031,abs(bound-zone)))*sm(.0,.214,t)*sm(1.,.86,t);
 vec2 z=uvOf(q);
 ph*=sm(.0,.077,min(min(z.x,1.-z.x),min(z.y,1.-z.y)))+(.999-sm(.0,.077,min(min(z.x,1.-z.x),min(z.y,1.-z.y))))*sm(.912,1.,t);
 vec3 b=texture(brass,z).rgb;
 vec3 col=b*metal.y+glint*vec3(.632,.427,.224)*.718;
 frag=vec4(col*ph,ph);
}