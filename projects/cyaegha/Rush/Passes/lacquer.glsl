// 04 B. The hinge stays put as the painted paper opens between the ribs.
in vec2 uv;
out vec4 frag;
uniform vec4 phase;
uniform vec2 jitter;
const vec3 vermilion=vec3(.817,.063,.19),sumi=vec3(.071,.035,.123),blackPlum=vec3(.048,.031,.108),
          oldGold=vec3(.975,.669,.335), rice=vec3(1.023,.875,.673), rosewood=vec3(.308,.051,.179),
          jade=vec3(.035,.258,.294),river=vec3(.308,.829,.754);
float hair(float t,float w){
 float k=clamp(.43*fwidth(t),.00023,.0025);
 return sm(w+k,w-k,abs(t));
}
float roundel(vec2 p,float r){
 return sm(r+.0007,r-.0007,length(p));
}
float ume(vec2 p, float base){
 float a=atan(p.y,p.x)+base;
 a=mod(a+.2*PI,.4*PI)-.2*PI;
 float r=length(p);
 vec2 q=r*vec2(cos(a),sin(a));
 float d=length(vec2(q.x-.507,q.y*1.17))-.466;
 return min(d,r-.31);
}
float wave(vec2 p){
 p.x+=.47;
 vec2 g = fract(p)-.5;
 vec2 b = fract(p+.5)-.5;
 float r=min(length(g-vec2(.0,-.331)),length(b-vec2(.0,-.331)));
 return (1.-smoothstep(.053,.124,abs(fract(r*8.02)-.5)))*sm(.503,.47,r);
}
vec3 folded(vec3 bg,vec2 p,vec2 pivot, float a, float width, float z, float t, float light, bool back){
 vec2 x=R(a)*(p-pivot)/z;float r=length(x);
 float ang=atan(x.x,x.y);
 float xw=abs(ang)-width;
 float n=15.;
 float sector=(ang*.5/width+.5)*n;
 float fold=fract(sector);
 float side=min(1.-fold,fold)*2.;
 float v=r*(1.-.007*side);
 float tooth=.0032*sin(ang*78.)+.012*side;
 float cut=1.-v-.004*tooth; 
 if(r<1.09&&xw<.12){
 float inside=sm(.001,-.001,xw);float paper=sm(.309,.310,v)*sm(.0,.001,cut);
 float rail=sm(.011,.002,r*width*abs(fract(sector+.5)-.5)) * sm(.55,.32,v);
 float wood=sm(.335,.329,v)*max(rail,sm(.013,.008,abs(xw*r)));
 vec3 w=mix(sumi,oldGold,.54+.32*cos(sector*TAU));
 w*=.55+.44*sm(.05,.31,v);
 bg=mix(bg,sumi,.62*inside*sm(.06,.0,-cut)*sm(.253,.38,v));
 bg=mix(bg,w,inside*wood);
 vec3 base=back?mix(rosewood,vermilion,v):mix(vec3(.884,.331,.278),rice,sm(.282,.78,v));
 vec3 sec=back?oldGold:rosewood;
 vec3 rim=back?blackPlum:vermilion;
 // Broad curved impressions of blossoms follow the paper creases across the fan.
 vec2 q=R(.31)*vec2(x.x+.395,x.y-.507);q.x+=.028*side;
 float d=ume(q/.366, .75);
 float d2=ume((q-vec2(.414,.112))/.152,.319);
 float d3=ume((q+vec2(.351,.149))/.097,-.07);
 float veins=min(d,min(d2,d3));
 base=mix(base,sec,.193*sm(.005,-.005,veins));
 base=mix(base,sec,.37*hair(veins,.0078));
 float dots=sm(.30,.25,length(fract(R(.37)*x*126.)-.5));
 base*=1.-.102*sm(.64,.34,v)*dots;
 float seig=wave(x*7.11+vec2(.028*side,0.));
 base=mix(base,mix(oldGold,sec,.4),seig*.316);
 // Ink rims and gold stamping.
 base=mix(base,rim,sm(.943,.945,v));
 base=mix(base,blackPlum,sm(.985,.987,v));
 base=mix(base,rim,sm(.414,.412,v));
 base=mix(base,sec,hair(v-.78,.0009)*.54+hair(v-.818,.0014)*.44);
 base=mix(base,oldGold,min(1.,hair(v-.96,.0024)+hair(v-.409,.0043)+hair(v-.431,.0017)+hair(v-.933,.0016)));
 vec2 gp=vec2((fold-.5)*.204,(v-.878));
 float bl=ume(gp/.047,.31*PI+ang);
 base=mix(base,rim,sm(.019,-.014,bl));
 base=mix(base,oldGold,max(hair(length(gp)-.014,.0012),hair(bl,.041)));
 base=mix(base,oldGold,roundel(gp,.004));
 // The glint travels across the surface, leaving the eye line still.
 float sheen=exp(-sq((ang+.608-light*1.8)*5.78));
 float shade=.858+.113*step(.5,fold)+.103*side+.03*cos(ang*7.);
 shade*=.974+.021*hash(floor(p*641.));
 base=base*shade+oldGold*(.129*sheen+.052*sm(.95,1.,v))*(.377+.513*side);
 base=mix(base,blackPlum,.48*hair((fold-.5)*v,.0035));
 base=mix(base,oldGold,.71*hair((fold-.5)*v-.008,.0025));
 base=mix(base,blackPlum,sm(.017,.014,abs(xw*r)));
 base=mix(base,oldGold,hair(xw*r+.008,.0015));
 bg=mix(bg,base,inside*paper);
 }
 bg=mix(bg,oldGold,roundel(x,.032));
 bg=mix(bg,blackPlum,roundel(x,.024));
 bg=mix(bg,oldGold,roundel(x,.011));
 return bg;
}
void main(){
 vec2 p=pt(uv)-jitter;
 float t=phase.x, u=phase.y, l=phase.z, v=phase.w;
 vec3 c=mix(blackPlum,jade,sm(-.73,.61,p.y-p.x*.51));
 vec2 sun=p-vec2(.316,.117+.03*u);
 float moon=length(sun);
 float hal=exp(-sq((moon-.43)*6.1));
 c+=.039*oldGold*hal;
 c=mix(c,mix(rosewood,vec3(.991,.154,.207),sm(-.371,.203,sun.y)),roundel(sun,.411));
 float str=hair(moon-.441,.0008)+hair(moon-.45,.0011)+hair(moon-.404,.0017);
 c=mix(c,oldGold,.74*str);
 float hatch=cos(622.*p.y);
 c*=.973+.026*hatch;
 float s=sin(49.*p.y+.849);
 float rel=sm(.049,.768,abs(p.x));
 c+=wave(R(-.24)*p*5.911+t*.003)*.091*rel*rice;
 // Pigment on a second sheet opens against the principal arc.
 float w=max(.018,u*1.232);
 c=folded(c,p,vec2(.344,-.477),-.987+.786*u+.042*t,w*.927,.907,t,1.-l,true);
 c=folded(c,p,vec2(-.188,-.467),.671-.33*u-.043*t,w,.91,t,l,false);
 c+=vec3(.865,.593,.294)*.014*noise(p*316.);
 frag=vec4(c,1.);
}