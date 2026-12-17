in vec3 world,normal,trace,local;
in vec4 info;
flat in vec3 note;
out vec4 frag;
uniform sampler2DShadow caster;
float visibility(float co){
 vec3 q=trace*.5+.5;
 float d=maxc(abs(trace));
 if(d>.998)return 1.;
 float z=q.z-(.000194+.000257*(1.-co));
 vec2 pix=1./vec2(textureSize(caster,0));
 vec2 a=pix*vec2(.931,.417);
 vec2 b=pix*vec2(-.417,.931);
 float o=.25*(texture(caster,vec3(q.xy+a,z))+texture(caster,vec3(q.xy-a,z))+texture(caster,vec3(q.xy+b,z))+texture(caster,vec3(q.xy-b,z)));
 return mix(o,1.,sm(.811,.996,d));
}
float ridge(float x,float h){
 float w=max(.00001,.616*fwidth(x));
 return sm(h+w,h-w,abs(x));
}

// A five-petal mother-of-pearl intaglio cut under the crystal.
vec3 enamel(vec3 col, vec2 p, float light, float facet, float distance){
 float h=length(p);
 float a=atan(p.y,p.x)+.54*h-.521;
 float petal=mod(a+PI*.2,TAU*.2)-PI*.2;
 vec2 q=vec2(cos(petal),sin(petal))*h;
 q.y-=.224*(q.x-.134)*(.719-q.x);
 vec2 uv=(q-vec2(.243,.0))/vec2(.184,.126);
 float contour=length(uv)+.084*exp(-sq(uv.y*6.73))*sm(.518,.961,uv.x);
 float inner=sm(1.03,.96,contour);
 float line=ridge(contour-.959,.028)+ridge(contour-.808,.017)*.683;
 float spine=ridge(q.y,.00341)*sm(.119,.219,q.x)*sm(.384,.313,q.x);
 float filament=abs(sin(10.*a))*.037;
 float bead=length(vec2(q.x-.112,filament));
 float anther=ridge(bead,.0101);
 float core=sm(.079,.067,h);
 float rim=ridge(h-.077,.0056);
 vec3 jade=mix(vec3(.039,.186,.259),vec3(.638,.116,.147),light);
 vec3 nacre=mix(vec3(.398,.781,.838),vec3(1.153,.639,.329),light);
 vec3 gild=mix(vec3(1.049,.844,.57),vec3(1.433,1.139,.787),light);
 vec3 leaf=mix(jade,nacre,sm(.096,.383,h)*.591+.183*(1.-abs(uv.y)));
 leaf=mix(leaf,gild,clamp(.233*spine+line+anther,.0,1.));
 leaf=mix(leaf,gild,rim);
 leaf=mix(leaf,nacre,core);
 float cut=clamp(inner*.84+line+rim+core+anther,.0,1.)*sm(.472,.419,h);
 float depth=mix(.08,.976,sm(6.05,1.792,distance));
 vec3 base=mix(col,col*.195+leaf*(.651+facet*.311),cut*depth);
 return base;
}

