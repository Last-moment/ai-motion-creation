#version 410 core
uniform vec4 origin; // x y scale flight distance
uniform vec4 flight; // local time, rotation, density, clock
flat out vec3 root;
out vec2 stamp;
flat out float visible;
flat out float index;
const float TAU=6.28318531;
float h(float v){return fract(sin(v*11.49+73.89)*4798.33);}
void main(){
    float id=float(gl_InstanceID);
    float u=h(id+.08),a=id*2.39996323;
    float v=h(id+.88),w=h(id+3.8);
    float t=flight.x;
    float phase=clamp((t-(.09+.48*u+.129*sin(a)))*2.31,0.,1.37);
    float z=1.36-2.72*v;
    vec3 ray=vec3(cos(a),sin(a),z);ray=normalize(ray);
    float m=flight.y*.01745329252;
    ray.xz=mat2(cos(m),sin(m),-sin(m),cos(m))*ray.xz;
    float force=phase*phase*(1.9-v*.84)+.38*phase;
    vec3 p=ray*(.868+.169*w+force*2.14);
    p.x+=.167*sin(a*6.17+3.2*phase)*force;
    p.y-=.63*force;
    p.z+=force*.96;
    float sl=3.66-p.z;
    float f=3.66/max(.08,sl);
    float span=origin.z*f*(.014+.022*w)*(id<74.?2.71:1.);
    float angle=atan(ray.y,ray.x)+flight.w*1.43+phase*2.3;
    mat2 rot=mat2(cos(angle),sin(angle),-sin(angle),cos(angle));
    vec2 ink=vec2((gl_VertexID%2)*2-1,(gl_VertexID/2)*2-1);
    vec2 pixel=origin.xy+(origin.z*p.xy)*f+rot*(ink*vec2(1.93,1.)*span);
    root=vec3(p.z,w,u);
    gl_Position=vec4((pixel-vec2(960.,540.))/vec2(960.,-540.),0.,1.);
    visible=(1.-smoothstep(.95,1.31,phase))*smoothstep(.11,.37,sl)*flight.z;
    stamp=ink;index=id;
}