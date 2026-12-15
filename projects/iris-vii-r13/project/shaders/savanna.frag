#version 410 core
in vec2 UV;
uniform vec4 sun;
uniform vec4 wind;
out vec4 result;
float hash(vec2 p){
   vec3 p3=fract(p.xyx*vec3(.1031,.1030,.0973));
   p3+=dot(p3,p3.yzx+33.33);
   return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
   vec2 i=floor(p), a=fract(p);
   a=a*a*(3.-2.*a);
   return mix(mix(hash(i),hash(i+vec2(1,0)),a.x),mix(hash(i+vec2(0,1)),hash(i+1.),a.x),a.y);
}
float palm(vec2 p,float size,float rot,float curl,float seed){
   float s=sin(rot),c=cos(rot);
   vec2 q=mat2(c,-s,s,c)*p/size;
   float x=q.x;
   q.y+=curl*x*x;
   float y=abs(q.y);
   float root=1.-smoothstep(.004,.011,y+.005*x);
   float reach=.023+.192*pow(max(0.,sin(3.14159*clamp(x,0.,1.))),.72);
   float A=x-y*(.23+.64*x)-y*y*.86;
   float idx=A*18.8+.221*sign(q.y);
   float r=hash(vec2(floor(idx),seed+floor(sign(q.y))));
   float space=abs(fract(idx)-.5);
   float spine=1.-smoothstep(.04,.056,space);
   float edge=smoothstep(.015,.044,reach-y*(.93+.32*r));
   float tooth=1.-smoothstep(.229,.38,space+.145*y-.14*x);
   float tip=(1.-smoothstep(.0,.021,x-1.))*smoothstep(-.012,.014,x);
   return max(root,edge*tooth*(1.-.232*spine))*tip;
}
void main(){
    vec2 p=vec2(UV.x,1.-UV.y)*vec2(1920,1080);
    vec2 v=(p-sun.xy)/sun.z;
    float r=length(v),ang=atan(v.y,v.x);
    float a=wind.z*.023;
    // Gold stock, overprinted in three flat colours and cut by moving fronds.
    vec3 edge=vec3(.536,.574,.161);
    vec3 disk=vec3(1.,.933,.553);
    vec3 col=mix(disk,vec3(.998,.652,.162),smoothstep(197.,687.,r));
    col=mix(col,edge,smoothstep(683.,686.,r));
    float ribs=sin(ang*29.+.44)+.61*cos(ang*53.+.14);
    col+=vec3(.119,.116,.044)*smoothstep(.783,.82,ribs)*smoothstep(341.,567.,r);
    vec2 s=v+wind.xy*.48;
    float mid=palm(s-vec2(-1298.,-213.),1033.,.594+a,.327,9.);
    mid=max(mid,palm(s-vec2(1440.,823.),1420.,3.97+a,.12,4.));
    mid=max(mid,palm(s-vec2(1073.,-618.),1171.,2.513-a,-.027,6.));
    mid=max(mid,palm(s-vec2(-1245.,463.),1212.,-.191+a,.108,7.));
    col=mix(col,vec3(.201,.275,.077),mid*.942);
    vec2 d=v+wind.xy*.89;
    float far=palm(d-vec2(-919.,-363.),935.,.416+a,.337,1.);
    far=max(far,palm(d-vec2(1329.,-96.),1021.,2.99-a,-.139,3.));
    far=max(far,palm(d-vec2(-1173.,1118.),1322.,-.83-a,.155,7.));
    far=max(far,palm(d-vec2(-1310.,540.),992.,.249+a,-.093,2.));
    far=max(far,palm(d-vec2(1380.,662.),1124.,3.99+a,-.153,5.));
    far=max(far,palm(d-vec2(1060.,1251.),1318.,4.86-a,-.317,3.));
    float trunk=smoothstep(1018.,1021.,abs(d.x+.107*d.y+.00014*d.y*d.y)+39.*sin(.004*d.y));
    vec3 night=vec3(.038,.073,.053);
    col=mix(col,night,max(far,trunk*.952));
    col+=vec3(.271,.224,.186)*exp(-r*r*.000006)*(.863+.37*wind.w);
    // A tiny dusting of foil, never a new noisy sky on each frame.
    float speck=hash(floor(d*.17));
    col+=vec3(.197,.151,.037)*smoothstep(.987,1.,speck)*(1.-.7*far);
    // The palm sits against a clear piece of sun. No black bar behind the fingers.
    float w=smoothstep(.95,1.53,wind.z)*(1.-smoothstep(2.55,3.43,wind.z));
    float pen=length((v-vec2(823.,353.))*vec2(.89,1.19));
    float lift=(1.-smoothstep(308.,627.,pen))*w;
    col=mix(col,vec3(.992,.754,.233),lift*.821);
    result=vec4(col,1.);
}
