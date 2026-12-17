in vec2 uv;
in vec3 sur,light;
flat in float rank;
out vec4 frag;
uniform vec4 scene;
uniform float opacity;
float bar(float x,float w){return 1.-sm(w-fwidth(x)*.7,w+fwidth(x)*.7,abs(x));}
void main(){
 vec2 p=uv-.5;
 float shape=max(abs(p.x),abs(p.y));
 vec2 l=normalize(vec2(1.,.249));
 float i=rank;
 vec3 n=normalize(light);
 if(n.z>0.)n=-n;
 float bleach=.5+.5*dot(n,normalize(vec3(-.76,.237,-.43)));
 float a=mod(i,7.)<1.?1.:0.;
 float line=bar(shape-.451,.0061)+bar(shape-.424,.0027);
 float xy=length(p*vec2(.754,1.));
 float petal=.124+.041*sin(5.*atan(p.y,p.x*.754)+.31);
 float mask=sm(.008,.002,abs(xy-petal))+.541*sm(.009,.002,abs(xy-petal*.664));
 float printing=sm(.5,.486,abs(fract((p.y+.5)*32.)-.5));
 float note=printing*sm(.354,.351,abs(p.x))*sm(.211,.239,abs(p.y))*sm(.391,.382,abs(p.y));
 vec3 bone=mix(vec3(.64,.497,.56),vec3(1.121,.968,.784),bleach);
 vec3 lacquer=mix(vec3(.129,.022,.092),vec3(.964,.107,.207),bleach);
 vec3 c=mix(bone,lacquer,a);
 c=mix(c,mix(lacquer,bone,a),clamp(.846*mask+.65*line+.224*note,0.,1.));
 c+=.22*sm(.489,.5,shape)*bleach;
 c*=.817+.181*sm(6.,.0,sur.z);
 float alpha=opacity*sm(6.981,5.26,sur.z)*sm(.21,.581,sur.z);
 if(alpha<.003)discard;
 frag=vec4(c*alpha,alpha);
}