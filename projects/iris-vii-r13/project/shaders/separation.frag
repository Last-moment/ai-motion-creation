#version 410 core
in vec2 UV;
out vec4 film;
uniform sampler2D exposure;
uniform vec4 gain;   // dots, diffusion, cut glass, modulation
uniform vec4 fader;  // edge stretch, direction selector, waver, scale
uniform vec4 anchor; // aperture, frame, falloff
uniform vec3 white, black, third;
uniform vec4 registers;
uniform float relief;
uniform vec4 protectors[6];
float retain(vec2 p){
    float f=1.;
    for(int j=0;j<6;j++){
        vec4 b=protectors[j];
        vec2 z=max(abs(p-b.xy)-b.zw,0.);
        f=min(f,smoothstep(8.,79.,length(z)));
    }
    return f;
}
const vec2 RES=vec2(1920.,1080.);
const vec3 W=vec3(.2126,.7152,.0722);
const float pi=3.14159265359;
float sat(float x){return clamp(x,0.,1.);}
float hash(vec2 p){
    vec3 q=fract(vec3(p.xyx)*vec3(.179454,.10130,.21517));
    q+=dot(q,q.zxy+26.11);
    return fract((q.x+q.y)*q.z);
}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 expose(vec2 p){
    vec2 q=p/RES;
    return texture(exposure,clamp(vec2(q.x,1.-q.y),.0001,.9999)).rgb;
}
float luma(vec2 v){return dot(expose(v),W);}
vec3 closestInk(vec3 a){
    vec3 A=a-black,B=a-white,C=a-third;
    float x=dot(A,A),y=dot(B,B),z=dot(C,C);
    return x<y&&x<z?black:(z<y?third:white);
}
// Read the previous strips in print order. Residual error modulates the
// next quantizer. This is a finite scanline walk, deterministic on seeks.
vec3 diffuse(vec2 p,float size,int sign_){
    vec2 pitch=vec2(size,size*1.27);
    vec2 q=(floor(p/pitch)+.5)*pitch;
    vec2 axis=vec2(pitch.x*float(sign_),.0);
    vec3 err=vec3(0.),out_=vec3(0.);
    for(int i=11;i>=0;i--){
        vec2 at=q-axis*float(i);
        vec3 c=expose(at);
        vec3 value=clamp(c+err*.962,-.22,1.23);
        out_=closestInk(value);
        err=clamp(value-out_,-.79,.79);
    }
    return out_;
}
float printHead(vec2 p,float pitch,float angle,int plane){
    vec2 pos=rot(angle)*p/pitch;
    vec2 cell=floor(pos)+.5;
    vec2 centre=rot(-angle)*cell*pitch;
    vec2 q=pos-cell;
    float roundness=length(q);
    float r=mix(roundness,pow(sqrt(abs(q.x))+sqrt(abs(q.y)),2.)*.59,relief);
    float pixel=clamp(.57*fwidth(r),.024,.16);
    vec3 a=expose(centre);
    vec3 b=expose(centre+vec2(.23,-.18)*pitch);
    vec3 c=expose(centre+vec2(-.24,.18)*pitch);
    vec3 colour=.5*a+.25*(b+c);
    float tone=plane==3?dot(colour,W):colour[plane];
    float rad=.701*pow(sat(1.-tone),.672);
    return 1.-smoothstep(rad-pixel,rad+pixel,r);
}
vec3 dots(vec2 p,float pitch){
    float K=printHead(p,pitch,.26179,3);
    float M=printHead(p+vec2(2.1,1.),pitch,1.30899,1);
    float B=printHead(p-vec2(.19,.11)*pitch,pitch,-.7854,2);
    vec3 col=mix(white,third,M*.68);
    col=mix(col,mix(third,black,.27),.46*B);
    return mix(col,black,K*.91);
}
// Split through a separate soft-edged monochrome plate. Its continuous
// gradient determines the direction. Do not shift the entire red channel.
uniform vec4 lensPlace[2], lensWeights[2], lensMode[2];
uniform int layers;
float lamp(vec2 p,vec4 mode){
    float v=mode.y;
    float d=length(p);
    if(mode.x<.4)return smoothstep(.0,1.,1.-d*d)+.31*exp(-115.*(d-.736)*(d-.736));
    if(mode.x<1.5){
        float a=atan(p.y,p.x);
        return .6*(1.-d)+.21*cos(7.*a+3.1*v)*smoothstep(.21,.63,d)+.19*sin(15.*d-v*3.9);
    }
    if(mode.x<2.5){
        float g=p.x+.34*p.y-2.8*(v-.5);
        return exp(-9.*g*g)+.21*exp(-75.*(g+.59)*(g+.59));
    }
    return .31*sin(11.7*p.x+7.*p.y+3.*v)+.26*cos(5.*p.y+1.6*sin(7.*p.x+3.6*v))+.26*sin(5.*d);
}
vec3 compound(vec3 base,vec2 p,int j){
    vec4 reg=lensPlace[j],w=lensWeights[j],k=lensMode[j];
    vec2 q=(p-reg.xy)/reg.zw;
    float radius=length(q);
    if(radius>1.18||p.y<84.||p.y>995.)return base;
    float prot=(1.-smoothstep(.75,1.18,radius))*smoothstep(86.,171.,p.y)*(1.-smoothstep(906.,987.,p.y));
    vec2 u=vec2(.058,0.);
    vec2 g=vec2(lamp(q+u.xy,k)-lamp(q-u.xy,k),lamp(q+u.yx,k)-lamp(q-u.yx,k));
    g=g/(.49+length(g));
    float body=min(1.,abs(lamp(q,k))+.2);
    vec3 c=base;
    if(w.x>.02){
        vec2 dx=g*w.x*prot;
        vec3 a=expose(p+dx*1.221),z=expose(p-dx*.97),y=expose(p+.08*dx);
        vec3 bent=vec3(mix(a.r,expose(p+.77*dx).r,.36),y.g,mix(z.b,expose(p-.73*dx).b,.29));
        c=mix(c,bent,.73*min(1.,w.x*.13)*prot);
    }
    vec2 v=normalize(q+vec2(.0001,.0003));
    if(w.w>.002){
        // Oriented streak; weighted by the displaced plate normal.
        vec2 stepv=(v*.4+g)*w.w;
        vec3 z=c;
        for(int i=1;i<=6;i++)z+=expose(p-stepv*float(i*i)*3.54);
        c=mix(c,z/7.,w.w*prot*.91);
    }
    if(w.y>.002){
        vec3 rays=vec3(0.);
        for(int i=1;i<=11;i++){
           float z=float(i)/11.;
           vec2 samplePos=p-v*(z*z*193.+z*14.);
           vec3 c0=expose(samplePos);
           float e=sat(abs(dot(c0-expose(samplePos+v*4.1),W))*1.7);
           rays+=e*(.3+c0)*(1.-z*.75);
        }
        c+=rays*(.17*w.y*prot*body)*(1.-c*.6);
    }
    if(w.z>.002){
        vec3 stroke=vec3(0.);
        for(int axis=0;axis<2;axis++){
          vec2 dir=rot(.3927+float(axis)*pi*.5-.34*k.y)*vec2(1.,0.);
          for(int i=1;i<=5;i++){
             float length_=(2.+float(i*i)*1.965);
             vec3 peak=max(expose(p+dir*length_),expose(p-dir*length_));
             float a=dot(peak,W);
             stroke+=peak*smoothstep(.83,.99,a)*(.73-.117*float(i));
          }
        }
        c+=max(stroke/4.-.124,vec3(0.))*(1.-base)*w.z*prot*body;
    }
    return c;
}

