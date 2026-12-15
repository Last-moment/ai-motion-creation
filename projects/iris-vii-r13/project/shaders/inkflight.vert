#version 410 core
// Every facet of the emitter samples the earlier exposure, even when
// rendering one arbitrary later frame. Dot birth, flight and edge are
// functions of the source address, never of a frame-random number.
uniform sampler2D paper;
uniform float focused;
uniform vec4 job;       // phase, mode, elevation, amplitude
uniform vec4 destination;
uniform vec3 ink;
uniform vec3 sky;
uniform ivec2 matrixSize;
out vec2 UV;
flat out vec3 rgb;
flat out float density;
flat out int kind;
float h(float k){return fract(sin(k*.19659+1.1)*4317.679);}
void main(){
    int index=gl_InstanceID;
    vec2 N=vec2(matrixSize);
    vec2 ic=vec2(index%matrixSize.x,index/matrixSize.x);
    vec2 addr=(ic+.5)/N;
    float seed=h(float(index)+.9);
    float coin=h(float(index)*.67+76.);
    vec2 corners=vec2(float(gl_VertexID%2),float(gl_VertexID/2));
    UV=2.*corners-1.;
    float z=0.;
    vec2 from=addr*vec2(1920.,1080.);
    vec3 sampleRgb=textureLod(paper,addr,2.93).rgb;
    float Y=dot(sampleRgb,vec3(.2126,.7152,.0722));
    int shape=int(job.y+.5);
    kind=shape;
    float u=job.x;
    float blue=sampleRgb.b-sampleRgb.r;
    vec2 goal=destination.xy;
    float tau=6.283185307;
    vec2 d=destination.zw;
    float lag=.12*addr.x+.06*seed+.04*addr.y;
    if(shape==1 || shape==3)lag=.12*(1.-addr.y)+.072*seed;
    float q=smoothstep(.04+lag,.73+.66*lag,u);
    float press=smoothstep(.0,.18,u)*(1.-smoothstep(.734+seed*.1,.99,u));
    float bulge=4.*q*(1.-q);
    float radius=1920./N.x*.576;
    vec2 curl=vec2(0);
    float v=(addr.y-.5)*2.;
    float x=(addr.x-.5)*2.;
    float contrast=1.;
    if(shape==0){
        // Printed newspaper lifts off. One cylindrical destination; no
        // circular traversal of the camera. 16 graduated circumference
        // tracks move each to a different depth in the press.
        float angle=tau*addr.x+.67+1.43*u;
        goal+=vec2(cos(angle)*d.x*(1.+.12*v),v*d.y);
        z=q*sin(angle)*.46;
        curl=vec2(103.*x+103.*v,-162.-102.*seed+82.*x);
        radius*=.27+.79*sqrt(max(.0,1.-Y));
        contrast=smoothstep(.0,.36,1.-Y+max(0.,blue));
        rgb=mix(sampleRgb,mix(ink,sky,step(.44,seed)),q*.98);
    }else if(shape==1){
        // The soot is sorted *before* it is stamped into the crown,
        // preserving the packet of scarlet in every next tooth.
        float a=(.122+.755*addr.x)*tau;
        float r=.67+v*.22+.34*fract(addr.x*17.);
        goal+=vec2(cos(a),sin(a))*d*r;
        z=sin(a)*q*.19;
        curl=vec2(221.*x*coin,-444.*seed);
        contrast=smoothstep(.13,.63,max(Y,sampleRgb.r));
        radius*=.09+contrast*(.45+.52*coin);
        rgb=mix(sampleRgb,mix(sky,ink,step(.51,coin)),q);
    }else if(shape==2){
        // Cold powder keeps falling through a stationary negative.
        goal+=d*vec2(x*1.24,v+.92+.47*seed);
        z=(coin-.43)*.54*bulge;
        curl=vec2(-96.+48.*seed,-107.*seed);
        contrast=smoothstep(.23,.74,Y)*(.39+.61*coin);
        radius*=.23+contrast*.5;
        rgb=mix(sampleRgb,sky,step(.46,seed)*q);
    }else if(shape==3){
        // Deep-field transfer: real perspective and an accelerating
        // group of stars. Not a swirl of the background plate.
        goal+=vec2(x*d.x*(.95+.18*seed),v*d.y*.55+.18*seed*d.y);
        z=(.48+.33*seed)*q-.075;
        curl=vec2(81.+47.*seed,112.*(1.-coin));
        contrast=smoothstep(.11,.55,Y);
        radius*=.19+.29*contrast;
        rgb=mix(sampleRgb,mix(sky,ink,step(.67,coin)),q*.78);
    }else{
        float a=tau*addr.x;
        goal+=vec2(cos(a),sin(a))*d*(.57+.32*v);
        z=.56*q*sin(a);
        curl=vec2(-173.*seed,210.*cos(a));
        contrast=smoothstep(.17,.68,max(Y,1.-Y));
        radius*=.49;
        rgb=mix(sampleRgb,sky,.76*q);
    }
    density=press*job.w*contrast;
    float w=1.-z;
    vec2 p=mix(from,goal,q)-vec2(960.,540.)+curl*bulge;
    vec2 size=vec2(radius);
    if(shape==1)size.y*=1.+6.54*bulge*seed;
    if(shape==2)size.y*=1.+2.73*bulge;
    if(shape==3){size.y*=1.+4.81*q;density*=smoothstep(.047,.39,abs(addr.x-.5)+.55*abs(addr.y-.5));}
    if(focused>.5){
        vec2 gate=p/(1.-z)+vec2(960.,540.);
        if(shape==0){
            // Lift the tab onto two sidewalls of the drum. Preserve the
            // spectrum scale, the registered drawing and the mail strip.
            float f=smoothstep(.066,.56,u);
            float pass=abs(length(vec2(gate.x-1083.,(gate.y-405.)*.45))-312.);
            float v=1.-smoothstep(61.,237.,pass);
            float edge=1.-smoothstep(112.,255.,abs(gate.y+.211*gate.x-745.+u*191.));
            float y0=gate.y+.086*(gate.x-845.);
            float lift=1.-smoothstep(10.,137.,abs(y0-646.));
            density*=mix(edge,max(v*.88,edge*.34),f)*smoothstep(408.,685.,gate.x)*(1.-.895*lift);
            density*=1.-smoothstep(.546,.808,u);
            size.x*=.723+.29*seed;size.y*=.441+.77*coin;
        }
        if(shape==1){
            // Flame fragments comb the silver mane from the back of the
            // neck to the crown. Eye and small receiving tabs stay legible.
            float pass=smoothstep(.04,.78,u);
            float X=gate.x-591.-351.*pass+.22*(gate.y-427.);
            float curve=(gate.y-357.+102.*pass)+.267*X+.00041*X*X;
            float flow=1.-smoothstep(77.,249.,abs(curve+39.*sin(.00713*gate.x)));
            float back=1.-smoothstep(98.,294.,abs(X+113.*sin(.0044*gate.y)));
            float longside=smoothstep(41.,357.,gate.x)*(1.-smoothstep(951.,1492.,gate.x));
            float mask=max(flow*.74,back*.92)*longside;
            mask*=1.-smoothstep(614.,870.,gate.y);
            mask*=smoothstep(162.,369.,length(gate-vec2(1379.,268.)));
            density*=mask*(1.-smoothstep(.584,.847,u));
            size.y*=.24+.25*coin;
            size.x*=.746-.21*seed;

            size.x*=.8;
        }
        if(shape==3){
            // Two local streams pass the printed shell at different speeds.
            float band=gate.y+.361*(gate.x-867.)-497.+226.*u;
            float F=max(1.-smoothstep(63.,217.,abs(band+178.)),1.-smoothstep(39.,137.,abs(band-264.)));
            float circle=length((gate-vec2(961.,532.))*vec2(.7,1.));
            density*=F*smoothstep(142.,326.,circle)*(1.-smoothstep(.798,.915,u));
            size*=.74;
        }
    }
    vec2 corners2=UV*size;
    if(focused>.5 && shape==1)corners2=mat2(.9397,.342,-.342,.9397)*corners2;
    gl_Position=vec4((p+corners2)/vec2(960.,-540.),w-.03125,w);
}
