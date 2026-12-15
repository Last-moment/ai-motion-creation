#version 410 core
in vec2 UV;
flat in vec3 rgb;
flat in float density;
flat in int kind;
out vec4 film;
void main(){
    vec2 p=abs(UV);
    float d=(kind==0||kind==2)?length(p):(kind==3?p.x+p.y:max(p.x,p.y));
    if(d>1.)discard;
    float edge=smoothstep(-.001,min(.475,max(.048,fwidth(d))),1.-d);
    film=vec4(rgb,density*edge);
}
