#version 410 core
uniform sampler2D matte;
uniform float clock;
in vec2 UV;
out vec4 result;
void main(){
    vec4 paper=texture(matte,UV);
    if(paper.a<.002)discard;
    vec2 dt=vec2(1./1920.,1./1080.);
    float rim=1.-smoothstep(.046,.476,texture(matte,UV+dt*vec2(1.25,1.85)).a);
    float cold=1.-smoothstep(.061,.469,texture(matte,UV+dt*vec2(-.71,-.69)).a);
    float bounce=.56+.43*cos(11.3*UV.x+1.4*UV.y-.08*clock);
    float permit=smoothstep(.82,.99,paper.a);
    float face=1.-smoothstep(.05,.35,abs(paper.a-.55));
    rim*=permit;cold*=permit;
    vec3 ink=paper.rgb+vec3(1.,.67,.22)*rim*bounce+vec3(.41,.61,.75)*cold*.3;
    result=vec4(ink,smoothstep(.022,.54,paper.a));
}
