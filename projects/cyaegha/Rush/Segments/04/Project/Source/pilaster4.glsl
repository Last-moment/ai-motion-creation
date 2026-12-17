// A foreground mullion carries the change of background on its trailing edge.
in vec2 uv;out vec4 frag;
uniform sampler2D before;
uniform vec2 jitter;
uniform vec4 shift;
float rail(float x,float w){return sm(w+.002,w-.002,abs(x));}
void main(){
 vec2 p=pt(uv)-jitter;
 float h=shift.x;
 float a=shift.y;
 float ang=shift.z;
 float x=R(ang)[0].x*p.x+sin(ang)*p.y-a;
 float radius=(.121+.013*cos(p.y*5.121-.47)+.024*p.y*p.y);
 float t=abs(x);
 float blur=.038+.01*abs(p.y);
 vec3 hall=texture(before,uv).rgb;
 float cover=sm(radius+blur,radius-blur,t);
 vec3 stream=vec3(.031,.023,.069)+vec3(.153,.01,.082)*sm(.107,.0,abs(x+.014));
 float edge=rail(t-radius*.784,.016)+rail(t-radius*.387,.008);
 vec3 gold=mix(vec3(.451,.132,.071),vec3(1.249,.73,.364),sm(.311,.013,abs(p.y+.177)));
 stream+=gold*(.271*edge+.311*sm(.038,.0,abs(x-radius+.016)));
 stream+=vec3(.113,.109,.176)*sm(.023,.0,abs(x+.021));
 float k=sm(-.031,.031,-x);
 float alpha=max(k,cover);
 vec3 c=mix(hall,stream,cover);
 frag=vec4(c*alpha,alpha);
}