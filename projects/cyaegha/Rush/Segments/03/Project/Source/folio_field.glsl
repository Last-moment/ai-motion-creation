in vec2 uv;
out vec4 frag;
uniform vec4 table; // moving light
uniform vec4 turn; // rotation, pattern size, opacity
uniform vec3 shade1,shade2,shadow;
uniform vec2 jitter;
uniform sampler2D swatch,flourish;
void main(){
 vec2 p=pt(uv)-jitter;
 vec2 r=R(turn.x)*(p-table.xy)/turn.y;
 vec2 q=vec2(r.x+.374*r.y,r.y-.222*r.x);
 vec2 s=fract(q*vec2(2.218,2.09))-.5;
 vec2 t=R(1.11)*(s)*1.37+.5;
 vec4 a=textureGrad(swatch,t,dFdx(q)*2.6,dFdy(q)*2.6);
 float b=sm(.494,.452,max(abs(t.x-.5),abs(t.y-.5)));
 float gloss=.44+.33*sin(.79*r.x+.631*r.y+table.z);
 vec3 base=mix(shade1,shade2,sm(-.82,.65,q.y+.51*q.x));
 vec3 art=mix(base,shadow,a.g*turn.z*b*.242);
 art=mix(art,shadow,a.r*turn.z*b*.82);
 vec2 lace=R(-.217)*r*.827+.5;
 art=mix(art,shadow,texture(flourish,lace).r*sm(.505,.482,max(abs(lace.x-.5),abs(lace.y-.5)))*.64*turn.z);
 float sweep=exp(-sq((q.x-.32*q.y-table.w)*4.4));
 float vein=.5+.5*sin((r.x+r.y*.76)*1105.);
 float pulp=.31*noise(q*74.)+.239*noise(q*311.)+.45*noise(q*478.);
 art*=(.84+.22*gloss+.077*(pulp-.5)+.034*vein);
 art+=.056*sweep*shadow;
 art*=1.-turn.w*sm(.08,.99,length(p*vec2(.891,1.)));
 frag=vec4(art,1.);
}