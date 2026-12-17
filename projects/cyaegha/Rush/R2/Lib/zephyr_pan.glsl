in vec2 uv;
out vec4 frag;
float rnd3(vec3 x){x=fract(x*.1031);x+=dot(x,x.yzx+33.33);return fract((x.x+x.y)*x.z);}
float g3(vec3 x){
 vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 vec3 j=vec3(1.,0.,0.);
 return mix(mix(mix(rnd3(i),rnd3(i+j.xyy),f.x),mix(rnd3(i+j.yxy),rnd3(i+j.xxy),f.x),f.y),
        mix(mix(rnd3(i+j.yyx),rnd3(i+j.xyx),f.x),mix(rnd3(i+j.yxx),rnd3(i+j.xxx),f.x),f.y),f.z);
}
float cloud(vec3 p){
 float top=abs(p.y)/2.7;
 vec3 q=p*vec3(.373,.378,.353);
 q+=vec3(.573,14.02,11.44);
 float d=.561*g3(q);
 q=q.yzx*2.171+1.713;d+=.253*g3(q);
 q=q.yzx*2.078+3.146;d+=.122*g3(q);
 q=q.yzx*2.226+4.771;d+=.064*g3(q);
 return d-.432-.377*top;
}
vec3 back(vec3 d){
 float up=sm(.051,.935,d.y);
 float s=max(.0,dot(d,sun));
 float g=pow(s,6.);
 vec3 colour=mix(vec3(1.03,.811,.688),vec3(.286,.56,.742),sm(-.05,.259,d.y));
 colour=mix(colour,vec3(.031,.143,.376),up);
 colour+=vec3(.116,.111,.117)*g+vec3(.173,.172,.164)*pow(s,29.);
 float sea=sm(-.006,-.83,d.y);
 colour=mix(colour,vec3(.368,.482,.686),sea);
 vec2 q=d.xz/(.13+abs(d.y))*vec2(4.7,1.89);
 float base=noise(q*.811)+.41*noise(2.18*q)+.249*noise(4.6*q);
 colour+=vec3(.067,.071,.094)*sm(.84,1.36,base);
 float haze=exp(-sq(d.y*7.67));
 colour+=vec3(.076,.137,.152)*haze;
 return colour;
}
void main(){
 vec2 a=(uv-.5)*vec2(TAU,PI);
 vec3 d=vec3(cos(a.y)*sin(a.x),sin(a.y),cos(a.y)*cos(a.x));
 float sunDot=max(.0,dot(d,sun));
 vec3 col=back(d);
 float elevation=abs(d.y);
 vec3 dir=normalize(vec3(d.x,max(.046,elevation),d.z));
 vec3 cc=vec3(.0);float life=1.;
 float bank=sm(.379,-.5,d.y);
 for(int i=0;i<34;i++){
  float y=-2.83+.166*float(i);
  vec3 p=(4.11+y)*dir/dir.y+vec3(-1.,-4.11,3.92);
  if(d.y<0.)p+=vec3(2.3,.877,7.);
  p.xz*=.934;
  float fog=cloud(p);
  if(fog<.001)continue;
  float brightness=clamp(.611+4.36*(fog-cloud(p+sun*.371)),.0,1.);
  float dens=sm(.0,.118,fog)*.431;
  vec3 c0=mix(vec3(.247,.317,.537),vec3(.717,.559,.768),bank*.58+sunDot*.336);
  vec3 c=mix(c0,vec3(1.013,.788,.785),brightness*.931);
  c=mix(c,vec3(1.,.944,.877),.148*sm(.01,.17,fog));
  c+=vec3(.117,.147,.176)*sm(.22,.0,fog)*brightness+.221*paper*pow(sunDot,9.);
  cc+=life*dens*c;
  life*=1.-dens;
  if(life<.007)break;
 }
 float vis=sm(.015,.162,elevation)*sm(.96,.26,d.y);
 col=mix(col,cc+col*life,vis*.986);
 col+=vec3(.331,.216,.177)*pow(sunDot,61.);
 col+=vec3(.997,1.181,.953)*sm(.99831,1.,sunDot);
 frag=vec4(col,1.);
}