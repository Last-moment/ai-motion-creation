in vec2 uv;
out vec4 frag;
uniform sampler2D nocturne;
uniform sampler2D saya;
uniform sampler2D engraving;
uniform sampler2D botanical;
uniform vec4 gaffer;
uniform vec4 at;
uniform vec4 tail;
uniform vec2 jitter;
float pin(float x,float width){
 float a=clamp(fwidth(x)*.558,.00018,.008);
 return sm(width+a,width-a,abs(x))*min(1.,1.57*width/a);
}
float stamp(sampler2D tex,vec2 q){
 return texture(tex,.5+vec2(q.x,-q.y)).a*sm(.5,.495,max(abs(q.x),abs(q.y)));
}
float luma(vec3 x){return dot(x,vec3(.241,.664,.095));}
float glitter(vec2 p){
 float rad=max(.00024,length(p));
 float cross0=pow(abs(p.x*p.y)*4.1,.62);
 return 1.44*sm(.168,.018,rad*.163+cross0)+.411*exp(-rad*7.1);
}
vec3 turn(vec3 x,vec3 a,vec3 b,float f){
 float s=sm(.051,.919,luma(x));
 return mix(x,mix(a,b,s),f);
}
vec4 tracing(vec2 t){
 vec4 s=texture(saya,t);
 float edge=sm(.5,.491,max(abs(t.x-.5),abs(t.y-.5)));
 return s*edge;
}
vec3 profile(vec3 behind,vec2 p,vec2 t,vec2 focus0,vec2 glint0,float h,float v,float draw){
 vec4 raw=tracing(t);
 float mask=sm(.002,.961,raw.a);
 vec3 hair=raw.rgb/max(.002,raw.a);
 float n=dot(hair,vec3(.216,.625,.159));
 vec2 dx=vec2(.00191,.0);
 float above=tracing(t+vec2(-.0034,-.0049)).a;
 float upper=tracing(t+vec2(-.00621,-.013)).a;
 float along=tracing(t+vec2(.00415,.0063)).a;
 float lim=clamp(mask-above,.0,1.);
 float second=clamp(mask-upper,.0,1.);
 float limb=clamp(mask-along,.0,1.);
 float hi=sm(.473,.91,n);
 vec2 rel=p-focus0;
 float falloff=exp(-4.21*length(rel));
 float move=sm(152.,207.,h);
 float sky=sm(.512,-.271,-p.y);
 float reflected=sm(.216,.0,abs(rel.y+.483*rel.x-.071-.719*sm(218.,261.,h)));
 float edgeLight=sm(-.293,.261,rel.y+.376*rel.x);
 float lo=sm(.061,.246,n);
 float eye=exp(-49.*length(rel));
 vec3 lightBlue=vec3(.619,.973,.926);
 vec3 pink=vec3(.934,.216,.447);
 vec3 blue=vec3(.161,.399,.871);
 vec3 midnight=vec3(.035,.036,.136);
 vec3 shade=mix(midnight,vec3(.243,.139,.423),sm(.317,.911,n));
 vec3 c=hair*mix(vec3(.161,.247,.389),vec3(.998,.961,1.001),move);
 c+=mix(shade*.664,shade*.193,move);
 c*=.647+.388*sky;
 c=mix(c,midnight,(1.-sky)*.286);
 c+=lightBlue*(.042*hi*sky+.084*falloff*reflected+.043*sky*reflected);
 c+=vec3(.0,.203,.266)*sm(.27,.647,n)*sm(.084,.349,rel.x)*.668;
 c+=blue*sm(.22,.924,n)*.03;
 c*=.981-.113*sm(.589,.873,n)*sky;
 c+=vec3(.496,.836,.982)*lim*.628;
 c+=second*lightBlue*(.066+.174*edgeLight);
 c+=limb*pink*(.291+.31*reflected);
 float iris=sm(-.071,.001,hair.g-hair.r)*sm(.042,.013,length(rel))*sm(.16,.446,n);
 c+=iris*glitter((p-focus0)/(.014+.019*sm(169.,214.,h)))*mix(ice,lightBlue,.45)*.52;
 c+=eye*lightBlue*.041*iris;
 c=mix(c,mix(vec3(.024,.097,.192),vec3(.246,.912,.814),sm(.141,.803,n)),.473*iris*move);
 // A dulled ink impression on the side away from the moon.
 float tram=sm(.377,.073,n)*.245;
 vec2 st=R(.413)*p*173.;
 c*=1.-tram*sm(.491,.28,length(fract(st)-.5));
 c+=behind*(.042+.207*(1.-move))*(1.-.783*falloff);
 vec3 backlight=behind*vec3(.447,.717,.882)+.069*blue;
 c=mix(c,backlight,.028+.106*(1.-sky));
 float edgeglow=sm(.311,.876,tracing(t-vec2(-.004,.002)).a)*(1.-mask);
 vec3 comp=mix(behind,c,mask*draw);
 comp+=vec3(.829,.177,.438)*edgeglow*.161*draw;
 return comp;
}
void main(){
 vec2 p=pt(uv)-jitter;
 vec3 field=texture(nocturne,uv).rgb;
 float h=gaffer.x,hit=gaffer.y,reveal=gaffer.z,arrival=gaffer.w;
 float crest=sm(219.,273.,h);
 vec2 eye=at.xy;
 vec2 tt=vec2(.605,.332)+R(-at.w)*(p-at.xy)*vec2(1.,-1.)/at.z;
 float t=sm(146.,284.,h);
 vec3 c=field;
 float power=sm(138.,177.,h);
 float sidelight=sm(186.,227.,h);
 vec2 sun=vec2(-.263-.173*t,.016+.098*sin(.032*h-.713));
 vec2 star=tail.xy;
 vec2 q=p-sun;
 vec2 e=R(.017*(h-147.))*q;
 float r=length(q);
 float a=atan(q.y,q.x);
 float k=.321+.102*sm(154.,241.,h);
 float edge=abs(r-k);
 vec3 salt=vec3(.744,.981,1.);
 vec3 amber=vec3(1.,.68,.461);
 vec3 warm=vec3(1.,.181,.416);
 vec3 cobalt=vec3(.247,.409,1.);
 float ring=pin(edge,.0014)+pin(r-k-.019,.00074);
 float shadow=sm(k+.015,k-.195,r);
 float starched=stamp(engraving,e/(k*2.249));
 float orbit=pin(cos(a*113.+.021*h),.213)*sm(.015,.003,edge);
 float seal=stamp(botanical,R(.193-.007*h)*q/(k*1.779));
 vec3 beam=mix(ice,amber,.188+.693*t);
 c=mix(field,field*vec3(.371,.593,.907)+cobalt*.075,power*shadow*.643);
 c+=power*(ring*.386+starched*.219+orbit*.312+seal*.138)*beam;
 c+=power*(.076+.028*hit)*exp(-8.92*edge)*salt;
 // Color trails from a single off-axis point. The star crosses these engraved circles.
 float v=length(p-star);
 vec2 dir=R(tail.z)*(p-star);
 vec3 glint=mix(vec3(.393,.77,.984),amber,t);
 c+=glint*exp(-5.11*v)*(.428+.133*hit)*power;
 c+=beam*glitter(dir/.059)*power;
 c+=glint*exp(-204.*abs(dir.y)-3.42*abs(dir.x))*power*.399;
 c=profile(c,p,tt,eye,star,h,t,reveal);
 // The leading line changes direction once and wipes to the light paper of the coda.
 float drift=sm(146.,245.,h);
 float stroke=sm(153.,187.,h);
 float fly=sm(232.,280.,h);
 float sky=sm(213.,271.,h);
 float head=-.123+.431*sin(.017*h+.14);
 float y0=mix(-.444+.041*drift+.437*sky,.014,fly);
 float s=(.128+.202*sm(162.,246.,h))*(1.-fly);
 float wobble=s*sin(4.019*p.x-.037*h+.67)+.224*p.x*(1.-fly);
 float curve=y0+wobble;
 float trail=p.y-curve;
 float spread=.002+.146*(1.-fly)*(.513+.397*cos(p.x*3.677-.037*h));
 float d=abs(trail)/spread;
 vec3 flash=mix(cobalt,amber,sm(.0,.513,cos(.048*h+3.*p.x)));
 float stroke0=.0;
 float grouping=sm(-.04,.007,cos(.024*h+3.732*p.x));
 float wire=pin(trail,.0015+.0012*hit)*.953;
 for(int j=1;j<=8;j++){
  float a=float(j);
  float v=sin(a*4.671+p.x*(1.57+a*.156)+a+.034*h);
  float d2=trail-v*spread*(a*.147);
  float w=(.00127+.000386*sin(.017*h+a))*(1.-.06*a);
  stroke0+=pin(d2,w)*(.598+.317*sin(2.*a+p.x-.054*h));
 }
 c+=stroke*(wire+stroke0*.854)*(flash*.783+salt*.183);
 c+=stroke*flash*.15*exp(-d*1.03);
 // A wide flash sweeps the line closed from left to right.
 float wave=sm(251.,284.,h);
 float centre=-1.13+2.387*sm(250.,286.,h);
 float xx=centre-p.x;
 float open=.646-wave*.851-.145*xx*wave;
 float aperture=sm(open+.045,open-.007,abs(trail));
 float opacity=(1.-sm(248.,257.,h)) + sm(248.,257.,h)*aperture;
 float light=sm(232.,260.,h);
 float dust=sm(287.,283.,h);
 vec3 blueLight=vec3(.32,.95,.956);
 c+=vec3(.651,.897,.976)*sm(247.,267.,h)*exp(-7.892*abs(trail));
 c+=amber*glitter(vec2(xx*.42,trail)/(.084+.144*wave))*light;
 c+=salt*light*(.61*exp(-29.*abs(abs(trail)-open)));
 opacity*=sm(282.,276.,h);
 float wake=sm(256.,287.,h);
 float residual=trail+.037*(1.-wake)*sin(3.*p.x-h*.041)+.0232*(1.-wake)*p.x;
 float dist=abs(residual);
 float height=.00073+.023*sm(286.,266.,h);
 float drop=-1.426+2.621*sm(260.,287.,h)-p.x;
 float sweep=exp(-60.*dist)*light*sm(288.,282.,h)*sm(-.317,.351,-drop);
 // Leave exactly the same paper on the last frame, including its grain and the sky gradation.
 vec3 after=mix(vec3(.011,.129,.244),vec3(.926,.065,.218),sm(.007,-.003,residual));
 vec3 rgb=c*opacity;
 float left=mix(.0,1.,sm(265.,277.,h));
 float narrow=(.869*pin(residual,height)+.581*pin(trail-.005*(1.-fly),.0021)+.425*pin(residual-.011,.0011))*sm(-.124,.149,-drop);
 float veil=clamp((.29*sweep+narrow*left*dust)*(1.-opacity),.0,1.);
 rgb+=after*veil;
 opacity+=veil;
 frag=vec4(rgb,clamp(opacity,0.,1.));
}