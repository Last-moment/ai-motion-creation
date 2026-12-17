in vec2 uv;
layout(location=0) out vec4 frag;
layout(location=1) out vec4 faceNormal;
void main(){
 vec2 p=pt(uv)-lens.yz;
 vec3 d=normalize(transpose(view)*vec3(p/lens.x,1.));
 vec3 c=skyColor(d);
 float y=max(.024,abs(d.y));
 vec2 sc=d.xz/(y+.027)*.91+eye.xz*.006;
 sc+=vec2(-.00153,.00043)*now;
 float a=twirl(sc+vec2(4.1,-11.776));
 float b=twirl(sc*2.21+a*.537+vec2(41.01,11.94));
 float w=twirl(sc+vec2(.142,-.058)+b*.538+vec2(4.1,-11.776));
 float t=sm(.29,.711,a*.847+.326*b-.114*w);
 float low=sm(-.031,-.161,d.y);
 float high=sm(.031,.162,d.y);
 vec3 cloud=mix(vec3(.471,.585,.881),vec3(.851,.897,.989),.47*b+.68*a);
 cloud+=vec3(.397,.323,.286)*sm(.286,.657,b)*sm(.744,.312,w);
 cloud+=vec3(.305,.252,.209)*sm(.331,.631,a)*sm(.272,.604,w);
 c=mix(c,cloud,low*(.597+.381*t));
 c=mix(c,cloud,high*t*(.601+.306*sm(.511,.861,a)));
 float q=length(d-solar);
 c+=amber*exp(-sq(q*4.671))*.67;
 c=mix(c,vec3(2.954,2.83,2.633),sm(.092,.091,q));
 // Last opening: warm white held slightly to the right of a cool horizon.
 float k=notes.z;
 vec3 air=mix(vec3(.926,.919,1.),vec3(.561,.871,.954),sm(-.451,.511,p.y));
 float rim=exp(-sq((p.y+.062)*6.047));
 air+=vec3(.177,.112,.073)*rim*(.872+.128*noise(sc));
 air+=vec3(.289,.156,.068)*exp(-sq(length(p-vec2(.164,.032))*2.976));
 c=mix(c,air,k*.831);
 frag=vec4(c,480.);faceNormal=vec4(0.);
}