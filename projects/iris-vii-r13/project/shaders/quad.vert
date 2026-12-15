#version 410 core
out vec2 UV;
out vec2 XY;
uniform vec4 BOX;            // centre, extent; all units are 1/1920th of the image
uniform vec4 BASIS;
void main(){
    UV=vec2(float(gl_VertexID%2),float(gl_VertexID/2));
    vec2 p=(UV-.5)*BOX.zw;
    p+=p.yx*BASIS.zw;
    XY=BOX.xy+mat2(BASIS.x,BASIS.y,-BASIS.y,BASIS.x)*p;
    gl_Position=vec4(XY/vec2(960.,-540.)+vec2(-1.,1.),0.,1.);
}