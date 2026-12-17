// Spherical, step-ground photographic loupe. The glass is never fractured.
in vec2 uv;in vec2 xy;
uniform sampler2D scene,ornament;
uniform vec4 aspect;  // anchor UV, diameter in original UV x,y
uniform vec4 detail;  // rim roll, ink amount, tint shift, focus
uniform vec3 low,high;
out vec4 col;
float line(float t,float x,float d,float aa){
 return (1.-sm(d-aa,d+aa,abs(t-x)))*min(1.,d/aa);
}
void main(){
 vec2 p=(uv-.5)*2.;
 float w=max(.00016,fwidth(length(p))*.57),r=length(p);
 if (r>1.+w)discard;
 float th=atan(-p.y,p.x),roll=detail.x;
 float q=sin(th+roll);
 float g=sin(th*19.-roll);
 float d=sm(.815,.949,r);
 float cut=mix(.898,.886,cos(th*18.+roll)*.5+.5);
 float bezel=sm(cut-w,cut+w,r);
 float k=1.-.09*cos(3.*r)+.37*pow(r,4.)-.267*d;
 vec2 tx=aspect.xy+R(sin(roll*1.42)*.045)*(p*aspect.zw*.5*k);
 vec2 delta=p*(.0023+.016*d)*aspect.zw;
 vec4 shot=texture(scene,tx);
 vec3 c=vec3(texture(scene,tx+delta).r,shot.g,texture(scene,tx-delta).b);
 float a=shot.a;
 vec3 bg=low+(.079+.063*q)*high;
 c+=bg*(1.-a);
 float L=dot(c,vec3(.242,.645,.113));
 vec2 px=R(.62)*xy*184.;
 float grid=(.5+.5*cos(px.x*TAU)*cos(px.y*TAU));
 float screen=sm(.113,.91,L+(.5-grid)*.121);
 vec3 screened=mix(low,high,screen);
 c=mix(c,screened,detail.y);
 vec3 A=vec3(.852,.59,.37),B=vec3(.147,.051,.105),C=vec3(.053,.414,.536);
 vec3 patina=mix(A,C,detail.z);
 vec3 inner=mix(vec3(.129,.092,.185),vec3(.077,.13,.175),detail.z);
 vec3 flare=mix(ice,vec3(1.,.865,.713),detail.z);
 float specular=.93*exp(-sq(q*5.2))+.34*exp(-sq((q+.261)*13.))+1.45*exp(-sq(q*38.));
 float reed=abs(sin(52.*th+roll));
 vec3 ring=inner*.65+patina*(.31+.33*sin(168.*r)+.093*reed)+specular*flare*(.27+.28*reed)+.11*noise(uv*731.);
 float edges=line(r,.901,.0051,w)+line(r,.966,.0035,w)+line(r,.926,.0022,w)+line(r,.985,.0018,w);
 ring+=patina*.27*line(r,.99,.015,w)+edges*(.6+.576*g)*flare;
 vec4 lace=texture(ornament,.5+.5*R(roll*.317)*p);
 ring=mix(ring,flare+specular,lace.a*.71);
 float fres=sm(.54,.928,r);
 c=mix(c,inner,.044+.19*fres)+fres*.43*specular*flare;
 vec2 v=R(roll*.871)*p;
 float glint=sm(.003,-.012,abs(v.x+.27-.16*v.y+.143*sq(v.y))-.049);
 c+=flare*.116*glint*sm(.1,.76,v.y);
 c+=flare*line(r,.855,.002,w)*(.43+.39*q);
 c=mix(c,ring,bezel);
 float alpha=sm(1.+w,1.-w,r);
 col=vec4(c*alpha,alpha);
}