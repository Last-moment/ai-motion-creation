in vec3 texco;in vec3 eyePos;in vec3 nor;
in float fadeZ;
flat in int number;
out vec4 frag;
uniform sampler2DArray im;
uniform sampler2D typeface;
uniform vec4 rail;
uniform vec4 feel;
uniform vec4 light;
uniform vec4 pigment;
uniform vec4 drive;
uniform vec3 back;
float rect(vec2 p,vec2 dim,float r){
 vec2 m=abs(p)-dim+r;
 return length(max(m,0.))+min(max(m.x,m.y),0.)-r;
}
float line(float d,float w){
 return (1.-sm(.0,.75*fwidth(d)+.00011,abs(d)-w));
}
vec3 foil(vec3 c, float nL,float spec,float d){
 float k=(sin(d*272.)*.41+.579);
 return c*(.337+.673*nL)+spec*(.864+.19*k)*ice;
}
void main(){
 float z=eyePos.z;
 float i=float(number);
 float band=floor(texco.x);
 vec2 f=vec2(fract(texco.x),texco.y);
 float unit=fwidth(texco.x)+fwidth(texco.y);
 float fp=max(.00058,.343*unit);
 float edge=min(f.y,1.-f.y);
 // Rounded sprocket holes at the original pitch, cut out of solid brass.
 vec2 phase=vec2((fract(texco.x*8.)-.5)*.16775,edge-.062);
 float hole=rect(phase,vec2(.033,.023),.0045);
 if(hole<0.)discard;
 int id=int(mod(band,16.));
 float crop=drive.w;
 vec2 q=vec2((f.x-.5)*1.342,f.y-.5);
 float d=rect(q,vec2(.646,.371),.024);
 float frame=sm(fp,-fp,d);
 vec3 V=normalize(-eyePos);
 vec3 L=normalize(vec3(.58,.97,-.54)+vec3(.43*cos(rail.z*.036),.247,.0));
 vec3 N=normalize(nor);
 float face=abs(dot(N,V));
 float shine=pow(abs(dot(reflect(-L,N),V)),18.);
 float diffuse=abs(dot(L,N));
 vec3 primary=mix(vec3(.95,.527,.24),vec3(.059,.837,.861),pigment.x);
 vec3 secondary=mix(vec3(.431,.095,.098),vec3(.071,.287,.338),pigment.x);
 float glint=exp(-sq((texco.z-light.x)*1.92))*.676;
 float n=hash(floor(vec2(texco.x*790.,texco.y*632.)));
 float inky=.016+.026*n;
 vec3 c=vec3(.015,.011,.032)+secondary*(.112+.189*diffuse+.195*sin(edge*228.)*sm(.1,.04,edge));
 c+=ink*inky+.114*shine*ice;
 float engrave=.73*line(d-.005,.0014)+.66*line(d-.013,.00073);
 engrave+=.93*line(edge-.013,.0018)+.43*line(edge-.016,.00273);
 engrave+=.94*line(edge-.1,.0021)+.42*line(edge-.108,.00084);
 engrave+=.86*line(hole-.0047,.0018);
 float t0=(fract(texco.x*32.)-.5)*.03125;
 float tick=sm(.0007+fp,.00073,abs(t0))*sm(.046,.028,edge)*sm(.018,.025,edge);
 engrave+=.92*tick;
 vec3 gold=foil(primary,diffuse,.538*shine+glint,edge);
 c=mix(c,gold,clamp(engrave,0.,1.));
 if(frame>.0){
  vec2 tc=vec2((f.x-.5)*1.014,.0+(f.y-.5)*1.331);
  vec2 dx=dFdx(texco.xy)*vec2(1.014,1.331),dy=dFdy(texco.xy)*vec2(1.014,1.331);
  vec3 art=textureGrad(im,vec3(.5+tc,id),dx,dy).rgb;
  float ll=dot(art,vec3(.245,.647,.108));
  float cyanFilm=mix(pigment.x,float(id%2),.57);
  vec3 paper=mix(vec3(1.,.673,.463),vec3(.479,.957,.903),cyanFilm);
  vec3 cyanotype=vec3(.028,.014,.047)+paper*sm(.045,.865,ll);
  float side=sm(.26,.86,abs(texco.z));
  float inv=light.z*float(number==0)+float(number!=0 && id%6==1);
  cyanotype=mix(cyanotype,paper*.976-cyanotype,clamp(inv,0.,1.));
  float mixColour=number==0?(.98-.632*side)*light.w:.063;
  c=mix(c,mix(cyanotype,art*1.043,mixColour)*(.71+.389*face)+ink*.399,frame);
  c+=.027*(n-.5);
  float vertical=sm(.0021,.0,abs(fract(texco.x*6.+.081*sin(texco.y*2.3))-.314));
  c+=vertical*vec3(.124,.096,.042);
  c+=.144*glint*ice;
 }else if(abs(q.x)>.651&&abs(q.y)<.27){
  vec2 uv=vec2(1.-(q.y+.127)/.254,(abs(q.x)-.652)/.019);
  if(uv.x>0.&&uv.x<1.){
   float glyph=texture(typeface,uv).a;
   c=mix(c,gold,glyph);
  }
 }
 // Thin turquoise bloom changes polarity as the viewer passes the printed side.
 c+=.523*primary*pow(1.-face,4.6)+ice*(.15*shine+glint*.113);
 c+=primary*line(edge-.002,.0024)*1.42;
 float mist=1.-exp(-max(z-rail.x-.33,0.)*.156);
 float dim=number==0?1.018:.783;
 c*=dim;
 c+=pigment.y*vec3(.97,.653,.485)*sm(.268,.0,abs(texco.z+.27));
 c=mix(c,back,clamp(1.-(1.-mist)*fadeZ,.0,1.));
 c*=1.-sm(.618,.0,z)*.862;
 c+=vec3(.51,.836,.839)*drive.x*sm(3.,.1,length(eyePos.xy));
 frag=vec4(max(c,vec3(0.)),1.);
}