void main(){
 int m=int(info.x+.317);
 float life=note.x;
 if(m==20){
    frag=vec4(mix(vec3(.883,.342,.191),vec3(1.241,1.034,.718),life)*note.y,1.);
    return;
 }
 vec3 v=world-eye;
 float distance=length(v);
 v/=distance;
 vec3 n=normalize(normal);
 if(dot(n,v)>0.)n=-n;
 vec3 reflected=reflect(v,n);
 float co=max(dot(n,sun),0.);
 float sh=visibility(co);
 float fr=pow(max(.0,1.+dot(n,v)),3.);
 float spot=max(.0,dot(sun,reflected));
 float east=pow(max(dot(sun,v),.0),9.);
 float up=.5+.5*n.y;
 vec3 ref=env(reflected);
 vec3 albedo=vec3(.731,.629,.626);
 vec3 emit=vec3(0.);
 vec2 st=info.zw;
 float metal=.361;
 float shine=.39;
 float rim=.081;
 float rough=.521;
 float occ=info.y;
 float glow=sm(.17,.69,note.x);
 float kick=.613+.387*pulse;
 if(m==0||m==9){
  albedo=m==0?vec3(.044,.066,.116):vec3(.188,.201,.304);
  metal=.623;
  shine=.227;
 }else if(m==1||m==2||m==13||m==17){
  albedo=(m==1?vec3(.792,.399,.161):vec3(.997,.716,.369));
  albedo*=.861+.144*noise(.351*world.xy+world.zy*7.56);
  metal=.852;shine=.799;rough=.173;
  rim=.131;
  if(m==2)emit+=vec3(.127,.076,.041)*(.683+.39*glow);
  if(m==17){
   float wave=sm(.153,.024,abs(st.x-fract(.0178*F+note.y)));
   emit+=bright*(.117+.663*wave)*(.723+.277*pulse);
  }
 }else if(m==3||m==5){
  albedo=(m==3?vec3(.024,.303,.353):vec3(.033,.127,.236));
  albedo*=.818+.211*noise((world.xz+world.yy*.144)*3.11);
  metal=.677;rim=.156;shine=.547;
  if(m==5){
   float shingle=mod(floor(world.y*3.),2.);
   float r=length(fract(vec2(st.x*31.+shingle*.5,world.y*3.2))-.5);
   albedo*=.773+.227*sm(.52,.388,r);
   albedo+=vec3(.152,.138,.177)*sm(.453,.512,r)*sm(.621,.521,r);
   albedo+=vec3(.029,.091,.143)*sm(.062,.394,noise(world.xz*2.47));
   emit+=vec3(.042,.041,.063)*(.311+.678*up);
  }
 }else if(m==4||m==18){
  float layer=floor(world.y*1.47);
  float brick=fract((world.x+world.z)*.811+.5*mod(layer,2.));
  float block=1.-.19*sm(.061,.02,brick)*sm(.3,.19,abs(fract(world.y*1.47)-.5));
  float band=1.-.211*sm(.061,.0,fract(world.y*1.47));
  float texture=.84+.147*noise(world.xy*1.732+world.zy*.42)+.065*noise(world.zy*34.);
  albedo=(m==4?vec3(.921,.828,.763):vec3(.533,.453,.529))*mix(1.,block*band,m==4?.147:.79)*texture;
  metal=.047;shine=.088;
 }else if(m==6||m==23){
  float glass=hash(floor(vec2(world.x+world.z,world.y*.226)));
  float on=sm(.416,.637,glass);
  albedo=vec3(.067,.172,.259);
  emit=vec3(.86,.418,.169)*on*(.41+.41*glass);
  metal=.638;
 }else if(m==7||m==8||m==10||m==12||m==15||m==16){
  float aqua=step(.31,sin(local.y*76.+local.z*.37)*.5+.5);
  vec3 rock=m==10?vec3(.816,.082,.122):m==7?vec3(.537,.789,.871):m==8?vec3(.949,.737,.523):m==16?mix(vec3(.122,.666,.712),vec3(.989,.572,.194),life):vec3(.988,.824,.728);
  albedo=rock;
  metal=.614;rough=.173;shine=.854;rim=.27;
  if(m==15){
   albedo=vec3(.86,.338,.093);
   emit=bright*(.089+life*(1.298+.846*pow(max(.0,1.+dot(n,v)),.4)+.187*pulse));
   emit+=vec3(.343,.104,.073)*life*life;
  }else if(m==7||m==16){
   vec3 t=refract(v,n,.64);
   vec3 k=env(t);
   float soft=pow(max(.0,dot(sun,t)),11.);
   albedo*=.83+.46*k;
   emit+=rock*(.111+.413*life+.354*soft);
   emit+=k*(.088+.217*life)+vec3(.228,.491,.569)*(1.-life)*.33;
   if(m==16&&maxc(abs(local))<.691){
     float moon=length(local.xy);
     float ardor=exp(-sq((F-144.)*.241));
     emit+=bright*(.073+(.321+.971*ardor)*life)*sm(.54,.0,moon);
     emit+=rock*.26*ridge(moon-.419,.023);
   }
  }else if(m==12||m==8){
    emit=antique*(.273+.927*life);
  }else{
   emit=vec3(.261,.033,.049)*(.393+life*.678);
   if(local.y>7.12){
     // The setting sun lines up with the garnet inside the western turret.
     float angular=length(v-sun);
     float transmitted=exp(-sq(angular*13.34));
     float core=exp(-sq(angular*29.4));
     emit+=vec3(1.473,.543,.231)*transmitted*(.657+.555*abs(dot(n,v)));
     emit+=bright*core*(1.617+.588*pulse);
   }
  }
 }else if(m==11){
  // Sewn fan: mirrored gold stems, alternating pearl and coral cells, copper foil.
  float u=st.x;
  float h=st.y;
  float x=abs(u-.5)*2.;
  float pole=abs(note.x+note.y)*.36;
  float id=floor((note.x+note.y+.007)*2.6);
  float shade=.461+.411*sin((u-.12)*3.226);
  float silkNoise=.022*noise(vec2(h,u)*71.4)+.038*noise(vec2(u,h)*16.);
  float anchor=1.-abs(.497-h);
  float aqua=sm(.63,.131,h+.021*sin(x*4.71));
  vec3 magenta=mix(vec3(.513,.073,.193),vec3(.981,.426,.302),sm(.313,.881,h));
  vec3 paper=mix(vec3(.847,.51,.318),vec3(.882,.772,.674),sm(.414,.91,h));
  vec3 silk=mix(magenta,paper,sm(.617,.937,h+.141*x*x));
  float top=.754+.166*(1.-x*x);
  float spot1=length(vec2((u-.5)*1.56,(h-.677)*3.83));
  float spot2=length(vec2((u-.5)*2.73,(h-.663)*5.221));
  float border=ridge(h-top,.012)+ridge(h-top+.028,.0036);
  float axis=ridge(x,.024)+ridge(x-.929,.021);
  float ribs=ridge(h-.124-.049*x,.016)+ridge(h-.169-.051*x,.005);
  float vine=ridge(spot1-.493,.016)+ridge(spot2-.321,.023);
  float drop=ridge(x-.612*sin((h-.221)*5.111),.021)*sm(.221,.32,h)*sm(.847,.701,h);
  float seed=ridge(x-.308*abs(cos(h*31.8)),.028)*sm(.329,.273,h);
  silk=mix(silk,vec3(.023,.239,.27),aqua*.85);
  silk=mix(silk,vec3(.131,.372,.391),sm(.614,.53,spot1)*.611);
  silk=mix(silk,vec3(.897,.113,.17),sm(.384,.261,spot2)*.96);
  float edge=sm(.923,.986,h);
  silk=mix(silk,vec3(.057,.193,.227),edge);
  float leaf=sm(.94,.732,x);
  float threaded=clamp(axis+border+ribs+vine+drop+seed,0.,1.);
  silk*=.812+.184*shade+silkNoise;
  albedo=mix(silk,vec3(.932,.601,.281),threaded);
  metal=.281+.439*threaded;
  rim=.151;
  float open=note.z;
  float charge=exp(-sq((F-162.)*.218));
  float breathe=exp(-sq((F-198.)*.178));
  float fanLine=sm(.046,.0,abs(h-.681-.167*sm(161.,165.,F)));
  float crest=sm(.42,.141,spot2);
  emit+=(antique*.272+vec3(.277,.096,.049))*(crest*breathe+.227*threaded*charge);
  emit+=bright*.316*charge*(.769*fanLine+.196+.317*crest);
  float impulse=exp(-sq((h-(F-142.)*.019-pole*.289)*9.7));
  emit+=silk*(.091+.194*east+.187*open+.393*impulse);
  emit+=antique*(.138+.348*open+.281*impulse)*threaded;
  emit+=vec3(.667,.319,.162)*impulse*(.17+.133*leaf);
 }else if(m==14||m==19||m==22||m==24){
   float bend=st.x;
   float y=m==14?st.x:st.y;
   float x=m==14?abs(st.y):abs(st.x);
   float vein=.5+.5*sin(47.*x+4.*sin(y*7.)+y*8.);
   float contour=sm(.78,.987,x);
   if(m==14){
    albedo=mix(vec3(.049,.318,.353),vec3(.128,.716,.719),y);
    albedo=mix(albedo,antique,contour*.869+.051*vein);
    float ornament=ridge(x-.642*abs(sin(y*8.)),.043)+ridge(x-.15,.035);
    albedo=mix(albedo,antique,sat(ornament));
    emit+=albedo*(.131+.316*life);
   }else if(m==24){
    albedo=mix(vec3(.264,.032,.069),carmine,.53+.43*y);
    albedo=mix(albedo,antique,sat(ridge(x-.833,.021)+ridge(x-.939,.014)));
    emit+=albedo*.187;
   }else{
    vec3 outer=mix(vec3(1.041,.228,.2),vec3(1.,.767,.673),note.y);
    albedo=mix(vec3(.471,.038,.123),outer,sm(.0,.899,y)+vein*.078);
    albedo=mix(albedo,vec3(1.,.781,.679),contour*.407);
    emit=albedo*(.416+.313*east)+vec3(.136,.021,.049);
   }
   metal=.091;shine=.236;
 }else if(m==21){
   float panel=abs(local.y);
   vec3 c=mix(vec3(.009,.009,.033),vec3(.031,.091,.161),sm(.7,.011,panel));
   c+=vec3(.369,.157,.047)*exp(-panel*11.)*sm(11.,.0,F);
   frag=vec4(c,1.);return;
 }
 vec3 sky=mix(vec3(.266,.143,.229),vec3(.397,.511,.837),up);
 vec3 bounce=vec3(.391,.097,.149)*max(.0,dot(n,vec3(.29,.27,-.817)));
 float al=1.-.27*sm(.24,.023,abs(n.y-.027));
 float sss=m==11?.346:(m==19||m==22||m==24)?.591:.071;
 float through=max(dot(-n,sun),.0)*sss;
 float spec=(.561*pow(spot,47.)+1.067*pow(spot,214.))*shine;
 vec3 lam=albedo*((.718+.089*up)*sky+bounce*.557+bright*(co*sh*.831+through*.811));
 vec3 chrome=albedo*(ref*(.863+.193*sh)+bright*.16*co*sh+sky*.146)+bright*(.873*spec*sh);
 vec3 col=mix(lam,chrome,metal)+bright*(.636*spec)*sh+ref*rim*(.387+1.517*fr);
 col+=emit;
 if(m==16 && length(local.xy)<.563 && local.z<-.241 && distance<15.){
   float flare=exp(-sq((F-144.)*.26));
   vec3 engraved=enamel(col,local.xy,sat(life),.531+dot(n,vec3(.621,.374,.217)),distance);
   col=mix(engraved,col,.016+.361*flare);
 }
 float radius=length(heart-world);
 if(m==1||m==2||m==3||m==8||m==7){
   float lamp=sm(.498,1.,life);
   float h=local.y;
   float d=length(local.xz);
   float lum=exp(-sq((d-1.021)*2.137)-sq((h-.672)*1.427))+.771*exp(-sq(h*2.141)-sq(d*2.162));
   col+=vec3(.189,.071,.024)*lamp*lum;
 }
 col+=vec3(.131,.064,.038)*spill*exp(-sq(radius*.319));
 col*=.393+.607*occ;
 vec3 air=silver(v);
 float f=1.-exp(-pow(distance*.0226,1.508));
 f+=.129*sm(9.,41.,distance)*sm(8.,-1.,world.y)*(1.-f);
 float glowFog=exp(-sq(max(.0,distance-17.)*.053))*east;
 col=mix(col,air*.925,f*.973);
 col+=vec3(.19,.118,.063)*glowFog*sm(1.,17.,distance);
 col*=mix(vec3(.846,.879,.95),vec3(1.,.981,1.),dusk);
 frag=vec4(aperture(max(col,vec3(.0)),gl_FragCoord.xy/res),1.);
}