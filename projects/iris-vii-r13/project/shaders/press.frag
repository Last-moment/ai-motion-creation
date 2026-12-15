#version 410 core
uniform sampler2D image;
uniform vec4 video;       // tape, print, tension impulse, y where the head slips
uniform vec4 diffuseLight; // rays, diffusion, optical process, overall tape
uniform vec4 press;    // colour misregistration, softening, grain, integer frame
uniform vec4 kick;     // softness radial, focus x y, halo
in vec2 UV;
out vec4 film;
vec3 readtex(vec2 uv){return texture(image,uv).rgb;}
float hash(vec2 p){
    vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
vec3 exposed(vec2 uv,vec2 delta){
    vec3 c=readtex(uv);
    if(press.x>.001){
        c.r=readtex(uv+delta).r;
        c.b=readtex(uv-delta*.82).b;
    }
    return c;
}
const vec3 Y=vec3(.2126,.7152,.0722);
float sat(float x){return clamp(x,0.,1.);}
vec3 paperStock(vec3 input_) {
    // Two slightly different paper whites and a cold black point.
    vec3 c=clamp(input_,0.,1.);
    float y=dot(c,Y);
    float spec=smoothstep(.71,1.,y);
    vec3 zero=vec3(.023,.026,.057), white=vec3(1.,.980,.921);
    vec3 a=c+(c-.5)*.061*(1.-abs(2.*y-1.));
    a=mix(zero,white,clamp((a-.021)*1.038,0.,1.));
    a+=vec3(.027,.008,.047)*(1.-spec)*sat(1.-1.75*y);
    float cobalt=max(0.,c.b-max(c.g,c.r));
    float sour=max(0.,min(c.g,c.r)-c.b);
    float magenta=max(0.,c.r-max(c.g,c.b));
    // Registration reds stay on the red plate. Pure digital blue is
    // brought closer to ultramarine. Narrow, high-luma lines survive.
    a+=cobalt*vec3(.009,.067,.027)+sour*vec3(.014,-.051,.042);
    a+=magenta*vec3(.047,.011,.074);
    float deep=1.-smoothstep(.01,.10,y);
    a-=deep*vec3(.023,.018,.031);
    return mix(input_,a,video.y);
}
vec3 chroma(vec3 c){return c-dot(c,Y);}
float lineNoise(float y,float n){
    float m=floor(y),p=fract(y);
    return mix(hash(vec2(m,n)),hash(vec2(m+1.,n)),p*p*(3.-2.*p))-.5;
}
// Long exposures are gathered along rays cast from a selected plate origin.
// A signal must be bright relative to the incoming pixel to pass the gate.
vec3 bloom(vec2 uv,vec2 ref,vec3 source,vec2 px){
    float y=dot(source,Y);
    if(y>.85)return source;
    vec3 add=vec3(0.);
    if(diffuseLight.x>.016){
        vec3 shafts=vec3(0.);
        vec2 delta=ref-uv;
        float dither=hash(floor(gl_FragCoord.xy)*.5)*.61;
        for(int i=0;i<27;i++){
            float t=(float(i)+dither)/27.;
            vec3 q=readtex(uv+delta*(.46*t));
            float a=smoothstep(.58,.94,dot(q,Y));
            shafts+=a*q*(1.-.64*t);
        }
        add+=diffuseLight.x*shafts*(1.17/27.);
    }
    if(diffuseLight.y>.02){
        vec3 g=vec3(0.);
        for(int j=0;j<19;j++){
            float a=float(j)*2.3999632+1.031;
            float r=(float(j)+.42)/19.;
            vec3 q=readtex(uv+px*vec2(cos(a),sin(a))*(1.7+36.*r*r));
            g+=max(q-.54,0.)*(1.-r*.31);
        }
        add+=g*diffuseLight.y*.1025;
    }
    return source+add*(1.-source)*(1.-smoothstep(.42,.86,y));
}

// The three stages below are independent from the edge displacement.
// Anchor the pulp and copper marks to the page, keep the silver grain
// in emulsion time. Fine noise remains at 30Hz, coarse noise rolls.
// Allows chroma to bleed without paying for the same blur in K.
uniform vec3 deepKey,fibreWhite,rebound;
uniform vec4 stock;    // dye, saturation, silver grain, characteristic
uniform vec4 glace;    // response, exposure impulse, shutter speed, paper
float grainBox(vec2 p){
   vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);
   return mix(mix(hash(i),hash(i+vec2(1.,0.)),u.x),
              mix(hash(i+vec2(0.,1.)),hash(i+1.),u.x),u.y)-.5;
}
float persistent(vec2 p,float t){
   float f=fract(t);f=f*f*(3.-2.*f);
   vec2 off=vec2(91.3,47.1);
   return mix(grainBox(p+off*floor(t)),grainBox(p+off*(1.+floor(t))),f);
}
float coatEdge(vec2 uv,vec2 px,vec3 c,out float contour,out float shadow){
   vec2 xx=vec2(1.2*px.x,0.),yy=vec2(0.,1.2*px.y);
   vec3 l=readtex(uv-xx),r=readtex(uv+xx),a=readtex(uv+yy),b=readtex(uv-yy);
   vec3 mid=(l+r+a+b)*.25;
   float y=dot(c,Y),m=dot(mid,Y);
   contour=min(1.,abs(dot(r-l,Y))+abs(dot(b-a,Y)));
   shadow=dot(a+l-b-r,Y);
   return clamp(y-m,-.234,.226);
}
vec3 printDye(vec3 c,vec2 uv,vec2 px,float contour,float shadow,float tooth){
   float y=sat(dot(c,Y));
   float stop=sat(1.-abs(2.*y-1.));
   // Steep toe and rolled highlights. Only the extremities of paper
   // are assigned to the stocks; the engraved shapes retain local hue.
   float dye=stock.x;
   float dark=1.-smoothstep(.036,.38,y);
   float light=smoothstep(.67,.993,y);
   vec3 tone=c;
   vec3 delta=deepKey-vec3(.049,.046,.088);
   tone+=delta*(dark*.592);
   tone+=(fibreWhite-vec3(1.,.98,.921))*(light*.577);
   tone+=vec3((stock.w-1.+.062)*(y-.498)*(.35+.65*stop));
   vec3 body=c-vec3(y);
   tone+=body*(stock.y-1.)*(1.-.441*light);
   float key=(.62+.38*stop);
   tone+=key*tooth*(.277-.172*glace.z)+clamp(shadow,-.48,.48)*.028;
   // Thin positive and negative shoulders prevent hard clips on the
   // ivory stock, while leaving a distinct white point for the glints.
   tone-=.62*pow(max(tone-.913,0.),vec3(1.42));
   tone+=.50*pow(max(.059-tone,0.),vec3(1.38));
   vec3 d=mix(c,tone,dye);
   if(glace.x<.001)return d;
   vec3 back=vec3(0.);
   // Ring scatter is separated by wavelength. No full-screen fog layer.
   for(int j=0;j<13;j++){
       float theta=float(j)*2.3999632+.431;
       float u=(float(j)+.712)/13.;
       vec2 v=vec2(cos(theta),sin(theta))*(2.+19.*u*u)*px;
       vec3 light_=readtex(uv+v);
       float diff=max(0.,dot(light_,Y)-y);
       float gate=smoothstep(.34,.92,dot(light_,Y));
       back+=light_*gate*diff*(1.-u*.47);
   }
   back*=.131;
   vec3 h=mix(rebound,vec3(1.),.125+contour*.17);
   d+=back*h*(.144+glace.y*.13)*glace.x*(1.-d);
   return d;
}
vec3 fleck(vec3 c,vec2 p,float n,float contour){
    float y=sat(dot(c,Y));
    float amp=.43+.62*sin(3.14159265*(.083+.833*y));
    float fog=hash(floor(p)+vec2(31.91,92.12)*mod(n,316.))-.5;
    float fibre=grainBox(vec2(p.x*.293,p.y*.324)+vec2(19.1,-267.1));
    float size=grainBox(vec2(p.x*.073+p.y*.017,p.y*.089)-vec2(331.1,15.));
    float grain2=persistent(p*vec2(.39,.43),n*.728);
    float grain3=persistent(p*vec2(.187,.19),n*.337);
    float grain4=persistent(p*vec2(.092,.132),n*.149);
    float streak=grainBox(vec2(.084*p.x+.029*p.y,.716*p.y));
    float dust=grainBox(vec2(p.x*.707,p.y*.714));
    float attrition=smoothstep(.352,.485,abs(dust));
    float comb=hash(floor(vec2(p.x*.038,p.y*.858)))-.5;

    float flaws=(.003*comb+.009*streak+.014*size+.017*fibre)*(.64+.36*y);
    flaws+=attrition*sign(dust)*(.018+.022*y);
    float motion=(.026*fog+.025*grain2+.016*grain3+.009*grain4);
    float bleach=(1.-.238*contour);
    float k=stock.z*amp*bleach;
    // One silver grain changes all three channels. A small independent
    // shadow stain is kept apart from the high-frequency luma grain.
    float mineral=grainBox(p*.029+vec2(476.,53.));
    vec3 flake=vec3(motion+flaws)+vec3(.0075,.0007,-.0071)*(grain4+.57*grain3+.28*mineral);
    c+=k*flake;
    c+=glace.x*vec3(.004,-.001,-.009)*mineral;
    return c;
}

