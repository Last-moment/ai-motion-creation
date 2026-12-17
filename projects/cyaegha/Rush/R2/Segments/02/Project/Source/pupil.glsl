// The following staircase shot is already moving in the actual eye reflection.
in vec2 uv;
out vec4 frag;
uniform sampler2D world2;
uniform vec4 iris;
uniform vec4 metal;
void main(){
 vec2 p=pt(uv)-iris.xy;
 float size=iris.z;
 float tunnel=iris.w;
 float L=length(p);
 vec2 q=R(metal.x)*p;
 vec2 irisQ=q*vec2(1.,mix(1.47,1.,tunnel));
 float r=length(irisQ)/size;
 float a=atan(irisQ.y,irisQ.x);
 float scar=.084*sin(5.*a+1.18*r)+.021*sin(41.*a-.51*r)+.038*noise(irisQ*37.);
 float pupil=sm(1.204+scar,.491+scar,r);
 float rim=sm(.242,.0,abs(r-.811));
 float silk=.5+.5*cos(131.*a+.47*sin(16.*a)+.45*r);
 vec2 zq=R(metal.z)*mix(mix(p,irisQ,.13*(1.-tunnel)),pt(uv),tunnel);
 // Keep the reflection in motion. The last view exactly fills the sensor.
 float scale=min(1.,size*1.125+.079);
 vec2 tex=.5+zq*vec2(.5625,1.)/scale;
 vec2 uv2=clamp(tex,vec2(.001),vec2(.999));
 float dia=1.-sm(.332,.504,max(abs(tex.x-.5),abs(tex.y-.5)));
 float edge=mix(dia,1.,sm(.67,.933,tunnel));
 vec3 c=texture(world2,uv2).rgb;
 vec3 ink=mix(vec3(.022,.013,.046),vec3(.214,.515,.481),.169+.35*rim);
 c=mix(ink,c,edge);
 float tint=(1.-tunnel);
 c=c*(1.-.336*tint)+vec3(.013,.071,.062)*tint;
 c+=vec3(.046,.113,.093)*tint*rim*(.31+.64*silk);
 c+=ice*metal.w*.031*tint;
 float m=metal.y*mix(pupil,1.,sm(.807,1.,tunnel));
 frag=vec4(c*m,m);
}