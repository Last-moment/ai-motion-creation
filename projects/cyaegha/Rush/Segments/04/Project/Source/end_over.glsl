in vec2 uv; out vec4 frag;
uniform sampler2D over4;
uniform vec4 amount;
void main(){
 vec2 q=pt(uv);
 float a=atan(q.y,q.x);
 float r=length(q);
 float edge=r*(.833+.153*sin(a*5.-.43+amount.y*.079));
 float f=mix(1.,sm(amount.x*1.45,amount.x*1.45-.48,edge),amount.z);
 frag=texture(over4,uv)*f*amount.w;
}