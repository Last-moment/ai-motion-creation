in vec2 uv;out vec4 frag;
uniform sampler2D cloth;
uniform vec4 cam;
uniform vec4 tone4;
uniform vec2 jitter;
void main(){
 vec2 p=R(-cam.w)*(pt(uv)-jitter-cam.xy)/cam.z;
 float a=atan(p.y,p.x);
 float d=length(p);
 vec2 v=R(-.247+tone4.w*.00131)*p;
 vec2 tex=v*vec2(.338,-.586)+.5;
 vec3 garden=textureLod(cloth,tex,1.971+.443*sm(.38,1.31,d)).rgb;
 float l=dot(garden,vec3(.271,.611,.118));
 vec3 c=mix(vec3(.028,.021,.067),vec3(.157,.125,.24),l);
 c=mix(c,garden,.283+.377*sm(.17,.523,l));
 float glint=.38*sm(.107,.0,abs(sin(8.*v.x+v.y*.84)));
 float shade=.57+.36*sm(.32,.971,d);
 float pattern=sm(.87,.99,cos(a*62.+d*9.984));
 float glow=sm(.058,.0,abs(p.y+.38*p.x-.073));
 float sweep=sm(.29,.0,abs(p.y+p.x*.47-tone4.y));
 c+=vec3(.044,.019,.024)*pattern+.186*glint*vec3(.169,.218,.367);
 c*=shade;
 c+=vec3(.091,.017,.036)*sm(.0,1.,-p.x)*sweep;
 c+=vec3(.026,.051,.064)*sm(.0,1.,p.x)*glow;
 frag=vec4(c*tone4.x,1.);
}