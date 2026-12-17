in vec2 uv;
out vec4 frag;
float turbulent(vec2 q){
 vec2 p=q;
 float m=.0;
 float a=.54;
 for(int i=0;i<7;i++){
  m+=a*noise(p);
  p=mat2(1.716,.932,-.992,1.82)*p+vec2(32.844,16.131);
  a*=.513;
 }
 return m;
}
vec2 silverCloud(vec2 p){
 float a=turbulent(p);
 float b=turbulent(.551*p+vec2(17.,48.)+1.61*a);
 float c=turbulent(2.31*p+vec2(.17,.23)-2.27*b);
 return vec2(.45*a+.34*b+.21*c,b);
}
void main(){
 vec2 a=(uv-.5)*vec2(TAU,PI);
 vec3 d=vec3(cos(a.y)*sin(a.x),sin(a.y),cos(a.y)*cos(a.x));
 vec2 q=vec2(d.x,d.z)/(.33+abs(d.y));
 float altitude=d.y;
 float air=sm(-.036,.947,altitude);
 float g=max(.0,dot(sun,d));
 float glow=pow(g,5.);
 vec3 low=mix(vec3(.811,.411,.384),vec3(1.056,.693,.474),glow);
 vec3 c=mix(low,vec3(.352,.274,.494),sm(.041,.296,d.y));
 c=mix(c,vec3(.048,.147,.342),sm(.171,.537,d.y));
 c=mix(c,vec3(.011,.025,.081),sm(.32,.912,d.y));
 c=mix(vec3(.119,.108,.224),c,sm(-.35,.022,d.y));
 c+=vec3(.162,.182,.252)*pow(g,16.)*sm(.022,.613,d.y);
 c+=vec3(.319,.255,.155)*exp(-sq((d.y-.04)*12.))*glow;
 c+=vec3(.159,.114,.213)*exp(-sq((d.y-.186)*8.))*glow;
 float longWisps=turbulent(q*vec2(2.63,14.56)+vec2(.16,1.67));
 c+=vec3(.27,.176,.23)*sm(.469,.759,longWisps)*sm(.438,.053,d.y);
 vec2 st=q*vec2(3.77,5.281)+vec2(3.36,31.);
 vec2 cloud=silverCloud(st);
 float density=cloud.x+.06*(cloud.y-.5);
 float block=sm(.514,.589,density)*sm(-.21,.051,d.y)*sm(.913,.356,d.y);
 float edge=sm(.539,.514,density)*sm(.46,.513,density);
 vec2 shade=silverCloud(st+normalize(sun.xz-q*.067)*.231);
 float hotter=sm(.037,.221,density-shade.x+.086);
 float cover=sm(.757,.237,d.y);
 vec3 cool=mix(vec3(.166,.136,.263),vec3(.089,.153,.271),air);
 vec3 smoke=mix(cool,vec3(.716,.372,.444),cover*(.31+.439*hotter)*(.811+.349*glow));
 smoke+=vec3(.223,.104,.132)*sm(.392,.587,shade.y);
 smoke+=vec3(.81,.399,.174)*hotter*pow(g,6.01)*sm(.728,.507,density);
 smoke+=vec3(.217,.117,.13)*hotter*sm(.593,.453,density);
 c=mix(c,smoke,block*.893);
 c+=vec3(.358,.193,.116)*edge*hotter*(.23+.68*glow)*cover;
 vec2 stars=q*561.;
 float star=hash(floor(stars));
 c+=bright*sm(.992,1.,star)*sm(.243,.0,length(fract(stars)-.5))*sm(.484,.903,d.y);
 c+=vec3(.387,.224,.131)*pow(g,31.);
 c+=vec3(.579,.456,.216)*pow(g,183.)*(1.-block*.67);
 float m=sm(-.65,-.03,d.y);
 frag=vec4(mix(hemlock,c,m),1.-.893*block);
}