in vec2 uv;
out vec4 frag;
uniform sampler2D garment;
uniform vec4 pose;      // eye centre, scale, angle
uniform vec4 motif;     // reference UV, direction, sloping axis
uniform vec4 passage;      // moment, stage open, design, elapsed
uniform vec3 root,paper,paint,foil;
uniform vec2 jitter;
float wire(float d,float w){
 float fw=clamp(fwidth(d)*.677,.00013,.02);
 return sm(w+fw,w-fw,abs(d)) * min(1.,1.32*w/fw);
}
float linefill(float p,float w){
 float fw=clamp(fwidth(p)*.49,.00013,.482);
 return sm(w+fw,w-fw,abs(fract(p+.5)-.5))*sm(.61,.34,fw);
}
float berry(vec2 q){
 float r=length(q);
 float a=mod(atan(q.y,q.x)+.2*PI,.4*PI)-.2*PI;
 return min(length(vec2(cos(a)*r-.461,sin(a)*1.257*r))-.419,r-.288);
}
void main(){
 vec2 p=pt(uv)-jitter;
 float u=passage.x,o=passage.y,way=motif.z;
 float which=passage.z;
 vec2 w=R(-motif.w)*(p-pose.xy);
 vec2 q=w*vec2(way,1.);
 float r=length(q);
 float z=pose.z;
 float cut=1.;
 float eye=smoothstep(.131,.4,u)*sm(.921,.67,u);
 float d=q.y-.137*q.x+.043*q.x*q.x;
 float off=.084-.054*o;
 float n=.46+o*.7;
 float tip=.115*abs(q.x-.069)-.014;
 float serr=.017*floor(7.12*(q.x+.05));
 float slash=max(abs(d*.869+.03)-o*.313+tip*.646,abs(q.x)-n);
 float border=abs(slash-.031)-.0027;
 if(which==1.){
   float a=atan(q.y,q.x);
   float rad=length(q*vec2(.594,.956));
   float tooth=.116*abs(cos(3.*a-.18));
   float gate=rad-(.54-.113*q.x+tooth)*o;
   float lance=abs(d-.116)-o*.064+.056*abs(q.x+.12);
   slash=min(gate,lance);
   border=min(abs(gate-.027)-.003,abs(lance-.063)-.0017);
 }else if(which==2.){
   float needle=abs(q.y+.107*q.x-.142)-.22*o+.078*abs(q.x);
   if(q.y<.0)needle+=.066*sm(.0,.21,-q.y);
   slash=min(slash-.119*o,needle);
   border=min(abs(needle-.033)-.005,abs(slash-.068)-.0022);
 }else if(which==3.){
   float edge=length(q*vec2(.61,1.));
   float a=atan(q.y,q.x);
   slash=edge-o*(.838+.161*cos(a*5.+u*.51));
   border=abs(slash-.019)-.0027;
 }else{
   float a=atan(q.y,q.x);
   float tip=abs(q.x+.152)+abs(q.y-.081)*1.377;
   slash=min(slash,min(tip-.541*o,abs(d+.427+.056*q.x)-.028*o+.033*abs(q.x)));
   border=min(abs(slash-.036)-.002,abs(slash-.076)-.00096);
 }
 if(which!=3.){
   float off=(u-.52);
   float bend=abs(d-.076*off);
   float taper=abs(q.x-.09);
   float arc=q.y+q.x*(which==1.?.173:-.136)+.056*sq(q.x);
   float a=which==1.?-.1:.02;
   float edge=abs(arc-a);
   float mainblade=edge-(which==1.?.574:.319)*o+.112*taper;
   float flank=abs(arc-a-(which==1.?.41:-.23))-.073*o+.041*q.x;
   float base=min(mainblade,flank);
   if(which==1.)base=min(base,abs(q.x-.21)+.834*abs(arc-.13)-.51*o);
   float sliver=abs(arc-a-(which==1.?-.713:.464)*o)-.029+.017*abs(q.x);
   float thin=abs(arc-a+(which==1.?-.527:.387)*o)-.019+.014*abs(q.x);
   slash=min(base,min(sliver,thin));
   border=abs(base-.023)-.0019;
   float j=sm(.082,.32,u)*sm(.96,.678,u);
   float tear=sin(107.41*arc)+.5*cos(548.5*arc);
   slash+=.025*(1.-j)*step(.53,abs(tear));
   if(o<.15)slash+=.112-.712*o;
  }
  if(min(slash-.028,border)>.003)discard;
 float s=1.+.113*q.x-.129*q.y;
 vec2 local=R(-pose.w)*(p-pose.xy);
 vec2 tc=motif.xy+vec2(1.,-1.)*local*(s/z);
 float spl=sin(73.77*d);
 float slice=step(1.927,abs(sin(273.73*d)+spl));
 tc.x+=slice*(.0017+.052*abs(u-.5))*(1.-.937*eye)*sign(spl);
 float valid=sm(.501,.498,max(abs(tc.x-.5),abs(tc.y-.5)));
 vec4 raw=texture(garment,tc)*valid;
 vec3 src=raw.rgb/max(.004,raw.a);
 float value=dot(src,vec3(.216,.683,.101));
 vec2 screen=R(.561)*p*151.67;
 float dots=length(fract(screen)-.5);
 float charcoal=sm(.511,.466,dots+value*.58);
 float low=sm(.181,.254,value);
 float high=sm(.576,.658,value);
 float hair=sm(.031,.219,min(src.g,src.b)-src.r);
 float st=sm(.141,.971,value);
 // Preserved drawn contours and a two-ink half-tone that stays tied to the print.
 vec3 proc=mix(root,paint,.259*low+.461*st);
 proc=mix(proc,paper,.701*high+.293*st);
 proc=mix(proc,root,.364*charcoal*(1.-high));
 proc=mix(proc,mix(root,foil,.27+.74*st),hair*.673);
 proc=mix(proc,src,.186);
 vec2 grids=tc+vec2(.009*way,.004)*2.47/z;
 float lift=texture(garment,grids).a*valid;
 vec3 back=mix(root,paint,.079+.17*linefill((q.x-.245*q.y)*36.,.036));
 vec2 bud=R(.941-.468*u)*(q-vec2(-.492,.03));
 float shape=berry(bud/.531);
 back=mix(back,paint,.52*sm(.002,-.004,shape));
 back=mix(back,paper,.701*wire(shape-.054,.006));
 float h=atan(bud.y,bud.x);
 back=mix(back,foil,.34*linefill(h*11.7,.052)*sm(.018,.581,length(bud)));
 back=mix(back,foil,.986*lift);
 vec3 c=mix(back,proc,raw.a);
 // Print directly onto inclined leaves. Etched intervals let the spatial drawing below them through.
 float eyeHi=sm(.069,.021,length(local*vec2(1.,1.5)-vec2(.0,-.003)));
 if(which==3.)c=mix(c,foil,eyeHi*.393);
 c=mix(c,foil,.779*wire(slash+.013,.0032));
 if(slash>.0)c=slash<.014?root:paint;
 if(slash>.021)c=border<.0?paper:foil;
 float edge=max(sm(.027,.023,slash),sm(.0013,-.0013,border));
 if(which!=3.){
   float scar=abs(slash+.023);
   float keep=sm(.871,.052,abs(q.x))*(.112+.18*o);
   float comb=linefill((q.y-.003*sin(4.*q.x))*93.,.031);
   float g=max(max(wire(slash+.013,.0036),wire(slash-.042,.0014)),max(.213*comb,wire(berry(bud/.531)-.027,.003)));
   if(slash>.0)c=(slash<.01)?paint:foil;
   float clip=sm(.012,-.0,slash);
   float plate=max(lift,raw.a);
   edge*=clamp(max(keep,g)+.89*plate*clip,.0,1.);
   float spec=.389*clamp(2.*length(fwidth(tc)),.0,1.);
   c+=paper*spec;
 }
 frag=vec4(c,1.)*edge;
 // Apertures cut by the most immediate foreground.
 gl_FragDepth=1.000129-.0415/(3.3+12.*sq(u-.571)+1.951*(1.-o));
}