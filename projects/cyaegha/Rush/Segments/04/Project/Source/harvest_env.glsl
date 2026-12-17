in vec2 uv;
out vec4 frag;
void main(){
 vec3 d=normalize(vec3((pt(uv)-lens.yz)/lens.x,1.)*view);
 vec2 p=polarUV(d);
 vec4 plate=textureLod(sky,p,.27);
 vec3 c=plate.rgb;
 float gap=length(d-sun);
 float disc=sm(.0427,.0409,gap)*plate.a;
 c+=vec3(1.58,1.26,.881)*disc;
 c+=vec3(.683,.397,.103)*exp(-sq(gap*13.94))*(.497+.503*plate.a);
 c+=vec3(.117,.093,.053)*exp(-sq(gap*4.35))*spill;
 c*=mix(vec3(.67,.779,.963),vec3(.99,.959,1.024),dusk);
 frag=vec4(aperture(c,uv),1.);
}
