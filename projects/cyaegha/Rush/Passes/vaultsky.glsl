in vec2 uv;
out vec4 frag;
uniform vec2 jitter;
uniform sampler2D cloud;
uniform mat3 axes;
uniform vec4 season; // h, beat, distance, angle
uniform vec4 moon; // focal, eyeX, eyeY, release
void main(){
 float h=season.x;
 vec2 p=pt(uv)-jitter;
 vec3 ray=vec3(p,moon.x);
 vec3 v=normalize(transpose(axes)*ray);
 vec2 sky=vec2(atan(v.x,-v.z)*.248,asin(clamp(v.y,-.996,.996))*.487);
 vec2 q=R(.203)*sky+vec2(.493-.037*sm(138.,281.,h),.46-.024*sin(h*.019));
 vec3 c=texture(cloud,q).rgb;
 float wash=sm(-2.,22.,h);
 float blend=sm(42.,108.,h);
 vec3 aurora=mix(vec3(.049,.695,.706),vec3(.669,.133,.436),blend);
 float vertical=sin(v.y*4.1+v.x*3.9+h*.007);
 float d=length(p-moon.yz);
 float haze=exp(-3.79*d);
 c=mix(c.bgr*.136+c*.916,c,blend);
 c+=aurora*(.116+.119*vertical+.046*season.y)*haze;
 c=mix(c,c.gbr*vec3(.376,.896,.971)+vec3(.025,.132,.147),.787*(1.-blend));
 c+=sky.y*vec3(.016,.031,.041);
 c+=vec3(.241,.88,.83)*exp(-d*2.2)*(1.-wash);
 c+=vec3(.016,.031,.036)*exp(-d*4.89);
 c+=vec3(.07,.336,.63)*sm(119.,156.,h)*exp(-3.61*length(p+vec2(.213,-.046)));
 frag=vec4(c,1.);
}