#version 410 core
in vec2 UV;
flat in vec3 color;
flat in float alpha;
flat in int kind;
out vec4 outputPixel;
void main(){
    float d=length(UV);
    if(kind<4)d=max(abs(UV.x),abs(UV.y));
    if(kind==5)d=length(UV)+abs(UV.x*UV.y)*2.71;
    float a=1.-smoothstep(.65,1.,d);
    outputPixel=vec4(color,alpha*a);
}