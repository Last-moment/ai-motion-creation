in vec3 P,N,Q,S;
in vec4 info;
in vec3 seed;
uniform sampler2DShadow shadow;
layout(location=0) out vec4 frag;
layout(location=1) out vec4 faceNormal;
float vis(vec3 s,float nl){
 float dist=maxc(abs(s));
 if(dist>.993)return 1.;
 vec2 uv=s.xy*.5+.5;
 float z=s.z*.5+.5-.000119-.000258*(1.-nl);
 vec2 pix=1.148/vec2(textureSize(shadow,0));
 vec2 x=pix*vec2(.871,-.489),y=pix*vec2(.489,.871);
 float shade=texture(shadow,vec3(uv+x,z))+texture(shadow,vec3(uv-x,z))+texture(shadow,vec3(uv+y,z))+texture(shadow,vec3(uv-y,z));
 return mix(shade*.25,1.,sm(.817,.987,dist));
}
float edge(float a,float w) {return sm(w+max(fwidth(a)*.783,.0001),w,abs(a));}
float glimmer(vec3 d){
 return .193+.417*sm(-.578,.717,d.y)+sm(.082,.003,abs(d.y-.074*sin(d.x*8.61+d.z*.618)-.671))+.461*sm(.167,.047,abs(d.x+.414-.428*d.z));
}
void main(){
 vec3 d=P-eye;
 float dist=length(d);
 d/=max(.000001,dist);
 int m=int(info.x+.37);
 vec3 n=normalize(N);
 if(dot(d,n)>.0)n=-n;
 float nl=max(0.,dot(n,solar));
 float lightV=vis(S,nl);
 float hemi=clamp(.534+.493*n.y+.056*n.x,0.,1.);
 vec3 r=reflect(d,n);
 float spec=power(dot(r,solar),68.);
 float grazing=power(1.+dot(d,n),3.3);
 float shadowing=info.y;
 float u=info.z,v=info.w;
 float id=seed.x;
 float k=notes.x,b=notes.y;
 vec3 pigment=.828*snow;
 float metal=.041;
 float coat=.127;
 vec3 emission=vec3(.0);
 float ambient=.981;
 if(m==17){
  float gleam=sin(now*.146+id*614.123);
  vec3 motes=mix(vec3(1.,.497,.157),vec3(1.,.962,.823),id)*(.94+2.139*gleam*gleam);
  motes=mix(motes,skyColor(d),sm(8.72,29.61,dist));
  if(dist<.148)discard;
  frag=vec4(mix(motes,skyColor(d),notes.w),(view*(P-eye)).z);
  faceNormal=vec4(0.);
  return;
 }
 if(m<=9||m==19){
  // Veining and section-specific polish are evaluated in the unrestored stone,
  // so the pattern follows each moving piece instead of swimming in screen space.
  vec2 st=Q.xz+Q.y*vec2(.71,.643)+id*2.1;
  float grains=noise(st*31.412);
  float deposit=noise(st*8.316+grains*.313);
  float tint=noise(st*1.205);
  float chert=noise(st*.543+grains*.141);
  float melt=sm(.078,.009,abs(.398-noise(st*1.711+chert*.671+.039*grains)));
  vec3 stone=mix(vec3(.831,.849,.889),vec3(.959,.927,.846),.641*chert+.372*tint);
  stone*=.864+.087*grains+.087*deposit+.073*id;
  stone-=vec3(.167,.162,.129)*sm(.113,.028,grains)*sm(.443,.213,deposit);
  if(dist<15.&&m!=3&&m!=5){
   // Fine calcite deposits are pinned to the block before its detachment.
   vec2 at=st*vec2(.764,2.171);
   float cloudy=noise(at*2.184+.115*grains);
   float vein=sm(.016,.001,abs(noise(at+cloudy*.287)-.481));
   float nicks=sm(.159,.071,noise(st*59.+.773*deposit))*sm(.411,.142,deposit);
   stone-=sm(15.,2.193,dist)*(vec3(.057,.073,.079)*vein+.164*nicks);
  }
  stone+=vec3(.138,.067,.012)*sm(.614,.931,chert+.213*tint-.163*id);
  stone-=vec3(.176,.143,.103)*melt*sm(.271,.713,tint);
  pigment=stone;
  if(m==2)pigment*=vec3(.893,.897,.944);
  if(m==19)pigment=mix(stone,vec3(.943,.943,.971),.718);
  if(m==3||m==5){
   pigment=m==3?vec3(.878,.542,.204):vec3(.636,.351,.127);
   metal=.817;coat=.88;
   emission=pigment*(.054+.133*b+.045*seed.y);
  }
  if(m==4){
   pigment=mix(vec3(.022,.086,.179),vec3(.052,.418,.454),.153+chert*.833);
   metal=.439;coat=.931;
   emission=vec3(.049,.242,.267)*(.178+.159*k+.231*b+.94*sm(2.614,.531,dist));
  }
  if(m==8){
   pigment=vec3(.079,.078,.164)*(.733+.421*tint);
   metal=.391;coat=.414;
  }
  if(m==6){
   pigment=mix(stone,vec3(.419,.691,.724),.611);
   coat=.621;metal=.171;
  }
  if(m==7&&abs(n.y)>.49){
   // Long ochre fillets and water-green serpentine in polished marble.
   // The main path is kept pale for a readable floor during the low pass.
   vec2 tile=Q.xz;
   float x=abs(tile.x);
   float y=tile.y;
   float border=x-2.571;
   float p=border;
   float t=y*1.569+.15*sign(tile.x);
   float r=.202*sin(t);
   float vine=abs(p)-abs(r);
   float inlay=sm(.298,.291,abs(p));
   float w0=edge(abs(p)-.352,.011);
   float w1=edge(abs(p)-.296,.022);
   float curved=edge(vine,.009)+edge(abs(abs(p)-abs(.248*sin(t*.5)))-.028,.004);
   float tile_joint=edge(abs(p)-.44,.012);
   float leaf=sm(.931,1.,cos(t*2.+PI))*sm(.111,.036,abs(p));
   float gold=clamp(w0+w1+leaf+curved*inlay,.0,1.);
   float band=sm(.349,.337,abs(p))*sm(.271,.273,abs(p));
   float f0=sm(.303,.259,abs(p))*sm(.0,.077,vine);
   vec3 lapis=mix(vec3(.074,.272,.343),vec3(.147,.513,.572),tint);
   pigment=mix(stone,lapis,.863*inlay-.226*f0);
   pigment=mix(pigment,vec3(.151,.138,.192),.786*band+.641*tile_joint);
   // Inset central diamond tiles in thin strips of tawny, translucent chalcedony.
   float seam=abs(abs(fract((y+x)*.52)-.5)-abs(fract((y-x)*.52)-.5));
   float diamonds=sm(.592,.571,x);
   float line=sm(.009,.001,seam)*diamonds+edge(x-.595,.006)+edge(x-.618,.004);
   float dark=.092*diamonds*sm(.0,.34,seam)+.019*(1.-diamonds);
   pigment*=1.-dark;
   pigment=mix(pigment,vec3(.277,.324,.361),.301*clamp(line,.0,1.));
   pigment=mix(pigment,vec3(.969,.602,.256),gold);
   metal=.041+.371*inlay+.279*gold;coat=.619+.246*gold;
   emission=gold*vec3(.069,.056,.031)*(.451+.466*k);
  }
 }else if(m==10){
  float petal=sm(.061,.971,u+.119*v);
  vec3 base=mix(vec3(.714,.029,.088),vec3(1.,.639,.558),sm(.041,.699,id));
  vec3 edgeTint=mix(vec3(.979,.326,.429),vec3(1.,.968,.901),sm(.202,.717,id));
  pigment=mix(base,edgeTint,petal);
  pigment*=.982+.013*cos(125.8*v+3.731*u+sin(12.*u));
  pigment=mix(pigment,vec3(.69,.116,.182),sm(.319,.041,u)*.771);
  pigment-=vec3(.065,.086,.093)*sm(.949,.997,max(abs(v),u));
  float vein=edge(fract(v*18.69+u*.713)-.5,.085);
  pigment+=vec3(.087,.061,.053)*vein*sm(.741,.221,u);
  float between=power(max(.0,dot(-n,solar)),1.41);
  emission=(.211+.297*between*lightV)*pigment;
  shadowing*=.671+.339*sm(.201,.84,u);
 }else if(m==11){
  pigment=mix(vec3(.798,.029,.138),vec3(1.,.39,.311),u);
  if(id>.764)pigment=mix(vec3(.929,.585,.609),vec3(1.,.935,.798),u);
  emission=vec3(.269,.073,.092)*(.743+.381*b);
  coat=.376;
 }else if(m==12){
  pigment=vec3(1.,.693,.411);
  emission=pigment*.413;
  coat=.573;
 }else if(m==13){
  pigment=vec3(.247,.058,.122);
 }else if(m==14){
  pigment=mix(vec3(.023,.062,.107),vec3(.071,.311,.284),.279+.611*u+.111*v);
  pigment+=vec3(.049,.074,.084)*sm(.971,.995,cos(v*24.7+u*17.66));
  coat=.389;
 }else if(m==15){
  float across=abs(v);
  float sewn=edge(across-.852,.014)+edge(across-.765,.008)+edge(across-.953,.021);
  float pattern=.791+.076*cos(v*12.71+3.316*u)+.103*sin(Q.y*.728+v*7.313);
  pigment=vec3(.851,.032,.117)*pattern;
  // Each silk initially shares the same embroidered plant mark as the parapet.
  vec2 q=vec2(v,(u-.311)*6.714);
  float a=atan(q.y,q.x);
  float y=length(q);
  float rose=edge(y-.361-.093*sin(5.*a),.014)+edge(y-.184,.013)+edge(y-.529,.007);
  float stems=sm(.016,.002,abs(length(vec2((abs(v)-.492)*1.427,(u-.567)*3.491))-.217))*sm(.631,.477,u);
  float tail=sm(.016,.002,abs(abs(v)*.141-.922+u))+edge(u-.771-.021*sin(9.*v),.003);
  float t=clamp(sewn+rose+.618*stems+.916*tail,0.,1.);
  pigment=mix(pigment,vec3(1.,.624,.294),t);
  emission=pigment*(.172+.122*nl+.052*k);
  metal=.061+.297*t;coat=.266;
 }
 vec3 sky=mix(vec3(.343,.293,.554),vec3(.744,.806,1.031),hemi);
 sky+=vec3(.096,.034,.079)*sm(.591,.021,n.y);
 float ao=clamp(shadowing,.344,1.);
 vec3 dark=sky*(.729+.151*ambient)*(.751+.231*lightV);
 vec3 direct=vec3(1.024,.891,.696)*(.831*nl*lightV);
 vec3 diff=pigment*(dark+direct)*ao;
 vec3 ref=(mix(vec3(.283,.226,.487),vec3(.791,.919,1.),sm(-.529,.673,r.y))*glimmer(r));
 float sharp=power(dot(r,solar),177.);
 vec3 c=mix(diff,(.097+direct*.617+ref)*pigment,metal);
 c+=vec3(1.,.891,.737)*(.263*spec+1.831*sharp)*lightV*coat;
 c+=ref*grazing*(.067+.141*metal)*coat+emission;
 // Pale light from the newly exposed horizon touches the inner gate leaves.
 if(Q.z>127.&&Q.z<137.&&m!=11){
  float glow=sm(223.,246.,now)*sm(265.,252.,now)*sm(9.77,1.197,abs(P.x));
  c+=pigment*glow*(.541+.499*abs(n.x))*vec3(1.,.822,.761);
 }
 float fog=1.-exp(-pow(dist*(.0139+.034*notes.w),1.581));
 vec3 skyCol=skyColor(d);
 c=mix(c,skyCol,fog);
 c=mix(c,vec3(.936,.952,.981),notes.w*.95);
 frag=vec4(c,(view*(P-eye)).z);
 faceNormal=vec4(view*n,1.);
}