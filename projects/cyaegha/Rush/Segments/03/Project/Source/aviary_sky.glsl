in vec2 uv;
layout(location=0) out vec4 frag;
void main(){
 vec2 xy=(pt(uv)-lens.yz)/lens.x;
 vec3 dir=normalize(transpose(view)*vec3(xy,1.));
 vec3 c=air(dir);
 // Cloud shadows are in the same coordinate system as the trusses.
 vec2 p=dir.xz/max(.17,abs(dir.y+.076))*.951+eye.xz*.0047;
 p.x+=now*.0023;
 float d=billows(p*1.371+vec2(18.9,5.9));
 float m=billows(p*.997+d*.713+11.931);
 float f=billows(p*3.753+d*.39+2.691);
 float t=sm(.318,.749,m+.133*f);
 float dark=.54+.41*stage.x;
 float front=sm(-.076,-.494,dir.y);
 float high=sm(.19,.491,dir.y);
 vec3 base=mix(vec3(.119,.122,.251),vec3(.427,.631,.797),stage.x);
 vec3 lid=mix(vec3(.916,.36,.287),vec3(.965,.896,.823),stage.x);
 vec3 cloud=mix(base,lid,sm(.418,.814,d*.659+f*.197+t*.339));
 cloud+=vec3(.375,.248,.154)*sm(.398,.779,d)*sm(.711,.451,m);
 c=mix(c,cloud,(front*.677+.698*high)*t*dark);
 float r=length(dir-sun);
 float glow=exp(-r*6.117)+exp(-r*34.)*.597;
 c+=vec3(1.,.519,.329)*glow*.694;
 c=mix(c,vec3(2.77,2.02,1.186),sm(.061,.058,r)*(1.-stage.z));
 // A blue-white opening above the lilac cloud bank matches the next shot.
 vec2 pt1=pt(uv);
 float across=sm(-.636,.413,pt1.x*.746+pt1.y+.049*f);
 vec3 lilac=mix(vec3(.442,.406,.653),vec3(.894,.781,.898),sm(.32,.79,d*.51+t*.417+m*.286));
 vec3 white=mix(vec3(.669,.889,.958),vec3(1.121,.983,.879),exp(-sq(length(pt1-vec2(.241,.208))*1.843)));
 c=mix(c,mix(lilac,white,across),stage.z*.729);
 frag=vec4(c,1.);

}
