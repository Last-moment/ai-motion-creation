in vec2 uv;out vec4 frag;
void main(){
 vec3 d=normalize(transpose(view)*vec3(pt(uv)-lens.yz,lens.x));
 vec3 c=air(d);
 float g=pow(max(.0,dot(d,sun)),12.);
 c+=paper*.081*g*beat.x;
 c=mix(c,vec3(.952,.563,.561),.228*beat.z);
 c=mix(c,vec3(.211,.127,.26),.269*sm(-.094,-.317,d.y)*beat.w);
 frag=vec4(c,1.);
}