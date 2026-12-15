#version 410 core
in vec2 UV;
in float shade;
uniform sampler2D engraving,paper;
uniform vec3 black,ivory,ocean;
uniform float shadePass,rim;
out vec4 ink;
void main(){
    float cover=texture(paper,UV).r;
    float hatch=clamp(.5-(texture(engraving,UV).r-.5)*1.38,0.,1.);
    float a=max(cover,hatch);
    vec3 color=mix(ivory*(1.-shade),black,hatch/max(.004,a));
    if(rim>.001 && shadePass<.5){
        float d0=texture(paper,UV+vec2(-.0014,.0046)).r;
        float d1=texture(engraving,UV+vec2(-.0014,.0046)).r;
        float k=clamp(max(d0,1.-d1)-a,0.,1.)*smoothstep(.44,.77,UV.x)*rim;
        color=mix(color,mix(ivory,vec3(1.,.91,.64),.46),k);
        a+=k;
    }
    ink=vec4(mix(color,ocean*.755,shadePass),a*(1.-.35*shadePass));
}
