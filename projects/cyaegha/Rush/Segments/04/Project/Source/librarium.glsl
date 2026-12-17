in vec2 uv;out vec4 frag;
uniform sampler2D tower;
uniform vec4 lens; // pan, zoom, roll
uniform vec4 emulsion;
uniform vec2 jitter;
uniform float h;
void main(){
 vec2 p=pt(uv)-jitter;
 vec2 q=R(-lens.w)*p/lens.z;
 vec2 tc=q*vec2(.5625,-1.)+lens.xy;
 float r=length(q);
 float smudge=emulsion.x;
 vec3 src=textureLod(tower,tc,smudge).rgb;
 vec3 b=src-textureLod(tower,tc,smudge+1.02).rgb;
 src+=b*.32;
 float y=dot(src,vec3(.259,.64,.101));
 vec3 film=mix(vec3(.052,.063,.134),vec3(.304,.316,.43),sm(.039,.41,y));
 film=mix(film,vec3(.993,.867,.794),sm(.343,.953,y));
 vec3 chroma=(src-y)*vec3(1.01,1.073,1.091);
 vec3 c=mix(src,film+chroma,.583);
 float rose=sm(.013,.194,src.r-src.g);
 float jade=sm(.0,.17,src.g-src.r);
 c+=rose*vec3(.033,.007,.024)+jade*vec3(.013,.048,.053);
 // Sky visible through the opening blossom in the previous shot.
 float opacity=1.;
 if(h<21.){
  float w=sm(-1.5,12.,h);
  vec2 s=R(-.007*h)*p;
  float n=noise(s*4.+3.65+h*.024);
  float v=noise(s*7.6+n*.6);
  float edge=sm(-.576,.389,s.y+s.x*.656+.234*v);
  vec3 cloud=mix(vec3(.526,.476,.712),vec3(.893,.813,.91),v*.628+.183*n);
  vec3 sky=mix(vec3(.746,.881,.988),vec3(1.07,.953,.867),exp(-sq(length(s-vec2(.242,.233))*1.763)));
  sky=mix(cloud,sky,edge);
  float a=sm(.025,.641,w)*sm(-.294,.291,w*1.12-r+.018*n);
  float haze=sm(.27,.82,y)*sm(21.,10.,h);
  c=mix(c,sky,haze*.486);
  c=mix(sky,c,.481+.519*sm(.0,.56,w));opacity=mix(clamp(a,0.,1.),1.,sm(11.,19.5,h));
 }
 float highlight=emulsion.z;
 float k=sin(atan(q.y,q.x)*7.-.078*h+r*3.46);
 float g=sm(.094,.20,r)*sm(.76,.351,r);
 float gleam=(.34+highlight*.68)*sm(.62,.95,k)*g;
 float w=emulsion.y;
 c=c*emulsion.w+gleam*vec3(.317,.139,.07)*w*(.29+.791*y);
 c+=vec3(.075,.13,.141)*w*sm(.089,.243,src.g-src.r+.074*y)*(.51+highlight);
 c+=vec3(.32,.181,.129)*sm(.26,.0,r)*w*(.15+.26*highlight);
 c+=vec3(.019,.017,.045)*w*(1.-y);
 c*=1.-.29*sm(.12,.91,length(p))*w;
 frag=vec4(c*opacity,opacity);
}