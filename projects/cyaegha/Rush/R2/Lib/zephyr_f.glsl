in vec3 pos,N,trace;
in vec4 info;
in float dist;
flat in vec3 dye;
out vec4 frag;
uniform sampler2DShadow caster;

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

float peak(float x,float a){return pow(max(0.,x),a);}
void main(){
 vec3 v=normalize(eye-pos);
 vec3 n=N/max(.00000000001,length(N));
 if(dot(n,v)<.0)n=-n;
 float nl=dot(n,sun);
 float l=sm(-.541,.951,nl);
 vec3 h=normalize(v+sun);
 vec3 reflection=reflect(-v,n);
 float fresnel=peak(1.-dot(n,v),3.);
 vec2 q=info.zw;
 int id=int(info.x+.5);
 float lit=shadow(nl);
 float side=.5+.5*n.y;
 vec3 ambient=mix(vec3(.327,.35,.536),vec3(.794,.851,1.093),side);
 vec3 beam=vec3(.98,.797,.569)*lit*(.641*l+.167*side);
 vec3 specular=vec3(1.3,1.087,.84)*peak(dot(n,h),61.)*lit;
 vec3 c=vec3(.0);
 vec3 ruby=vec3(.74,.023,.109);
 vec3 blue=vec3(.016,.133,.259);
 vec3 opal=vec3(.191,.881,.82);
 vec3 skyLight=air(reflection);
 vec3 au=mix(vec3(.224,.096,.093),vec3(.971,.698,.419),.438+side*.353);
 au*=.368+.604*skyLight;
 au+=vec3(.328,.199,.141)*(peak(dot(n,h),7.)+.457*fresnel);
 au+=2.51*specular;
 vec3 cream=vec3(.951,.934,.913);
 float weft=.534*noise(9.31*pos.xy+2.*pos.z)+.281*noise(pos.yz*27.1)+.185*noise(pos.zx*83.);
 if(id<7){
   vec3 st=mix(cream,vec3(.762,.663,.723),sm(.38,.743,weft));
   st*=.932+.119*weft;
   if(id==1)st=mix(blue,opal,.391*weft);
   if(id==4)st=mix(cream,vec3(.696,.633,.781),.566+.314*cos(q.x*12.31));
   if(id==2)st=mix(vec3(.797,.782,.926),vec3(.866,.729,.646),weft);
   c=st*(.84*ambient+beam)+specular*.149+skyLight*.107*fresnel;
   if(id==3)c=au;
   if(id==5||id==6){
     c=mix(id==5?ruby:blue,id==5?vec3(1.,.284,.41):opal,side*side);
     c+=fresnel*skyLight*.431+.921*specular;
   }
 }else if(id==8){
   float t=q.x;float w=abs(q.y);
   float turn=t*19.81+.311*dye.x;
   float key=fract(turn);
   float diamond=abs(2.*key-1.)*.294;
   float line=band(w-.731,.013)+band(w-.921,.024)+band(w-.576,.004);
   float cut=band(w-.921+diamond,.021)+band(w-.612-diamond,.018);
   vec3 f=mix(vec3(.033,.043,.113),vec3(.204,.231,.31),w*.498+.472*side);
   f=mix(f,vec3(.044,.538,.514),.53*sm(.768,.939,w));
   f=mix(f,opal,min(1.,line+cut*.814));
   if(dye.z>.172&&dye.z<.36)f=mix(ruby,vec3(.979,.341,.331),clamp(w*w*.916+cut,0.,1.));
   if(dye.z>.36&&dye.z<.47)f=mix(cream,vec3(.926,.459,.373),w*w);
   c=f*(ambient*.91+beam*.71+skyLight*.167)+skyLight*fresnel*.253+specular*.39;
   c=mix(c,au,sm(.982,.997,w));
   if(dye.z>.9)c=au+vec3(.119,.144,.171);
   c+=pow(max(0.,dot(v,normalize(sun-1.31*n))),9.)*opal*.243;
 }else if(id==7){
   vec3 p=dye.x>.712?vec3(.98,.796,.731):mix(vec3(.619,.036,.161),vec3(1.,.478,.46),q.x);
   c=p*(.997*ambient+.761*beam)+skyLight*(.311*fresnel+.062)+specular*.137;
 }else{
   float t=q.x;
   float edge=abs(q.y-.175+t*.23);
   float hero=dye.z;
   vec3 tip=hero>.93?ruby:hero>.6?mix(ruby,cream,.37):hero>.277?blue:vec3(.271,.639,.797);
   vec3 f=cream;
   if(id==20||id==21)f=hero>.93?mix(cream,opal,.271):cream;
   if(id==12||id==22)f=hero>.93?vec3(.026,.16,.249):tip;
   if(id==11||id==23)f=hero>.93?ruby:blue;
   if(id==10)f=mix(blue,opal,.622);
   if(id==13)f=cream;
   float edge1=abs(t+.534*q.y-.636);
   if(id>=20){
    float d=sm(.47,.616,t+.436*q.y);
    f=mix(f,tip,d);
    f=mix(f,blue,sm(.664,.671,t+.534*q.y));
    f=mix(f,opal,band(edge1-.062,.013));
    f=mix(f,au,min(1.,band(edge1-.024,.006)+band(edge1-.112,.003)));
    float freq=mod(10.3*t+.2,1.);
    float tick=abs(2.*freq-1.);
    f=mix(f,opal,.8*band((q.y+.437*t)*.96-tick*.174-.037,.007));
    f*=.865+.121*weft;
   }
   c=f*(.884*ambient+.691*beam+vec3(.094,.062,.111));
   c+=skyLight*(fresnel*.217+.057)+specular*.218;
   if(id==24)c=au*1.31;
 }
 c*=info.y;
 float fog=(1.-exp(-sq(dist*.043)));
 vec3 haze=mix(vec3(.908,.754,.797),vec3(.629,.716,.917),sm(-.38,.363,-v.y));
 haze=mix(haze,air(-v),.274+fog*.54);
 c=mix(c,haze,fog*.984);
 float solar=peak(dot(-v,sun),18.);
 c+=vec3(.237,.163,.132)*solar*(.53+.132*beat.x);
 c+=vec3(.069,.049,.053)*fresnel;
 c*=sm(.054,.23,dist)*.159+.841;
 if(any(isnan(c)))c=haze;
 frag=vec4(c,1.);
}