void main(){
    // The output target is read top to bottom. The intermediate targets aren't.
    vec2 uv=vec2(UV.x,1.-UV.y);
    vec2 xy=UV*vec2(1920.,1080.);
    vec2 px=vec2(1./1920.,1./1080.);
    float n=press.w;
    float strength=video.x;
    float line=floor(xy.y);
    float bend=0.,head=0.,hiss=0.,phase=0.,scratch=0.;
    if(strength>0.) {
        float yy=xy.y*(1./1080.);
        float band=lineNoise(xy.y*.034+.092*n,floor(n*.13)+.9);
        float hf=hash(vec2(line,n*.37))-.5;
        float k=0.;
        if(video.z!=0.){
            float d0=(yy-video.w)*1080.;
            k=video.z*exp(-abs(d0)*.060)*(.53+.47*smoothstep(-2.5,.12,d0));
            scratch=abs(k)*smoothstep(.1,.47,hf);
        }
        head=smoothstep(1064.,1078.,xy.y+2.4*sin(n*.59));
        float drift=.27*sin(.088*n+.004*xy.y)+.16*cos(n*.64+.052*xy.y);
        phase=lineNoise(line*.009-n*.038,10.)+.43*band;
        float rowPhase=hf*.65+.51*lineNoise(xy.y*.397,n*.84);
        bend=strength*(.08*band+.072*rowPhase+2.65*k+(1.1+hf*7.)*head);
        uv.x-=px.x*bend;
        hiss=band*.009+hf*.014;
    }
    vec2 d=(xy-kick.yz)/1080.;
    float rd=length(d);
    vec2 delta=(vec2(.38,.16)+d*rd)*px*press.x;
    vec3 c=exposed(uv,delta);
    if(press.y>.001 || kick.x>.001){
        float b=press.y+kick.x*rd*rd;
        vec3 avg=c*.23;
        for(int i=0;i<8;i++){
            float a=2.39996323*float(i);
            avg+=exposed(uv+px*vec2(cos(a),sin(a))*b*sqrt((float(i)+.5)/8.),delta)*.09625;
        }
        c=avg;
    }
    if(kick.w>0.){
        vec3 g=vec3(0.);
        for(int j=0;j<12;j++){
            float a=float(j)*2.3999632;
            g+=max(readtex(uv+px*vec2(cos(a),sin(a))*(2.+float(j)*.94))-.48,0.);
        }
        c+=.0833*kick.w*g*(1.-c);
    }
    vec2 glowFrom=vec2(kick.y/1920.,1.-kick.z/1080.);
    c=bloom(uv,glowFrom,c,px);
    if(strength>0.){
        // Low chroma bandwidth, biased to the trailing side of the head.
        // Luma is read separately so the printed hairlines remain intact.
        float y=dot(c,Y);
        float shift=2.15+phase*1.86+abs(video.z)*1.57;
        vec2 a=px*vec2(shift,0.);
        vec3 q1=readtex(uv-a*.39);
        vec3 q2=readtex(uv-a);
        vec3 q3=readtex(uv-a*1.97);
        vec3 q4=readtex(uv+a*.61);
        vec3 q5=readtex(uv-a*3.33);
        vec3 lo=q1*.27+q2*.25+q3*.17+q4*.21+q5*.10;
        float mixLevel=min(.98,strength*(.45+head*.46+.12*abs(video.z)));
        c+=mixLevel*(chroma(lo)-chroma(c));
        float a1=dot(q1,Y),a2=dot(q2,Y);
        float ghost=.116*(a1-y)-.032*(a2-y)+.045*dot(q3-c,Y);
        float alternating=mod(line,2.)-.5;
        float snow=hash(vec2(floor(xy.x*.17+n*3.02),line+n*2.76))-.5;
        float noise=hiss+snow*(.011+head*.23+scratch*.136);
        float phosphor=alternating*(.023+.017*y)*(.19+.81*sqrt(sat(y)));
        c+=strength*(ghost+noise+phosphor+scratch*.031);
        c+=strength*vec3(.027,.003,-.022)*(phase+.49*head);
    }
    c=paperStock(c);
    float grainA=hash(floor(xy)+vec2(169.12,91.3)*mod(press.w,312.));
    float n2=hash(floor(xy*.45)+vec2(91.2,115.3)*mod(press.w,379.));
    vec3 vanilla=c+press.z*((grainA-.5)+.48*(n2-.5))*(.82+.18*sin(3.14159*c.g));
    float contour=0.,shadow=0.;
    float tooth=coatEdge(uv,px,c,contour,shadow);
    c=printDye(c,uv,px,contour,shadow,tooth);
    c=fleck(c,xy,n,contour);
    c=mix(vanilla,c,min(1.,glace.w));
    film=vec4(clamp(c,0.,1.),1.);
}