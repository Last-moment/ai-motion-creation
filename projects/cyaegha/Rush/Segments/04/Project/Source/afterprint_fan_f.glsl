in vec4 uv;
in vec3 warp;
uniform vec3 ink1,ink2,edge;
uniform vec4 silk; // exposure, opacity, gold, relief
out vec4 result;
void main(){
 float gloss=.5+.5*cos(uv.x*9.78+warp.y*3.+uv.y*1.13);
 float sh=pow(gloss,7.);
 float satin=sm(.23,.81,gloss);
 vec3 p=mix(ink1,ink2,clamp(.38+.57*warp.x+.11*uv.y,.0,1.));
 if(warp.z>.5)p=mix(p,mix(ink2,edge,warp.y),.24);
 float e=sm(.568,1.,abs(uv.y));
 p+=edge*(.119*sh+.067*satin+.27*e)*silk.w;
 p*=1.+silk.w*(.29*warp.x-.216*uv.y);
 p=mix(p,edge,silk.z*sm(.652,.889,-uv.y));
 float d=max(.019,min(.754,fwidth(uv.y)*.477));
 float op=uv.w*silk.y*sm(.0,.22,uv.z)*(1.-sm(1.-d,1.+d,abs(uv.y)));
 if(warp.z>.5)op*=.72+.28*warp.y;
 result=vec4(p*op*silk.x,op);
}