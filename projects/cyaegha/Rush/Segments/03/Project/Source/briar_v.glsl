// Undulating woven fabric and bent filigree mounted on one 3D lattice.
out vec2 uv;
out vec3 normal,eyeRay,p0;
flat out int slot;
flat out float weave;
uniform vec4 cam;        // projected centre, magnification, z roll
uniform vec4 twist;      // time, arc, wind, sweep
uniform vec4 glass;      // aperture x y, focus, stage
uniform vec4 parts;      // lon lat period phase
uniform vec2 jitter;
mat3 X(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}
mat3 Y(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
vec3 curve(float u,float i){
 float k=i*.927+twist.x*.314;
 float t=twist.x;
 vec3 p=vec3(0.);
 float a=i*2.399963+twist.y;
 float h=twist.w;
 float d=.5+.5*sin(i*761.);
 float low=glass.w;
 if(low<.5){
    float c=sin(u*PI);
    float r=.128+(.71+.52*d)*c-.093*u;
    a+=1.251*u+.24*sin((u+.151)*TAU)+.16*sin(t+i);
    p.xy=vec2(r*cos(a),r*sin(a)*(.761+.289*d));
    p.z=.212+.641*d-.267*cos(u*TAU+t)+.21*u;
 }else if(low<1.5){
    float r=.102+1.333*u+.168*cos(u*7.+k);
    a+=.841*sin(k+u*2.389+t*.437)-.52+.8*d+u*(.671+.77*d);
    p.xy=vec2(cos(a),sin(a))*(r*vec2(1.294,.839));
    p.z=.712+.451*sin(u*2.32+k+t*.5)-.249*u*h;
 }else{
    a=i*PI+1.012+twist.y*.553+.223*sin(i*6.088+t);
    float spin=.227*i+1.031;
    // Two great lengths of silk slide across the near margin. A tapered lift on the trailing edge.
    float y=(u-.5)*3.67;
    float x=.87+.138*cos(u*8.+spin+t)+.106*cos(i+t*2.711)+.18*d;
    x-=(.402+.183*cos(4.1*u))*h+.038*u;
    p.xy=R(a)*vec2(x,y);
    p.z=-.603+.244*cos(u*7.+i*4.+t)-.339*h;
 }
 return p;
}
vec3 loom(float u,float w,float i){
 float t=twist.x,k=i*2.74+.966*sin(i*3.+u*2.)+t;
 vec3 P=curve(u,i);
 vec3 D=normalize(curve(u+.0007,i)-curve(u-.0007,i));
 vec3 A=normalize(cross(D,vec3(.093,.164,-1.)));
 vec3 B=cross(D,A);
 float bias=glass.w<1.5?1.:.553;
 float bank=.992*sin(u*6.52+k)*bias+.881*twist.z*cos(6.*u-.477*k);
 float d=pow(max(.0,sin(u*PI)),.651);
 float r=(glass.w<.5?.083:glass.w<1.5?.061:.151);
 if(glass.w<.5&&i>5.)r*=.19;
 if(glass.w>1.5&&i>1.99)r*=.143;
 float wide=r*(.11+d*.963);
 float y=w*wide;
 float z=(1.-w*w)*r*.237*d+.071*r*sin(w*7.941+u*14.+t)*d;
 P+=A*(cos(bank)*y-sin(bank)*z)+B*(sin(bank)*y+cos(bank)*z);
 return P;
}
void main(){
 int n=gl_VertexID,quad=n/6,tri=n%6,C=int(parts.x);
 float i=float(gl_InstanceID)+parts.w;
 float u=float(quad%C+int(tri==1||tri==4||tri==5))/parts.x;
 float v=float(quad/C+int(tri==2||tri==3||tri==5))/parts.y*2.-1.;
 vec3 p=loom(u,v,i);
 vec3 x=loom(u+.001,v,i)-loom(u-.001,v,i);
 vec3 y=loom(u,v+.001,i)-loom(u,v-.001,i);
 vec3 N=normalize(cross(x,y));
 mat3 rot=Y(.216*sin(twist.x*.682))*X(.218*cos(twist.x*.818));
 p=rot*p;p.xy=R(cam.w)*p.xy;
 normal=rot*N;normal.xy=R(cam.w)*normal.xy;
 float z=2.829+p.z;
 vec2 at=cam.xy+jitter+(cam.z*2.829*p.xy+glass.xy*(p.z-glass.z))/z;
 gl_Position=vec4(at*vec2(1.125,2.)*z,z*.977-.231,z);
 uv=vec2(u,v);eyeRay=vec3(-p.xy,-z);p0=p;slot=int(glass.w);weave=i;
}