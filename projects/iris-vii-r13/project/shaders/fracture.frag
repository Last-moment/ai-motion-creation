#version 410 core
in vec2 UV;
in vec2 XY;
uniform sampler2D prior;
uniform sampler2D silk;
uniform vec4 mode;       // kind (0 slit-scan, 1 pearl, 2 ink etch, 3 time-warp gate)
uniform vec4 shade;      // t in frames since start, bands, phase, real opacity
uniform vec4 inertia;    // crop x, crop y, scale x, scale y
uniform vec3 pigment,stock,glare;
uniform vec3 hue;
out vec4 print;
float hash(vec2 p){
  vec3 q=fract(p.xyx*vec3(.1527,.1289,.1351));q+=dot(q,q.yzx+38.3);
  return fract((q.x+q.z)*q.y);
}
float noise(vec2 p){
  vec2 q=floor(p),w=fract(p);
  w=w*w*(3.-2.*w);
  return mix(mix(hash(q),hash(q+vec2(1,0)),w.x),mix(hash(q+vec2(0,1)),hash(q+1.),w.x),w.y);
}
void main(){
 vec2 q=(UV-.5)*2.;
 float t=shade.x,p=shade.z;
 float alpha=shade.w;
 vec3 col=stock;
 vec2 uv=UV*inertia.zw+inertia.xy;
 float tau=6.28318531;
 if(mode.x<-.5){
   // q is relative to the postmark. Each exposure keeps its own region
   // of the fold. The envelope contracts from the outermost fringes.
   float k=mode.y,N=mode.z;
   vec2 d=UV-inertia.xy;
   float drift=inertia.z,open=inertia.w;
   float x=-d.x;
   float y=d.y-.19*d.x+(.111*sin(4.3*x+1.1*drift)-.059)*smoothstep(-.08,.39,x);
   float shell=length(vec2(d.x*1.32,d.y));
   float axis=atan(y,.35+x);
   float curved=x+.52*y*y-.088*sin(10.9*y+2.48*drift)+.086*sin(4.17*x+6.37*y);
   float sub=curved*shade.y+drift*11.7+sin(21.71*y+7.1*x)*.48;
   float id=mod(floor(sub),N);
   if(id!=k)discard;
   float r=fract(sub);
   float strand=sin(49.*y+4.6*x+4.7*drift);
   float radius=(.202+.122*open+.061*strand)*(1.-smoothstep(.287,.811,x)*.733);
   float tip=.43+.103*strand+.157*open+.103*sin(83.*y+2.2*x);
   float md=smoothstep(-.142,-.037,x)*(1.-smoothstep(tip-.16,tip+.017,x));
   md*=1.-smoothstep(radius-.039,radius+.039,abs(y));
   md*=smoothstep(.067,.222,shell);
   md*=smoothstep(.015,.073,UV.y)*(1.-smoothstep(.913,.985,UV.y));
   md*=smoothstep(.014,.114,UV.x)*(1.-smoothstep(.933,.99,UV.x));
   md*=smoothstep(151.,217.,XY.x)*(1.-smoothstep(737.,867.,XY.y));
   if(md<.001)discard;
   vec2 ip=UV+vec2(-.05-.15*drift+.014*(.5-r),.067*(k/N-.5)+.078*sin(2.78*r+6.8*x));
   ip.y+=.162*axis;
   vec3 raw=texture(prior,clamp(ip,.001,.999)).rgb;
   float stamp=1.-smoothstep(.013,.014+fwidth(sub)*.71,r);
   col=mix(raw,mix(glare,stock,raw.g),.123*(1.-k/N));
   col=mix(col,glare,.643*stamp);
   alpha*=md;
 }else if(mode.x<.5){
   float k=mode.y,N=mode.z;
   float spacing=shade.y;
   float angle=mode.w;
   float sub=(UV.x*spacing+(UV.y-.5)*angle+sin(UV.y*5.3+t*.018)*1.25+p*N);
   float i=mod(floor(sub),N);
   if(i!=k)discard;
   float r=fract(sub);
   uv.x+=(.5-r)/spacing*.51;
   uv.y+=.08*(k/N-.5)+.036*sin(r*3.141+UV.x*3.8);
   vec3 raw=texture(prior,clamp(uv,.001,.999)).rgb;
   col=mix(raw,mix(pigment,stock,raw.g),.27*(1.-k/N));
   col+=.035*hue*sin(r*tau);
   col=mix(col,glare,.74*(1.-smoothstep(.005,.005+fwidth(sub),r)));
 }else if(mode.x<1.5){
   // Light travels through a scalloped sheet, inner and outer rays sample
   // different coordinates in the prior exposure. Wavelengths have their own index.
   float a=atan(q.y,q.x);
   float radius=length(q);
   float folds=mode.y;
   float ripple=cos(folds*a+p*1.47);
   float r=radius+.021*ripple*radius*radius*radius+.037*sin(5.*a-p)*radius*radius;
   if(r>1.001)discard;
   alpha*=1.-smoothstep(.994,1.,r);
   float z=sqrt(max(0.,1.-r*r));
   vec3 n=normalize(vec3(q,z)+vec3(.08*sin(p+3.*a),.127*sin(p-a*7.)*r,0.));
   vec3 l=normalize(vec3(.52*cos(p)-.27,-.56,.61));
   vec3 refracted=refract(vec3(.0,.0,-1.),n,.66);
   vec3 tint=cos(tau*(vec3(.03,.385,.713)+dot(n,l)*1.18+.17*ripple*r+.33*z+p*.16))*.45+.55;
   vec3 k=vec3(0.);
   for(int j=0;j<3;j++){
      vec2 offset=refracted.xy*(.49-z*.366+mode.w*float(j));
      vec2 b=uv+offset+vec2(.026*sin(7.*a+p),.018*cos(5.*a))*r*r;
      k[j]=texture(prior,clamp(b,.006,.994))[j];
   }
   float lit=max(0.,dot(n,l));
   float fres=1.-n.z;
   float split=pow(.5+.5*cos(r*33.-p+1.6*a),5.);
   float wire=pow(.5+.5*cos(r*77.-p+2.*ripple),10.);
   // Low-order shell caustic. The earlier plate is visible through the
   // relatively flat core. The more curved outer third has denser interference.
   float blue=dot(k,vec3(.23,.69,.08));
   vec3 pearlBase=mix(mix(pigment,glare,.37),stock,.16+.61*blue);
   float band=clamp(dot(tint,vec3(.39,.34,.27)),0.,1.);
   vec3 opal=mix(mix(glare,hue,band),tint,.29+.32*fres);
   float mantle=.13+.38*smoothstep(.32,.87,r)+.05*ripple;
   vec3 fall=mix(pearlBase,opal,clamp(mantle*mode.z,.04,.91));
   col=fall*(.72+.239*lit)+opal*.15;
   col+=pow(lit,69.)*stock*.84+.33*pow(fres,2.)*glare+wire*.118*tint+split*lit*.068;
   vec2 rimLight=q-vec2(-.32+.14*cos(p*.72),-.45);
   col+=pow(max(0.,1.-length(rimLight*vec2(.66,1.7))),8.)*.55*hue;
   col+=.134*hue*pow(max(0.,q.y*.7+q.x*.41),3.);
   col=mix(col,stock,smoothstep(.985,.994,r));
 }else if(mode.x<2.5){
   // The receptive field measures the local normal of the actual engraving.
   // Each engraved line feeds separately displaced rivulets, flight time and
   // eroded-edge illumination. A blank piece of paper does not grow veins.
   vec2 unit=vec2(1.)/vec2(textureSize(silk,0));
   vec2 loc=uv;
   float cells=shade.y;
   float y=uv.y+.19*uv.x;
   float g=noise(vec2(uv.x*cells*.15,uv.y*7.+.018*t));
   float seed=hash(floor(vec2(uv.x*cells,y*29.)));
   float reach=mode.y;
   float etch=mode.z;
   float a=uv.x-.124*sin(11.*y)+.13*(g-.5)+.05*seed;
   float melt=smoothstep(p-.09,p+.09,a);
   if(mode.w<-.1)melt=1.-melt;
   float edge=4.*melt*(1.-melt);
   float wiggle=sin(10.*y+7.*g+.037*t);
   vec2 flowUV=vec2(-.075+wiggle*.061,.32+.14*g);
   vec2 homes=uv+flowUV*reach*(1.-melt)*(.19+.79*seed);
   vec2 normal=vec2(texture(silk,homes+vec2(unit.x*2.,0)).r-texture(silk,homes-vec2(unit.x*2.,0)).r,texture(silk,homes+vec2(0,unit.y*2.)).r-texture(silk,homes-vec2(0,unit.y*2.)).r);
   vec2 water=homes+.028*etch*edge*vec2(normal.y,-normal.x);
   float Y=texture(silk,water).r;
   float ink=clamp((1.-Y)*1.28,0.,1.);
   float fibre=noise(water*vec2(87.,23.)+vec2(.07*t,0.));
   float heat=.73*edge+.17*length(normal);
   col=mix(pigment,glare,smoothstep(.0,.79,heat));
   col=mix(col,hue,smoothstep(.36,.92,fibre)*edge);
   alpha*=ink*(.97*melt+edge*.8+.41*(1.-melt)*step(.62,seed));
 }else{
   // A luminous radial exposure slit moving through the print.
   float spoke=shade.y;
   float d=length(q),a=atan(q.y,q.x)/tau+.5;
   float slot=fract(a*spoke+p);
   float hole=length(q*vec2(.85,1.));
   vec2 ray=vec2(cos(a*tau),sin(a*tau));
   float y=.5+.5*cos((a+mode.z*.004*t+p*.021)*spoke*tau);
   vec3 under=texture(prior,clamp(uv+ray*mode.y*(y-.5)*d,.01,.99)).rgb;
   float w=pow(y,11.)*smoothstep(.01,.31,d);
   col=mix(under,glare,w*.48);
   alpha*=smoothstep(.22,.52,hole)*(1.-smoothstep(.85,1.31,d));
 }
 print=vec4(col,alpha);
}