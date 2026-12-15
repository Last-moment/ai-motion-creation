#version 410 core
uniform vec3 camera;
uniform vec2 banking;
in vec3 space;
in vec3 local;
out vec3 cell;
noperspective out vec2 coatXY;
void main(){
    vec3 d=space-camera;
    float w=-d.z;
    vec2 screen=vec2(dot(d.xy,vec2(banking.x,-banking.y)),dot(d.xy,banking.yx));
    gl_Position=vec4(screen*vec2(2016./960.,-2016./540.),1.0095694*w-80.382775,w);
    cell=local;
    coatXY=camera.xy+d.xy*(camera.z/w);
}
