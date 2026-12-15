#version 410 core
in vec2 UV;
in vec2 XY;
out vec4 paint;
uniform vec4 surface; // incident, light azimuth, optical thickness, intensity
uniform vec3 cobalt,warm,sky;
uniform sampler2D env;
float sq(float v){return v*v;}
vec3 deposit(float distance, float incidence, vec3 base){
    vec3 wavelength=vec3(630.,530.,425.);
    float path=2.*1.49*distance*sqrt(max(.0,1.-(1.-incidence*incidence)/sq(1.49)));
    vec3 tint=.62+.38*cos(6.283185*path/wavelength);
    return mix(base,base*(.18+.98*tint),.428);
}
void main(){
    vec2 p=(UV-.5)*2.;
    float r=length(p),z=sqrt(max(0.,1.-r*r));
    float lim=smoothstep(.988,1.,r);
    if(r>1.)discard;
    vec3 n=normalize(vec3(p,z));
    vec3 v=vec3(0.,0.,1.);
    float t=surface.x;
    vec3 l=normalize(vec3(.86*cos(surface.y),.93*sin(surface.y),.551));
    vec3 f=reflect(-v,n);
    float shade=dot(n,l);
    float nl=smoothstep(-.91,.91,shade);
    vec2 curl=f.xy+.052*sin(f.yx*6.+t*.21);
    float phase=.78*sin(2.7*curl.x+2.*curl.y+t*.233)+.37*cos(3.5*curl.y+t*.119)+.25*sin(f.z*7.2);
    float index=texture(env,clamp(.5+.402*curl, .0,1.)).r;
    float thin=surface.z+phase*43.+index*18.+4.*sin((n.x-.45*n.y)*9.+t);
    vec3 enamel=mix(mix(cobalt,sky,.297+.251*index),vec3(1.,.974,1.),smoothstep(.09,1.,nl));
    vec3 base=deposit(thin,z,enamel);
    float fres=.046+.954*pow(1.-z,4.);
    vec3 body=mix(base,sky,.819*fres);
    body-=vec3(.116,.113,.08)*exp(-sq((r-.891)*11.));
    body+=warm*pow(max(.0,dot(f,l)),27.3)*1.29;
    body+=sky*.86*pow(max(.0,dot(f,vec3(.451,.807,.374))),52.);
    float pin=abs(curl.y+.24*curl.x+.044*sin(curl.x*4.+t*.16)+.294);
    body+=(1.-smoothstep(.0,.061,pin))*.695*vec3(1.,.985,.896);
    body+=(1.-smoothstep(.0,.022,abs(pin-.088)))*.467*vec3(.881,.942,1.);
    body+=(1.-smoothstep(.0,.010,abs(r-.974)))*.51*warm;
    paint=vec4(body,(1.-lim)*surface.w);
}