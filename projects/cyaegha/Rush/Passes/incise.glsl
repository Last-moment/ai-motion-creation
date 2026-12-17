in vec2 uv;
uniform sampler2D worldPlate;
uniform sampler2D courtPlate;
uniform vec4 opening;
uniform vec4 bearing;
uniform vec2 jitter;
out vec4 frag;
float pen(float x,float w){
 float d=max(.00025,.598*fwidth(x));
 return sm(w+d,w-d,abs(x));
}
void main(){
 vec2 p=pt(uv)-jitter;
 float k=opening.x;
 float age=opening.y;
 float outwards=opening.z;
 float width=opening.w;
 vec2 o=bearing.xy;
 vec2 a=R(-bearing.z)*(p-o);
 vec3 real=texture(worldPlate,uv).rgb;
 vec3 cet=texture(courtPlate,uv).rgb;
 float r=length(a);
 float theta=atan(a.y,a.x);
 vec3 champagne=vec3(1.13,.876,.609),jade=vec3(.486,1.02,.921);
 vec3 dark=vec3(.092,.013,.126),red=vec3(.797,.043,.167);
 float luma=dot(real,vec3(.23,.71,.06));
 // The outline starts as a reflected seam of the corridor and follows the jewel.
 float phi=theta+.011*k+.073*r;
 float leaf=mod(phi+PI*.2,PI*.4)-.2*PI;
 float key=cos(leaf*5.)*.5+.5;
 float twist=sin(leaf*5.+r*.9);
 float elong=length(a*vec2(.761,1.158))+.052*abs(a.x*a.y);
 float shape=elong/(.994+.168*key+.031*twist);
 float boom=pow(age,1.45);
 float front=1.641*boom-.082;
 float d=shape-front;
 float wave=step(.61,sin(5.*phi+1.11))*.091*length(p-o);
 d+=wave;
 float reveal=sm(.004,-.003,d);
 float heat=sm(.0,.16,age)*sm(1.,.85,age);
 vec3 lo=outwards>.5?cet:real;
 vec3 hi=outwards>.5?real:cet;
 vec3 color=mix(lo,hi,reveal);
 // Glazed edging tracks the same seam, leaving the centre unobstructed.
 float ghost=pen(d-.058-.034*twist,.0035);
 float print=pen(d-.024,.009)+pen(d+.071-.064*key,.018);
 float glint=pen(d-.027,.00198)+pen(d+.051,.00271);
 float petal=sm(.015,.008,abs(d-.09-.043*key))*sm(.073,.15,key);
 color=mix(color,mix(dark,red,key),clamp(heat*(.934*print+.878*petal),0.,1.));
 color=mix(color,champagne,heat*max(pen(d,.00445),glint)*.97);
 color=mix(color,jade,heat*ghost);
 color+=.125*heat*exp(-abs(d)*29.)*champagne;
 frag=vec4(color,1.);
}