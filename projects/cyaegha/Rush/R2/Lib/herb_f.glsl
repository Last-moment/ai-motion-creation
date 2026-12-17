in vec3 pos,N,trace;
in vec4 info;
in float dist;
flat in vec3 dye;
out vec4 frag;
uniform sampler2DShadow caster;
uniform sampler2D cameo,figure,flora,frame7,bud,sig,stem,spine;
float shadow(float nl){
 float f=max(abs(trace.x),abs(trace.y));
 if(f>=.998)return 1.;
 vec3 p=trace*.5+.5;
 vec3 z=p-vec3(.0,.0,.00013+.00086*(1.-abs(nl)));
 float value=.0;
 for(int i=0;i<6;i++){
   float a=2.39996*float(i);
   vec2 d=vec2(cos(a),sin(a))*sqrt(float(i));
   value+=.16667*texture(caster,z+vec3(d*.00057,.0));
 }
 return mix(value,1.,sm(.85,.996,f));
}
float band(float u,float w){
 float a=max(.00012,.467*fwidth(u));
 return sm(w+a,w-a,abs(u))*min(1.,w/a);
}
vec3 botan(vec2 st,vec3 c,vec3 black,vec3 fill,vec3 gold,float z){
 vec4 print0=texture(stem,st);
 float valid=sm(.502,.488,max(abs(st.x-.5),abs(st.y-.5)))*z;
 c=mix(c,black,print0.b*valid);
 c=mix(c,fill,print0.g*valid);
 c=mix(c,gold,print0.r*valid);
 return c;
}
vec3 press(vec2 uv,int id,vec3 foil,float shine,vec3 n){
 vec2 p=uv-.5;
 float cut=max(abs(p.x),abs(p.y));
 vec3 dark=vec3(.016,.031,.096);
 vec3 red=vec3(.671,.046,.158);
 vec3 pale=vec3(.94,.806,.638);
 vec3 aqua=vec3(.172,.764,.707);
 float seed=fract(dye.x*7.136+.19);
 vec3 base=seed>.712?mix(soil,vec3(.086,.183,.245),.61):seed>.251?mix(paper,pearl,.416):red;
 float w=sm(.04,.833,seed);
 vec3 ink0=seed>.712?aqua:dark;
 vec3 tincture=seed>.712?red:seed>.241?vec3(.703,.093,.173):pearl;
 float fabric=.5+.5*cos(uv.x*1242.+.176*sin(uv.y*174.));
 vec3 c=base*(.921+.045*fabric+.041*noise(391.*uv));
 float h=texture(sig,uv).r;
 c=mix(c,foil,h*.33);
 if(id==9||id==10){
  vec4 frame=texture(frame7,uv);
  vec3 foil2=foil;
  bool jadePrint=(id==10);
  bool first=dye.x<3.48;
  vec3 vermilion=first?vec3(.178,.498,.536):red;
  vec3 under=jadePrint?mix(vec3(1.02,.87,.693),vec3(.991,.842,.646),.61*shine):vermilion;
  if(!first&&jadePrint)under=vec3(.074,.262,.318);
  c=under*(.973+.019*fabric);
  c=mix(c,foil2,h*.273);
  vec2 q=p*vec2(.718,1.);
  vec2 st=first?vec2(.593,.366)+R(-.268)*(q+vec2(.035,-.023))*.686:
      vec2(.37,.222)+(q+vec2(.04,-.027))*.559;
  vec4 raw=first?texture(cameo,st):texture(figure,st);
  float al=raw.a*sm(.501,.498,max(abs(st.x-.5),abs(st.y-.5)));
  vec3 src=raw.rgb/max(.001,raw.a);
  float L=dot(src,vec3(.248,.656,.096));
  float lines=.5+.5*cos((p.x-p.y*.79)*1533.);
  vec3 print1=mix(vec3(.027,.017,.068),first?vec3(.92,.959,.904):vec3(.653,.924,.894),sm(.102,.956,L));
  print1=mix(print1,src,first?.388:.305)+.024*lines*sm(.01,.137,L);
  c=mix(c,print1,al*sm(.453,.433,cut));
  c=botan(vec2(-p.x,p.y)*1.61+vec2(.388,.03),c,stripe,tincture,foil,.96);
  c=botan(-p*2.04+vec2(.141,-.14),c,dark,tincture,foil,.816);
  c=mix(c,dark,frame.b);
  c=mix(c,first?red:jade,frame.g);
  c=mix(c,foil2,frame.r);
  c=mix(c,under*.56,sm(.491,.501,cut)*.55);
 }else{
  vec4 b=texture(bud,(uv-.5)*1.86+.5);
  float motif=fract(dye.x*.479);
  if(motif<.63){
    vec2 s=p*vec2(.714,1.);
    vec2 x=R(dye.x+.5)*s;
    float portrait=texture(spine,x*vec2(.76,-.76)+.5).r;
    float stroke=texture(sig,x*1.13+.5).r;
    float r=length(s);
    float loop=band(r-.212,.0021)+band(r-.198,.0016);
    vec2 j=R(PI*.247)*x;
    float star=band(abs(j.x)+abs(j.y)-.137,.0016)+band(r-.049,.0038);
    vec3 fill=motif<.26?mix(paper,vec3(.929,.673,.479),.33):mix(stripe,vec3(.151,.332,.374),.463);
    c=mix(fill,ink0,portrait*.249);
    c=mix(c,foil,clamp(stroke*.946+loop+star,.0,1.));
    c=mix(c,red,b.g*sm(.144,.107,r));
    c=mix(c,foil,band(cut-.46,.003)+band(cut-.471,.001));
    c=botan(vec2(.0,.34)+R(.392)*(s*1.884+.5),c,dark,red,foil,.97);
    return c;
  }
  float field=sm(.286,.248,cut);
  c=mix(c,ink0,b.b*field);
  c=mix(c,tincture,b.g*field);
  c=mix(c,foil,b.r*field);
  c=botan(R(1.142*dye.x)*(p+vec2(.0,.411))+vec2(.56,.43),c,ink0,tincture,foil,.867);
  c=botan((vec2(.484,.121)-p)*1.74+.22,c,ink0,tincture,foil,.828);
  float emblem=abs(length(p*vec2(.72,1.))-.218);
  float lines=band(emblem,.0021)+band(emblem-.012,.00082)+band(cut-.472,.0021)+band(cut-.456,.0011);
  c=mix(c,foil,clamp(lines,.0,1.));
  c+=.047*h*paper;
 }
 return c;
}
void main(){
 int id=int(info.x+.5);
 vec3 v=normalize(eye-pos);
 vec3 n=N/max(.00001,length(N));
 if(dot(n,v)<0.)n=-n;
 float facing=clamp(abs(dot(n,v)),.0,1.);
 float edge=pow(1.-facing,3.);
 float nl=dot(n,sun);
 float lit=sm(-.86,.987,nl);
 float sh=shadow(nl);
 vec3 H=(sun+v)/max(length(sun+v),.001);
 float glint=pow(max(.0,dot(n,H)),48.);
 float frost=pow(max(.0,dot(n,H)),5.);
 float back=pow(max(.0,dot(-v,sun)),3.);
 float transmit=sm(-.136,-.84,nl);
 vec3 skyLight=vec3(.503,.569,.831);
 vec3 light=vec3(1.046,.751,.524);
 vec3 c=soil;
 float u=info.z,y=info.w;
 vec3 r=reflect(-v,n);
 float shine=sm(.166,.0,abs(.37*r.z+.6*r.x+r.y+.047*sin(F*.02)));
 float thin=sm(.056,.0,abs(r.y-r.x*.5-.28));
 float mat=lit*(.339+.661*sh);
 vec3 foil=mix(vec3(.387,.084,.102),vec3(.976,.584,.309),.18+.48*mat+.235*frost);
 foil+=pearl*(.76*glint+.629*shine+.361*thin)*(.318+.682*sh)+.168*edge*jade;
 if(id==0||id==16){
  float ridges=.5+.5*sin(64.*y+.42*cos(10.*u)+u*3.);
  c=mix(vec3(.045,.017,.076),vec3(.296,.109,.152),.11+.61*mat+.126*ridges);
  c+=skyLight*.228*edge+foil*(.056*shine+.15*thin+.082*frost+.14*glint);
 }else if(id==1){
  float vein=sm(.058,.0,abs(y));
  float gro=.5+.5*sin((u-.087*abs(y))*62.41);
  float stria=sm(.924,.994,gro);
  vec3 tint=mix(vec3(.058,.094,.202),vec3(.117,.427,.386),.287+.219*sin(pos.z+pos.x)+.32*mat);
  c=mix(stripe,tint,.44+.47*mat+.111*gro);
  c+=jade*(.08*stria+.087*vein+.16*edge+.21*glint+.067*frost)*(.33+.67*sh);
  c+=light*(.23*transmit+.18*sm(.914,.991,abs(y))+.11*glint)*sh;
 }else if(id==2||id==7){
  float tint=clamp(.553+.217*sin(dye.x*1.712+pos.x*1.13+pos.y+.244*pos.z)+dye.y,.0,1.);
  vec3 root=mix(vec3(.28,.018,.087),vec3(.609,.062,.162),tint);
  vec3 rim=mix(vec3(.858,.086,.188),vec3(1.09,.891,.851),tint);
  float veins=.5+.5*cos(19.498*y+.54*u);
  float fil=.5+.5*cos(101.*y+u*sin(24.*y+u));
  float grad=sm(-.033,.872,u+.072*cos(y*4.92)+.044*veins-.092*y*y);
  vec3 ink=mix(root,rim,grad);
  ink+=vec3(.116,.123,.067)*sm(.178,.106,abs(y))*.58;
  ink+=.046*paper*fil*grad;
  float pink=.063+sm(.0,.8,transmit)*.414;
  float path=.574+.412*lit+pink;
  c=ink*path*(.683+.317*sh);
  c+=light*((.123+.24*back)*transmit+.102*glint+.061*edge+.052*frost)*sh;
  c+=edge*.124*pearl;
  c+=vec3(.15,.097,.046)*veins*(1.-grad)*.48;
  c+=.161*pearl*sm(.934,.992,abs(y))*(.3+.7*sh);
  c+=.072*pearl*exp(-sq((u-.72)*4.))*sm(.0,.179,abs(y));
  c=mix(c,vec3(.419,.093,.193),.469*sm(.969,.999,u)+.277*sm(.942,1.,abs(y)));
 }else if(id==3||id==6||id==14){
  c=foil;
  if(id==3)c+=.381*light+.332*glint;
  if(id==14)c=mix(.8*jade,foil,.61)+pearl*(.529+.214*beat.x);
 }else if(id==4||id==5){
  c=id==4?vec3(.164,.031,.092):mix(lacquer,paper,lit*.836);
  c+=.381*glint*paper;
 }else if(id==8||id==9||id==10||id==17||id==18){
  c=press(info.zw,id,foil,shine,n);
  float ground=sm(.0,.16,abs(nl));
  float bright=.892+.171*lit+.126*transmit;
  c*=bright*(.67+.33*sh)*(.86+.14*ground);
  c+=vec3(.042,.044,.061)*frost+paper*(.14*edge+.064*shine)*sh;
 }else if(id==11||id==13||id==15){
  float line=band(abs(y)-.789,.027)+band(abs(y)-.941,.013)+band(y,.023)*.14;
  vec3 crimson=mix(vec3(.259,.017,.042),vec3(.889,.072,.17),.173+.76*mat);
  c=id==13?mix(jade,pearl,.481)*(.61+.625*mat):id==11?crimson:mix(vec3(.486,.369,.512),paper,.478+.41*lit);
  c+=.37*paper*shine+.093*pearl*thin+.211*edge*jade;
  c+=.143*paper*transmit;
  c=mix(c,foil,clamp(line,.0,.896));
 }else c=foil;
 c*=mix(.621,1.,info.y);
 c+=vec3(.27,.131,.168)*sm(-.8,-2.4,pos.y)*.394;
 float fog=sm(1.1,31.,dist);
 vec3 skyColor=mist(-v,dist);
 c=mix(c,skyColor,.784*fog+.136*sm(1.,22.,dist));
 c=mix(c,air(-v),sm(22.,42.,dist));
 c+=paper*back*.181*sm(1.,17.,dist);
 c+=.032*light*beat.x*sh;
 if(any(isnan(c))||any(isinf(c)))c=vec3(.288,.102,.204);
 frag=vec4(clamp(c,vec3(.0),vec3(3.)),1.);
}