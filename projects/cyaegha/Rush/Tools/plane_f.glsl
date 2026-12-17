in vec2 uv;
in vec2 xy;
uniform sampler2D img;
uniform sampler2D bladeMask;
uniform int wipe;
uniform vec4 base; // opacity, exposure, saturation, contrast
uniform vec4 tone; // tint RGB, low lift
uniform vec4 trim; // screen edge clipping
uniform vec4 slant; // axis, low, high, feather
uniform vec4 box; // uv crop
uniform vec4 art; // thresholds
uniform vec4 misc;
uniform vec3 lo,hi;
uniform int effect;
uniform float roll;
out vec4 result;
vec3 inkplate(vec3 c,float l,vec2 p){
  vec3 z=vec3(dot(c,vec3(.229,.704,.067)));
  float a=sm(art.x-art.y,art.x+art.y,l);
  vec2 printuv=R(.72)*(p*art.z+roll);
  float b=length(fract(printuv)-.5);
  float nw=clamp(.5*art.z/res.y,.012,.35);
  float s=1.-sm(-nw,nw,b-(.08+.56*a));
  float halfTone=mix(a,s,art.w*sm(.79,.38,abs(a-.5)));
  return mix(lo,hi,halfTone);
}
// Signed-distance chrome enamel with a two-piece bevel and a touring softbox.
float boxGlow(float z,float s,float w){return 1.-sm(s,s+w,abs(z));}
vec4 foilFace(vec2 t,vec4 data) {
 float phase=misc.x, spec=misc.y;
 float a=data.a;
 if(a<.002)discard;
 float d=data.r;
 // normals are prefiltered over the flowing outlines, so the ridges roll over at a serif
 float lip= .94*(1.-sm(3.,37.,d));
 vec2 edge=vec2(-data.g,-data.b);
 vec2 q=t-vec2(.5);
 vec2 bulge=edge*(.237+.43*exp(-max(0.,d)*.009)+lip*1.61)+q*vec2(.33,-.23);
 bulge.x+=.144*sin(phase*4.+1.)+.097*sin(q.y*8.+.39);
 bulge.y+=.121*cos(phase*3.-1.)+.223*q.x-.044*sin(phase*6.+q.y*6.);
 vec3 N=normalize(vec3(bulge,1.));
 vec3 r=reflect(vec3(0,0,-1),N);
 float yy=r.y*.633+q.y*1.43+q.x*.46+.086*sin(r.x*3.4+q.y*4.8)+.18*phase-.127;
 float xx=r.x+.47*r.y+q.x*.49+.13*sin(r.z*6.6);
 float f=pow(1.-N.z,1.57);
 vec3 jet=vec3(.024,.024,.086),metal=vec3(.643,.708,.782);
 vec3 purple=vec3(.196,.158,.313),silver=vec3(.925,.968,1.);
 vec3 tintKey=mix(mint,vec3(.985,.231,.353),spec);
 vec3 under=mix(vec3(.782,.192,.293),vec3(.179,.894,.891),spec);
 vec3 c=mix(metal,silver,.45+.47*sin(yy*6.32+xx*.47));
 c=mix(c,vec3(.973,.837,.814),sm(.57,1.09,yy));
 c=mix(c,jet,mix(.45,.96,sm(-.278,.06,yy))*boxGlow(yy+.102,.047,.129));
 c+=silver*boxGlow(yy-.041,.009,.04);
 c+=vec3(.757,.898,1.)*boxGlow(yy+.291,.027,.205);
 c=mix(c,mix(jet,purple,.16),.91*boxGlow(yy-.5,.039,.092));
 c+=mix(silver,tintKey,.71)*boxGlow(yy-.431,.0,.03);
 c=mix(c,jet,.89*boxGlow(yy+.79,.074,.117));
 c+=tintKey*boxGlow(yy+.683,.002,.056)*.81;
 c=mix(c,tintKey,.47*boxGlow(xx-.846,.014,.187));
 c+=under*boxGlow(xx+.61,.016,.081)*.56;
 c+=vec3(.902,.994,.982)*boxGlow(xx+.457,.017,.045);
 c+=.7*silver*boxGlow(xx-.1,.003,.037);
 // Inlaid nail, then the narrow enamel edge
 c=mix(c,vec3(.036,.034,.126),.76*boxGlow(d-18.,1.2,2.));
 c+=boxGlow(d-12.,1.,2.71)*tintKey*.944;
 c=mix(c,mix(under,silver,.402),.84*(1.-sm(.3,5.3,d)));
 c+=mix(under,tintKey,.48)*(.377*f);
 float shine=xx*.041+q.x*.68+q.y*.46+.71-1.68*phase;
 c+=vec3(1.,.98,.953)*(.403*boxGlow(shine,.021,.21)+.781*boxGlow(shine,.006,.038));
 c+=vec3(.19,.224,.277)*(1.-lip);
 return vec4(c,a);
}
// Five treatments share the same exposure, timing marks and source frame.
vec4 editions(int k,vec2 t,vec4 s){
 float d=s.r;
 float beat=misc.x;int num=int(misc.y+.5);
 float size=max(fwidth(d),.45);
 float edge=1.-sm(5.0-size,5.0+size,d);
 float gleam=t.y*.68-t.x*.48-.78+beat*1.56;
 vec3 bruise=vec3(.036,.024,.113),gold=vec3(1.,.731,.343);
 vec3 hot=vec3(1.,.136,.161),ash=vec3(1.,.924,.808);
 vec3 sea=vec3(.114,.989,.941);
 float alpha=s.a;
 vec3 col=ash;
 if (k==20){
  if(s.a<.002)discard;
  float h=t.y+.401*t.x;
  bool mid=num==2;
  vec3 pos=mid?vec3(.025,.018,.083):vec3(1.116,1.052,.889);
  vec3 tone=mid?hot:vec3(.056,.963,.945);
  float hatching=(.5+.5*cos(460.*(t.x+.7*t.y)));
  float mark=sm(.87,.872,h);
  col=pos;
  if(h<.611)col=mix(col,mid?vec3(.107,.091,.19):vec3(.85,.94,.891),.57);
  col=mix(col,mid?hot:vec3(.63,.72,.782),.34*hatching*sm(.95,1.09,h));
  col=mix(col,mid?vec3(1.,.97,.847):vec3(.022,.015,.092),.87*(1.-sm(2.1,4.1,abs(d-24.))));
  col+=.12*boxGlow(gleam,.003,.054);
 }else if(k==21){
  if(s.a<.002)discard;
  vec2 q=t-.5;
  vec2 N=s.gb;
  float steep=exp(-max(0.,d)*.017);
  vec3 n=normalize(vec3(-N*(.54+steep*1.83)+q*.16,1.));
  float L=dot(n,normalize(vec3(-.42,-.57,.42)));
  vec3 plum=vec3(.225,.018,.09);
  vec3 shell=mix(vec3(.91,.307,.335),vec3(1.11,.95,.82),sm(.05,.89,1.-t.y+.13*sin(11.*t.x+beat*.42)));
  col=mix(plum,shell,.27+.72*sm(-.37,.57,L));
  float carve=sin(2.3*q.x+3.1*q.y+.4*sin(q.y*9.)+beat);
  float tooth=.5+.5*cos(415.*carve);
  col+=.061*tooth*sm(15.,53.,d)*vec3(1.,.597,.232);
  col+=pow(max(0.,L),26.)*vec3(1.19,.992,.747);
  col+=.446*vec3(.91,.944,.899)*boxGlow(q.x+.32*q.y+.02*N.y-.08*sin(beat*5.),.002,.032);
  float contour=boxGlow(d-16.,9.,4.15);
  float graze=clamp(.37+.42*sin(32.*t.y+2.*N.x+beat*4.)+.163*L,.0,1.);
  vec3 brass=mix(vec3(.48,.146,.071),vec3(1.59,1.32,.769),graze);
  col=mix(col,brass,contour);
  col=mix(col,vec3(1.129,.973,.836),.9*boxGlow(d-32.,1.8,3.12));
  col+=.21*vec3(1.,.68,.33)*boxGlow(gleam,.042,.137);
  col=mix(col,vec3(.265,.037,.083),edge);
 }else if(k==22){
  if(d< -74.)discard;
  float x=t.x,y=t.y;
  float far=1.-sm(-.7,.7,d);
  vec3 aquamarine=vec3(.133,1.182,1.211);
  vec3 bank=vec3(.006,.045,.128);
  float pulse=sm(-.91,.93,cos(12.*y+8.*x-6.8*beat));
  float c0=(1.-sm(2.1,4.8,abs(d-7.)));
  float line=abs(fract((d-3.)/23.)-.5)*23.;
  float band=(1.-sm(1.62,3.31,line));
  float fine=exp(-line*.31);
  col=mix(bank,vec3(.066,.235,.318),.37+.44*pulse);
  col+=(.069+.106*pulse)*aquamarine;
  col+=mix(vec3(.052,.66,.772),aquamarine,pulse)*(.792*band+.428*fine);
  col+=vec3(.69,1.,1.)*c0;
  float core=boxGlow(d-121.,2.,4.4);
  col+=mix(vec3(1.3,.485,.345),vec3(1.63,1.49,1.21),pulse)*core;
  float beam=boxGlow(gleam,.004,.135);
  col+=.46*beam*aquamarine;
  if(d<1.25){
   col=mix(col,aquamarine*.753,far);
   alpha=max(alpha,.653*exp(.057*d));
  }
 }else{
  if(s.a<.002)discard;
  // black enamel, chased gold contours and mother of pearl edge
  vec2 q=t-.5;
  vec3 N=normalize(vec3(-s.gb*(.44+1.32*exp(-max(.0,d)*.043)),1.));
  float H=dot(N,normalize(vec3(-.31,-.48,.56)));
  vec3 blade=vec3(.052,.035,.075);
  float waves=cos(.74*t.x+13.*t.y+cos(4.*t.x)+beat*1.034);
  col=mix(vec3(.018,.011,.05),vec3(.278,.037,.118),.42+.36*waves);
  col+=vec3(.367,.251,.352)*pow(max(0.,H),12.);
  float U=sm(-.661,.96,sin(t.y*17.+4.6*N.y-1.7*beat)+N.x*.643);
  vec3 goldLeaf=mix(vec3(.664,.227,.121),vec3(1.404,1.151,.707),U);
  float ramp=1.-sm(13.,19.,d);
  col=mix(col,goldLeaf,ramp);
  col+=goldLeaf*.7*boxGlow(d-29.,1.1,2.7);
  col+=vec3(.91,.716,.568)*.55*boxGlow(d-4.,.7,1.91);
  col+=.297*boxGlow(gleam,.016,.069)*gold;
  if(num!=2)col+=vec3(.086,.017,.038);
 }
 return vec4(col,alpha);
}
void main(){
 vec2 p=pt(gl_FragCoord.xy/res);
 if(p.x<trim.x||p.x>trim.z||p.y<trim.y||p.y>trim.w)discard;
 vec2 q=R(slant.x)*p;
 float a=sm(slant.y-slant.w,slant.y,q.x)*sm(slant.z+slant.w,slant.z,q.x);
 if(wipe!=0){
   vec2 wuv=uvOf(p);
   float m=texture(bladeMask,vec2(wuv.x,1.-wuv.y)).r;
   a*=wipe==1?sm(.024,.965,m):1.-sm(.024,.965,m);
 }
 if(a<.0001)discard;
 vec2 t=uv*box.zw+box.xy;
 if(effect==10){
   vec2 cell=fract((uv-.5)*misc.xy+.5);
   t=cell*box.zw+box.xy;
   a*=sm(0.,.008,min(cell.x,cell.y))*sm(1.,.992,max(cell.x,cell.y));
 }
 vec4 s=texture(img,t);
 if(effect>=20){
  vec4 col=editions(effect,t,s);
  float qA=clamp(a*base.x*col.a,0.,1.);
  result=vec4(col.rgb*tone.rgb*base.y*qA,qA);
  return;
 }
 if(effect==14){
  vec4 z=foilFace(t,s);
  float cov=clamp(a*base.x*z.a,0.,1.);
  result=vec4(z.rgb*base.y*tone.rgb*cov,cov);
  return;
 }
 if(effect==15){
  float edge=max(0.,s.r-misc.x);
  float B=1.-sm(1.,3.5,abs(s.r-misc.x));
  float cov=clamp(a*base.x*B,0.,1.);
  result=vec4(hi*cov,cov);
  return;
 }
 if(effect==16){
  float cov=clamp(sm(.12,.82,s.r)*base.x*a,0.,1.);
  result=vec4(hi*cov,cov);
  return;
 }
 vec3 c=s.rgb/max(.003,s.a);
 float l=dot(c,vec3(.246,.679,.075));
 c=mix(vec3(l),c,base.z);
 c=(c-.42)*base.w+.42;
 if(effect==1)c=inkplate(c,l,p);
 else if(effect==2)c=hi;
 else if(effect==3){
   c=mix(c,inkplate(c,l,p),misc.x);
 }else if(effect==4){
   vec2 coords=(uv-.5)*2.;
   a*=1.-sm(misc.x,misc.x+.01,length(coords));}
 else if(effect==5){
   vec2 u=t;
   float t0=dot(c,vec3(.24,.675,.085));
   float z=.0012;
   vec3 offset=texture(img,t+vec2(z,z)).rgb-texture(img,t-vec2(z,z)).rgb;
   float lim=length(offset);
   c=mix(lo,hi,sm(.051,.47,lim)*.81+.4*l);
 }else if(effect==6){
   vec2 Q=R(misc.w)*(p-misc.xy);
   a*=sm(misc.z+.001,misc.z,length(Q));
 }else if(effect==7){
   float m=sm(art.x,art.y,l);
   c=mix(lo,hi,m);
   a*=sm(.0,.26,l);
 }else if(effect==8){
   vec2 q=R(misc.z)*(p-misc.xy);
   float d=length(q);
   float phase=atan(q.y,q.x)-d*.86;
   float edge=misc.w*(.82+.27*sqrt(.501+.5*cos(5.*phase))+.061*sin(10.*phase+1.83)+.018*noise(q*64.));
   float feather=.0034+.011*d;
   a*=1.-sm(edge-feather,edge+feather,d);
 }else if(effect==9){
   vec2 u=R(misc.z)*(p-misc.xy);
   float z=u.y+.024*sin(u.x*2.9);
   a*=sm(misc.w+.001,misc.w,abs(z));
 }
 if(effect==12||effect==13||effect==8){
    vec2 du=vec2(1./631.,0.),dv=vec2(0.,1./633.);
    vec3 halo=(texture(img,t-du).rgb+texture(img,t+du).rgb+texture(img,t-dv).rgb+texture(img,t+dv).rgb)*.25;
    c+=clamp((s.rgb-halo)*.455,-.083,.074);
    if(effect==12){
       float side=min(uv.x,1.-uv.x);
       float e=side+.038*(noise(uv*32.)-.5)+.016*(noise(uv*109.)-.5);
       float m=sm(.014,.093,e)*sm(.001,.056,min(uv.y,1.-uv.y));
       a*=mix(1.,m,misc.x);
    }
 }
 if(effect==11){c=hi;a*=(1.-sm(.35,1.,length(uv-.5)*2.));}
 c=max(c*tone.rgb*base.y+tone.a,0.);
 float alpha=clamp(s.a*base.x*a,0.,1.);
 result=vec4(c*alpha,alpha);
}