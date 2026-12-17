in vec2 uv;
uniform sampler2D img;
out vec4 frag;
void main(){
 vec3 c=vec3(0.);
 for(int i=0;i<2;i++)for(int j=0;j<2;j++){
 vec3 s=texelFetch(img,2*ivec2(gl_FragCoord.xy)+ivec2(i,j),0).rgb;
 c+=min(vec3(2.),s)*sm(.54,1.1,dot(s,vec3(.28,.56,.16)))*.25;
 }
 frag=vec4(c,1.);
}