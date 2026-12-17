out vec2 uv;
out vec2 xy;
uniform vec4 geo; // centre, dimensions
uniform vec4 ori; // rotation, reference xy, distortion
uniform vec2 tilt;
uniform vec2 jitter;
void main(){
 uv=vec2((gl_VertexID==1||gl_VertexID==3)?1.:0.,gl_VertexID>1?1.:0.);
 xy=(uv-ori.yz)*geo.zw;xy.y*=-1.;
 float w=1.+dot(tilt,xy);
 vec2 pos=R(ori.x)*xy;
 gl_Position=vec4((pos+(geo.xy+jitter)*w)*vec2(1.125,2.),0.,w);
}