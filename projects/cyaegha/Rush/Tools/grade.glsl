in vec2 uv;
uniform sampler2D img,halo;
uniform vec4 chem; // vignette, glow, chromatic, grain
uniform vec4 color; // contrast, saturation, exposure, invert
uniform vec4 smear; // focus, strength, base angle
uniform vec4 burn; // color, amount
uniform vec4 slice; // slice length, partition count, block height, line threshold
uniform vec4 fade; // amount, type, border, scanlines
uniform vec4 slit; // shift, direction, center, width
out vec4 frag;
vec3 read(vec2 t,vec2 d){
 vec2 g=d*chem.z*vec2(9./16.,1.)/1440.;
 return vec3(textureLod(img,t+g,0.).r,textureLod(img,t,0.).g,textureLod(img,t-g*.85,0.).b);
}
vec3 glow(vec2 t,float l){
 float a=exp2(l)*1.14;
 vec2 dx=vec2(a/res.x,0.),dy=vec2(0.,a/res.y);
 return (textureLod(halo,t,l).rgb*2.+textureLod(halo,t+dx,l).rgb+textureLod(halo,t-dx,l).rgb+textureLod(halo,t+dy,l).rgb+textureLod(halo,t-dy,l).rgb)/6.;
}
void main(){
 vec2 p=pt(uv);vec2 sp=p;
 if(abs(slice.x)>.0001){
   float id=floor((p.y+.7)*slice.y);
   float a=hash(vec2(id,floor(F*.5)));
   p.x+=slice.x*sm(.42,.46,a)*(a-.68)*2.3;
 }
 vec2 q=R(slit.y)*(p);
 if(abs(slit.x)>.00001){
   q.x+=slit.x*sm(slit.w+.001,slit.w,abs(q.y-slit.z));
   p=R(-slit.y)*q;
 }
 vec2 X=uvOf(p);
 float rad=length(p);
 vec2 ca=(p-smear.xy)*(.15+1.81*rad);
 vec3 c;
 if(abs(smear.z)>.001){
   vec2 axis=mix(p-smear.xy,vec2(cos(smear.w),sin(smear.w)),sm(4.,5.,abs(smear.w)));
   vec2 ds=axis*vec2(9./16.,1.)*smear.z;
   float jitter=hash(gl_FragCoord.xy)-.5;
   vec3 mc=vec3(0.);
   for(int i=0;i<13;i++){
      float h=(float(i)+jitter)*.083333;
      mc+=read(X-h*ds,ca)*(1.-.61*h);
   }
   c=mix(read(X,ca),mc/9.035,.74);
 }else c=read(X,ca);
 c+=chem.y*(.28*glow(X,1.)+.24*glow(X,2.3)+.26*glow(X,3.8)+.28*glow(X,5.5)+.18*glow(X,6.8));
 c=mix(vec3(dot(c,vec3(.228,.698,.074))),c,color.y);
 c=(c-.32)*color.x+.32;
 c*=color.z*(1.-chem.x*sm(.27,1.07,rad));
 c=shoulder(max(vec3(0.),c));
 if(color.w>0.)c=mix(c,1.-c.bgr,color.w);
 c=mix(c,burn.rgb,burn.a);
 float flick=hash(floor(gl_FragCoord.xy)+vec2(floor(F/2.)*23.,F*.027));
 float g=((flick+hash(gl_FragCoord.yx+F*1.3))*.5-.5)*chem.w;
 c+=g*(1.-.5*maxc(c));
 c*=1.-fade.w*(.5+.5*cos(p.y*1979.));
 c=mix(c,vec3(fade.y),fade.x);
 if(fade.z>0.)c*=sm(.502-fade.z,.499-fade.z,abs(sp.y));
 frag=vec4(clamp(c,0.,1.),1.);
}