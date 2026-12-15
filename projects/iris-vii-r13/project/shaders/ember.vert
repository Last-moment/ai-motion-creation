#version 410 core
// Taper each folded flame by arclength; retard the curl at the root.
// Lines around its hollow edge outlive the opaque body.
uniform sampler2D spect;
uniform vec4 pos;
uniform vec4 clock0;
out vec2 uv;
flat out float id;
out float cell;
float h(float k){return fract(9875.1746*sin(17.1457*k+71.642));}
void main(){
    float a=float(gl_InstanceID);
    float g=mod(a,7.);
    float m=floor(a/7.);
    float r=h(a), s=h(g+4.);
    float along=float(gl_VertexID/2)/56.;
    float side=2.*float(gl_VertexID%2)-1.;
    float n=(g-3.)/3.;
    float b=(m-4.)/4.;
    float t=clock0.x-749.;
    float phase=t*(.16+.132*s)+s*13.+12.-along*(7.48+s*4.73);
    float em=textureLod(spect,vec2(.03+.115*g,(749.+t-4.*r+.5)/1170.),0.).r;
    float u=clamp(clock0.y*(1.12-.24*r-.19*abs(n))+.03,0.,1.);
    float burn=(1.07-.51*abs(n)+.17*sin(.29*t+8.*s)+.11*em);
    float length0=burn*(.98-.18*b*b+.10*h(m+3.))*(.94+.11*sin(.241*t+7.*s-1.5*b));
    float ht=along*u*length0;
    float w=(.91-along*.89)*(.22+.69*sin(3.1*pow(along,.68))+.28*pow(cos(phase*1.07),2.))+.026;
    float curl=sin(phase)*.032+sin(phase*.47)*.023+sin(phase*1.8)*.006;
    float x=n*(.204+.237*ht)+(.014+.055*ht)*b+curl*(.63+.77*ht)+clock0.w*ht;
    float width=(.077+.035*s)*w;
    bool carved=m==7.;
    if(carved){x+=(.041*sin(phase-1.4)+.032*sin(phase*1.7))*ht; width*=1.46;}
    float cut=mod(m,3.);
    float thin=1.-step(.5,cut);
    float nail=mix(width,.0036+.0025*r,thin)*(.98-.64*pow(along,4.));
    x+=side*nail;
    vec2 p=pos.xy+vec2(x*pos.z*mix(.09,1.,u),-ht*pos.w);
    p.x+=pos.w*.0038*sin(phase*2.+b);
    uv=vec2(side,along);id=a;cell=em;
    gl_Position=vec4((p-vec2(960.,540.))/vec2(960.,-540.),0.,1.);
}
