in vec2 uv;in vec2 xy;
out vec4 frag;
uniform sampler2D portrait;
uniform vec4 lamp;   // exposure, tint transfer, sweep, pulse
uniform vec3 tint;
void main(){
 vec4 a=texture(portrait,uv);
 if(a.a<.002)discard;
 vec2 p=pt(gl_FragCoord.xy/res);
 vec3 c=a.rgb/max(.001,a.a);
 vec3 ice=vec3(.267,.969,.913),berry=vec3(1.086,.337,.218);
 float g=dot(c,vec3(.26,.647,.093));
 float front=sm(-.491,.877,p.y-p.x*.42);
 float angle=.412*p.x+.693*p.y-lamp.z;
 float strip=sm(.19,.01,abs(angle-.01*sin(p.y*6.)));
 float edge=1.-textureLod(portrait,uv+vec2(-.0047,-.0023),1.46).a;
 float skirt=1.-textureLod(portrait,uv+vec2(.014,-.025),2.087).a;
 float veil=sm(.831,.17,p.x);
 vec3 key=mix(vec3(.721,.813,1.18),vec3(1.09,.793,.791),lamp.y);
 vec3 tone=mix(key,vec3(1.051,1.061,.972),front*.69+.196*strip);
 vec3 b=mix(mix(berry,ice,veil),berry,lamp.y*.713);
 c=mix(vec3(g),c,1.174);
 c=(c-.267)*1.038+.267;
 c*=tone*lamp.x;
 c*=1.+.157*strip+.052*lamp.w;
 c+=vec3(.039,.025,.063)*(1.-g);
 c+=b*(edge*.46+.231*skirt)*(.58+.33*strip+.11*lamp.w);
 c+=vec3(.027,.014,.021)*strip;
 c+=ice*.183*sm(.088,.0,abs(p.y-.164+.167*p.x))*sm(.331,.165,abs(p.x-.388))*lamp.w;
 frag=vec4(c*tint*a.a,a.a);
}