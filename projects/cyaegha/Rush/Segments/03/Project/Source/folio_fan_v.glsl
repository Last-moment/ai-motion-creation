// Thirty-six folded leaves and their copper guards, articulated about a single pin.
uniform vec4 place; // centre, size, angle
uniform vec4 folds; // opening, pitch, yaw, plate release
uniform vec4 fly; // angle of release, pulse, 2-D lens jitter
uniform vec2 jitter;
out vec2 paperXY;
out vec2 radius;
out vec2 across;
out float light0;
out float leaf;
out float loose;
vec3 V(float h){
 float angle=(h/36.-.5)*folds.x;
 float full=2.722/36.;
 float end=sm(.0,.51,abs(h/36.-.5));
 float ridge=(.17+.16*end)*sqrt(max(.0,sq(full)-sq(folds.x/36.)))+.0021;
 float depth=mix(-ridge,ridge,mod(h,2.));
 return vec3(sin(angle),cos(angle),depth);
}
void main(){
 int id=gl_VertexID/6;
 int v=gl_VertexID%6;
 float i=float(id);
 float j=float(id)+float(v==1||v==4||v==5);
 float r=(v==2||v==3||v==5)?1.:.021;
 float a=(j/36.-.5)*2.722;
 float slip=sm(0.,1.,folds.w*2.11-i/36.);
 float phase=(i+.5)/36.;
 vec3 base=V(j);
 vec3 left=V(i),right=V(i+1.);
 vec3 centre=(left+right)*.5;
 vec3 n=normalize(cross(right-left,centre));
 float ang=sm(.0,1.,slip)*(.816+hash(vec2(5.6,i)));
 vec3 p=r*base;
 vec3 offset=centre*(.38+.063*sin(i*3.12));
 p-=offset;
 p.yz=R(ang*(.26+.451*sin(phase*14.54)))*p.yz;
 p.xz=R(ang*1.452)*p.xz;
 p.xy=R(ang*.44)*p.xy;
 p+=offset+(1.651+.738*hash(vec2(i+334.,.54)))*slip*centre;
 p.z-=1.248*slip*slip;
 p.xz=R(folds.z)*p.xz;
 p.yz=R(folds.y)*p.yz;
 p.xy=R(place.w)*p.xy;
 p*=place.z;
 float w=max(.16,1.+p.z*.43);
 vec2 screen=p.xy+(place.xy+jitter)*w+fly.zw*(w-.96);
 gl_Position=vec4(screen*vec2(1.125,2.),clamp(p.z*.26,-.98*w,.98*w),w);
 paperXY=vec2(sin(a),cos(a))*r;
 radius=vec2(r,a);
 across=vec2(j,v==0||v==2||v==3?0.:1.);
 light0=dot(n,vec3(.31,-.283,.6));
 leaf=i;
 loose=slip;
}