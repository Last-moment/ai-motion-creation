if(m==26){
  // Stained glass, cut into scaled petals. The leading is opaque and picks up the sky.
  vec2 s=vec2(st.x,st.y*5.921);
  float part=floor(s.y+.25);
  float y=fract(s.y+.25)-.5;
  float x=s.x*.752+.146*cos(PI*part);
  float plot=abs(x)+.819*abs(y);
  float seed=hash(vec2(part,floor(s.x*2.7+.34))+note.y);
  float pc=noise(local.xy*13.21)+noise((local.xy+local.z)*42.6)*.32;
  vec3 a=mix(vec3(.038,.041,.119),vec3(.021,.467,.531),.18+.7*pc);
  vec3 b=mix(vec3(.115,.017,.139),vec3(.694,.064,.246),.792*pc);
  float silverline=ridge(plot-.29,.017)+ridge(plot-.51,.021)+ridge(y,.018);
  float cut=sm(.37,.48,plot+.239*seed);
  vec3 col=mix(a,b,sat(.896*note.y+cut*.221+.104*seed));
  float wave=sm(.0,.91,sin(s.y*1.616-.104*F+note.z));
  col=mix(col,vec3(.859,.579,.276),.171*wave+.268*ridge(plot-.432,.037));
  albedo=mix(col,vec3(.028,.042,.106),sat(silverline));
  emit=col*(.329+.157*life+.129*wave+.134*east+.051*pulse)*(1.-sat(silverline));
  metal=.342;
  rim=.127;
  shine=.446;
 }else if(m==27){
  float y=st.x,x=abs(st.y);
  float rib=ridge(x-.91,.023)+ridge(x-.79,.018);
  float vein=cos(x*41.331+.38*cos(7.91*y)+y*3.413);
  vec3 pinot=mix(vec3(.374,.023,.114),vec3(.963,.128,.189),sm(.22,.894,y+.18*vein));
  vec3 petal=mix(pinot,vec3(.963,.736,.648),sat(note.y)*sm(.18,.97,y+.14));
  float silk=.546+.167*life+.169*vein;
  albedo=mix(petal*(.682+.434*silk),bright,sat(rib));
  float lamp=sm(.47,.81,y);
  emit=petal*(.129+.183*east+.157*lamp+.085*pulse);
  emit+=bright*(.121*lamp+.119*east)*sat(rib);
  metal=.196+.331*sat(rib);
  rim=.128;shine=.463;
 }