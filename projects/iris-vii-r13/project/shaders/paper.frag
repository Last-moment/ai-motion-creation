#version 410 core
in vec2 tex;
in vec3 P;
flat in int stock;
noperspective in vec3 corner;
uniform sampler2D fibres, postcard;
uniform vec3 vermilion,dark,lit,gold;
uniform vec4 control;             // memory / opacity / t / spec
uniform int cold;
uniform vec3 lens;                // offset source in negative
out vec4 final;
void main(){
  vec3 n=normalize(cross(dFdx(P),dFdy(P)));
  if(n.z<0.)n=-n;
  vec3 q=abs(n);
  vec3 dp=fwidth(corner)+.00002;
  vec3 border=corner/dp;
  float side=min(border.x,min(border.y,border.z));
  float edge=1.-smoothstep(.62,1.28,side);
  float foil=1.,printAmt=1.;
  int c=stock;
  vec3 co=lit;
  if(c==17 || c==18) {
    // The gravure is printed on four rigid fore/hind wings. Only the
    // engraving covers this stock. The empty paper is punched through.
    float stamp=texture(fibres,tex).r;
    float f=clamp((.972-stamp)*1.59,0.,1.);
    if(f<.017)discard;
    vec3 tone=mix(c==17?vermilion:gold,lit,.29+.71*abs(n.z));
    float v=pow(abs(dot(n,normalize(vec3(.37,-.03,.92)))),42.);
    vec3 c0=mix(dark,tone,.75+.24*(1.-stamp));
    c0=mix(c0,gold,v*.73);
    final=vec4(c0,f*control.y);return;
  }
  if(c==0)co=lit;
  if(c==1)co=dark;
  if(c==2)co=vermilion;
  if(c==3)co=mix(vermilion,dark,.49);
  if(c==4)co=mix(dark,lit,.39);
  if(c==5)co=gold;
  if(c==6)co=mix(lit,vermilion,.27);
  if(c==7)co=mix(dark,vermilion,.13);
  if(c==8)co=mix(lit,dark,.15);
  if(c==9){co=lit;foil=.04;printAmt=.0;}
  if(c>=10){
    vec3 raw=texture(postcard,tex*lens.xy+lens.z).rgb;
    co=mix(c==11?vermilion:lit,raw,control.x);
    if(c==12)co=mix(dark,raw.brg,control.x*.61);
    if(c==13)co=mix(lit,mix(dark,vermilion,raw.r),control.x);
    foil=.18;printAmt=.0;
  }
  vec3 light=normalize(vec3(-.63,-.3,.68));
  float f=dot(n,light);
  float face=.72+.28*f;
  float shine=pow(max(0.,dot(n,normalize(vec3(-.3,.08,1.)))),21.);
  float spec=pow(max(0.,dot(n,normalize(vec3(.03,.43,.91)))),11.);
  float grating=dot(tex,vec2(4.73,1.37))+.135*control.z;
  vec3 irid=.5+.5*cos(6.283*(grating+vec3(.18,.4,.68)+n.x*.42));
  float ruled=abs(fract(tex.y*185.+tex.x*64.)-.5);
  float hatch=(1.-smoothstep(.08,.25,ruled))*(1.-smoothstep(.3,1.1,length(fwidth(tex)*100.)));
  vec3 base=co*mix(1.,face,c>=10?.64:1.);
  base+=lit*(.018+.14*shine*foil+.035*q.y);
  base=mix(base,irid,.33*spec*control.w+.038*control.w);
  if(c>=10 && control.w>2.0){
    // Cold light on the outer planes. Copper in the centre still belongs
    // to the previous exposure.
    float val=dot(base,vec3(.212,.687,.101));
    float frost=smoothstep(.06,.39,q.x+.87*q.y);
    vec3 blue=mix(dark,mix(vermilion,gold,val*val),.04+.95*val);
    blue=mix(blue,lit,.23*shine+.24*pow(frost,3.));
    base=mix(base,blue,.025+.566*frost);
    base=mix(base,gold,.48*edge*frost);
  }
  if(cold==1 && c>=10){
    // An image in the centre face. Strongly oblique faces print a saturated
    // cold intaglio with one sharp ridge and a travelling reflected sky.
    vec3 goldsample=texture(postcard,tex).rgb;
    float grey=dot(goldsample,vec3(.3,.5,.2));
    vec3 e0=reflect(vec3(0.,0.,-1.),n);
    float stripe=.5+.5*cos(6.283185*(.65*e0.x+.3*e0.y+.016*control.z));
    float v1=.51*grey+.49*stripe;
    vec3 local=mix(vec3(.01,.035,.19),vec3(.025,.29,.849),smoothstep(.15,.42,v1));
    local=mix(local,vec3(.51,.979,1.),smoothstep(.48,.77,v1));
    local=mix(local,vec3(1.),smoothstep(.79,.895,v1));
    float glow=pow(max(.0,dot(e0,normalize(vec3(.469,-.824,.467)))),19.);
    vec3 inter=mix(vec3(.035,.052,.17),vec3(.457,.84,.98),smoothstep(.04,.81,grey));
    float seat=1.-smoothstep(.69,.97,length(q.xy));
    base=mix(local,inter,.247);
    base=mix(base,goldsample,.61*smoothstep(.93,.992,n.z)*control.x);
    base+=vec3(.86,1.,1.)*(glow*.762+edge*.588+.13*spec);
    base*=.84+.17*seat;
  }
  if(c!=9 && c<10){
    vec2 uv=vec2(tex.x,fract(2.*tex.y));
    float ink=texture(fibres,uv).r;
    if(c==2||c==1||c==7||c==3)base=mix(base,lit,.30*ink*printAmt);
    else base=mix(base,dark,.26*ink*printAmt);
    base=mix(base,dark,.13*hatch*printAmt);
  }
  // The per-triangle number carries a genuine fold edge.
  if(c<9)base=mix(base,c==1||c==7?gold:dark,.42*edge);
  if(c==5)base=mix(gold,lit,.52*abs(n.y));
  if(c==9)base=lit;
  final=vec4(base,control.y);
}