in vec2 uv;
uniform sampler2D img;
uniform float fac;
out vec4 frag;
void main(){frag=vec4(texelFetch(img,ivec2(gl_FragCoord.xy),0).rgb*fac,0.);}