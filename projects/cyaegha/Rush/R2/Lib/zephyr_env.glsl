in vec2 uv;
out vec4 frag;
void main(){
 vec3 d=normalize(transpose(view)*vec3(pt(uv)-lens.yz,lens.x));
 float solar=pow(max(.0,dot(d,sun)),6.);
 vec3 c=air(d);
 c+=vec3(1.,.75,.65)*beat.x*.086*solar;
 frag=vec4(c,1.);
}