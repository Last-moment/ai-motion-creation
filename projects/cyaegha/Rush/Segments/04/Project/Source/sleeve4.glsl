in vec2 uv;in vec2 xy;
out vec4 frag;
uniform sampler2D jacket;
uniform vec4 satin; // tip orientation, light sweep, lightness, time
uniform vec4 border; // roughness, copper-rose, highlight, exposure
float line(float d,float w){
 float n=max(.000148,min(.0111,.571*fwidth(d)));
 return sm(w+n,w-n,abs(d));
}
void main(){
 vec2 q=(uv-.5)*1.198;
 vec2 p=abs(q);
 float d=max(p.x,p.y);
 float edge=.532;
 if(d>.576)discard;
 float grain=hash(floor(uv*1921.));
 float h=satin.w;
 float angle=atan(q.y,q.x);
 float y=q.y+.236*q.x;
 float t=dot(q,vec2(.871,.43))-satin.y;
 float k=sm(.029,.0,abs(t+.015));
 float light=sm(.389,.0,abs(t));
 float halo=sm(.091,.0,abs(t+.074));
 float warm=.5+.5*sin(q.x*12.+.977*satin.x+q.y*7.32+.33*light);
 vec3 indigo=vec3(.028,.039,.109);
 vec3 seed=vec3(.561,.111,.29);
 vec3 gold=vec3(1.073,.783,.496);
 vec3 white=vec3(1.23,1.093,.982);
 vec3 col=mix(indigo,vec3(.094,.186,.21),warm*.573);
 float knurl=.5+.5*sin(t*24.);
 vec3 foil=mix(vec3(.381,.109,.086),gold,.091+.811*warm+.112*knurl);
 foil+=white*(.341*light+.446*k+.274*halo);
 foil+=vec3(.411,.718,.681)*sm(.79,1.,knurl)*.441;
 float lap=min(p.x,p.y);
 float rail=line(d-.5251,.0011)+line(d-.5117,.0022)+line(d-.5054,.00064);
 col+=.093*seed*grain;
 col=mix(col,foil,clamp(rail,0.,1.));
 float base=sm(.4993,.5013,d);
 float mesh=sin(1197.*(lap+d))*sin(1372.*(lap-d));
 col+=foil*(.117+.081*mesh)*line(d-.518,.0043);
 vec2 corner=abs(q)-.488;
 float rosette=abs(abs(corner.x+corner.y)-.027);
 float rose=line(rosette,.0012)*sm(.059,.039,length(corner));
 float petal=line(length(corner)-.024-.004*sin(5.*atan(corner.y,corner.x)),.0013);
 float diamond=line(abs(corner.x-.026)+abs(corner.y-.026)-.022,.0024);
 float gem=sm(.012,.009,abs(corner.x-.026)+abs(corner.y-.026));
 col=mix(col,foil,clamp(rose+petal*.721+diamond,0.,1.));
 col=mix(col,mix(vec3(.019,.271,.216),vec3(.602,.999,.891),sm(-.01,.003,corner.x-.026)),gem);
 float mask=sm(.531,.529,d);
 vec2 j=clamp(q*vec2(1.,631./633.)+.5,vec2(.0001),vec2(.9999));
 vec2 dx=vec2(1./631.,.0),dy=vec2(.0,1./633.);
 vec3 ref=texture(jacket,j).rgb;
 vec3 filt=texture(jacket,j+dx).rgb+texture(jacket,j-dx).rgb+texture(jacket,j+dy).rgb+texture(jacket,j-dy).rgb;
 ref+=clamp((ref-filt*.25)*.486,-.071,.068);
 float lum=dot(ref,vec3(.277,.64,.083));
 ref=mix(vec3(lum),ref,1.041);
 ref=(ref-.351)*1.018+.351;
 float edgeFall=sm(.442,.502,d);
 ref=ref*(1.-.137*edgeFall+.018*(grain-.5));
 ref+=vec3(.056,.036,.027)*light+.037*vec3(.981,.791,.675)*halo;
 ref+=.041*vec3(.729,.965,1.)*sm(-.193,-.586,q.y+.414*q.x)*border.z;
 ref*=satin.z;
 col=mix(ref,col,base);
 col+=foil*(.451*line(d-.502,.0017)+.713*line(d-.53,.0012));
 col+=vec3(.799,.673,.438)*sm(.0003,.0,abs(d-.509))*.263;
 frag=vec4(col*mask,mask);
}