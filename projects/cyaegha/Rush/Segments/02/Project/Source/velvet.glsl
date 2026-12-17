// Printed film, for the two tracking shots.
in vec2 uv;in vec2 xy;
out vec4 frag;
uniform sampler2D scene;
uniform vec4 plate;
void main(){
 vec2 d=1./vec2(textureSize(scene,0));
 vec3 raw=texture(scene,uv).rgb;
 vec3 x1=texture(scene,uv+vec2(d.x,0.)).rgb, x2=texture(scene,uv-vec2(d.x,0.)).rgb;
 vec3 y1=texture(scene,uv+vec2(0.,d.y)).rgb, y2=texture(scene,uv-vec2(0.,d.y)).rgb;
 float edge=length(x1-x2)+length(y1-y2);
 vec3 x=raw+.48*(raw-(x1+x2+y1+y2)*.25);
 float l=dot(x,vec3(.224,.696,.08));
 vec3 lower=mix(vec3(.031,.023,.078),vec3(.057,.012,.056),plate.x);
 vec3 upper=mix(vec3(.986,.922,.856),vec3(1.027,.882,.794),plate.x);
 vec3 mid=mix(vec3(.356,.322,.425),vec3(.339,.183,.245),plate.x);
 float lk=mix(l,floor(l*9.+.52)/9.,.24);
 vec3 ink=mix(lower,mid,sm(.013,.347,lk));
 ink=mix(ink,upper,sm(.298,.987,lk));
 vec3 extra=(x-l)*vec3(1.119,.948,1.024);
 vec3 c=ink+extra*.241;
 vec2 pv=R(.37)*xy*327.;
 float mesh=cos(pv.x*TAU)*cos(pv.y*TAU);
 c=mix(x,c,.219+.143*plate.y);
 c+=lower*.148*(1.-l);
 c+=vec3(.015,.004,.026)*.29;
 c+=mesh*plate.z*sm(.013,.09,l)*sm(.96,.62,l);
 c*=1.-sm(.095,.65,edge)*.137;
 frag=vec4(c,1.);
}