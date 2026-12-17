out vec2 uv;
out vec3 colour;
out vec3 data;
uniform vec4 project; // z time, spread, twist, scale
uniform vec4 shoot; // centre x,y,amount,colour family
uniform vec2 jitter;
uniform float seed;
void main(){
 vec2 t=vec2(gl_VertexID==1||gl_VertexID==3?1.:0.,gl_VertexID>1?1.:0.);
 uv=t*2.-1.;
 float i=float(gl_InstanceID);float key=seed+119.;
 float a=hash(vec2(i,key));
 float b=hash(vec2(key*1.25,i+1.));
 float c=hash(vec2(i+1.5,key+3.));
 float k=hash(vec2(key-15.,i+1.3));
 float phase=hash(vec2(key+15.,i+88.));
 float dt=project.x;
 float phi=a*TAU+.25*sin(4.*b+dt*.08)+project.z;
 float depth=.15+.85*fract(c+1.-dt*.00241);
 float radius=(.07+.89*pow(b,.74))*(.64+project.y*(.45+.8*k));
 float grav=.000039*dt*dt*(.25+k);
 vec2 p=vec2(cos(phi),sin(phi))*(radius+.0017*dt)*vec2(1.28,.91);
 p+=vec2(.0011*dt*phase,-grav+.1*sin(dt*.034+c*9.));
 float scl=(.005+.02*k*k)*(.74+.53*project.y)*project.w;
 float angle=c*TAU+dt*(.03+.088*b);
 vec2 edge=uv*scl;
 float facing=sin(b*13.+dt*(.048+.06*k));
 edge.x*=.11+.68*abs(facing);edge.y*=1.27;
 edge.y+=uv.x*uv.x*.17*scl;
 vec2 xy=p+R(angle)*edge;
 float fade=sm(.15,.21,depth)*sm(1.,.92,depth);
 gl_Position=vec4(((shoot.xy+jitter)*depth+xy)*vec2(1.125,2.),0.,depth);
 vec3 tint=phase<.31?mix(vec3(.96,.745,.728),ecru,k):mix(vec3(.69,.06,.137),peach,k*.97);
 if(phase>.91)tint=mix(vec3(.056,.34,.38),mint,k);
 if(shoot.w==1.)tint=phase<.32?ecru:mix(ice,mint,phase);
 if(shoot.w==2.)tint=phase<.33?vec3(.028,.024,.074):mix(vec3(.751,.083,.197),peach,k);
 if(shoot.w==3.)tint=mix(vec3(.073,.028,.119),vec3(.64,.076,.154),k);
 colour=tint*(.43+.71*abs(facing));
 data=vec3(facing,shoot.z*fade,1.-sm(.14,.35,depth));
}