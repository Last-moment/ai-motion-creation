
in vec2 uv;
layout(location=0) out vec4 frag;
void main(){
 vec2 p=(pt(uv)-lens.yz)/lens.x;
 vec3 e=normalize(transpose(view)*vec3(p,1.));
 vec3 c=haze(e);
 // Two elevations of cloud, registered to a world-space sky dome.
 float yt=max(.085,abs(e.y+.011));
 vec2 q=e.xz/yt*.94+eye.xz*.003;
 q.y+=.0039*(F-2389.);
 float rough=fb(q*2.036+vec2(41.,.5));
 float body=fb(q+rough*.427);
 float back=fb(q*1.28+rough*.55+vec2(.14,.17));
 float v=sm(.312,.685,body);
 float edge=sm(.362,.506,body)-sm(.398,.733,back);
 vec3 air=mix(vec3(.361,.591,.685),vec3(.781,.873,.901),v);
 air+=cream*(.11+edge*.38)*(.761+.45*rough);
 float day=sm(-.027,-.157,e.y);
 c=mix(c,air,day*(.23+v*.56));
 float b=sm(.081,.42,e.y)*sm(.399,.792,body)*(.68+.25*edge);
 c=mix(c,mix(vec3(.773,.844,.873),cream,sm(.72,1.,dot(e,sunD))),b);
 vec3 sd=sbase*e;
 float dist=length(e-sunD);
 vec3 sunV=view*sunD;
 if(sunV.z>.25){
  vec2 pc=(pt(uv)-lens.yz)/lens.x-sunV.xy/sunV.z;
  float circle=length(pc)*sunV.z;
  float d0=mix(dist,circle,.82);
  sd.xy*=d0/max(.00001,dist);dist=d0;
 }
 float heart=sm(2620.7,2623.81,F)*sm(2638.,2627.,F);
 vec2 offset=mix(vec2(-.013,.013),vec2(-.022,.037),heart);
 float eclipse=length(sd.xy+offset);
 float ang=atan(sd.x,sd.y);
 float frac=fb(vec2(sin(ang),cos(ang))*12.+.002*(F-2389.));
 float r=.128;
 float h=dist-r;
 float h2=eclipse-r*.97;
 float flare=.29+.73*frac+.067*pulse+.79*heart;
 vec3 halo=mix(vec3(.93,1.,1.),vec3(1.,.663,.386),.58+sd.y+.381*heart);
 c+=halo*flare*(.67*exp(-abs(h)*22.)+.78*exp(-abs(h)*83.)+.37*exp(-dist*4.2));
 c=mix(c,vec3(2.85,2.17,1.33)+.58*flare,sm(.002,-.001,h));
 if(sd.z>0.){
   vec3 disc=mix(vec3(.017,.051,.086),vec3(.083,.242,.29),sm(-.132,.026,sd.y));
   disc+=vec3(.752,.611,.531)*exp(-max(-h2,0.)*69.)*.22;
   disc+=vec3(.32,.237,.221)*exp(-max(-h2,0.)*334.);
   c=mix(c,disc,sm(.0011,-.0012,h2));
   c+=halo*exp(-abs(h2)*386.)*.65;
   c+=vec3(1.,.69,.41)*(.73+.724*heart)*exp(-length(sd.xy-vec2(-.111,.069))*42.);
  c+=vec3(.052,.026,.019)*heart;
  vec2 normalCorona=(sd.xy+offset)/max(.00001,eclipse);
  float lunar=sm(-.66,.74,dot(normalCorona,vec2(-.61,.792)));
  float corona=sm(-.011,-.002,h2)*sm(.019+.009*frac,.002,h2);
  c=mix(c,vec3(1.51,.51,.103),.942*heart*corona*lunar);
  c+=vec3(1.,.361,.093)*heart*lunar*.48*exp(-abs(h2)*46.);
  c*=1.-.231*exp(-sq((F-2620.68)*.61))*exp(-sq(dist*2.39));
 }
 c=mix(c,c*vec3(.503,.037,.096)+vec3(.043,.008,.022),veil*.962);
 frag=vec4(c,1.);
}
