in vec2 uv;in vec3 colour,data;
out vec4 frag;
void main(){
 vec2 q=uv;
 q.y+=.086*exp(-sq(q.x*3.4))*sm(.01,.8,q.y);
 q.x-=.174*(q.y*q.y-.43);
 q.x*=1.27-.34*q.y;
 float r=length(q);
 float aa=min(.47,fwidth(r)*.92+.44*data.z);
 float a=(1.-sm(.80-aa,.80+aa,r))*data.y;
 if(a<.001)discard;
 float edge=sm(.55,.78,r);
 float shine=.112*sm(.7,.73,sin(q.y*3.+q.x*1.6))*sm(-.34,.51,q.x)*data.x;
 vec3 c=colour*(.92+.19*uv.x-.2*abs(q.y)+edge*.18 +shine)+ecru*.17*pow(max(.0,q.y),3.);
 c*=.95+.13*sm(-.18,.02,q.x+q.y*.12);
 frag=vec4(c*a,a);
}