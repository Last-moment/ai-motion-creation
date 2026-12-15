#version 410 core
uniform sampler2D surface;
uniform int role;
uniform vec4 light;
in vec2 uv;
in vec3 point;
in float gloss;
out vec4 result;
float sat(float x){return clamp(x,0.,1.);}
float narrow(float d,float b){return 1.-smoothstep(b-.58,b+.59,abs(d));}
float raw(vec2 q){return texture(surface,q).a;}
float shut(vec2 q){
    // Only the hair and cape from the old plate, NEVER its printed paws.
    // The lower edge is cut on a bias just inside the articulated sleeve.
    vec2 v=q*vec2(1536.,1024.);
    float cut=1162.-183.*smoothstep(326.,459.,v.y)+83.*smoothstep(481.,611.,v.y);
    cut+=34.*sin(.007*(v.y-538.))*smoothstep(518.,730.,v.y);
    return 1.-smoothstep(cut-1.,cut+1.,v.x);
}
float cover(vec2 q){
    float a=raw(q);
    if(role!=0)return a;
    // The interior of the cloak is 251-253/255 on the plate. Normalize
    // the three rim probes like the centre so solid ink never emits gold.
    float cloak=smoothstep(.318,.438,q.y);
    return mix(a,smoothstep(.17,.81,a),cloak)*shut(q);
}
float lozenge(vec2 x,vec2 radius){return dot(abs(x),1./radius);}
vec2 turn(vec2 q,float t){return mat2(cos(t),-sin(t),sin(t),cos(t))*q;}
// Eye apertures registered to the two inner corners and the gold forehead
// jewel on the unrotated master drawing. Both eyes use one head plane.
// Colour can only come through the slit, the lid, and a single gilded lash.
uniform vec3 glance;
float dash7(float d,float r){return 1.-smoothstep(max(.0,r-.54),r+.54,abs(d));}
vec3 windowLight(vec3 ink,vec2 v,float frame){
    vec2 face=turn(v-vec2(764.,264.5),-.3012);
    float side=face.x<0.?-1.:1.;
    float right=step(0.,side);
    float nose=mix(37.5,33.5,right);
    float rim=mix(124.,122.5,right);
    float radius=(rim-nose)*.5;
    float X=abs(face.x)-nose;
    float r=X/(2.*radius);
    if(r<-.16 || r>1.39 || abs(face.y)>57.)return ink;
    float u=clamp(r,0.,1.);
    float curve=4.*u*(1.-u);
    float bend=curve*(1.+.16*(1.-2.*u));
    float shift=glance.z;
    float blink=smoothstep(831.2,833.94,frame)-smoothstep(835.18,840.02,frame);
    float wake=smoothstep(859.,866.,frame)-smoothstep(869.,881.,frame);
    float open=(1.-blink)*(.884+.074*shift+.039*wake);
    // The outer corner stays higher than the inside, as on the original plate.
    float chord=mix(9.0-.63*right,-11.4+.46*right,u);
    float closeY=chord+8.45*curve;
    float top=mix(closeY,chord-17.85*bend,open);
    float base=mix(closeY,chord+12.76*curve*(.72+.73*u),open);
    float x=(r-.5)*(2.*radius)*side;
    float y=face.y;
    float area=min(min(y-top,base-y),min(X,2.*radius-X));
    float hole=smoothstep(-.64,.78,area)*smoothstep(.025,.088,open);
    // Independent convergence. Do not add a pair of mirrored offsets
    // to a common gaze as that makes the face look out of focus.
    vec2 centre=vec2(glance.x-side*(2.31-.92*shift),-4.28+glance.y-side*.11*glance.x);
    vec2 d=vec2(x,y)-centre;
    float h=length(d/vec2(23.3-1.29*shift,22.24));
    float lens=1.-smoothstep(.967,1.033,h);
    float phase=smoothstep(-13.,10.,d.y);
    vec3 silk=mix(vec3(.507,.119,.078),vec3(1.,.887,.612),
                  smoothstep(1.,10.,y-top));
    vec3 amber=mix(vec3(.38,.019,.036),vec3(1.,.18,.025),phase);
    amber=mix(amber,vec3(1.,.702,.028),smoothstep(1.,12.,d.y));
    float a=atan(d.x,d.y);
    amber+=vec3(.115,.068,.019)*(.5+.5*cos(a*29.7+1.1*sin(a*7.)))*phase;
    amber=mix(amber,vec3(.262,.016,.031),smoothstep(.81,1.,h));
    float slit=length(d/vec2(5.38-.83*shift,10.19));
    amber=mix(amber,vec3(.058,.012,.056),1.-smoothstep(.9,1.09,slit));
    vec3 lit=mix(silk,amber,lens);
    // A single source in the upper left, with a cut-paper reflected spark.
    vec2 gl=d-vec2(-7.55,-3.72);
    float glint=1.-smoothstep(.74,1.08,lozenge(gl,vec2(3.77,5.04)));
    glint=max(glint,1.-smoothstep(1.04,2.22,length(d-vec2(8.,5.2))));
    lit=mix(lit,vec3(1.,1.,.948),glint);
    lit*=mix(vec3(.831,.565,.51),vec3(1.),smoothstep(-.3,5.5,y-top));
    float act=smoothstep(819.,826.,frame)-.211*smoothstep(868.,887.,frame);
    ink+=vec3(.075,.011,.0006)*exp(-.00068*(x*x+y*y))*act*open;
    ink=mix(ink,lit,hole*act);
    // The upper stroke grows organically out of the outside corner.
    float outside=X-2.*radius;
    float wing=clamp(outside/24.,0.,1.);
    float drop=smoothstep(.05,.83,open);
    float h0=-11.4+.46*right;
    float upper=top-curve*mix(0.,4.20,drop);
    float tip=h0+outside*mix(-.517-.129*wing,.108-.58*wing,drop);
    float lineY=mix(upper,tip,smoothstep(-.75,.1,outside));
    float width=mix(1.8,1.24,drop)+.75*curve+.38*u;
    float mask=smoothstep(.0,.18,r)*(1.-smoothstep(-8.+23.*drop,4.+18.*drop,outside));
    float stroke=dash7(y-lineY,width*(1.-.84*wing)*(.29+.71*smoothstep(0.,.93,mask)))*mask;
    float lower=dash7(y-base-3.6,.71)*smoothstep(.43,.72,u)*(1.-smoothstep(.819,.96,u))*drop;
    vec3 foil=mix(vec3(1.,.44,.048),vec3(1.,.68,.15),smoothstep(.42,.94,u));
    ink=mix(ink,foil,act*max(stroke*(.81+.14*blink),.527*lower));
    return ink;
}
void main(){
    vec2 U=uv;
    if(role==3)U.x=.5*(clamp(uv.x,.002,.998)+(role==3?1.:0.));
    vec4 fg=texture(surface,U);
    float f=light.x+844.;
    float a=smoothstep(.17,.81,fg.a);
    vec3 ink=vec3(0.);
    if(role!=1){
        vec2 stepUV=1./vec2(textureSize(surface,0));
        if(role==0)a*=shut(U);
        if(a<.005)discard;
        vec2 q=point.xy;
        float wave=.5+.3*sin(.011*q.x-.004*q.y+.053*light.x)+.2*cos(.026*q.y+.017*q.x-.031*light.x);
        float comb=pow(sat(.5+.5*sin(.0375*q.x+.025*q.y+.71*sin(q.y*.012)+.06*light.x)),3.);
        float sweep=light.w*pow(sat(1.-abs(q.x+.23*q.y-light.z)*.00234),2.8);
        vec2 off=stepUV*vec2(role==3?-2.3:1.72,-2.81);
        float foil=sat((a-cover(U+off))*1.51);
        float hair=sat((a-cover(U-.476*off))*1.37);
        float bounce=sat((a-cover(U+off*3.1))*1.65);
        if(role==0){
            vec2 v=uv*vec2(1536.,1024.);
            ink=vec3(.074,.036,.081)+vec3(.016,.003,.007)*wave;
            ink=windowLight(ink,v,f);
            // Single perforation and three pinholes above the brow.
            vec2 delta=turn(v-vec2(698.,194.),-.33);
            float tear=lozenge(delta,vec2(10.8,18.1));
            float mark=1.-smoothstep(.83,1.04,tear);
            mark=max(mark,narrow(tear*12.-18.,.68));
            mark=max(mark,1.-smoothstep(1.25,2.9,length(abs(delta)-vec2(24.,0.))));
            ink=mix(ink,mix(vec3(1.,.593,.216),vec3(.26,1.,.763),1.-step(.75,tear)),mark);
            ink+=vec3(1.,.491,.108)*(foil*(.576+.323*wave)+bounce*.19*comb);
            ink+=vec3(1.,.21,.041)*hair*.43;
        }else{
            // West: a full RGBA portrait. East: the second panel on the source.
            // Each luminous aperture belongs to its very own painted socket.
            float blue=smoothstep(.085,.40,fg.b-fg.r)*smoothstep(.245,.56,fg.b);
            vec2 v=uv*((role==2)?1254.:887.);
            vec2 p0=(role==2)?vec2(657.,412.):vec2(413.,424.);
            vec2 p1=(role==2)?vec2(902.,416.):vec2(238.,495.);
            vec2 d0=v-p0,d1=v-p1;
            vec2 nearR=(role==2)?vec2(74.,34.):vec2(50.,51.);
            vec2 farR=(role==2)?vec2(42.,28.):vec2(30.,22.);
            float win=min(length(d0/nearR),length(d1/farR));
            float iris=smoothstep(802.,807.,f)*blue*(1.-smoothstep(.905,1.20,win));
            ink=role==3?vec3(.021,.036,.103):vec3(.033,.047,.114);
            ink+=vec3(.007,.014,.019)*wave;
            ink+=vec3(.037,.095,.12)*(exp(-.000107*dot(d0,d0))+.78*exp(-.000134*dot(d1,d1)));
            if(role==2){
                // Bring the paired lamps up together only after the
                // second socket clears the gate, and down as they leave.
                iris*=smoothstep(826.84,829.17,f)*(1.-smoothstep(864.42,866.71,f));
                // A very small amount of reflected gold at the upper plane
                // of the muzzle, the brow and the sunward side of the ear.
                float stage=1.-smoothstep(.53,1.,length((v-vec2(743.,446.))/vec2(345.,289.)));
                float dark=texture(surface,U-vec2(.00045,.00289)).r;
                float edge=smoothstep(.18,.55,fg.r-dark);
                float crest=stage*edge*smoothstep(.52,.91,fg.r);
                ink+=vec3(.338,.183,.045)*crest;
                ink+=vec3(.001,.007,.014)*fg.r*stage;
                // Dark pupils cut through cyan. Keep the original iris shape.
                float slit=min(length((v-vec2(658.,410.))/vec2(5.1,17.3)),
                               length((v-vec2(898.,413.))/vec2(4.1,13.4)));
                iris*=smoothstep(.79,1.16,slit);
            }else{
                iris*=smoothstep(804.42,806.15,f)*(1.-smoothstep(839.91,842.14,f));
                float stage=(1.-smoothstep(.58,1.,length((v-vec2(342.,483.))/vec2(210.,169.))))*smoothstep(818.,827.,f);
                float dark=texture(surface,U-vec2(.00019,.00244)).r;
                ink+=vec3(.351,.181,.06)*stage*smoothstep(.15,.51,fg.r-dark)*smoothstep(.52,.91,fg.r);
            }
            ink=mix(ink,vec3(.058,.675,.984)*(.54+1.22*fg.g),iris);
            ink+=mix(vec3(.431,.845,.987),vec3(.988,.723,.259),smoothstep(813.,823.,f))
                   *foil*(.32+.41*wave);
            ink+=vec3(.161,.532,.785)*(hair*.46+bounce*.1*comb);
        }
        ink+=vec3(.356,.189,.049)*sweep*(foil+.12);
    }
    if(a<.006)discard;
    result=vec4(ink*gloss,a);
}
