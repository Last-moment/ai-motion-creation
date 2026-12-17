in vec2 uv;
out vec4 frag;
uniform sampler2D glass;
void main(){
  vec3 d=normalize(vec3((pt(uv)-lens.yz)/lens.x,1.)*view);
  vec3 air=haze(d);
  vec2 s=vec2(.5+atan(d.x,d.z)/TAU,.5-d.y*.428);
  vec3 farHall=textureLod(glass,s,3.82).rgb;
  vec3 c=air+farHall*vec3(.241,.299,.372)*(.647+.358*sm(-.87,.41,d.y));
  frag=vec4(c,1.);
}
