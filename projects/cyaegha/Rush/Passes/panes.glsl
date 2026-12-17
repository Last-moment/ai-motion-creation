in vec2 uv;
out vec4 frag;
uniform sampler2D vista;
uniform sampler2D printLayer;
uniform sampler2D etched;
uniform vec2 jitter;
uniform vec4 lyric; // clock, beat age, hit, group
uniform vec4 focus;
uniform vec3 inks[8];
float gray(vec3 c){return dot(c,vec3(.231,.672,.097));}
float band(float x,float w){
 float s=.68*clamp(fwidth(x),.00045,.007);
 return sm(w+s,w-s,abs(x))*min(1.,1.57*w/s);
}
float mintmark(sampler2D img,vec2 p){
 vec2 q=.5+p*vec2(1.,-1.);
 return texture(img,q).a*sm(.5,.497,max(abs(p.x),abs(p.y)));
}
vec3 getC(vec2 p){return texture(vista,uvOf(p)).rgb;}
vec3 getP(vec2 p){return texture(printLayer,uvOf(p)).rgb;}
vec3 hatch(vec3 c,vec2 p,vec3 a,vec3 b){
 float lum=gray(c);vec2 st=R(.629)*p*144.;
 float dot0=length(fract(st)-.5);
 float value=sm(.486,.391,dot0-.62*(lum-.361));
 return mix(a,b,.657*sm(.081,.799,lum)+.343*value);
}
float edge(vec2 p){
 vec2 d=vec2(1.44/res.y,0.);
 vec3 x=getC(p+d)-getC(p-d);vec3 y=getC(p+d.yx)-getC(p-d.yx);
 return sm(.069,.43,max(length(x),length(y)));
}
vec2 wedges(vec2 pos,float sides,float angle){
 float a=atan(pos.y,pos.x)+angle;
 float y=abs(mod(a+PI/sides,TAU/sides)-PI/sides);
 return length(pos)*vec2(cos(y),sin(y));
}
void main(){
 float u=lyric.x,age=lyric.y,hit=lyric.z;
 vec2 p=pt(uv)-jitter;
 vec3 shell=inks[4],dye=inks[2],glint=inks[5],base=inks[1],foil=inks[3];
 float signx=p.x>=.0?1.:-1.,signy=p.y>=.0?1.:-1.;
 vec3 canvas=getC(p);
 vec3 c=canvas;
 float stepU=floor(u+.5);
 if(u<.0){
  // The final engraved plate becomes a moving gutter.
  float e=sm(-46.,-28.,u);
  float release=sm(-12.,.2,u);
  float width=mix(1.131,.299,e)*(1.-release);
  float theta=.091+.097*e+.077*release;
  float center=(.143+.026*cos(.154*u))*e-.344*release;
  vec2 strip=R(theta)*(p-vec2(center,.0));
  float x=strip.x;
  float local=sign(x);
  float d=abs(x)-width;
  float offset=local*width;
  float entry=sm(-47.,-30.,u);
  vec2 pp=p;
  pp.x-=center;
  pp*=1.-.244*e;
  pp.x+=.226*e;
  vec3 plate=getP(pp);
  float ed=abs(x)-width-.35;
  vec2 side=p-vec2(offset+.147*local,.034*local);
  vec3 city=getC(vec2(-side.x*local,side.y));
  vec3 darkcity=hatch(city,p,vec3(.058,.037,.126),vec3(1.,.186,.273));
  vec3 brightcity=hatch(city,p,vec3(.073,.19,.222),vec3(.97,.81,.687));
  vec3 printcity=local>.0?brightcity:darkcity;
  vec3 expose=mix(printcity,canvas,release);
  if(d>.0)c=expose;else c=plate;
  if(d>.0 && d<.089*entry*(1.-release)){
   c=local<.0?glint:shell;
   c*=1.-.67*band(fract((strip.y+.0184*u)*22.5)-.5,.033);
  }
  c=mix(c,base,band(d,.009)*entry);
  c=mix(c,foil,band(d-.018,.0021)*entry);
  c=mix(c,glint,band(d+.012,.0013)*entry);
  c=mix(c,canvas,sm(-4.,-.15,u));
 }else if(u<144.){
  // Alternating reflected cuts. Both horizons meet at the middle of the same avenue.
  if(u>43.&&u<74.){
   float e=sm(43.,56.,u)*sm(74.,67.,u);
   float a=(.522-.374*e);
   float r=p.y+.073*p.x;
   float d=abs(r)-a;
   float s=sign(r);
   vec2 pp=vec2(-p.x*.885,-s*(abs(r)-a-.16)*1.228);
   if(d>.0)c=hatch(getC(pp),p,s>.0?base:inks[6],s>.0?glint:shell);
   if(d>.0 && d<.019)c=base;
   c=mix(c,foil,.95*band(d-.021,.0024));
  }
  if(u>=100.){
   float e=sm(100.,112.,u);
   vec2 delta=R(-.15)*(p-focus.xy);
   float line=abs(delta.y);
   float h=.113+.042*sin(.27*u);
   float b=sm(119.,142.,u);
   float d=line-h-.033*cos(delta.x*3.91+.047*u);
   vec2 pp=vec2(delta.x,-delta.y);
   float etch=edge(p);
   vec3 w=vec3(.961,.104,.276)*(.137+.522*gray(canvas))+.75*vec3(1.,.43,.52)*etch;
   vec3 inked=mix(mix(b>.36?vec3(.063,.037,.122):base,canvas,.111),w,.921);
   vec3 flip=hatch(getC(pp),p,dye,shell);
   float lane=sm(.008,-.005,d);
   if(stepU<124.)c=mix(c,flip,e*lane);
   c=mix(c,inked,e*(1.-(1.-b)*lane)*.967);
   c=mix(c,shell,.94*band(d,.0023)*e*(1.-b));
  }
 }else if(u<432.){
  // Two opposing vanishing points, with a cut down the binding.
  if(stepU<198. || (stepU>327. && stepU<360.)){
   float a=u<198.?sm(143.8,158.,u):sm(327.,338.,u);
   float b=u<198.?sm(199.,190.,u):sm(372.,358.,u);
   float t=a*b;
   float side=(u<198.?.41:.385)*t;
   vec2 n=p;
   if(u>327.){n=R(1.492+.092*sin((u-347.)*.041))*n;n*=vec2(1.17,.543);side*=.703;}
   vec2 q=vec2(abs(n.x),n.y);
   float ls=sign(n.x);
   q.x-=side;
   vec2 pass=R(-.173*t+.083*sin(u*.122))*q;
   pass.y*=.811;
   vec3 streaks=getC(pass);
   vec3 twins=mix(streaks,streaks.gbr,ls>.0?.13*t:.02);
   c=mix(canvas,twins,sm(.02,.581,t));
   float link=abs(n.x);
   c=mix(c,base,t*sm(.007,.004,link));
   c+=band(link-.006,.00091)*t*glint;
   // One punctuation on the common axis, with a forked tail.
   vec2 star=vec2(n.x,-.282+.0062*(u-144.)-n.y);
   float mark=abs(star.x*star.y)*265.+dot(star,star*vec2(44.,4.));
   c+=t*sm(.15,.022,mark)*shell;
  }else if((stepU>=198.&&stepU<217.)||(stepU>=359.&&stepU<398.)){
   float cIndex=u<217.?0.:1.;
   float gap=.0037;
   vec2 scale=vec2(1.777777,1.);
   float x=sin(.071*u);
   vec2 divide=vec2(.116*x,.048*cos(.087*u));
   float width=u<385.?1.:sm(398.,385.,u);
   vec2 side=sign(p-divide);
   vec2 v=abs(p-divide)/(.5*scale-side*divide);
   vec2 q=(v-.5)*scale;
   q.y*=side.y;
   q.x*=u<380.?1.:side.x;
   q=R(.094*x*side.y)*q*.892;
   vec3 frame=getC(q);
   float odd=side.x*side.y;
   if(odd>.0)frame=mix(frame,frame.brg,.19+.32*cIndex);
   else if(cIndex>.1)frame=mix(frame,frame.grb,.233);
   vec2 line=abs(p-divide);
   float seam=min(line.x,line.y);
   vec3 tiles=mix(frame,base,sm(gap+.002,gap,seam));
   tiles+=.616*foil*band(seam-gap,.0013);
   c=mix(c,tiles,width);
  }else if((u>251.&&u<288.)||u>=399.){
   float old=u<288.?252.:399.;
   float t=sm(old-1.,old+12.,u);
   vec2 z=focus.xy*(1.-t);
   vec2 s=wedges(p-z,u<288.?3.:4.,(.22-.017*(u-old)));
   vec2 path=R(u<288.?-.513:-.386)*s*vec2(.849,.704);
   vec3 folds=getC(path+focus.xy*.51);
   c=mix(c,folds,t);
   float e=mintmark(etched,R(.64-.021*(u-old))*(p-z)/(.89+.0283*(u-old)));
   c+=mix(foil,glint,.57)*e*t*.36;
  }
  // Hot emulsion on the two streak passages, a quieter platinum negative on the return.
  float value=maxc(c);
  if(u<=288.){
   float energy=sm(144.,159.,u)*sm(288.,281.,u);
   float gold=sm(196.,218.,u)*sm(258.,237.,u);
   c*=1.+energy*(.21+.22*sm(.115,.698,value))+.27*gold;
   c.g+=gold*(.147*c.r+.144*value);
   c.b*=1.-.361*gold;
   c+=sm(.11,.95,value)*inks[5]*(.043+.04*hit);
  }else if(u>325.){
   float e=sm(325.,355.,u)*sm(432.,416.,u);
   c=mix(c,c.brg*.21+(.791*c+.11*vec3(.69,.92,.997)*sm(.131,.68,value))*1.33,e);
  }
 }else{
  // Leave the main pass visible through the apertures.
  if((u>469.&&u<508.)||(u>603.&&u<643.)){
   float s=(u>603.?u-604.:u-470.);
   float turn=u>603.?-.168:.076;
   float t=sm(-1.,8.,s)*sm(38.5,28.,s);
   vec2 n=R(turn)*(p);
   float x=n.x;
   float y=n.y-.032*sin(.111*u);
   float d=abs(y)-(.635-.52*t);
   vec2 q=vec2(-x*.83+.043*sin(.1*u),(-abs(y)+.342)*1.123);
   if (d>.0){
    vec3 put=getC(q);
    vec3 tint=y>.0?vec3(.073,.054,.178):vec3(.13,.029,.163);
    vec3 top=y>.0?glint:foil;
    if(u>603.){tint=inks[6];top=y>.0?shell:glint;}
    c=mix(put,hatch(put,p,tint,top),u>603.?.779:.438);
   }
   c=mix(c,ink,sm(.012,.009,abs(d)));
   c+=band(d-.007,.0022)*(y>.0?glint:foil);
   c+=band(d+.015,.00079)*glint;
  }
  if((u>531.&&u<553.)||(u>666.&&u<684.)){
   float s=u>666.?u-666.:u-531.;
   float t=sm(.0,6.,s)*sm(22.,16.,s);
   float d=abs(p.x-.071*p.y+.108)-.651+.289*t;
   vec2 n=vec2(-p.x,p.y);
   vec3 plate=hatch(getC(n),p,base,foil);
   c=mix(c,plate,sm(.0,.006,d)*t);
   c+=band(d,.0027)*t*glint;
  }
 }
 if(u>704.){
  vec3 graphite=mix(vec3(.043,.039,.12),vec3(.045,.287,.312),.45*sm(.54,.0,abs(p.y)));
  graphite+=.327*vec3(.995,.911,.751)*mintmark(etched,R(.28+.01*(u-720.))*p/.958);
  c=mix(c,graphite,sm(708.,718.,u));
 }
 frag=vec4(c,1.);
}
