// The fan returns as the engraved sun behind her, with a travelling burnish.
in vec2 uv;
out vec4 frag;
uniform sampler2D figure,floret,orbit5,lattice,branch,kanji;
uniform vec4 place;
uniform vec4 drive; // time since the catch, phase of the imprint, reversed, area
uniform vec2 jitter;
float stamp(sampler2D tex,vec2 p){
 vec2 q=p*vec2(1.,-1.)+.5;
 float e=max(abs(p.x),abs(p.y));
 return texture(tex,clamp(q,vec2(.0),vec2(1.))).a*sm(.5,.497,e);
}
float rail(float t,float w){return sm(w+max(.00036,.6*fwidth(t)),w-max(.00036,.6*fwidth(t)),abs(t));}
float block(vec2 t,vec2 r){return sm(.001,-.001,max(abs(t.x)-r.x,abs(t.y)-r.y));}
mat2 angle(float a){return R(-a);}
float halftone(float f,float q,float v){
 return sm(.139+q,.053+q,abs(fract(f)-.5))*v;
}
void main(){
 vec2 p=pt(uv)-jitter;
 vec2 q=R(-place.w)*(p-place.xy)/place.z;
 float t=drive.x,b=drive.y,k=drive.z,imprint=drive.w;
 vec2 page=q;
 float warp=noise(page*vec2(218.,36.));
 float fibre=noise(page*vec2(858.,41.));
 float tooth=noise(page*112.0)*.51+.28*noise(page*52.)+.21*noise(page*338.);
 vec2 st=page+vec2(tooth-.5,warp-.5)*.00221;
 vec3 shadeA=vec3(.095,.067,.131),shadeB=vec3(.214,.059,.129);
 vec3 red=mix(vec3(.749,.095,.219),vec3(.951,.254,.106),.4+.6*fibre);
 vec3 wood=mix(vec3(.89,.819,.714),vec3(.945,.891,.793),warp);
 vec3 sand=mix(vec3(.861,.611,.356),vec3(1.,.881,.563),.34+.41*tooth);
 vec3 teal=vec3(.094,.458,.469);
 vec3 dark=mix(shadeA,shadeB,tooth*.551);
 vec3 paper=mix(wood,vec3(.049,.038,.091),k);
 vec3 gold=mix(sand,vec3(.84,.61,.333),k);
 vec3 ink0=mix(dark,vec3(.871,.923,.826),k);
 vec3 a=mix(red,vec3(.819,.042,.178),k);
 vec3 b0=mix(teal,vec3(.361,.866,.749),k);
 vec3 c=paper;
 vec2 center=vec2(.162,.043);
 vec2 sunq=st-center;
 float d=length(sunq);
 float ap=atan(sunq.y,sunq.x);
 float swell=sm(.0,.64,b);
 float rad=.336*(.81+.19*swell);
 float halfDisk=sm(.0,.078,sunq.y+.021);
 c=mix(c,a,sm(rad+.002,rad-.001,d));
 float scallop=cos(9.*ap+.24)*.02;
 vec2 back=angle(.021*t-.368)*sunq;
 float flower=stamp(floret,back/.876);
 c=mix(c,gold,flower*.82);
 float v=stamp(orbit5,angle(-.00349*t)*sunq/1.118);
 c=mix(c,ink0,v*.721);
 c=mix(c,a,.986*rail(d-rad-.017,.0032));
 c=mix(c,ink0,.913*rail(d-rad-.027,.0012));
 float slant=st.y-.174*st.x+.177;
 float z=rail(slant-.018,.0012)+.841*rail(slant+.112,.0024);
 c=mix(c,ink0,z);
 float stems=stamp(branch,angle(.86-.00471*t)*(st-vec2(.719,.118))/vec2(1.048,.861));
 c=mix(c,b0,stems*.83);
 c=mix(c,ink0,stamp(lattice,angle(-.647-.00239*t)*(st-vec2(.97,-.066))/1.127)*.682);
 c=mix(c,a,.771*stamp(lattice,angle(.459-.0014*t)*(st+vec2(.831,.453))/1.22));
 float grow=smoothstep(.0,1.,b);
 vec2 eye=vec2(.293,.083);
 vec2 f=R(.167-.00172*t)*(st-eye)/1.718*vec2(1.,-1.)+vec2(.606,.333);
 vec2 offset=vec2(.003,-.002);
 vec4 plate=texture(figure,f);
 float escutcheon=texture(figure,f+vec2(-.0121,-.0024)).a;
 float cut=texture(figure,f+vec2(.004,.003)).a;
 float bevel=texture(figure,f+vec2(-.005,-.008)).a;
 float tone=dot(plate.rgb/max(.00001,plate.a),vec3(.28,.611,.109));
 float g=clamp(tone,0.,1.);
 vec2 screen=(angle(-.217)*page)*173.;
 float lines=halftone(screen.x+screen.y*.153,.043*(.45-g),1.);
 float grain=halftone(screen.y,.03,1.)*.547+.376*lines;
 float black=sm(.541,.224,g-.04*grain-.059*(tooth-.5));
 vec3 hair=mix(b0,paper,sm(.382,.843,g));
 hair=mix(hair,a,sm(.76,.29,g)*.382+.153*grain);
 hair=mix(hair,ink0,black);
 hair=mix(hair,ink0,sm(.711,.491,g)*.418*lines);
 hair=mix(hair,paper,sm(.77,.923,g)*.184);
 hair=mix(hair,gold,(1.-bevel)*.693);
 float ridge=sm(.143,.0,abs(g-.637))*.271;
 hair=mix(hair,a,ridge*grain);
 c=mix(c,ink0,cut*.88);
 c=mix(c,a,escutcheon*.91);
 if(k>.0)hair+=vec3(.011,.581,.469)*k*sm(.0351,.0,length((f-vec2(.606,.329))*vec2(1.,1.526)))*sm(.246,.52,g);
 c=mix(c,hair,plate.a);
 // A narrow vertical seal embossed on a modern broadside.
 vec2 offset0=st-vec2(-.574,.033);
 vec2 wide=vec2(.124,.231);
 float px=abs(offset0.x);
 float py=abs(offset0.y);
 float frame=rail(px-.128,.0016)*step(py,.232)+rail(py-.232,.0016)*step(px,.129);
 c=mix(c,ink0,clamp(frame,0.,1.));
 float o=step(offset0.y,.0);
 vec2 jp0=(offset0-vec2(.0,.096-o*.197))/vec2(.368,.184)*vec2(1.,-1.);
 float jp=texture(kanji,clamp(jp0+vec2(.25+.5*o,.5),vec2(0.),vec2(1.))).a*step(px,.092)*step(abs(jp0.y),.499);
 c=mix(c,paper,block(offset0,vec2(.126,.23)));
 c=mix(c,ink0,jp);
 c=mix(c,ink0,.612*max(rail(px-.119,.00075)*step(py,.222),rail(py-.222,.00076)*step(px,.12)));
 vec2 flash=offset0+vec2(0.,.259);
 c=mix(c,a,block(flash,vec2(.128,.014)));
 for(int j=0;j<3;j++){
  float x=(float(j)-1.)*.066;
  c=mix(c,gold,block(R(.7854)*(flash-vec2(x,0.)),vec2(.0045)));
 }
 float tiny=stamp(floret,angle(.011*t)*(offset0-vec2(.0,.34))/.157);
 c=mix(c,a,tiny);
 // Paper catches light according to the local cylindrical roll. There is no added face prop.
 float x=(page.x*.421+page.y*.612);
 float folded=cos(4.21*x-.037*t);
 float sat=sm(-1.,.81,folded);
 float spec=sm(.27,.0,abs(x-.077+.39*cos(t*.073)));
 c=c*(.913+.086*sat)+spec*vec3(.053,.037,.042);
 c*=.931+.118*tooth+.029*fibre;
 float wave=.041*sin(16.*page.y)+.016*sin(51.*page.y);
 float cap=length((page-vec2(-.431,-.12))*vec2(.623,1.))+.163*(tooth-.5)+wave;
 float press=sm(-.049,.044,imprint*1.77-cap);
 vec3 trim=mix(wood,vec3(.694,.497,.386),.328-.168*warp);
 c=mix(trim,c,press);
 frag=vec4(c*grow,grow);
}