in vec2 uv;
uniform sampler2D front,basePlane,shape;
layout(location=0) out uvec4 record;
void main(){
 ivec2 xy=ivec2(gl_FragCoord.xy);
 vec3 c=clamp(texelFetch(front,xy,0).rgb,0.,1.);
 vec3 b=clamp(texelFetch(basePlane,xy,0).rgb,0.,1.);
 vec3 d=c-b;
 vec3 need=max(d/max(vec3(.000001),1.-b),-d/max(vec3(.000001),b));
 float m=maxc(need);
 float a=maxc(abs(d))<.0002?0.:min(1.,m*1.057+.0018);
 float opacity=texelFetch(shape,xy,0).a;
 a=max(a,min(1.,max(.0,opacity)));
 vec3 ink=a<.0002?vec3(0.):b+d/a;
 record=uvec4(clamp(vec4(ink,a),0.,1.)*65535.+.5);
}