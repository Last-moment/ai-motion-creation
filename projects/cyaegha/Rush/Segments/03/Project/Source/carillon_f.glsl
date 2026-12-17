in vec3 xyz,V,N,Q;
in vec4 part;
flat in vec3 charge;
uniform sampler2DShadow caster;
uniform sampler2D glass,face,carving,edging;
out vec4 frag;
float visibility(float co){
 vec3 v=Q*.5+.5;
 float d=maxc(abs(Q));
 if(d>.999)return 1.;
 float z=v.z-(.000137+.000252*(1.-co));
 vec2 texel=vec2(1.)/textureSize(caster,0);
 vec2 dx=texel*vec2(.822,.339);
 vec2 dy=texel*vec2(-.339,.822);
 float a=.25*(texture(caster,vec3(v.xy+dx,z))+texture(caster,vec3(v.xy-dx,z))+texture(caster,vec3(v.xy+dy,z))+texture(caster,vec3(v.xy-dy,z)));
 return mix(a,1.,sm(.86,.995,d));
}
float ruled(float d,float size){
 float w=max(.0001,.625*fwidth(d));
 return 1.-sm(size-w,size+w,abs(d));
}
vec3 specular(vec3 d,float blur){
 // Angular bands in the gallery illuminate the machined surfaces.
 float y=d.y+.119*d.x+.066*sin(5.8*d.z);
 float x=d.x-.22*d.z+.34*d.y;
 float p=d.z+.173*d.x-.114*d.y;
 vec2 uvH=vec2(.5+atan(d.x,d.z)/TAU,.5-d.y*.443);
 vec3 hall=textureLod(glass,uvH,2.687+blur*2.38).rgb;
 float b=sm(-.65,.71,y);
 vec3 c=hall*vec3(.433,.357,.395)+mix(vec3(.084,.057,.099),vec3(.319,.411,.453),b);
 c*=1.-.78*band(y,.193,.211);
 c+=pale*(1.473*band(y,.636,.203)+.484*band(y,.881,.037))*sm(-.88,-.069,x);
 c+=vec3(.87,.317,.238)*(.914*band(p,-.239,.137)+.338*band(p,-.409,.034))*sm(.26,-.07,x);
 c+=vec3(.281,.931,1.)*(.918*band(x,-.496,.116)+.58*band(x,-.337,.043)+.35*band(y,-.761,.071));
 c+=vec3(1.,.807,.523)*(.796*band(y,-.205,.038)+1.47*band(y,-.311,.023))*sm(-.846,-.102,p);
 c*=1.-.557*band(p,.491,.069);
 c+=pale*pow(max(dot(d,sourceDir),0.),55.)*1.573;
 return c;
}
vec3 brass(vec2 p){
 float x=.5+.5*sin(p.x*16.+p.y*67.);
 return mix(vec3(.641,.341,.188),vec3(.886,.633,.382),.174+.237*x);
}
vec3 brocade(vec2 s){
 vec2 p=s*vec2(1.291,1.37);
 float alt=mod(floor(p.y),2.);
 vec2 q=fract(p+vec2(.5*alt,.0))-.5;
 float r=length(q);
 float a=atan(q.x,q.y);
 float f=.279+.101*cos(5.*a+.113);
 float b=ruled(r-f,.0041)+ruled(r-f+.039,.0015);
 b+=ruled(q.x+.29*sin(q.y*5.+.288),.007)*sm(.21,.44,r);
 b+=ruled(length(q*vec2(1.33,.88))-.114,.006);
 float k=.5+.5*sin(18.6*s.x+3.6*sin(s.y*4.9));
 float grain=noise(s*14.37)+.5*noise(s*39.771);
 vec3 c=mix(vec3(.036,.018,.055),vec3(.279,.025,.064),.35+.268*k+.241*grain);
 return c+vec3(.45,.319,.127)*min(1.,b)*.58;
}
float stipple(vec2 p,float level){
 vec2 z=R(.654)*p*155.;
 float w=clamp(.56*length(fwidth(z)),.06,.316);
 float d=length(fract(z)-.5);
 float halfink=sm(w,-w,d-.644*sqrt(level));
 float spot=mix(level,halfink,.79*sm(.008,.301,level)*sm(1.,.69,level));
 return mix(spot,sq(level)*(.82+.332*(.5+.5*sin(dot(p,vec2(.76,1.23))*1611.))),.177);
}
vec3 portrait(){
 // The engraving is physically inlaid in the locket. Its two copper etch
 // plates continue on the following folio at the same subject registration.
 vec2 q=(V.xy-locket.xy);
 vec2 st=vec2(.350,.191)+q*vec2(1.,-1.)/4.12;
 vec4 raw=texture(face,st)*sm(.501,.499,max(abs(st.x-.5),abs(st.y-.5)));
 vec3 src=raw.rgb/max(raw.a,.003);
 float l=dot(src,vec3(.253,.618,.129));
 vec2 a=(st-vec2(.366,.162))*1.514+vec2(.001,0.);
 vec2 p=a*vec2(3.17,-3.17)+vec2(.16,.03);
 vec3 cold=vec3(.051,.090,.149);
 vec3 tint=mix(cold,vec3(.722,.9647,.906),stipple(p,sm(.121,.954,l)));
 tint=mix(tint,src*vec3(1.116,1.093,1.024)-.032,.139);
 float offset=.632*a.x-.603*a.y+.611;
 float gleam=exp(-sq(offset*6.5));
 vec3 bronze=mix(vec3(.516,.252,.178),vec3(1.237,.962,.636),.43+.41*sin(2.41*offset+a.x*.3))*(.83+.22*sin(17.8*offset));
 vec2 uv=R(-.18125)*a*.98+.5;
 vec2 plate=a*vec2(1.4,1.)+.5;
 float line=texture(carving,uv).r*sm(.499,.482,max(abs(uv.x-.5),abs(uv.y-.5)));
 vec3 paper=vec3(.89,.137,.239);
 vec3 art=.938*paper;
 art=mix(art,bronze,.37*line);
 art=mix(art,tint,raw.a);
 vec3 foil=texture(edging,plate).rgb;
 art=mix(art,cold,foil.b);
 art=mix(art,vec3(1.,.855,.608),foil.g);
 art=mix(art,bronze,foil.r);
 float fading=1.-riff.w;
 art*=1.022+.021*noise(451.*p);
 art+=.038*gleam;
 float spec=sm(.17,.327,abs(q.x+.497*q.y+.772))*fading;
 return (art*(.768+.232*riff.w)+vec3(.141,.063,.038)*spec)*(.46+.54*sm(478.,514.,F));
}
void main(){
 int m=int(part.x+.48);
 if(m==18){frag=vec4(portrait(),1.);return;}
 if(m==21){
  frag=vec4(mix(vec3(.396,.791,.731),vec3(.98,.676,.361),charge.x)*(.143+1.226*charge.y),1.);return;
 }
 vec3 delta=V-eye;
 float dist=length(delta);
 vec3 e=delta/dist;
 vec3 n=normalize(N);
 if(dot(n,e)>0.)n=-n;
 vec3 r=reflect(e,n);
 vec2 st=part.zw;
 vec3 base=vec3(.683,.653,.616);
 float metal=.83;
 float occ=part.y;
 float rough=.338;
 vec3 emit=vec3(0.);
 float pulse=riff.x;float light=riff.z;
 float activation=max(charge.x,0.);
 float detail=.0;
 float lustre=1.;
 if(m==0){
  base=vec3(.052,.041,.071);metal=.327;
 }else if(m==1||m==2){
  base=m==1?brass(xyz.xy):vec3(.978,.728,.514);
  if(m==2)rough=.145;
  float gr=noise(xyz.xy*28.+xyz.yz*16.);
  base*=.943+.128*gr;
  if(charge.z>.5)emit=vec3(1.,.602,.173)*activation*.787;
  metal=.812;
 }else if(m==3||m==5){
  base=m==3?vec3(.012,.183,.197):vec3(.057,.474,.412);
  metal=.732;
  rough=.147;
  base*=.83+.34*noise(xyz.xy*2.03+xyz.zy*8.3);
 }else if(m==4){
  base=vec3(.496,.02,.056);metal=.456;
 }else if(m==6||m==7){
  base=m==6?vec3(.902,.811,.749):vec3(.642,.517,.418);metal=.071;
  emit=lamp*.087;
 }else if(m==8){
  // Fine machine marks, alternating enamel courses, and an engraved melody.
  float lane=xyz.x/.147;
  float v=fract(lane+.5)-.5;
  float index=floor(lane+.5);
  float a=atan(xyz.y,-xyz.z);
  float u=fract(a*32./TAU+.5)-.5;
  vec2 chart=vec2(v,u);
  float bandA=ruled(abs(v)-.41,.021)+ruled(abs(v)-.365,.009);
  float note=ruled(abs(v*1.61)+abs(u)-.312,.019);
  note*=sm(.186,.256,hash(vec2(floor(lane+.5),floor(a*32./TAU+.5))));
  float flower=ruled(v+.231*sin(23.*a+.733*floor(lane+.5)),.023);
  float s=pow(max(.0,.5+.5*sin(1249.*xyz.x)),3.)*.036;
  base=mix(vec3(.274,.172,.116),vec3(.731,.513,.327),.373+.19*cos(lane*3.14159));
  base*=.792+.194*noise(vec2(a*34.,xyz.x*12.1))+s;
  base=mix(base,vec3(.037,.055,.064),min(1.,.667*bandA+.732*note+.394*flower));
  float polished=sm(.442,.474,abs(v));
  base=mix(base,vec3(.931,.693,.377),polished);
  metal=.835;rough=.37;
 }else if(m==9){
  float v=abs(st.y-.5);
  float fillet=ruled(v-.353,.012)+ruled(v-.331,.009);
  float via=length(vec2(v*1.5,(st.x-.724)*12.));
  float seal=ruled(via-.344,.024)+ruled(via-.179,.021);
  base=mix(vec3(.137,.168,.211),vec3(.514,.641,.734),.462+.39*st.x);
  base*=1.-.492*min(1.,fillet+seal);
  base*=.91+.12*sin((st.y+st.x*.071)*381.);
  float heat=activation*(.22+.65*pow(st.x,3.));
  emit=mix(aquamarine,vec3(1.,.34,.176),step(.02,riff.y))*heat;
  rough=.342;
 }else if(m==10){
  base=vec3(.024,.537,.473);metal=.511;
  emit=(.083+activation*1.377)*vec3(.298,.952,.821);
 }else if(m==11||m==12){
  base=m==11?vec3(.898,.031,.114):vec3(.042,.593,.531);
  float facet=.51+.51*abs(r.z);
  float energy=.088+.143*pulse+.39*pow(facet,8.);
  emit=base*energy;
  metal=.689;rough=.097;
  if(m==12&&abs(xyz.z+.324)<.205&&length(xyz.xy)<.221){
   vec3 t=refract(e,n,.665);
   vec3 op=reflect(t,normalize(vec3(-n.xy+.016,-.67)));
   float spot=max(.0,dot(op,vec3(.562,.653,.497)));
   float mirror=pow(max(.0,dot(r,vec3(.639,.428,.639))),6.);
   vec3 interior=specular(normalize(op),.18);
   vec3 prism=vec3(.031,.557,.561)*interior*(.48+.48*spot);
   float flash=exp(-sq((xyz.x-.36*xyz.y+.234-.016*F)*25.412));
   emit+=prism+vec3(.041,.116,.126)*spot+(.48*mirror+.186*flash)*vec3(.623,.977,.911);
  }
 }else if(m==13||m==17){
  base=brocade(xyz.xy+xyz.zy*.492);
  metal=.065;rough=.752;
  emit=base*.085;
 }else if(m==14||m==19||m==20){
  float x=st.x-.5;
  vec2 q=vec2(x,st.y);
  float veins=pow(max(.0,.5+.5*sin(113.*x+3.1*st.y+2.2*sin(st.y*7.))),6.);
  float edge=sm(.443,.496,abs(x));
  float shine=sm(.78,.991,st.y+.031*veins);
  vec3 core=vec3(.199,.012,.061);
  vec3 flush=m==19?vec3(.737,.065,.128):vec3(.957,.107,.203);
  base=mix(core,flush,sm(.071,.933,st.y)+veins*.117);
  base=mix(base,vec3(1.,.603,.474),.817*shine);
  base=mix(base,pale,edge*.711);
  float fleck=sm(.927,.999,hash(floor(q*237.)))*sm(.73,.82,st.y);
  base+=fleck*.52;
  metal=m==20?.058:.43;
  float high=max(.0,1.-sm(.17,.8,abs(x)));
  emit=base*high*(.08+.158*pulse+.12*activation);
 }else if(m==15){
  float w=atan(xyz.y,xyz.x);
  float r=length(xyz.xy);
  float f=1.-.163*cos(5.*w);
  float b=ruled(r-.701*f,.012)+ruled(r-.855*f,.009)+ruled(r-.913,.005);
  base=mix(vec3(.019,.091,.118),vec3(.784,.466,.149),min(1.,b));
  metal=.784;
 }else if(m==16){
  base=vec3(.531,.632,.667);
  metal=.94;
 }
 float co=max(.0,dot(n,sourceDir));
 float sh=visibility(co);
 vec3 refl=specular(r,rough);
 float up=sm(-.97,.86,n.y);
 float horizon=1.-abs(dot(n,e));
 float F0=pow(horizon,3.);
 float s=max(dot(r,sourceDir),0.);
 float dif=co*sh;
 vec3 fill=mix(vec3(.19,.171,.211),vec3(.41,.578,.65),up);
 float sheen=pow(s,mix(217.,41.,rough));
 float ruby=pow(max(.0,dot(n,vec3(-.707,.284,-.644))),2.);
 float windowC=pow(max(.0,dot(n,vec3(.744,.494,-.454))),2.);
 vec3 spill=vec3(.721,.144,.187)*ruby+vec3(.141,.672,.712)*windowC;
 vec3 diffuse=base*(fill*.775+pale*dif*.917+spill*.573);
 vec3 gloss=base*refl*(.294+.488*sh)+base*(.067+.122*dif)+pale*sheen*sh*.748;
 vec3 col=mix(diffuse,gloss,metal)+refl*(.036+.154*F0)+lamp*sh*sheen*.188;
 float ao=sm(.0,.467,V.y+1.557);
 col*=mix(.641,1.,ao)*(.21+.79*occ);
 col*=vec3(.918,.927,.979)*(.963+.087*pulse+.096*light);
 vec3 spillP=vec3(.148,.659,.613);
 float arcDist=length(V.yz-vec2(.167,-1.184));
 float echo=exp(-16.*arcDist*arcDist-3.8*sq(V.x-riff.y));
 col+=spillP*(.174+.249*pulse)*echo;
 col+=emit;
 col=mix(col,haze(e),1.-exp(-pow(dist*.056,1.81)));
 float lock=sm(181.,216.,F)*sm(265.,237.,F)*sm(2.374,2.606,V.x)*sm(1.362,.274,length(V.yz));
 if(lock>.001){
  col+=vec3(.113,.288,.266)*lock*(.231+.298*sh+.451*sm(.23,.39,abs(n.x)));
  col+=vec3(.617,.281,.079)*lock*(.171+.53*pow(max(dot(n,vec3(.821,.311,-.461)),.0),7.));
 }
 if(charge.z>2.8||abs(V.x)>5.1||V.z>4.27||V.y<-2.77){
    float glow=.57+.425*sin(2.3*V.x+V.y*.43+F*.024);
    float coil=sm(4.86,7.36,length(V.xz));
    float mist=pow(glow,2.)*sm(.49,-.57,n.z);
    col*=vec3(.522,.645,.777);
    col+=vec3(.051,.192,.183)*(.478+.393*glow)*coil;
    col+=vec3(.182,.041,.116)*mist;
    col=mix(col,vec3(.022,.049,.081),.302*coil);
    if(m==6)col+=lamp*(.236+.871*mist);
    if(m==12)col+=vec3(.053,.311,.287)*(.442+.42*glow);
 }
 frag=vec4(max(vec3(.0),col),1.);
}
