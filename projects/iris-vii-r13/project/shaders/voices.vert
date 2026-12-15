#version 410 core
// A pleated thin film. The frequencies are not decorative keyframes.
// Each pleat has two illuminated edges and samples the local sound once.
uniform sampler2D spect;
uniform vec4 at;      // time relative to clip in frames, wave, tilt, x drift
uniform vec4 area;    // centre x and y, width, height
uniform vec3 ash,flame,tip;
uniform vec4 fan;     // bend, lean, delay, intensity
flat out vec3 ink;
out vec2 local;
flat out float order;
flat out vec2 code;
float rnd(float j){return fract(931.873*sin(j*135.739));}
void main(){
   int k=gl_InstanceID/2;
   float a=(float(k)+.5)/192.;
   float layer=float(gl_InstanceID%2);
   float pitch=area.z/192.;
   float sel=rnd(float(k)+1.);
   float s=.045+.908*fract(2.*a);
   float t=at.x-fan.z*(.49+.5*layer+sel*2.+(1.-a)*5.);
   float w=textureLod(spect,vec2(s,(t+.5)/1170.),0.).r;
   float tail=textureLod(spect,vec2(s,(t-3.8)/1170.),0.).r;
   int idx=gl_VertexID/2;
   float v=float(idx)/18.;
   float x=float(gl_VertexID%2);
   local=vec2(x,v);
   float row=sin(17.43*a+at.y)+.86*sin(a*5.53+1.4*at.y);
   float rise=(.18+.22*sel+.41*(w+tail)*.5+.34*w*w+.145*row);
   float f=.74*a+.25*sel;
   vec2 p=area.xy+vec2((a-.5)*area.z+at.w,-area.w*v*rise);
   float amount=.61*layer+.37*sel;
   p.y+=layer*.06*area.w+area.z*at.z*(a-.5);
   float crease=mod(float(k),2.)*2.-1.;
   float width=1.62+.83*amount;
   float melt=v*v*.86;
   p.x+=pitch*(x-.5)*width*(1.-melt)+area.w*(fan.y*v+fan.x*v*v*(.46*row+.71*sin(7.*v+at.y+6.*a)+.22*sel));
   p.y+=x*rise*melt*9.13;
   float depth=.115*layer+.19*crease*width*(x-.5)*v+.214*(w-.46)+.084*row*v;
   float g=1.-depth;
   ink=mix(ash,flame,clamp(.03+.71*sel+.35*w+.083*crease,0.,1.));
   ink=mix(ink,tip,clamp(.55*w*w+.19*layer-.11+.06*row,0.,1.));
   order=layer;
   code=vec2(crease,fan.w);
   gl_Position=vec4((p-vec2(960.,540.))/vec2(960.,-540.),g-.08,g);
}