#version 410 core
out vec2 UV;
void main(){
    UV=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));
    gl_Position=vec4(UV*2.-1.,0.,1.);
}