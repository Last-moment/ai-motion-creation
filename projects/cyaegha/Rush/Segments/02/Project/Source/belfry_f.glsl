
in vec3 P,N,W;
in vec4 info;
in vec2 phrase;
uniform sampler2DShadow shadow;
layout(location=0) out vec4 frag;
float visibility(float co){
 vec3 v=W*.5+.5;
 float d=maxc(abs(W));
 if(d>.997)return 1.;
 float z=v.z-(.000205+.000302*(1.-co));
 vec2 pix=1./vec2(textureSize(shadow,0));
 vec2 xoff=pix*vec2(.842,.452);
 vec2 yoff=pix*vec2(-.452,.842);
 float occ=.25*(texture(shadow,vec3(v.xy+xoff,z))+texture(shadow,vec3(v.xy-xoff,z))+texture(shadow,vec3(v.xy+yoff,z))+texture(shadow,vec3(v.xy-yoff,z)));
 return mix(occ,1.,sm(.76,.98,d));
}
float band(float a,float b,float c){return 1.-sm(.78*c,c,abs(a-b));}
vec3 env(vec3 d,float shine){
 float e=d.y+.15*sin(d.x*5.-d.z*3.)-.08*sin(11.*d.z);
 float x=d.x-.243*d.y+.27*sin(d.z*5.7+d.y);
 vec3 c=mix(vec3(.037,.064,.124),vec3(.601,.79,.843),sm(-.64,.84,e));
 c=mix(c,vec3(.05,.132,.158),band(e,.13,.267)*.81);
 c+=vec3(.76,.677,.612)*band(e,-.17,.042);
 c+=vec3(.123,.325,.41)*band(e,-.526,.098);
 c+=vec3(.658,.891,1.)*band(e,.507,.117);
 c+=vec3(1.,.862,.68)*band(e,.303,.019);
 c*=1.-band(x,-.7,.151)*.76;
 c+=vec3(.36,.062,.079)*band(x,-.334,.112);
 c*=1.-band(x,.306,.05)*.74;
 c+=vec3(.41,.63,.76)*band(x,.636,.046);
 c+=pow(max(dot(d,sunD),0.),42.)*cream*.87;
 return c;
}
void main(){
 vec3 delta=P-eye;
 float d=length(delta);
 vec3 e=delta/d;
 vec3 n=normalize(N);
 if(dot(e,n)>0.)n=-n;
 vec3 r=reflect(e,n);
 vec2 st=info.zw;
 int m=int(info.x+.25);
 float co=max(dot(n,sunD),0.);
 float sh=visibility(co);
 float dif=co*sh;
 float up=.49+.5*n.y;
 float s=max(dot(r,sunD),0.);
 float fr=pow(1.+min(0.,dot(n,e)),3.);
 float kick=.57+.43*pulse;
 vec3 ref=env(r,1.);
 vec3 albedo=vec3(.602,.774,.825);
 float metal=.13;
 vec3 emission=vec3(0.);
 float ambient=.40;
 float side=clamp(.55+.34*n.x-.176*n.z,.11,.99);
 float occ=info.y;
 if(m==76 || m==61){
  albedo=vec3(.89,.876,.843);
  metal=.04;
  ambient=.56;
  if(m==76){
   float v=sm(.014,.049,min(st.y,1.-st.y));
   albedo*=.50+.50*v;
   albedo*=1.-.17*sm(.327,.685,st.x);
   occ*=.985+.015*sin(39.*P.x+5.*P.z);
   emission=vec3(.224,.089,.051)*sm(.867,.975,st.x)*pulse;
  }
   float note=phrase.x;
   vec3 hue=mix(vec3(1.,.355,.255),vec3(.071,.623,.683),phrase.y);
   float paint=sm(.544,.166,st.x);
   float edgeGlow=sm(.094,.021,min(st.y,1.-st.y));
   albedo=mix(albedo,hue,note*(.593*paint+.347*edgeGlow+.126));
   emission+=hue*note*(.33*paint+.618*edgeGlow+.042);
 }else if(m==60 || m==0 || m==8 || m==9 || m==10 || m==28 || m==40 || m==42){
  albedo=vec3(.056,.102,.157);metal=.72;
 }else if(m==62){
  albedo=vec3(.028,.037,.062);metal=.83;
 }else if(m==63 || m==1 || m==18 || m==45){
  albedo=vec3(.858,.551,.254);metal=.775;
 }else if(m==73){
  albedo=vec3(.985,.718,.442);metal=.63;
  emission=vec3(.169,.087,.043)*kick;
 }else if(m==64){
  albedo=vec3(.043,.249,.288);metal=.68;
  float ribs=sm(.49,.47,abs(fract(st.x*24.)-.5));
  albedo+=.039*ribs;
 }else if(m==65 || m==7 || m==46 || m==6){
  albedo=vec3(.99,.083,.146);metal=.37;
  emission=vec3(.24,.051,.041)*(.58+.28*kick);
  if(m==7){albedo=mix(vec3(.582,.016,.085),vec3(1.,.513,.411),sm(.05,.963,st.x));metal=.09;}
 }else if(m==66 || m==11 || m==14 || m==49){
  albedo=vec3(.94,.818,.639);metal=.11;
  emission=vec3(1.4,1.,.84)*kick;
 }else if(m==67 || m==13){
  albedo=vec3(.162,.338,.412);metal=.42;
  float pane=floor(st.x*48.);
  float slats=sm(.001,.107,min(fract(st.x*72.),1.-fract(st.x*72.)));
  float light=hash(vec2(pane,floor(st.y*5.)));
  emission=vec3(.39,.195,.085)*sm(.42,.91,light)*slats;
 }else if(m==68 || m==4 || m==27 || m==21 || m==51){
  albedo=vec3(.753,.835,.833);
  metal=.12;
  albedo*=.90+.131*noise(P.xy*1.84-P.yz*.73);
  if(m==21)albedo*=.32;
 }else if(m==69){
  float b=abs(st.x-.5);
  float k=band(b,.372,.012)+band(b,.383,.005)+band(b,.452,.006);
  vec2 lobe=vec2(st.x-.5,(st.y-.431)*2.991);
  float flower=.253-.063*cos(5.*atan(lobe.x,lobe.y));
  k+=band(length(lobe),flower,.008)+band(length(lobe),.069,.009)+band(length(lobe),.344,.006);
  albedo=mix(vec3(.816,.027,.131),vec3(.976,.489,.313),min(1.,k));
  albedo*=.76+.15*sin(P.y*.51+st.x*4.)+.08*sin(P.y*5.+st.x*19.);
  metal=.092;
  emission=vec3(.174,.016,.024)*kick;
 }else if(m==77){
  float w=st.x*2.-1.;
  float porcelain=sm(.137,1.,st.y);
  albedo=mix(vec3(.502,.006,.106),vec3(1.,.688,.653),porcelain*.892);
  albedo+=.09*cos(54.*w+st.y*3.)*sm(.927,.31,st.y);
  albedo=mix(albedo,vec3(.969,.592,.313),sm(.941,.995,abs(w)));
  emission=vec3(.28,.069,.051)*(.71+.34*kick)*(.764+.23*st.y);
  metal=.23;
 }else if(m==70){
  albedo=vec3(.016,.318,.361);metal=.73;
 }else if(m==72){
  albedo=vec3(1.,.13,.108);metal=.35;
  emission=vec3(1.13,.113,.077)*kick;
 }else if(m==74 || m==43){
  albedo=vec3(.136,.787,.72);metal=.37;
  emission=vec3(.056,.518,.611)*kick;
 }else {metal=.81;}
 vec3 fill=mix(vec3(.148,.314,.417),vec3(.614,.823,.932),up);
 vec3 lam=albedo*(fill*(ambient+.191*side+.136*sh)+cream*(.794+.089*kick)*dif);
 float spec=(.323*pow(s,24.)+1.23*pow(s,143.))*sh;
 vec3 mcol=ref*(.64+.53*sh)*albedo+albedo*(.06+.177*dif)+cream*spec;
 vec3 c=mix(lam,mcol,metal)+cream*spec*.194;
 c+=fr*ref*(.063+.127*metal)+emission;
 c*=mix(.48,1.,occ);
 c+=vec3(.106,.198,.235)*pow(max(dot(-sunD,e),0.),4.)*.33;
 vec3 air=haze(e);
 float fog=1.-exp(-pow(d*.022,1.61));
 c=mix(c,air,fog);
 c=mix(c,c*vec3(.556,.037,.117)+vec3(.043,.008,.022),veil*.98);
 frag=vec4(c,1.);
}
