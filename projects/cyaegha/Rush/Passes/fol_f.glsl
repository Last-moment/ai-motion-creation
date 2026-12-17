in vec3 world;
in vec3 ori;
in vec2 tex;
flat in vec4 mat;
in float distanceZ;
uniform vec3 camera;
uniform vec4 optics;
uniform vec4 score;
uniform vec3 dye[9];
out vec4 frag;
float mark(float a,float w){
 float dx=clamp(.625*fwidth(a),.00015,.22);
 return sm(w+dx,max(.0,w-dx),abs(a))*min(1.,w/dx*1.39);
}
float freq(float p,float w){
 float fw=clamp(.478*fwidth(p),.00015,.482);
 return sm(w+fw,w-fw,abs(fract(p+.5)-.5))*sm(.52,.227,fw);
}
float crest(vec2 q){
 float a=atan(q.y,q.x);float r=length(q);
 float x=mod(a+.2*PI,.4*PI)-.2*PI;
 float l=length(vec2(r*cos(x)-.479,1.021*r*sin(x)))-.394;
 return min(l,r-.231);
}
void main(){
 int shape=int(mat.x+.5);
 int id=int(mat.y+.2);
 float seed=mat.z;
 float t=optics.x;
 float h=t-288.;
 vec3 color=dye[id];
 vec3 deep=dye[1],ivory=dye[4],flame=dye[2],cool=dye[5],sorbet=dye[3],black=dye[8];
 float u=tex.x,v=tex.y;
 vec2 s=tex*2.-1.;
 float side=abs(s.x);
 float fl=mat.w;
 vec3 N=normalize(ori);
 vec3 V=normalize(camera-world);
 if(dot(V,N)<.0)N=-N;
 float face=clamp(dot(N,V),.0,1.);
 vec3 inv=reflect(-V,N);
 float shade=dot(N,normalize(vec3(.521,.687,.371)));
 vec3 line=id==4||id==3?deep:ivory;
 if(shape<10){
   if(shape==0){
     // Broad folded blades, broken lengthwise. Some bear a cutwork centre.
     float glint=.5+.5*cos(3.17*seed-.038*world.z+.036*t);
     float facet=.5+.5*shade;
     float inlay=step(.0,s.x);
     if(seed<.541)inlay=1.-inlay;
     color=mix(color,seed>.63?dye[6]:deep,.213*inlay+.073*(1.-facet));
     if(id==1 || id==6)color=mix(color,dye[7],.18*facet);
     float border=max(mark(side-.927,.0063),mark(side-.99,.018));
     float central=mark(s.x,.005);
     if(seed<.17){
       float yy=(v-.66)*3.;
       float offset=abs(s.x-.096);
       if(offset<.24*(1.-abs(yy)*1.712))discard;
       border=max(border,mark(offset-.271*(1.-abs(yy)*1.572),.011));
     }else if(seed<.39){
       // Botanical carving on alternating flutes. Relief taper follows the fold.
       float p=side+.592*v;
       float str=mark(s.x-.073,.011);
       str=max(str,mark(s.x-.138,.004));
       float etch=mark(crest(vec2(s.x-.617,8.1*(v-.43))/.272),.039);
       border=max(border,max(str,etch));
       float f=freq((v+.058*side)*24.,.048)*sm(.067,.086,side)*sm(.667,.653,side);
       color=mix(color,line,.231*f);
     }else if(seed<.58){
       float cut=abs(s.x+.351);
       color=mix(color,line,.792*sm(.093,.084,cut));
       color=mix(color,cool,.737*mark(cut-.169,.028));
     }else{
       float f=freq((side-.04*v)*5.,.084);
       color=mix(color,seed>.821?line:deep,.193*f);
     }
     float film=sm(.314,.798,seed);
     color=mix(color,line,clamp(.48*border+central*.37,0.,1.));
     color=mix(color,ivory,.078*glint*film*sm(.834,.992,side));
   }else if(shape==1){
     color*=.94+.072*seed;
   }else if(shape==2){
     color=mix(color,line,.886*max(mark(u-.072,.034),mark(u-.955,.038)));
   }else if(shape==3 ||shape==4){
     color=mix(color,deep,.233*step(.5,u)+.163*(1.-face));
     color=mix(color,line,.53*mark(u-.483,.024));
     if(shape==4 && seed>.873)color=mix(color,cool,.793*sm(.0,.864,v));
   }else if(shape==5){
     color=mix(color,deep,.387*sm(.833,.014,v));
     color=mix(color,line,.538*mark(side-.91,.041));
     color=mix(color,ivory,.243*freq(u*7.1,.035));
   }else if(shape==6){
     color=mix(black,cool,sm(.75,.78,v));
   }
   else if(shape==7){
     color=mix(color,flame,.254*step(.761,seed));
     color=mix(color,line,.72*mark(u-.5,.12));
   }else if(shape==8){
     vec2 p=s*1.241;
     float a=atan(p.y,p.x)+2.32*seed;
     float r=length(p);
     float b=mod(a+.2*PI,.4*PI)-.2*PI;
     vec2 q=r*vec2(cos(b),sin(b));
     float d=length((q-vec2(.526,.0))*vec2(1.,1.36))-.399;
     float cell=length((q-vec2(.52,.0))*vec2(.91,1.29))-.328;
     float l=abs(b)+.018;
     float phi=abs(l-.125-.13*sin(q.x*2.83));
     float rim=abs(r-1.073+.031*cos(5.*a));
     float dash=abs(r-.975+.029*cos(5.*a));
     float center=length(p);
     float bold=step(.43,seed);
     bool solid=(d<.012 && (cell>-.003 || seed<.114))||(abs(r-.213)<.023);
     float outer=1.118+.046*cos(5.*a);
     float dt=abs(r-.609+.346*cos(5.*a));
     bool ornament=(abs(d+.127)<.01 || abs(d-.046)<.012 || abs(d-.082)<.007 || abs(q.y)<.012 && d<.012 || 
        rim<.007 || dash<.006 || abs(center-.163)<.012 ||
        (phi<.008 && d<.0) || abs(.332-r-.061*sin(5.*a))<.01 ||
        (abs(r-outer)<.037 && cos(35.*a)>.835) );
     if(seed>.721){
       solid=((d<.0 && d>-.025) || abs(center-.168)<.033 || (r>.941&&abs(r-outer+.061)<.068&&cos(5.*a)<-.027));
       ornament=ornament||(dt<.013&&d>.0)||(abs(r-.83)<.138 && abs(b)<.009);
     }
     if(!solid&&!ornament)discard;
     color=mix(color,seed<.58?flame:deep,.432*sm(.963,.362,r));
     if(ornament)color=(id==4 && seed<.36)?cool:ivory;
     if(r<.337)color=seed>.53?cool:flame;
     if(seed<.166 && d<-.057) color=mix(color,ivory,.315*freq((b+.15*r)*6.31,.073));
   }else if(shape==9){
     color=mix(color,deep,.54*step(.5,u));
     color=mix(color,ivory,.59*(1.-face));
   }
   // Only the most distant shapes fade. Keep the flight visually deep.
   float fog=sm(64.,286.,distanceZ);
   color=mix(color,dye[0],fog*.915);
 }else if(shape==17){
   // A pointed arch, two lancets and a quatrefoil opening. No cardinal direction repeats.
   float width=.943-.66*exp(-v*11.);
   float inset=abs(s.x)-.447;
   float outer=v-.234*(1.-sqrt(max(.0,1.-s.x*s.x)));
   float bay=v-.318+.21*sqrt(max(.0,1.-sq(inset/.4)));
   float p0=length(vec2(s.x,v*5.-1.02));
   float aa=atan(v*5.-1.02,s.x);
   float rect=max(abs(s.x)-.981,-outer);
   float r=sqrt(sq(inset)+sq(min(0.,(v-.441)*4.))*1.071);
   float r0=max(abs(inset)-.397,-bay+.192);
   float fleur=p0-.053*cos(aa*4.);
   bool light=(fleur<.291 || max(r0,.283-v)<.0);
   bool ink=abs(rect)<.018||abs(fleur-.193)<.018||abs(r0)<.017||abs(abs(inset)-.346)<.014&&v>.38;
   bool casing=(abs(outer-.023)<.009||abs(s.x)<.046)&&v>.466||abs(fleur-.331)<.014;
   if(rect>.001)discard;
   if(fl<.5 && !ink && !casing)discard;
   if(light && !ink && !casing)discard;
   if(fl>.5&&v>.6&&abs(inset)<.354)discard;
   if(ink||casing)color=mix(ivory,cool,.067+.293*seed);
   else if(v>.882)color=mix(color,flame,.687);
   else if(seed>.65)color=mix(color,deep,.45);
 }else if(shape==18){
   color=mix(color,ivory,.193);
 }else if(shape==19){
   float r=abs(s.x)+abs(s.y);
   if(r>.981)discard;
   if(fl<.5 && (r<.908||r>.952))discard;
   if(fl>.5 && r<.392)discard;
   if(fl>.5){
    color=mix(color,ivory,.37*step(.0,s.x));
    color=mix(color,deep,.48*step(.0,s.y));
    if(abs(r-.621)<.021)color=ivory;
   }
 }else if(shape==20){
   if(abs(s.x)*.738+abs(s.y)*.41>.83)discard;
   color=mix(color,ivory,step(.62,seed)*.127);
 }else if(shape==21){
   float x=abs(s.x+sin(v*3.1415)*.083);
   float bar=abs(v-.389+.33*side);
   float band=abs(v-.718+.331*side);
   float g=abs(side-.531+.178*s.y);
   if(seed>.67 && v>.153 && x<.466-.652*abs(s.y))discard;
   color=mix(color,id==4?flame:cool,(seed>.53?.307:.091)*step(.5,u));
   if(seed<.31)color=mix(color,id==4?deep:ivory,.529*mark(x,.067));
   if(seed>.54)color=mix(color,deep,.68*mark(band,.039));
   color=mix(color,id==1?cool:deep,clamp(.906*mark(bar,.029)+.85*mark(band-.05,.014)+.62*mark(side-.95,.017),.0,1.));
   if(seed<.67)color=mix(color,line,.91*mark(g,.018));
 }else{
   // Dual-colour hard specular on enamel, with inked relief, reflecting a moving strip box.
   vec3 L=normalize(vec3(.737*cos(h*.041)+.14,-.47*sin(h*.039)-.14,.72));
   float shine=dot(inv,L);
   float k=atan(inv.x,inv.z)*1.58+inv.y*1.32+.027*h;
   float lobe=.51+.5*sin(k*3.7+.312*inv.y);
   float band=sin(14.77*inv.y-.08*h+3.39*inv.x);
   float refl=sm(.613,.69,lobe)*.41+sm(.72,.77,band)*.37+sm(.857,.907,shine)*.91;
   float rim=pow(max(0.,1.-face),2.58);
   float n0=sm(-.67,.47,shade);
   float diff=.061+.346*n0+.23*sm(.167,.213,lobe)+.059*sm(-.07,.09,band);
   if(shape==10){
     float rad=length(world.xy);
     float sweep=.743*v+.241*side+.137*sin(6.18*u);
     vec3 body=mix(deep,color,.441+diff*.711);
     float rib=sm(.02,.43,v)*sm(1.,.895,v);
     vec3 accent=fl<1.5?ivory:(seed<.733?cool:sorbet);
     vec3 hot=mix(dye[6],flame,.6*diff+.2);
     if(fl<.5)body=mix(hot,ivory,clamp(diff+.441*v-.418*side,.04,.982));
     if(fl>1.5)body=mix(deep,color,.44+diff*.521);
     float rays=freq(u*18.+.32*sin(4.761*v+u*10.),.042)*rib;
     float under=mark(v-.937,.004)+mark(v-.919,.0026);
     color=mix(body,deep,.26*rays+.63*under);
     float mask=sm(.33,.38,sin(sweep*14.-h*.081));
     color=mix(color,accent,clamp(refl*(.113+.59*mask)+.76*rim,.0,.978));
     color=mix(color,line,.371*mark(u-.5,.0027));
   }else if(shape==11||shape==15){
     color=mix(color,ivory,.131+.65*sm(.337,.927,shine));
     color*=.821+.57*sm(.25,.62,band);
   }else if(shape==12){
     float a=atan(world.y,world.x)-.08*h;
     float r=length(world.xy)/1.387;
     float gl=sm(.34,.52,shine)+sm(.017,.012,abs(lobe-.5));
     float iris=abs(r-.461+.037*cos(5.*a+.481));
     color=mix(black,dye[7],.432*diff);
     color=mix(color,flame,sm(.31,.313,r)*sm(.67,.651,r));
     color=mix(color,cool,.721*mark(iris-.13,.016)+.23*mark(iris-.07,.012));
     color=mix(color,ivory,sm(.916,.978,shine)+.681*rim+.253*mark(iris-.107,.028));
     color+=sorbet*(.076*gl+.09*freq(2.84*a,.19)*sm(.538,.468,r));
   }else if(shape==13||shape==14){
     color=mix(color,black,.436*sm(.063,-.093,shade));
     color+=.167*ivory*refl;
   }else{
     float halfTone=sm(.5,.501,u);
     if(score.z==2. || score.z==7.){
       float curve=.063*sin(v*12.1+seed*11.5);
       float width=(score.z==2.?.764:.672);
       float sc=abs(s.x+curve);
       float arch=sm(.151,.34,v)*sm(.967,.798,v);
       float open=width*(.718+.282*arch);
       if(sc<open && abs(sc-.139)>.031 && abs(sc-.481)>.014)discard;
     }
     color=mix(color,deep,.286+.551*halfTone);
     color=mix(color,ivory,min(1.,refl*.488+rim*.525+.793*mark(side-.806,.024)));
   }
   color=mix(color,dye[0],.51*sm(12.,44.,distanceZ));
 }
 frag=vec4(color,1.);
}