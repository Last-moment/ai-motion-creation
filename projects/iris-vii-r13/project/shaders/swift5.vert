#version 410 core
uniform vec4 body, joint;
uniform float shadePass;
out vec2 UV;
out float shade;
void main(){
   const ivec2 wh=ivec2(60,52);
   const ivec2 tri[6]=ivec2[6](ivec2(0,0),ivec2(1,0),ivec2(0,1),
                               ivec2(0,1),ivec2(1,0),ivec2(1,1));
   int k=gl_VertexID/6;
   UV=vec2(ivec2(k%wh.x,k/wh.x)+tri[gl_VertexID%6])/vec2(wh);
   vec2 pos=(UV-.5)*vec2(1.,2./3.);
   vec2 lateral=normalize(vec2(.435,.9));
   float across=dot(pos-vec2(.092,-.062),lateral);
   vec2 a=across<0.?joint.xy:joint.zw;
   vec2 arm=vec2(clamp(abs(across)-.102,0.,.156),max(abs(across)-.258,0.));
   float z=dot(arm,sin(a))*body.w;
   pos+=lateral*sign(across)*dot(arm,cos(a)-1.);
   shade=clamp(.21*dot(arm,abs(sin(a)))-z*.00011,0.,.14);
   float c=cos(body.z),s=sin(body.z);
   vec2 view=mat2(c,s,-s,c)*pos*body.w;
   float w=1.-z/2460.*(1.-shadePass);
   view+=body.xy*w+shadePass*(vec2(-37.,27.)+z*vec2(-.115,.102));
   gl_Position=vec4(view/vec2(960.,-540.)+vec2(-w,w),0.,w);
}
