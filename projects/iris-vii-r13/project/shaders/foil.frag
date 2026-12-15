#version 410 core
in vec2 uv;
in vec3 fragmentPos;
in vec3 normal;
in vec3 tangent;
in vec3 local;
flat in int seed;
uniform int part;
uniform int strike;
uniform vec4 trim;
uniform float t;
uniform vec4 stage;
uniform vec4 pigment;       // tint, amount
uniform vec4 reflectance;   // diffraction, surface relief, silk, exposure
uniform vec4 lighting;      // yaw, pitch, contrast, refractive pitch
uniform vec4 printOn;       // lettering repeat, along position, marking width, holes
uniform vec4 modulate;
uniform vec4 slicing;       // front/back separation, trim at z, show from u to u
uniform vec4 window;        // local screen clip
uniform vec4 ink;
uniform sampler2D type;
uniform int style;
out vec4 color;
const float pi=3.14159265359, tau=6.28318530718;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float sat(float x){return clamp(x,0.,1.);}
float band(float x,float w,float b){return 1.-smoothstep(w,w+b,abs(x));}
vec3 spectrum(float x){return .55+.45*cos(tau*(x+vec3(.0,.345,.66)));}
float line(float x,float w){float aa=.58*fwidth(x);return 1.-smoothstep(w-aa,w+aa+.00001,abs(x));}
float dotInk(float x,float y,float freq,float radius){
    float d=length(fract(vec2(x,y)*freq)-.5);
    float aa=.58*fwidth(d);
    return 1.-smoothstep(radius-aa,radius+aa,d);
}
vec3 studio(vec3 r,float diff){
    // Black studio with four luminous panels, a soft horizon and slit lights.
    r.xz=rot(lighting.x)*r.xz;
    r.yz=rot(lighting.y)*r.yz;
    float s=r.y-.17*r.x;
    float y=s*.85+r.z*.19;
    float side=r.x+.36*r.z;
    float dark=.028+.13*(.5+.5*r.z);
    float tone=dark+.6*smoothstep(.22,.75,-s);
    tone+=.24*smoothstep(.1,.9,y);
    tone+=.64*band(y+.255,.067,.105);
    tone-=.2*band(y-.2,.056,.08);
    tone+=.68*band(y-.46,.096,.032);
    tone+=.37*band(y-.61,.014,.025);
    tone+=.59*band(side-.73,.046,.088);
    tone+=.63*band(side+.91,.018,.026);
    tone*=1.-.91*band(side+.71,.057,.054);
    tone*=1.-.94*band(y+.56,.014,.043);
    tone+=.93*band(r.x-.43*r.z+.04,.018,.019)*smoothstep(-.1,.2,r.z);
    tone-=.094*band(s+.17,.009,.018);
    tone+=.92*band(y-.0,.009,.008)*(1.-.85*abs(r.x));
    tone+=.76*band(y+.052,.003,.006);
    float power=pow(max(0.,dot(r,normalize(vec3(-.55,-.22,.7)))),75.);
    tone+=power;
    vec3 c=vec3(tone)*mix(vec3(.89,.93,1.),vec3(1.01,.995,.94),.5+.5*r.x);
    c+=vec3(.016,.027,.081)*(.4+.6*r.z);
    vec3 s1=spectrum(.16+lighting.w+.46*side+.32*r.z-1.83*y+.28*diff);
    c+=reflectance.x*(s1-.37)*(.16+.64*band(y-.22,.054,.24)+.42*band(side+.43,.18,.38));
    return c;
}
void main(){
    if(slicing.x*(fragmentPos.z-slicing.y)<0.)discard;
    if(uv.x<slicing.z||uv.x>slicing.w)discard;
    vec2 xy=(fragmentPos.xy*stage.z)/(1.-fragmentPos.z/stage.w)+stage.xy;
    if(xy.x<window.x||xy.y<window.y||xy.x>window.z||xy.y>window.w)discard;
    float a=uv.x,b=uv.y;
    float w=(b-.5)*2.;
    float j=2.399963*float(seed);
    vec3 V=normalize(vec3(0.,0.,stage.w)-fragmentPos);
    vec3 N=normalize(normal);
    vec3 T=normalize(tangent);
    if(dot(V,N)<0.)N=-N;
    vec3 B=normalize(cross(N,T));
    float rib=0.,seam=0.,grain=0.;
    if(part==37){
        float d=max(0.,dot(V,N));
        float rim=pow(1.-d,2.48);
        vec3 light=normalize(vec3(lighting.xy,.43));
        float hit=dot(N,light);
        vec2 st=vec2(fract(uv.x*2.+modulate.w+.15),uv.y);
        st.x=1.-abs(2.*st.x-1.);
        float dark=texture(type,st).r;
        float edge=modulate.y;
        float tone=clamp(.07+.26*hit+.71*dark+.1*rim,0.,1.);
        vec3 moon=mix(ink.rgb,pigment.rgb,tone);
        if(style==22){
            float flare=pow(max(.0,1.-abs(hit-.12)),42.);
            moon=mix(ink.rgb,moon,smoothstep(.046,.181,hit));
            moon+=lighting.z*vec3(.17,.48,.61)*flare;
            moon=mix(moon,vec3(.82,.96,1.),pow(1.-d,5.)*.85);
        }else if(style==23){
            float l=.5+.5*sin(13.*dot(N,light)+4.*modulate.x+dark);
            vec3 colour=mix(vec3(.43,1.,.95),vec3(1.,.67,.97),l);
            moon=mix(colour*moon,vec3(.95,1.,1.),.17+.33*rim);
            moon+=vec3(.7,.65,.63)*pow(max(0.,dot(N,normalize(vec3(-.36,-.45,.82)))),71.);
            moon*=.77+.24*d;
        }
        float tang=fract(uv.x*24.);
        float z=line(fract(uv.y*12.)-.5,.0038)+line(tang-.5,.0041);
        moon=mix(moon,pigment.rgb,clamp(edge*z,0.,1.));
        if(style==24){
            vec3 latlong=texture(type,uv).rgb;
            moon=mix(latlong,ink.rgb,.18-.12*d)+pigment.rgb*rim*.84;
        }
        color=vec4(moon,1.);
        return;
    }
    if(part==38 || part==39){
        vec2 st=uv;
        float a=modulate.x;
        vec3 key;
        if(part==39){
            st.x=fract(st.x*printOn.x+printOn.y+.118*float(seed));
            st.y=(st.y-.5)*printOn.z+.5;
            float l=texture(type,st).r;
            if(st.y<=0.||st.y>=1.)l=0.;
            if(abs(uv.y-.5)>.42 && abs(uv.y-.5)<.45)l=1.;
            if(abs(uv.y-.5)>.422 && abs(fract(st.x*24.+.5)-.5)<.073 && printOn.w>0.)discard;
            key=mix(pigment.rgb,ink.rgb,l);
            if(!gl_FrontFacing)key=mix(ink.rgb,pigment.rgb,l);
        }else{
            key=texture(type,st).rgb;
            if(gl_FrontFacing)key=mix(ink.rgb,key,.62);
            if(min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y))<.004)key=pigment.rgb;
        }
        float shade=.66+.34*abs(N.z)+.13*dot(N,normalize(vec3(-.49,-.76,.53)));
        vec3 light=mix(key*shade,key,.19);
        color=vec4(light+.2*pow(abs(dot(N,normalize(vec3(.57,-.02,.84)))),34.)*reflectance.x,1.);
        return;
    }
    if(part<=3){
        float h=b+.014*sin(6.*a+4.*b+j)+.006*sin(9.*b+2.*a)+.05*a*w;
        float n=h*26.+.16*sin(7.*a+j);
        float fw=fwidth(n);
        float ridges=sin(tau*n+.6*cos(tau*n*.33))*(1.-smoothstep(.18,.5,fw));
        float micro=sin(3.*tau*n+.5*a)*(1.-smoothstep(.1,.22,fw));
        float z1=exp(-abs(w+.035*sin(7.*a+j))*21.);
        float relief=(.044*ridges+.021*micro+.12*z1*sign(w))*reflectance.y;
        N=normalize(N+B*relief);
        rib=.16*line(abs(fract(n)-.5),.028)*(1.-smoothstep(.1,.5,fw));
        seam=z1;
        grain=.07*ridges+.04*micro;
    }
    float d=sat(dot(V,N));
    float fres=pow(1.-d,3.);
    vec3 R=reflect(-V,N);
    vec3 c=studio(R,d);
    vec3 pearl=.52+.25*vec3(d)+.19*spectrum(.13+lighting.w+.52*N.y-.34*N.x+.26*local.z+.47*d);
    pearl+=.14*N.y-.28*(1.-d)+.2*pow(sat(R.z),6.);
    c=mix(c,pearl,reflectance.z);
    c=mix(c,c*pigment.rgb*(1.+.28*pigment.a)+.13*pigment.rgb,pigment.a);
    c=mix(c,vec3(.89,.92,1.),.69*fres);
    c=(c-.44)*lighting.z+.44;
    c*=reflectance.w;
    if(part<=3){
        float edge=pow(abs(w),24.);
        c*=.53+.47*smoothstep(.05,.62,a)+.12*edge;
        c+=grain*reflectance.y+seam*.16;
        c-=rib*reflectance.y;
        c+=vec3(.88,.85,.99)*line(abs(w)-.969,.004)*.42;
        c+=vec3(.48,.56,.72)*line(a-.984,.003);
        c*=1.-.29*line(w-.1,.004)*(.9-.65*a);
        if(part==3)c+=.05;
    }
    if(style==1){
        c=pigment.rgb;
    }else if(style==2){
        float v=dot(c,vec3(.24,.65,.11));
        c=mix(ink.rgb,pigment.rgb,smoothstep(.28,.32,v)*.53+smoothstep(.70,.75,v)*.47);
    }else if(style==3){
        float v=dot(c,vec3(.25,.58,.17));
        float h=dotInk(.93*xy.x+.37*xy.y,.93*xy.y-.37*xy.x,.225,sqrt(sat(v)*.33));
        c=mix(ink.rgb,pigment.rgb,mix(h,v,.23));
    }else if(style==4){
        c=.9*mix(pigment.rgb,vec3(.034,.04,.085),.5+.5*N.y)+.27*c;
    }else if(style==5){
        c=mix(c,spectrum(.57+.44*N.x-.71*N.y+.83*d+lighting.w+.15*local.x),.67);
    }else if(style==7 || style==8){
        // Thin film on a milky, translucent pearl. View angle, field
        // curvature and a travelling internal wave vary optical thickness.
        float film=.17*sin(3.17*local.x+2.62*local.y+1.33*local.z+t*.79)
                  +.051*sin(8.26*local.x-2.54*local.y+t*.94);
        float path=(1.37+film+.21*lighting.w)*sqrt(max(.0,.58+.42*d*d));
        vec3 rgb=spectrum(1.83*path+.25*lighting.w-.4+film*.27);
        vec3 milky=mix(vec3(.80,.87,.94),vec3(1.,.94,.86),.5+.5*N.y);
        milky+=reflectance.x*(rgb-.59)*.62;
        float side=.62+.38*dot(N,normalize(vec3(-.53,-.62,.72)));
        vec3 cold=vec3(.47,.64,.88);
        vec3 shiny=mix(c,milky*side,.72);
        float limbus=smoothstep(.81,.98,1.-d);
        vec3 rimLight=vec3(.61,.79,.98);
        shiny=mix(shiny,milky,.22+.18*fres);
        shiny+=.56*pow(max(0.,dot(R,normalize(vec3(-.25,-.72,.11)))),28.);
        shiny+=.62*pow(max(0.,dot(R,normalize(vec3(.79,.27,-.41)))),17.);
        shiny+=.54*band(R.y+.14*R.x+.3,.032,.078);
        shiny+=.15*band(N.x+.32*N.y-.44,.014,.021);
        shiny=mix(shiny,rimLight,.74*limbus);
        shiny-=.38*band(1.-d-.773,.018,.15);
        if(style==8)shiny=mix(shiny,cold*rgb,.36)+.18*pow(max(0.,N.z),6.);
        // Cool vacuum coating. Suppress the yellow-green part of the
        // interference lobe in shadow to keep silver the primary material.
        float lightness=dot(shiny,vec3(.26,.61,.13));
        float green=sat(shiny.g-shiny.b)*smoothstep(.30,.96,lightness);
        shiny+=vec3(-.073,-.132,.65)*green;
        shiny=mix(vec3(lightness)*vec3(.94,.966,1.)+vec3(.045,.046,.079),shiny,.716);
        c=shiny;
    }else if(style==6){
        c=mix(pigment.rgb,vec3(.9),smoothstep(.0,.55,d)*.22);
        c-=.17*max(w,0.);
        c+=.24*band(b-.04,.013,.018);
    }
    if(part==9){
        c+=line(b-.001,.01)*.42;
        c+=line(a-.045,.004)*.32;
        c+=line(a-.916,.003)*.54;
        float q=fract((a-.07)*40.);
        c+=.13*line(q-.5,.025);
        c*=.76+.29*b;
    }
    if(part==6||part==11||part==13||part==17||part==23||part==24){
        float X=a*printOn.x+printOn.y;
        float Y=1.-(b-.5)*printOn.z-.5;
        float hole=abs(w);
        float period=abs(printOn.w);
        if(printOn.w!=0.){
            vec2 cell=vec2((fract(X*period)-.5)*2.,(hole-.822)*8.9);
            if(max(abs(cell.x)*1.6,abs(cell.y))<.75)discard;
        }
        if(printOn.x!=0.){
            vec2 st=vec2(X,Y);
            vec2 dx=dFdx(st),dy=dFdy(st);
            float text=textureGrad(type,vec2(fract(X),Y),dx,dy).r;
            if(Y<0.||Y>1.)text=0.;
            if(printOn.z<0.)text=1.-text;
            c=mix(c,ink.rgb,text*ink.a);
        }
        if(printOn.w>0.)c=mix(c,ink.rgb,.9*(line(hole-.692,.009)+line(hole-.96,.006)));
        if(printOn.w<0.)c+=.3*line(hole-.66,.007);
    }
    if(part==23){
        c*=.42+.58*smoothstep(.025,.55,a);
        c+=.08*(.5+.5*normal.x);
    }
    if(part==30){
        // Read the mark from the parametric surface; the bevel remains
        // polished silver on the facing and reverse of the lens.
        float rho=cos((a-.5)*pi);
        vec2 st=.5+.611*rho*vec2(cos(tau*b),sin(tau*b));
        vec3 base=mix(pigment.rgb,c,.134);
        float place=textureGrad(type,st,dFdx(st),dFdy(st)).r;
        float circle=line(rho-.755,.017);
        vec3 film=mix(base,ink.rgb,max(circle,place));
        c=mix(film,c,smoothstep(.835,.87,rho));
        c+=line(rho-.904,.029)*.21;
    }
    // UV-based reliefs are active only on their own contact exposure.
    // Discard before the depth write, so the underlying assembly keeps
    // moving, including any details hidden by a normally opaque ribbon.
    if(strike>0){
        vec3 blue=vec3(.125,.071,.93),paper=vec3(.953,.947,.918);
        vec3 acid=vec3(.785,.99,.024),carbon=vec3(.032,.032,.044);
        float val=dot(c,vec3(.23,.63,.14));
        if(strike==230 && part==17){
            float z=fract(91.*a);
            if(abs(w)<.86 && z>.087 && abs(w)>.025)discard;
            c=mix(acid,paper,step(.89,abs(w)));
        }
        if(strike==341 && part<=3){
            float ht=dotInk(.82*xy.x+.57*xy.y,.82*xy.y-.57*xy.x,.132,sqrt(sat(val)*.27));
            c=mix(blue,acid,max(ht,max(line(abs(w)-.95,.035),line(a-.968,.012))));
        }
        if(strike==414 && part<=3){
            float uv1=fract((b+.032*sin(a*4.+j))*15.);
            float uv2=fract(a*12.);
            if(uv1>.116 && uv2>.087 && abs(w)<.955 && a<.98 && d>.09)discard;
            c=mix(carbon,paper,step(.21,d));
        }
        if(strike==660 && part==11 && trim.w>.54){
            if(abs(w)<.79 && fract(a*124.)>.077)discard;
            c=mix(acid,blue,step(.904,abs(w)));
        }
        if(strike==747 && part<=3){
            float dep=sin(78.*a+3.*sin(w*3.)+.007*xy.y);
            c=mix(vec3(.94,.048,.23),paper,max(smoothstep(.31,.44,val),smoothstep(.85,.89,dep)));
            c=mix(c,carbon,max(line(w,.014),line(a-.97,.004)));
        }
        if(strike==821 && part==23 && (seed==1 || seed==3) && trim.w>.25){
            if(abs(w)<.95 && a>.09)discard;
            c=paper;
        }
        if(strike==891 && (part==9 || part==24)){
            float lines=fract(8.*a+.17*w), marks=fract(b*10.);
            if(abs(w)<.93 && lines>.11 && marks>.11 && a<.972 && a>.025)discard;
            c=mix(paper,acid,step(.93,abs(w)));
        }
        if(strike==955 && part==1){
            float falloff=length(vec2(3.5*(a-.69),.6*w));
            float inlay=sin(71.*falloff+3.*sin(13.*w))*(1.-smoothstep(.04,.09,fwidth(falloff)));
            c=mix(blue,paper,max(line(abs(w)-.97,.018),smoothstep(.51,.68,inlay)));
            c=mix(c,acid,line(w+.011,.028));
        }
    }
    if(part==31){
        float rim=line(abs(w)-.963,.018);
        float L=dot(c,vec3(.25,.62,.13));
        if(style==11){
            float dither=dotInk(xy.x+.13*xy.y,xy.y,.164,.044+.36*L);
            c=mix(ink.rgb,pigment.rgb,clamp(smoothstep(.36,.49,L)*.69+.318*dither+.1*a,0.,1.));
            c=mix(c,vec3(.98,.89,.67),max(rim,.68*line(w+.005,.014)));
        }else{
            c+=rim*.32+.41*line(w,.016);
            c*=.9+.1*cos(.057*xy.y+49.*w);
        }
    }
    if(part==33){
        vec3 F=normalize(cross(dFdx(fragmentPos),dFdy(fragmentPos)));
        if(dot(F,V)<0.)F=-F;
        float pos=fract(b*6.);
        vec3 rr=reflect(-V,F);vec3 glass=studio(rr,abs(dot(F,V)));
        vec3 s1=spectrum(.27*dot(rr,F)+rr.x*.37+rr.y*.41+lighting.w+.06*a+.14*pos+float(seed)*.021);
        float side=min(pos,1.-pos);
        vec2 pr=fract((xy+vec2(.85,-.29)*xy.y)*.046+rr.xy*2.);
        float silver=pow(1.-abs(dot(F,V)),2.);
        float etch=line(side-.046,.004)*.52+line(side,.015)+line(a-.741,.004);
        float lum=dot(glass,vec3(.25,.54,.21));
        c=mix(ink.rgb,pigment.rgb,clamp(.17+.7*lum+.31*silver+.042*line(pr.y-.5,.068),0.,1.));
        c+=.43*s1*(.6+.3*sin(4.*a+.96*rr.y))+.061*glass;
        c=mix(c,vec3(1.,.97,.91),smoothstep(.76,.935,lum)*.88);
        c+=etch*.56;
    }
    if(part==36){
        float q=abs(w);
        if(style==13){
            if(.49<q&&q<.74&&fract(89.*a)<.6)discard;
            c=pigment.rgb;
            vec2 xyInk=vec2(fract(a*printOn.x+printOn.y),w*.5*printOn.z+.5);
            float chars=texture(type,xyInk).r;
            if(abs(w)<.9)c=mix(c,ink.rgb,chars);
            c=mix(c,ink.rgb,line(q-.879,.027));
        }else c+=line(q-.89,.047)*.45;
    }
    color=vec4(clamp(c,0.,1.),1.);
}