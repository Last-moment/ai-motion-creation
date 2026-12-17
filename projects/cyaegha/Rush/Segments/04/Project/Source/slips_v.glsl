out vec2 uv;
out vec3 sur,light;
flat out float rank;
uniform vec4 scene; // start, now, camera, spread
uniform vec2 jitter;
uniform vec2 iris;
uniform vec4 warp;
mat3 du(float a){float s=sin(a),c=cos(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}
mat3 dv(float a){float s=sin(a),c=cos(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
mat3 dw(float a){float s=sin(a),c=cos(a);return mat3(c,s,0.,-s,c,0.,0.,0.,1.);}
void main(){
 int k=gl_VertexID,j=k/6,n=k%6;
 vec2 A=vec2((j%16)+int(n==1||n==4||n==5),(j/16)+int(n==2||n==3||n==5))/vec2(16.,13.);
 uv=A;
 float i=rank=float(gl_InstanceID);
 float dice=fract(i*.7638+.71);
 float t=scene.y;
 float time=(t-(i*.7137+floor(i/5.)*8.369+4.*sin(i*2.379)))/51.;
 float progress=sm(.0,.64,time);
 float ph=i*2.39996+scene.z*.49;
 float z=7.28-7.32*time;
 float turn=ph+time*.783+.494*sin(.032*t+2.449*i);
 float spread=(.491+.49*dice)*scene.w+1.326*(1.-progress);
 vec3 centre=vec3(spread*vec2(cos(turn),sin(turn)),z);
 centre.xy+=vec2(.069*sin(.071*t),.068*cos(.039*t))*z;
 vec2 xy=(A-.5)*vec2(.751,1.);
 float flap=t*.088+i;
 float bend=sin(xy.y*3.26+flap);
 float roll=cos(xy.x*3.764+flap);
 vec3 pos=vec3(xy,.154*bend+.084*roll);
 vec3 norm=vec3(.316*sin(xy.x*3.764+flap),-.5*cos(xy.y*3.26+flap),1.);
 mat3 spin=dw(turn+.187*sin(t*.061)+t*(dice-.5)*.12)*dv(1.+i*.857+t*.045)*du(t*.073+i+flap*.176);
 float size=(.14+.32*fract(i*.387))*sm(0.,.21,time);
 vec3 p=centre+spin*pos*size;
 vec2 projected=p.xy+iris*(1.-p.z*.392);
 sur=vec3(A,p.z);
 light=spin*norm;
 vec2 at=projected*vec2(1.125,2.)+jitter*vec2(1.125,2.)*p.z;
 gl_Position=vec4(at,p.z*.987-.14,p.z);
}