#version 410 core
uniform vec3 camera;              // world camera, f = 2016 px
uniform vec2 banking;
in vec3 space;
in vec2 paper;
in float sheen;
out vec2 uv;
out vec3 point;
out float gloss;
void main(){
    vec3 d=space-camera;
    float w=-d.z;
    vec2 screen=vec2(dot(d.xy,vec2(banking.x,-banking.y)),dot(d.xy,banking.yx));
    // Near 40, far 8400. The triangles of the origami share one depth buffer.
    gl_Position=vec4(screen*vec2(2016./960.,-2016./540.),1.0095694*w-80.382775,w);
    uv=paper;point=space;gloss=sheen;
}