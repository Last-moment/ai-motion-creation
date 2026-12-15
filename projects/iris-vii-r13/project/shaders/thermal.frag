#version 410 core
// Varying stroke width, sampled in the stencil's tangent frame. An ink tip
// develops outside the letters only where a real spectral pleat reaches it.
in vec2 XY;in vec2 UV;
uniform sampler2D die,frequency;
uniform vec4 flight;
uniform vec3 hot,surface,light;
out vec4 c;
void main(){
    float u=UV.x,h=UV.y;
    float date=flight.x;
    float address=(floor(u*144.)+.5)/144.;
    float bin=.064+.864*address;
    float f=textureLod(frequency,vec2(bin,(date+.5-3.*(1.-u))/1170.),0.).r;
    float q=textureLod(frequency,vec2(bin,(date-4.5)/1170.),0.).r;
    float a=clamp(.97*f+.31*q,.0,1.);
    float flame=max(.0,1.-h)*(.56+.41*cos(u*82.-flight.y*.847));
    float v=sin(u*114.+9.*h-3.2*flight.y)+.38*sin(u*291.+h*23.+1.42*flight.y);
    float r=flight.z;
    float z=1.83*(h-.415);
    float hop=clamp(.82*u+.2*sin(7.8*u+flight.y),0.,1.);
    float reach=(r*(.11+.61*a+.21*flame)+.072*hop);
    vec2 k=vec2(u+.007*v*reach,z+reach*.57);
    float ink=texture(die,k).r;
    float m=0.;
    for(int j=1;j<=12;j++){
       float d=float(j)/12.;
       float scar=texture(die,k+vec2(.004*v*d,d*reach)).r;
       m=max(m,scar*(1.-d*.982));
    }
    float mix0=m*(.32+.68*a);
    float track=max(ink,mix0*smoothstep(.03,.21,r));
    vec3 p=mix(surface,hot,mix0);
    p=mix(p,light,pow(ink,1.33));
    c=vec4(p,track*flight.w*smoothstep(.0,.08,h)*(1.-smoothstep(.913,1.,h)));
}