// An angled travelling lens. The entrance shoulder picks a narrow bundle
// of rays from the hot foil. Its weaker second image carries an engraved
// edge past the primary light. All offsets are in display units.
uniform vec4 slit;        // travel direction, progress, half width
uniform vec4 impression;  // amount, follow X/Y, hard focus
uniform float develop;
vec3 silverStrip(vec3 base,vec2 p){
   vec2 N=slit.xy,T=vec2(-N.y,N.x);
   float x=dot(p-vec2(960.,540.),N)-slit.z;
   float u=x/slit.w;
   if(u< -1.58||u>1.09||impression.x<.0001)return base;
   float y=dot(p,T);
   float t=length(p-impression.yz);
   float hot=impression.x*mix(1.,smoothstep(62.,184.,t),impression.w);
   hot*=smoothstep(26.,107.,p.y)*(1.-smoothstep(972.,1061.,p.y));
   float under=smoothstep(-1.58,-.75,u)*(1.-smoothstep(.06,.79,u));
   float mainGate=smoothstep(-.63,-.13,u)*(1.-smoothstep(.24,.99,u));
   float tile=floor(y*.086);
   float facet=hash(vec2(tile,4.64))-.5;
   float wave=sin(y*.029+2.2*u)*.37+sin(y*.0082)*.36;
   float r=14.+21.*mainGate+11.*wave;
   float gradient=dot(expose(p+N*2.1)-expose(p-N*2.7),W);
   float g=abs(gradient);
   vec2 edge=N*r+T*3.1*wave;
   vec2 drag=(.53+facet*.47)*N*slit.w;
   vec2 q=p-edge*(u+.27)+T*(gradient*4.7+1.4*facet);
   vec3 temp=vec3(expose(q+edge*.397).r,expose(q).g,expose(q-edge*.562).b);
   float exposure=dot(temp,W);
   vec3 split=.52*temp+.27*expose(q+.062*edge)+.21*expose(q-.126*edge);
   vec3 c=mix(base,split,hot*mainGate*min(.96,.58+.83*g));
   vec3 reflection=expose(p+drag);
   float cut=abs(dot(reflection-expose(p+drag+N*3.71),W));
   float gate=1.-smoothstep(.12,.69,fract(y*.375));
   vec3 dry=mix(third,white,smoothstep(.13,.81,exposure));
   c=mix(c,dry,hot*under*gate*min(.75,cut*1.83));
   // Fine bright fringe before the edge and a darker broken contour after.
   float lit=exp(-.0102*abs(x-slit.w*.214));
   float hair=1.-smoothstep(.56,1.74,abs(x-.168*slit.w));
   float cut2=1.-smoothstep(1.1,2.6,abs(x+slit.w*.76+facet*37.));
   c+=hot*(1.-c)*(lit*.124*max(white,reflection)+.52*hair*dry);
   c=mix(c,mix(black,reflection,.7),.53*cut2*hot);
   return c;
}
void main(){
    vec2 p=vec2(UV.x,1.-UV.y)*RES;
    vec2 q=p;
    float f=anchor.z;
    vec2 d=p-anchor.xy;
    float D=length(d);
    float protect=mix(1.,smoothstep(84.,192.,D),anchor.w);
    vec2 cd=(p-registers.xy)*vec2(1.,registers.w);
    float m=1.-smoothstep(registers.z*.673,registers.z*1.075,length(cd));
    protect*=m;
    bool vertical=abs(fader.y)>1.4;
    float axis=sign(fader.y);
    vec2 along=vertical?vec2(0.,axis):vec2(axis,.0);
    vec2 across=vertical?vec2(1.,0.):vec2(0.,1.);
    float row=dot(p,across);
    float dist=dot(d,along)+(develop-.5)*123.;
    if(fader.x>.001){
        // Clamped scan reads a coloured edge and pulls it into a tail.
        float edge=hash(vec2(floor(row/8.),5.5));
        float seed=hash(vec2(floor(row/3.),1.053));
        float line=(edge-.5)*151.+(seed-.5)*53.+46.*sin(.032*row+.31*f);
        float reach=(.38+.62*fader.x)*(127.+796.*seed*seed+194.*edge);
        float m=smoothstep(-43.,.0,dist-line)*(1.-smoothstep(reach-40.,reach+71.,dist-line));
        q-=along*max(.0,dist-line)*m*.998*protect*fader.x;
    }
    if(fader.z>.001){
        float v=fader.z*protect;
        if(f>=883.&&f<=902.)v*=smoothstep(193.,357.,D);
        float y=sin(.0073*p.x+.11*f)+.24*sin(.018*p.x-.16*f);
        float x=sin(.011*p.y-.17*f);
        q+=v*vec2(x*31.+77.*y,y*112.+32.*x);
    }
    vec3 c=expose(q);
    if(gain.z>.001){
        vec2 grid=vec2(73.,492.);
        vec2 tile=fract((q+.02*f*vec2(6,-58)+vec2(63.,-35.)*(develop-.5))/grid)-.5;
        float w=pow(abs(2.*tile.x),1.48)*sign(tile.x);
        vec2 off=vec2(w*(37.+67.*tile.y),tile.x*35.);
        float amt=protect*gain.z;
        vec3 ordered=vec3(expose(q-off*.92).r,expose(q-off).g,expose(q-off*1.18).b);
        c=mix(c,ordered,amt);
        c+=.153*amt*exp(-200.*abs(tile.x+.476));
    }
    if(gain.w>.001){
        float a=dot(c,W);
        float pitch=11.73;
        float y=mod(q.y,pitch)-pitch*.5;
        // Modulated ruled engraving. Line width follows local exposure.
        float sine=2.23*sin(.029*q.x+.21*f+2.*a);
        float z=abs(y+sine);
        float stroke=1.-smoothstep(4.6*(1.-a),4.6*(1.-a)+.89,z);
        vec3 engraving=mix(white,black,stroke);
        c=mix(c,engraving,gain.w*protect);
    }
    if(gain.y>.001)c=mix(c,diffuse(q,4.8+1.9*gain.y,axis<0.?-1:1),gain.y*protect);
    if(gain.x>.001)c=mix(c,dots(q,fader.w),gain.x*protect);
    for(int i=0;i<layers;i++)c=compound(c,p,i);
    c=silverStrip(c,p);
    c=mix(expose(p),c,.083+.917*retain(p));
    film=vec4(clamp(c,0.,1.),1.);
}
