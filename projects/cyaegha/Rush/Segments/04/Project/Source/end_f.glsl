in vec3 world,N;
in vec4 info;
flat in vec3 variation;
out vec4 frag;
uniform sampler2DShadow canopy;
uniform vec4 song;
uniform vec3 key;
void main(){
 vec3 w=world;
 vec3 n=normalize(N);
 if(n.z>0.)n=-n;
 vec3 v=normalize(vec3(-.12*w.xy,-1.));
 vec3 l=normalize(key);
 float t=song.x,beam=song.y,energy=song.z;
 vec3 pale=vec3(1.,.829,.697);
 vec3 blue=vec3(.336,.834,.995);
 vec3 uv=shadowUV(w);
 float sh=.0;
 for(int j=0;j<5;j++){
  float a=2.39996*float(j);
  vec3 u=uv+vec3(cos(a),sin(a),.0)*(.00045*sqrt(float(j)));
  sh+=.2*texture(canopy,u-vec3(.0,.0,.0024));
 }
 vec3 half1=normalize(l+v);
 vec3 l2=normalize(vec3(.631,-.261,-.19));
 float rim=pow(1.-abs(dot(n,v)),2.1);
 float diff=dot(l,n);
 float r0=max(.0,diff);
 float r1=max(.0,dot(l2,n));
 float side=.712+.288*smoothstep(.17,1.,w.x);
 float b=sin(w.x*4.39+w.y*5.3-.097*t+.8*variation.z);
 vec3 r=reflect(-v,n);
 float shine=sm(.071,.0,abs(r.y+.431*r.x-.062*b));
 float gl=sm(.033,.0,abs(r.x+.64*r.z));
 float g2=sm(.19,.0,abs(dot(r,vec3(-.72,.31,.63))-.48-.017*b));
 float shineA=pow(max(.0,dot(n,half1)),53.);
 float fall=dot(w.xy,vec2(.906,.534))-beam;
 float kick=sm(.287,.0,abs(fall));
 float sp=.14+1.257*shine+.812*gl+.37*g2+.86*shineA;
 vec3 gold=mix(vec3(.226,.063,.093),vec3(.971,.604,.371),sm(.04,1.,r0));
 vec3 metal=gold*(.216+.627*r0+.294*sh)+pale*sp*(.337+.58*sh);
 metal+=blue*(r1*.579+rim*.37+gl*.731)*side;
 metal+=vec3(.322,.203,.094)*kick+vec3(.152,.031,.043)*energy;
 vec3 ink1=vec3(.013,.011,.052),ink2=vec3(.113,.141,.276);
 float ao=info.y;
 float u=info.z,y=info.w;
 int id=int(info.x+.5);
 float h=hash(vec2(floor(w.x*11.),floor(w.y*12.)));
 vec3 c=metal;
 float k=.347+.543*r0*(.331+.67*sh)+.086*r1;
 if(id==1){
  float vein=sm(.048,.0,abs(y));
  float ridges=.5+.5*cos((u-.096*abs(y))*83.1+2.61*y);
  c=mix(vec3(.021,.017,.082),vec3(.058,.268,.283),r0*(.73+.26*sh));
  c=mix(c,vec3(.144,.077,.209),.11+.153*abs(y)+.141*h);
  c+=vec3(.079,.236,.213)*(.184*ridges+.267*vein);
  c+=blue*(.11*rim+.151*shineA+.21*gl+.084*r1);
  c+=pale*.11*sm(.921,.999,abs(y))*r0;
  c*=.671+.329*sh;
 }else if(id==2){
  c=mix(ink1,ink2,r0)+.16*metal*sp+.27*blue*r1*side+vec3(.071,.008,.028)*rim;
 }else if(id==3){
  float dye=clamp(.47+.185*sin(w.x*13.+w.y*9.+w.z*1.922+variation.z)+.723*variation.y,.0,1.);
  vec3 tip=mix(vec3(.891,.231,.328),vec3(1.069,.827,.812),dye);
  vec3 center=mix(vec3(.272,.026,.163),vec3(.861,.247,.318),dye*.817);
  float f=sm(.027,.822,u+.057*cos(y*4.927)+.09*abs(y));
  float veins=.5+.5*cos(24.331*y+.219*u*sin(u*11.)+3.*u-2.11);
  float silk=.5+.5*cos(129.*y+4.*sin(u*5.32));
  vec3 r2=mix(center,tip,f);
  float translucence=pow(.5+.5*dot(-l,n),2.);
  c=r2*(.728+.259*r0+.389*translucence)*(.792+.208*sh);
  c=mix(c,c*vec3(.713,.498,.581),.244*(1.-veins)*(1.18-u));
  c+=pale*(.106*shineA+.032*silk*f+.121*sm(.871,1.,u)+.158*rim);
  c+=blue*(.097*r1+.114*rim)*side;
  c+=tip*.046*sm(.042,.0,abs(y));
  c+=pale*.149*sm(.908,.984,abs(y))*sh;
  c+=pale*.129*kick*(.61+f);
  c=mix(c,vec3(.318,.079,.202),.472*sm(.936,1.0,abs(y))+.547*sm(.974,.997,u));
 }else if(id==4){
  c=mix(ink1,vec3(.619,.164,.217),k)+.231*metal*rim;
 }else if(id==5){
  c=mix(vec3(.559,.161,.186),vec3(1.42,1.18,.645),k)+pale*.78*shineA;
 }else if(id==6||id==7){
  vec3 enamel=id==6?vec3(.878,.087,.167):vec3(.119,.824,.767);
  c=mix(ink1,enamel,pow(max(.0,r0*.913+.073*r1),1.62));
  c+=enamel*.281*rim+metal*(.26+.142*gl)+pale*(.51*shineA+.313*shine+.287*g2);
 }else if(id==8){
  c=mix(ink1,vec3(.539,.211,.213),k)+.227*metal*rim;
 }else if(id==9){
  c=mix(ink1,vec3(.284,.71,.729),.162+.322*sp+.24*r1)+.179*metal;
 }
 float occl=1.-.714*sm(.713,.487,max(abs(w.x),abs(w.y)));
 occl*=.841+.201*sm(1.37,.49,length(world.xy));
 c*=mix(.761,1.,ao)*mix(occl,1.,sm(.012,-.152,w.z));
 c*=.846+.154*sh+.106*energy;
 c+=vec3(.012,.027,.072)*sm(.186,.917,-w.y-.299*w.x);
 c=c*song.w;
 frag=vec4(c,1.);
}