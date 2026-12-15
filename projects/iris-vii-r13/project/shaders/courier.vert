#version 410 core
uniform sampler2D course;
uniform vec4 sc;
uniform vec4 adv;
out vec2 coord;
out vec3 world;
out float edge;
float span=1.0/1023.;
vec3 route(float x){
    vec3 k=textureLod(course,vec2(clamp(x,0.,1.),.5),0.).rgb;
    float t=adv.x;
    k.y+=69.*sin(x*14.+(t-1094.)*.093)*sin(x*3.14);
    k.x+=83.*cos(6.*x+(t-1098.)*.098);
    return k;
}
void main(){
    float u=float(gl_VertexID/2)/64.,v=float(gl_VertexID%2);
    float x=(adv.y+u)*.08467+adv.z;
    vec3 a=route(x);
    vec3 dg=route(x+span)-route(x-span);
    vec2 unit=normalize(dg.xy+vec2(.000001));
    vec2 edgeward=vec2(-unit.y,unit.x);
    float ph=x*18.84956-(adv.x-1085.)*.127;
    float bend=.64+.67*sin(ph+1.7)+.208*sin(ph*2.+2.);
    float w=(v-.5)*(.99+.311*a.z)*sc.w;
    a.xy+=edgeward*w*cos(bend);
    a.z+=sin(bend)*w*.0018;
    // A folded sheet flies as a single body. No card is capable of
    // retiming the packet independently of its neighbours.
    float k=sc.z*(1.+a.z*.097);
    a.xy=(a.xy-vec2(960.,540.))*k+sc.xy;
    world=vec3(a.xy,a.z*164.);
    edge=x;coord=vec2(u,v);
    gl_Position=vec4((a.xy-vec2(960.,540.))/vec2(960.,-540.),-.473*a.z,1.);
}