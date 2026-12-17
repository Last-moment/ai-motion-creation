in vec2 uv;
out vec4 frag;
void main(){
 vec2 u=pt(uv)-lens.yz;
 vec3 d=normalize(transpose(view)*vec3(u/lens.x,1.));
 vec3 a=evening(d,2.928);
 float sky=sm(-.189,.389,d.y);
 a=pow(a,vec3(1.04))*vec3(.479,.427,.647)+vec3(.025,.033,.061)*sky;
 a+=vec3(.154,.047,.033)*sm(.77,.11,abs(d.y+.21))*(1.+sin(.4+d.x));
 a*=.88+.17*sm(-.68,.11,d.y);
 frag=vec4(a,1.);
}