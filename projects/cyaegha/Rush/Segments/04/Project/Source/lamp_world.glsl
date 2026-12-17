uniform vec4 dusk;
uniform vec4 lens;
uniform vec3 eye;
uniform mat3 view;
uniform sampler2D palace;
uniform float moment;
vec3 evening(vec3 d,float focus){
 float t=.5+atan(d.x,d.z)/TAU;
 vec2 tc=vec2(t,.565-.563*d.y);
 vec3 a=textureLod(palace,tc,focus).rgb;
 float key=sm(.82,1.,dot(d,normalize(vec3(-.38,.28,.7))));
 vec3 top=vec3(.027,.056,.124);
 vec3 floor0=vec3(.082,.019,.068);
 a=mix(a*vec3(.751,.719,1.076),floor0,sm(-.42,-.92,d.y));
 a=mix(a,top,sm(.16,.86,d.y));
 a+=vec3(.222,.091,.073)*key+.031*max(-d.y,.0);
 return a;
}