in vec2 uv;
in vec3 normal,eyeRay,p0;
flat in int slot;
flat in float weave;
uniform vec4 twist;
uniform vec4 dye;
out vec4 frag;
float rule(float v,float width){return 1.-sm(width-fwidth(v)*.56,width+fwidth(v)*.56,abs(v));}
void main(){
 vec3 n=normalize(normal),V=normalize(eyeRay);
 if(dot(V,n)<0.)n=-n;
 vec3 L=normalize(vec3(-.442,.579,-.47));
 float u=uv.x,v=uv.y,w=abs(v);
 float t=twist.x;
 float grain=.141+.859*fract(weave*.617);
 vec3 raw=reflect(-V,n);
 float z=raw.y*.761+.789*raw.x+.113*sin(p0.x*7.+p0.y*2.+t);
 float rim=pow(1.-abs(dot(n,V)),2.);
 float diffuse=clamp(.361+.523*dot(L,n),0.,1.);
 vec3 dark=mix(vec3(.024,.022,.074),vec3(.082,.027,.083),dye.x);
 vec3 leaf=mix(vec3(.043,.458,.515),vec3(.682,.081,.169),dye.x);
 vec3 shell=mix(vec3(.527,.944,.864),vec3(1.032,.396,.439),dye.x);
 vec3 alt=mix(vec3(.68,.046,.152),vec3(.058,.46,.511),dye.x);
 vec3 gilt=mix(vec3(.482,.177,.106),vec3(1.119,.873,.521),diffuse);
 vec3 c=mix(dark,leaf,diffuse*.721);
 c*=.76+.24*sm(-.961,.921,v);
 float face=mod(weave,3.);
 if(face<.75)c=mix(dark,alt,.737*diffuse);
 if(face>1.55)c=mix(dark,shell,diffuse*.557);
 c*=.718+.232*sm(-.73,.72,z)+.048*cos(v*41.);
 vec3 metal=mix(mix(gilt,vec3(.085,.102,.197),.591),gilt,sm(-.543,.473,z));
 metal=mix(metal,vec3(1.18,1.021,.937),.661*sm(.118,.004,abs(z-.17)));
 metal+=shell*(.176*rim+.501*rule(z+.56,.048));
 float line=rule(w-.873,.051)+rule(w-.701,.019);
 float lip=sm(.941,.983,w);
 float rep=u*14.+weave*.33;
 float x=fract(rep)-.5;
 float thorn=rule(abs(x)*2.+w*.92-.51,.046);
 float hol=rule(x,.013+.047*pow(1.-w,7.));
 if(slot==0){
  if(weave<6.){
   c=mix(c,metal,clamp(line+.817*thorn*sm(.038,.16,abs(x))+.291*hol,0.,1.));
   c=mix(c,shell*.34,sm(.56,.046,abs(x))*sm(.343,.214,w)*.671);
  }else c=mix(c,metal,.87);
 }else if(slot==1){
   float grid=rule(1.-abs(fract(rep*1.9+v*.793)*2.-1.),.086);
   float grid2=rule(1.-abs(fract(rep*1.9-v*.793)*2.-1.),.086);
   c=mix(c,metal,max(max(grid,grid2)*.452,line));
   if(w<.536&&max(grid,grid2)<.451&&face>1.5)discard;
 }else{
   c=mix(c,metal,line*.912);
   if(weave<1.99)c=mix(c,shell*.62+.07,sm(.21,.07,abs(x))*(.21+.13*cos(7.*v)));
   else c=mix(c,metal,.784);
 }
 c+=.341*rim*shell+.123*pow(.5+.5*cos(v*21.+u*7.),6.)*diffuse;
 c+=mix(shell,vec3(1.),.58)*(.519*sm(.116,.0,abs(z-.383))+.324*rule(z+.116,.017));
 c+=dye.y*shell*(.21+.422*sm(.238,.0,abs(u-dye.z)));
 c=mix(c,vec3(.043,.017,.061),lip*.749);
 c*=dye.w;
 c=mix(c,vec3(.171,.089,.196),sm(-.67,1.413,p0.z)*.272);
 frag=vec4(c,1.);
}