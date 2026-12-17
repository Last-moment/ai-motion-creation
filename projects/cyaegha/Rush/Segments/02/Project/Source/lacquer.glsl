in vec2 uv;in vec2 xy;
out vec4 frag;
uniform sampler2D stamp,lace,region;
uniform vec4 vinyl;  // rotation, light direction, amount of etching, cyan
uniform vec4 printP; // macro varnish, lamp, iris, shadow
float rim(float v,float u,float w,float g){
 return (1.-sm(w-g,w+g,abs(v-u)))*min(1.,w/g);
}
float lustre(float d,float width){return exp(-sq(d/width));}
void main(){
 vec2 p=(uv-.5)*2.;p.y=-p.y;
 float r=length(p),a=atan(p.y,p.x);
 float g=max(fwidth(r)*.57,.00016);
 if(r>1.+g)discard;
 vec2 X=R(-vinyl.x)*p;
 vec2 st=X*vec2(.5,-.5)+.5;
 vec2 n=p/max(.00001,r);
 float Y=a-vinyl.y;
 float key=sin(Y);
 float W=sin(Y*2.-.39);
 float tangent=cos(Y)*.94;
 float led=sin(Y+.035*cos(7.*r+F*.012));
 float diff=pow(.5+.5*cos(Y-.42),4.);
 float K=sin(Y*3.+.51)*.5+.5;
 float film=noise(X*8.)*.14+noise(X*47.)*.03;
 float stri=.31+noise(vec2(r*193.,r*21.))*.7;
 float freq=1.-sm(.00068,.00451,g);
 float wave=cos(r*2444.041-a+vinyl.x+.033*sin(a*17.81+r*371.))*.5+.5;
 float grooves=.2+.8*(.5+(wave-.5)*freq);
 float tone=.86+.098*cos(r*36.)+.028*sin(r*336.);
 vec3 blue=vec3(.082,.291,.358);
 vec3 burgundy=vec3(.35,.047,.134);
 vec3 gold=vec3(.985,.622,.415);
 vec3 ribbon=vec3(.072,.066,.106)+vec3(.085,.036,.062)*film;
 float spec=lustre(led,.238)*.34+lustre(led+.026,.055)*.36+lustre(key-.08,.009)*.44+lustre(key-.16,.03)*.15+lustre(key-.12,.006)*.36;
 float dim=.51+.49*cos(Y);
 vec3 chrome=mix(vec3(.31,.49,.56),vec3(1.22,.872,.835),dim);
 float facet=smoothstep(.1,.23,abs(W))*.62+.37;
 vec3 c=ribbon*tone*(grooves+.68)+mix(burgundy,blue,vinyl.w)*(.183+.28*K)*facet;
 c+=spec*(.58+.28*stri)*(.52+grooves)*chrome;
 c+=blue*lustre(W,.14)*.329+burgundy*lustre(sin(Y+.761),.443)*.459;
 c+=mix(vec3(.92,.514,.62),ice,vinyl.w)*lustre(sin(Y+.953),.026)*.176;
 c+=.119*noise(X*666.)*vec3(.22,.38,.36);
 float track=0.;
 for(int i=0;i<5;i++){
  float v=.475+.08*float(i)+pow(float(i)*.01,1.21)*.55;
  track+=rim(r,v,.006,g)*.34+rim(r,v+.009,.0016,g)*.617;
 }
 c*=1.-.887*track;
 c+=.12*ecru*rim(r,.877,.00092,g)+.3*gold*rim(r,.964,.00112,g);
 float inner=.397;
 float zone=sm(.852,.856,r);
 vec4 lacecol=texture(lace,st);
 vec4 ridge=texture(lace,st+vec2(.0006,-.0006));
 c=mix(c,c*.4+vec3(.054,.018,.042),zone*.575);
 float arc=sm(.786,.864,r)+.81*sm(.52,.446,r);
 float engrave=vinyl.z*(.22+.8*arc);
 c=mix(c,vec3(.012,.009,.029),ridge.a*engrave);
 c=mix(c,mix(vec3(.55,.314,.198),vec3(1.43,1.25,1.024),spec*1.2+.215*grooves),lacecol.a*engrave*(.513+.39*dim));
 vec2 labelUV=X/inner*vec2(.5,-.5)+.5;
 vec4 lab=texture(stamp,labelUV);
 vec3 inkprint=lab.rgb+.135*ice*lustre(led,.248);
 inkprint*=.875+.244*diff+.114*noise(X*531.);
 c=mix(c,inkprint,sm(inner+g,inner-g,r));
 float e=rim(r,inner+.012,.0058,g)+rim(r,inner-.007,.0029,g)+rim(r,.976,.0026,g)+rim(r,.992,.0048,g);
 vec3 trim=mix(vec3(.28,.112,.083),gold,.3+.42*dim)+spec*chrome+lustre(W,.044)*ice*.78;
 c=mix(c,trim,e);
 float pin=sm(.042+g,.042-g,r);
 c=mix(c,vec3(.01,.013,.026),sm(.051+g,.051-g,r));
 c=mix(c,vec3(.24,.165,.148)+.274*gold*cos(Y-r*37.)+spec*chrome+ice*lustre(W,.154),pin);
 c+=ice*(.36+.74*dim)*(rim(r,.043,.002,g)+rim(r,.996,.0015,g)+rim(r,.941,.00074,g));
 vec2 uvRef=R(.71)*p;
 vec4 arch=texture(region,vec2(.5,.51)+.47*vec2(uvRef.x,-uvRef.y));
 float h=mix(.013,.48,printP.x);
 c+=arch.rgb*(h*.681+spec*.134)*sm(.39,.43,r)*sm(1.,.947,r);
 c+=gold*printP.y*pow(max(0.,1.-length(p-vec2(cos(vinyl.y),sin(vinyl.y))*.871)*3.8),4.)*2.71;
 float m=sm(1.+g,1.-g,r);
 frag=vec4(c*m,m);
}