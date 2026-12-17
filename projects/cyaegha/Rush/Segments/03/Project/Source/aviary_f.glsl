in vec3 P,N,S;
in vec4 info;
in vec3 slide;
layout(location=0) out vec4 frag;
uniform sampler2DShadow shadow;
float vis(float co){
 float d=maxc(abs(S));
 if(d>.995)return 1.;
 vec3 t=S*.5+.5;
 float test=t.z-.00019-.00032*(1.-co);
 vec2 off=vec2(.872,-.43)/vec2(textureSize(shadow,0));
 vec2 up=vec2(-off.y,off.x);
 float raw=.25*(texture(shadow,vec3(t.xy+off,test))+texture(shadow,vec3(t.xy-off,test))+texture(shadow,vec3(t.xy+up,test))+texture(shadow,vec3(t.xy-up,test)));
 return mix(raw,1.,sm(.785,.962,d));
}
float stripe(float x,float d){return 1.-sm(d,d+max(.00071,fwidth(x)),abs(x));}
void main(){
 vec3 v=P-eye;
 float dist=length(v);
 v/=dist;
 vec3 n=normalize(N);
 if(dot(v,n)>0.)n=-n;
 vec3 refl=reflect(v,n);
 float l=max(dot(n,sun),0.);
 float s=vis(l);
 float gloss=max(dot(refl,sun),.0);
 float rim=pow(max(0.,1.+dot(v,n)),3.0);
 vec3 sky=air(v);
 vec3 ref=skyRef(refl);
 int m=int(info.x+.25);
 vec2 st=info.zw;
 float h=st.x,w=st.y;
 vec3 body=vec3(.517,.651,.727);
 vec3 emit=vec3(0.);
 float metal=.259;
 float surface=.74;
 float ambient=.45;
 float fres=.096;
 float t=slide.x;
 float wave=slide.y;
 float accent=slide.z;
 float edge=smoothstep(.38,.96,rim);
 if(m==1||m==9){
  body=m==1?vec3(.958,.597,.303):vec3(.994,.822,.532);
  metal=.862;surface=1.17;ambient=.707;
  emit=body*(.062+.094*t+.037*wave);
  if(m==9)emit+=vec3(.341,.207,.115)*(.537+.21*beat+.522*t);
 }
 if(m==2){
  body=vec3(.069,.076,.142);
  metal=.796;
  fres=.191;
 }
 if(m==3||m==10||m==16){
  body=m==16?vec3(.188,.792,.677):vec3(.038,.417,.427);
  metal=.388;
  emit=body*(.073+.297*t+.092*wave);
  fres=.326;
  if(m==10){
   float led=fract(h*17.);
   float fac=hash(vec2(floor(h*17.),0.));
   vec3 sea=mix(vec3(.032,.231,.367),vec3(.402,.894,.867),fac);
   float k=sm(.044,.068,min(led,1.-led));
   body=mix(inkblue,sea,k);
   emit=sea*k*(.147+.297*t+.399*wave+1.367*exp(-sq((h-wave)*8.26)));
  }
 }
 if(m==4||m==11){
  // Individual pieces of opalescent flashed glass, with curved hand-drawn ribs.
  float u=abs(w);
  float f=sin(PI*h);
  float thread=.585+.138*cos(h*17.+w*18.153)+.071*sin(h*49.62-w*36.);
  float bodyLuma=.577+.184*abs(dot(-v,n))+.169*noise(P.xy*.816+P.z);
  vec3 mid=mix(vec3(.796,.016,.108),vec3(1.,.586,.442),sm(.17,.756,h));
  vec3 core=mix(vec3(.103,.016,.132),vec3(.692,.034,.159),sm(.069,.431,h));
  vec3 cream=mix(vec3(.958,.467,.372),vec3(1.,.839,.795),sm(.28,.933,h));
  float ramp=h+.193*u+.113*sin(w*7.2+3.*h);
  vec3 color=mix(mix(core,mid,sm(.182,.637,ramp)),cream,sm(.529,.956,ramp));
  float lead=sm(.701,.753,u);
  float k=sm(.89,.941,u);
  vec3 rimcol=mix(vec3(.035,.232,.364),vec3(.315,.911,.853),sm(.129,.656,thread));
  color=mix(color,rimcol,lead*(1.-k));
  color=mix(color,vec3(.764,.143,.171),k*.931);
  float q=h*6.447-.934*u+sin(u*3.224)*.253;
  float vv=u*7.91-.791*h;
  vec2 pane=vec2(q,vv);
  float lobe=sm(.788,.833,u);
  float tile=fract(q*2.);
  float marks=stripe(fract(q)-.5,.0052)*sm(.39,.625,u);
  marks+=stripe(fract(vv)-.5,.0077)*sm(.594,.971,u);
  color*=.938+.126*hash(floor(pane))+.043*thread;
  color=mix(color,inkblue,clamp(marks,0.,1.)*.891);
  color+=sm(.157,.29,h)*stripe(tile-.5,.044)*lobe*vec3(.345,.137,.048);
  color+=.038*cos(h*28.+w*71.)*f;
  if(m==11){
   color=mix(vec3(.461,.013,.096),vec3(.992,.156,.144),sm(.104,.874,h));
   color+=sm(.517,.981,h)*vec3(.183,.316,.287)*(.733-.33*w*w);
   color=mix(color,vec3(.274,.019,.085),sm(.826,.987,u));
  }
  body=color;
  surface=.37;
  metal=.093;
  ambient=.564;
  fres=.237;
  float chase=exp(-sq((h-wave)*5.719));
  float reflected=.156+.109*s;
  emit=color*(reflected+chase*(.249+.183*t)+.098*t+.149*stage.y+.127*pow(max(.0,dot(-n,sun)),2.))*bodyLuma;
  emit+=vec3(.134,.126,.156)*(1.-u)*sm(.533,.996,ramp);
 }
 if(m==5||m==8){
  body=mix(vec3(.421,.009,.064),vec3(.971,.044,.073),.437+.43*abs(n.x));
  emit=vec3(.561,.043,.056)*(.459+.772*t+.187*beat);
  metal=.477;surface=1.31;fres=.249;
 }
 if(m==6||m==7||m==14){
  body=m==6?vec3(.804,.822,.863):vec3(.993,.859,.753);
  metal=.159;surface=.612;
  if(m==7)emit=vec3(.706,.386,.231)*(.341+.416*t+.218*beat);
 }

 if(m==13) {
   float v=abs(st.y);
   vec3 silk=mix(vec3(.239,.014,.044),vec3(.923,.039,.087),sm(.01,.644,h));
   float vein=sm(.86,.998,cos(v*19.+sin(h*11.)*1.3+sin(h*1.8+.171*v)*7.));
   if(accent>.64)silk=mix(vec3(.029,.076,.153),vec3(.029,.602,.604),sm(.051,.821,h));
   vec3 pattern=mix(silk,vec3(.966,.614,.283),sm(.948,.956,v)+.291*vein);
   body=pattern;
   metal=.145;surface=.521;
   emit=(.094+.713*t+.068*beat)*body;
 }
 if(m==12){
  body=mix(vec3(.951,.079,.187),vec3(1.,.754,.668),h);
  if(accent>.692)body=mix(vec3(.133,.667,.773),vec3(.801,.929,.877),h);
  emit=body*(.293+.07*h);surface=.138;metal=.019;
 }
 if(m==15){
  // Convex dark garnet cabochon, a turquoise spiral threaded under the glass.
  vec2 xy=n.xy;
  float r=length(xy);
  float a=atan(xy.y,xy.x);
  float coil=1.-sm(.097,.21,abs(sin(18.31*r-a)));
  float iris=.5+.5*sin(31.*a+71.*r+sin(a*17.));
  body=mix(vec3(.041,.006,.073),vec3(.688,.063,.122),sm(.119,.414,r));
  body=mix(body,vec3(.122,.017,.054),sm(.461,.829,r));
  body+=vec3(.199,.117,.081)*iris*sm(.273,.468,r)*sm(.881,.682,r);
  vec3 c=mix(warm,aqua,sm(.294,.087,r));
  emit=c*sm(.476,.237,r)*(.52+.82*coil+.32*beat);
  emit+=aqua*exp(-sq(r*8.1))*(1.+t);
  metal=.436;surface=1.783;fres=.39;
 }
 float val=clamp(.534+.411*n.y-.071*n.z,0.,1.);
 vec3 fill=mix(vec3(.224,.142,.357),vec3(.611,.771,.947),val);
 float cold=max(.0,dot(n,vec3(-.783,.372,-.448)));
 float red=max(.0,dot(n,vec3(.571,-.446,-.683)));
 vec3 fillKey=fill*(ambient+.184*s)+pale*(.874*l*s)+vec3(.096,.271,.313)*cold+vec3(.437,.118,.196)*red;
 vec3 matte=body*fillKey;
 float glint=(.384*pow(gloss,35.)+1.186*pow(gloss,148.))*s;
 vec3 spec=ref*body*(.692+.693*s)+body*(.041+.217*l*s)+pale*glint;
 vec3 c=mix(matte,spec,metal);
 c+=(pale*glint*.181+ref*rim*(fres+.121*metal))*surface+emit;
 c*=.72+.28*info.y;
 float haze=.015+.009*sm(18.,36.,dist);
 float airMix=1.-exp(-pow(dist*haze,1.865));
 c=mix(c,sky,airMix);
 float near=sm(.08,.197,dist);
 c=mix(sky,c,near);
 frag=vec4(c,1.);
}
