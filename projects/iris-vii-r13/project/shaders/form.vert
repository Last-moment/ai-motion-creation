#version 410 core
// Parametric, perspective-projected mechanical flower. u is distance along
// a rib, v is position across it. No photograph is used as a mesh.
in vec2 grid;
uniform vec4 stage;             // anchor x y, scale, camera distance
uniform vec4 growth;            // opening, torsion, wave scale, aperture
uniform vec4 trim;              // scale, radial displacement, z bias, taper
uniform vec4 modulate;          // phase, extra amplitude, repeat frequency, offset
uniform mat3 object;
uniform vec3 axle;
uniform int part, copies;
uniform float t;
uniform int guideOn;
uniform vec4 guide0,guide1,guide2,guide3;
out vec2 uv;
out vec3 fragmentPos;
out vec3 normal;
out vec3 tangent;
out vec3 local;
flat out int seed;
const float pi=3.14159265359, tau=6.28318530718;
const float phi=2.39996323;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float sat(float v){return clamp(v,0.,1.);}
float hsh(float v){return fract(sin(v*43.621+12.643)*7342.421);}
vec3 surface(float u,float v,float f){
    float a=modulate.x;
    float e=growth.x;
    float spin=growth.y;
    float a0=f*tau/float(copies);
    float wave=growth.z;
    float pupil=growth.w;
    float j=f*phi;
    float sn=sin(pi*u);
    float tip=smoothstep(.58,1.0,u);
    float heel=smoothstep(0.,.70,u);
    float r0=trim.y;
    float lean=.32*sin(j+1.7);
    float K=trim.w;
    if(part==37){
        // Surface of a geodetic graticule. Texture runs between the poles.
        float z=pi*(v-.5),theta=tau*u;
        return vec3(sin(theta)*cos(z),sin(z),cos(theta)*cos(z));
    }
    if(part==38){
        // Angle integration along a travelling crease: a sheet is rolled
        // progressively. Each line can cross the viewer only once.
        float l0=clamp((u-wave)*7.,0.,1.);
        float k=spin*(u-.31)+a*.79;
        float x=(u-.5)*1.7778, y=v-.5;
        float life=modulate.y;
        float X=x,Y=y,Z=0.;
        if(abs(spin)>.015){
            float c=(u-.5)*spin;
            X=1.77778*sin(c)/spin;
            Z=1.77778*(cos(c)-1.)/spin;
        }
        float fold=modulate.w;
        float d=(u-.5)*.82-(v-.5)*.53;
        float m=max(d-wave,0.0);
        X+=.82*m*(cos(fold)-1.);
        Y-=.53*m*(cos(fold)-1.);
        Z+=m*sin(fold);
        float furl=life*sin(k)*sin(pi*v);
        Z+=.096*furl+.021*life*y*sin(8.*u+a);
        return vec3(X,Y,Z);
    }
    if(part==39){
        // A line of type progresses along the centreline. The width
        // travels along the rotating unit binormal, preserving flat ends.
        float x=(u-.5)*3.89;
        float k=a+modulate.z*x;
        float z=.5*sin(k*.71+.5*j)+e*.191*f;
        float y=sin(k)*wave+.41*(f-.5*float(copies-1))+.16*sin(1.71*k-.8);
        vec3 T=normalize(vec3(1.,modulate.z*(cos(k)*wave+.274*cos(1.71*k-.8)),.355*modulate.z*cos(k*.71+.5*j)));
        vec3 R=normalize(cross(vec3(0,0,1),T));
        vec3 V=cross(T,R);float r=spin*(2.*u-1.)+.49*sin(k*.61)+modulate.w*f;
        return vec3(x,y,z)+(v-.5)*K*(cos(r)*R+sin(r)*V);
    }
    if(part==31 || part==32){
        // A caustic edge rolls along a sheaf of tapered metal leaves.
        // Each branch has its own age. Camera movement is external.
        float h=hsh(f+351.),len=.66+.45*h+.21*cos(6.*a0+.17);
        float age=t*1.09-.81*u;
        float qf=sin(a0*3.-2.35*age+2.5*u);
        float beta=a0+a+spin*u+.14*wave*sn*qf+.048*wave*sin(14.*u-7.*age+j);
        vec3 dir=vec3(cos(beta),sin(beta),0.);
        vec3 side=vec3(-sin(beta),cos(beta),0.);
        vec3 ax=vec3(0.,0.,1.);
        float rho=r0+.163+e*len*u;
        float z=.22*cos(a0*5.+.11)+.54*sn*cos(a0*3.-age)+.22*qf*u*wave;
        vec3 line=dir*rho+ax*z;
        float curve=modulate.y*pow(max(0.,u),1.7);
        line.y-=curve*(.78+len);
        line.x+=curve*(.25+.24*qf);
        float W=(v-.5)*2.;
        float flute=pow(max(0.,sn),.65);
        float twist=3.8*u+1.25*cos(a0*3.-age)+.75*wave*sin(3.*u+j);
        vec3 blade=side*cos(twist)+ax*sin(twist);
        vec3 front=-side*sin(twist)+ax*cos(twist);
        float width=(.072+h*.066)*(.024+flute);
        if(part==32)return line+K*.0034*(blade*cos(tau*v)+front*sin(tau*v))+width*blade*modulate.w;
        return line+width*(K*W*blade+front*(.177*W*W+.024*sin(W*12.)));
    }
    if(part==33){
        // Hexagonal pencil crystals. Seams in the six planes are true edges.
        float h=hsh(71.+f);float g=hsh(551.+f);
        float s=fract(v)*6.,k=floor(s);
        float A=(tau/6.)*k;
        vec2 side=mix(vec2(cos(A),sin(A)),vec2(cos(A+pi/3.),sin(A+pi/3.)),s-k);
        float tip=min(1.,min(u*7.,(1.-u)*3.85));
        float c=modulate.w;
        float H=e*(.497+.373*h+.19*cos(3.*a0));
        float W=.052+.147*g;
        vec3 p=vec3(u*H+.063+r0,K*W*side.x*tip,K*W*side.y*tip);
        p.yz=rot(spin+f*1.735+.18*wave*t)*p.yz;
        p.xz=rot(.16+.68*cos(3.*a0+1.03)+.37*wave*cos(t-j))*p.xz;
        p.x+=c*.65*H;
        p.z+=.67*c*sin(j);
        p.xy=rot(a+a0+modulate.y*cos(a0*5.+.5))*p.xy;
        return p;
    }
    if(part==34 || part==35){
        // Eccentric and precessing Kepler family. Uniform time follows
        // an eccentric anomaly approximation instead of uniform arc length.
        float num=float(copies);
        float h=hsh(79.+f), m=hsh(193.+f);
        float base=part==35?fract(h+modulate.w*(.5+.62*m)):u;
        float anomaly=tau*base;
        float ecc=part==35?.24:.18+.22*sin(a0*3.);
        float E=anomaly+ecc*sin(anomaly)+.5*ecc*ecc*sin(2.*anomaly);
        float P=part==34?f/max(1.,num-1.):m;
        float extent=r0+.216+e*(.35+1.41*P);
        vec3 path=vec3(extent*(cos(E)-ecc),extent*sqrt(1.-ecc*ecc)*sin(E),wave*.127*sin(E*3.+spin*P));
        float tilt=.36*sin(P*11.)+modulate.y*P;
        path.yz=rot(tilt)*path.yz;
        path.xy=rot(P*spin+a)*path.xy;
        if(part==35){
            float d=K*(.0033+.024*pow(hsh(f*7.+13.),4.));
            float phi=pi*(v-.5);
            return path+d*vec3(cos(tau*u)*cos(phi),sin(tau*u)*cos(phi),sin(phi));
        }
        return path+vec3(cos(E)*cos(v*tau),sin(E)*cos(v*tau),sin(v*tau))*.00322*K;
    }
    if(part==36){
        // Long, free untethered exposure, wandering in 3 axes.
        // Only the advance varies. This geometry itself crosses each edit.
        float z=(u-.5)*5.6;
        float dt=spin+modulate.w-1.83*u;
        float b=.35*j+.66*sin(.57*z+dt)+.47*cos(1.38*z-dt*1.38);
        float wt=wave*(.16+.032*f);
        vec3 axis=vec3(z,wt*(sin(a0+.41*z+dt)+.66*sin(z*1.89-dt+a0)+.81*cos(.35*z+1.1*dt)),.57*sin(dt+2.*z+1.3*a0));
        vec3 edge=vec3(0.,cos(b),sin(b));
        vec3 rise=vec3(0.,-sin(b),cos(b));
        float w=v*2.-1.;
        return axis+K*(edge*(r0+w*.034)+.008*w*w*rise);
    }
    if(part==28 || part==29 || part==30){
        // The same space curve carries a thread, small glass drops and
        // printed biconvex discs. Its two harmonics are periodic.
        float th=part==29 ? u*tau+a : a0+a;
        float rel=th-a;
        float rho=1.+r0+modulate.y*sin(3.*th-spin);
        vec3 radial=vec3(cos(th),sin(th),0.);
        vec3 side=vec3(-sin(th),cos(th),0.);
        vec3 front=vec3(0.,0.,1.);
        vec3 origin=radial*rho+front*(modulate.w+wave*(.76*sin(2.*th+spin)+.23*cos(th*3.-t*.7)));
        if(part==29)return origin+.0021*K*(front*cos(v*tau)+radial*sin(v*tau));
        float theta=v*tau;
        float p=(u-.5)*pi;
        float weight=mod(f,4.)==0.?1.:mod(f,2.)==0.?.59:.34;
        if(part==28){
            float r=K*.024*weight;
            return origin+r*vec3(cos(theta)*cos(p),sin(theta)*cos(p),sin(p));
        }
        float spinLocal=spin+.19*sin(j+th)+.6*t;
        float lean=wave*.66*sin(2.*th+1.4*t);
        float r=K*.102*(1.+.073*cos(3.*th));
        vec3 disc=vec3(cos(theta)*cos(p),sin(theta)*cos(p),.188*sin(p));
        disc.xy=rot(spinLocal)*disc.xy;
        disc.yz=rot(lean)*disc.yz;
        return origin+r*disc;
    }
    if(part<=3){
        // Each sepal has a gently scooped bed, a central keel, a rolled
        // irregular edge and an independently articulated hinge at the root.
        float q=u*u;
        float w=v*2.-1.;
        float vv=abs(w);
        float roll=sin(1.45+1.61*j+.4*t)*.12;
        float len=1.+.064*sin(j+.45);
        float amp=.9+.22*sin(f*7.17+.8);
        float root=.048+pupil;
        float b=pow(max(.00002,1.-pow(abs((u-.70)*3.334),2.1)),.58);
        float lip=1.-smoothstep(.79,1.,u);
        float broad=mix(.03+.115*u+.305*smoothstep(.31,.84,u),.447*b,tip);
        float width=broad*(.78+.22*e)*K;
        float zfold=sin(3.6*u-.16)*.29+.019;
        float along=(u*.995+.095*sin(2.9*u))*len;
        float turn=a0+a+pi/3.+.18*heel+lean*u+.17*spin*u;
        float ang=1.24*(1.-e)+.07*sin(j);
        if(part==2){
            // standards are convex and rise towards the eye
            width=K*(.023+.036*u+.326*smoothstep(.04,.65,u))*
                  mix(1.,pow(max(.00001,1.-pow(abs((u-.64)/.36),2.)),.67),smoothstep(.69,.97,u));
            along=.76*u*len+.11*sin(pi*u);
            zfold=.21*sn+.25*u+.12*tip;
            ang=1.19*(1.-e)+.09+.14*sin(j+1.2);
            turn=a0+a-.12+.16*heel+.15*sin(j)*u-.15*spin*q;
        }else if(part==3){
            width=K*(.013+.095*sn+.018*heel);
            along=.54*u;
            zfold=.21*sin(3.2*u)+u*.19;
            ang=1.25*(1.-e)-.08;
            turn=a0+a+pi/3.+.10*sin(j)*u+.21*heel+.06*spin*q;
        }
        float basal=sin(5.7*w+.35*j)*.011;
        float ripple=.75*sin(8.9*w+1.6*u+j)+.4*sin(16.2*w-3.5*u+.45*j)
                      +.22*cos(38.*w+5.7*u+2.*j);
        float wave1=sin(10.*u+2.*w+.76*j+.85*t);
        float crenation=sin(14.8*u+7.*w-j)+.36*sin(29.*u-5.*w+j);
        float fringe=(.26+.74*vv)*(.4*heel+.6*tip);
        float edge=wave*amp*(.069*ripple*fringe+.027*crenation*vv*vv*heel);
        float pleat=(.073*cos(4.5*w+roll+.41*sin(pi*u))+.042*cos(7.*w+basal)+basal)*(.17+.83*heel);
        float channel=part==1?-.16:.107;
        float offset=(channel*vv*vv*heel+pleat+.038*w*wave1*heel)*K;
        float widthscale=1.+wave*(.058*wave1+.049*crenation*vv*heel+.033*ripple*tip);
        float x=w*width*widthscale+.055*sin(5.2*u+j)*heel;
        float y=along-.083*heel*vv*vv+.038*wave*ripple*tip;
        float z=zfold+offset+edge;
        vec2 yz=rot(ang)*vec2(y,z);
        vec2 xz=rot((.33*spin+.19*roll+.18*sin(j+.37))*heel)*vec2(x,yz.y);
        vec2 xy=rot(turn)*vec2(xz.x,-(yz.x+root+r0));
        return vec3(xy,xz.y);
    }
    if(part==4 || part==5){
        float m=part==4?u:1.;
        float turn=a0+a+.68*m+.23*sin(4.*m+j)*m+.2*spin;
        float R=pupil+r0+.046+(.24+.18*e+.103*cos(j))*m*m;
        float z=(.39+.15*sin(j)+.055*wave*sin(t+j))*sin(2.12*m)+.05;
        vec3 pos=vec3(cos(turn)*R,sin(turn)*R,z);
        if(part==5){
            float d=cos(pi*(u-.5));
            vec3 b=vec3(.045*sin(pi*(u-.5)),.0135*d*sin(v*tau),.015*d*cos(v*tau))*K;
            b.xy=rot(turn+.94)*b.xy;
            return pos+b;
        }
        vec3 T=normalize(vec3(cos(turn+1.1*m),sin(turn+1.1*m),2.62*cos(2.12*m)));
        vec3 A=normalize(cross(T,vec3(0,0,1)));
        vec3 B=cross(T,A);
        return pos+(.0035+.003*(1.-m))*K*(A*cos(tau*v)+B*sin(tau*v));
    }
    if(part==6 || part==7 || part==11 || part==13){
        // Film, optical wire or the rolling spiral. Width follows a full
        // tangent frame so edge-on sections occlude the lettering naturally.
        float theta=tau*modulate.z*u+a+a0;
        float pulse=sin(2.*theta+t*.6+j);
        float R=r0+.98+.09*wave*pulse+.042*wave*cos(3.*theta-.93*t+j);
        float Z=wave*(.225*cos(theta+j+.6*t)+.12*sin(2.*theta-.8*t))+modulate.w;
        float halfWidth=K*.074;
        float twist=spin+wave*(.85*sin(2.*theta-1.06*t)+.49*cos(3.*theta+.86*t));
        vec3 dir=vec3(cos(theta),sin(theta),0.);
        if(part==11){
            R=r0+1.02+modulate.y*(u-.5)+.086*wave*sin(2.1*theta+.25*t);
            Z=modulate.w+(u-.5)*1.83*modulate.z+.16*wave*sin(theta*2.-t);
            twist=spin+.49*wave*sin(theta*1.9+.92*t);
            halfWidth=K*.12;
        }
        if(part==13){
            R=r0+1.;Z=modulate.w;twist=spin;halfWidth=K*.06;
        }
        vec3 q=dir*R+vec3(0.,0.,Z);
        if(part==7){
            float d=K*.0034;
            return q+d*(dir*sin(v*tau)+vec3(0,0,cos(v*tau)));
        }
        float y=v*2.-1.;
        vec2 off=rot(twist)*vec2(y*halfWidth,halfWidth*.12*y*y);
        return q+dir*off.x+vec3(0.,0.,off.y);
    }
    if(part==8 || part==10 || part==12 || part==16){
        vec3 off=vec3(0.);
        float r=1.;
        if(part==10){
            float h=hsh(f+9.);
            float w=hsh(f+148.);
            float theta=phi*f+a+t*(.06+h*.3);
            float rho=pupil+r0+.12+(1.+modulate.y)*(.12+w*.99);
            off=vec3(cos(theta)*rho,sin(theta)*rho,(h-.5)*1.6+.12*sin(.87*t+j));
            r=(.005+.027*pow(hsh(f+97.),2.3))*K;
        }
        if(part==12 || part==16){
            float h=hsh(f+9.),w=hsh(f+148.);
            float phase=fract(h+modulate.w*(.53+.57*w));
            float theta=j+a+phase*spin+.45*sin(phase*5.+j);
            float rho=r0+.13+1.17*w+modulate.y*phase;
            off=vec3(cos(theta)*rho,sin(theta)*rho,(phase-.5)*5.3);
            r=(.006+.031*pow(hsh(f+97.),3.))*K;
        }
        float theta=v*tau;
        float p=(u-.5)*pi;
        vec3 ball=r*vec3(cos(theta)*cos(p),sin(theta)*cos(p),sin(p));
        if(part==16){
            ball.y*=.26;
            ball.z*=.43;
            ball.yz=rot(t*1.1+j)*ball.yz;
            ball.xy=rot(a+f*3.+t*1.8)*ball.xy;
        }
        if(part==8)ball.z*=K;
        return off+ball;
    }
    if(part==9){
        // Nine curved diaphragm leaves; a moving polygonal inner boundary.
        float n=float(copies);
        float turn=a0+a+pupil*1.25;
        float rad=mix(max(.002,pupil),1.,u);
        float az=(v-.48)*tau/n*(1.085+.26*sn);
        float angle=turn+az+spin*u;
        rad/=cos(az);
        float z=.013*u+.064*(v-.5)+.026*sn;
        return vec3(cos(angle)*rad,sin(angle)*rad,z);
    }
    if(part==25 || part==26 || part==27){
        // Ballistic, non-looping spray. A bead and a thin shard share
        // their trajectory; their silhouettes differ as the light turns.
        float h=hsh(f+9.),amount=hsh(f+181.);
        float u0=max(.0,modulate.w-.18*hsh(f+67.));
        float theta=j+a+spin*(.15+u0*.85)*(.41+h);
        float distance=(.072+r0+u0*(.31+1.52*amount));
        vec3 center=vec3(cos(theta)*distance,sin(theta)*distance*.777,
                         .19*sin(j)+.082+.1*wave*sin(1.3*t+j)+u0*(h-.49)*4.16);
        center.y+=.27*u0*u0*wave-u0*.12;
        float r=K*(.008+.054*pow(hsh(f+137.),2.7))*(.45+.55*smoothstep(0.,.34,u0));
        if(part==25){
            float pitch=(u-.5)*pi;
            return center+r*vec3(cos(v*tau)*cos(pitch),sin(v*tau)*cos(pitch),sin(pitch));
        }
        if(part==26){
            r*=2.15;
            float w=v*2.-1.;
            float flute=sin(5.*u+3.*v+j)*.093;
            vec3 p=r*vec3((u-.5)*2.2,w*(.37+.28*h)*pow(max(0.,sn),.66),
                          .26*sn+.27*w*w+flute);
            p.xz=rot(j+2.*u0*spin)*p.xz;p.yz=rot(a+f*.18+3.*u0)*p.yz;p.xy=rot(theta+u*.26+u0*6.)*p.xy;
            return center+p;
        }
        float longR=pow(max(.0001,sn),.695);
        float th=theta+u*.18*sin(j+u0*1.1)+u0*4.73;
        vec3 q=vec3((u-.5)*r*8.3,r*(v-.5)*2.3*longR,r*(.71*sn+.26*sin(3.1*u+3.*v)));
        q.yz=rot(u0*8.+j)*q.yz;q.xy=rot(th)*q.xy;return center+q;
    }
    if(part==23 || part==24){
        // A slit-scan drum made of helical strips of type. The camera looks
        // down the axle. Unwrapped length and angular pitch are independent.
        float y=2.*v-1.;
        float z=(u-.60)*10.6+modulate.w;
        float theta=a+a0+modulate.z*(u-.5)*tau;
        float c=.95+wave*.17*sin(2.2*theta+.63*z+.38*t)+modulate.y*u;
        float ri=(.706+.70*u)+r0+c*.21;
        float tilt=.39*sin(theta+.25*z+1.93)+.14*cos(theta*3.);
        float trap=K*(pi/float(copies));
        if(part==24){
            z=modulate.w+.26*cos(2.*u*pi+j)+wave*(.79*sn+.36*sin(3.*u*pi+.8*t));
            theta=a+a0+modulate.z*1.35*pow(max(0.,u),.74);
            ri=pupil+r0+(1.33+modulate.y)*u;
            trap*=.61+.39*sn;
            tilt=.58*sin(pi*u+.1+spin);
        }
        vec2 q=rot(tilt*wave+spin)*vec2(trap*y,.15*trap*(1.-y*y));
        float radi=max(.002,ri*(1.+q.y));
        vec2 xy=radi*vec2(cos(theta+q.x),sin(theta+q.x));
        if(part==23)xy+=wave*.19*vec2(sin(z*1.28+.61*t),cos(z*.87+.93*t));
        return vec3(xy,z);
    }
    if(part==19 || part==20 || part==21 || part==22){
        // Crown of pen-drawn curls. Each strand has a continuous backbone
        // in space and a tapered nib. The beads sit exactly on the tips.
        float m=part==21?1.:u;
        float theta=j+a;
        float seed=hsh(1.+f*3.5);
        float span=.61+seed*.97;
        float zeta=1.65*seed+phi*f;
        float curve=wave*(.62*spin*sin(m*5.+zeta)+.37*cos(m*8.+.5*t+zeta))*(.2+.8*m);
        float r0p=pupil+r0;
        float hair=modulate.y;
        float direction=theta+.5*curve+.41*m*spin;
        if(part==20)direction=theta-.57*curve+.2*m*spin;
        float radius=r0p+span*m+.15*sin(m*7.+theta)*m;
        vec3 center=vec3(cos(direction)*radius,sin(direction)*radius,
                        .46*wave*m*cos(m*6.+zeta+t*.61)+modulate.w*m);
        if(part==21){
            float pitch=(u-.5)*pi;
            return center+K*(.008+.025*seed)*vec3(cos(v*tau)*cos(pitch),sin(v*tau)*cos(pitch),sin(pitch));
        }
        vec3 dir=vec3(-sin(direction),cos(direction),0.);
        float nib=K*.025*(.01+pow(max(0.,sn),1.2)*(.23+.77*seed));
        if(part==20)nib=K*.09*(.01+pow(max(0.,sn),1.05)*(.4+.6*seed));
        if(part==22)nib=K*.0019;
        float offset=nib*(v*2.-1.)+hair*m;
        vec2 yz=rot(.42*cos(m*5.+theta+spin))*vec2(offset,.02*offset*offset);
        return center+yz.x*dir+vec3(0.,0.,yz.y);
    }
    if(part==17 || part==18){
        // A length of calligraphic film unwinds in one piece. A degree of
        // backtracking makes real loops; the tangent carries the emulsion.
        float p=(u-.5)*5.66;
        float beta=p*modulate.z+a+j*.44;
        float ph=beta+.5*sin(.86*beta-t*.32);
        float L=modulate.z*(1.+.43*cos(.86*beta-t*.32));
        float W=wave;
        vec3 path=vec3(p+W*.41*sin(ph*1.66+.36),W*(-.54*sin(ph)+.32*cos(.79*ph+1.42)+.06*sin(3.*ph))+r0,
                       W*(.72*cos(ph*1.54)+.28*sin(.97*ph))+modulate.w);
        vec3 tangent=normalize(vec3(1.+L*W*.41*1.66*cos(ph*1.66+.36),W*L*(-.54*cos(ph)-.32*.79*sin(.79*ph+1.42)+.18*cos(3.*ph)),
                                    W*L*(-.72*1.54*sin(ph*1.54)+.28*.97*cos(.97*ph))));
        vec3 side=normalize(cross(vec3(.01,.19,1.),tangent));
        vec3 front=normalize(cross(tangent,side));
        float psi=spin+.97*W*sin(ph*1.42+.95)+.22*cos(ph+.16*t);
        vec3 transverse=side*cos(psi)+front*sin(psi);
        vec3 rise=front*cos(psi)-side*sin(psi);
        path+=transverse*modulate.y;
        if(part==18)return path+K*.0035*(transverse*cos(v*tau)+rise*sin(v*tau));
        float y=2.*v-1.;
        return path+K*.103*(transverse*y+.127*rise*y*y);
    }
    if(part==14 || part==15){
        // An unfurling family of foil leaves: curved in depth as well
        // as in silhouette. Used to bridge the print and melt sections.
        float h=hsh(f+9.),w=hsh(f+148.);
        float phase=fract(h+modulate.w*(.48+.52*w));
        float theta=j+a+phase*spin;
        float rho=r0+.09+.95*w+modulate.y*phase;
        vec3 off=vec3(cos(theta)*rho,sin(theta)*rho,(phase-.5)*4.8);
        float size=K*(.064+.23*pow(hsh(f+82.),2.));
        vec3 p=size*vec3(u*2.-1.,(.25+.34*w)*(v-.5)*2.*pow(max(0.,sn),.51),.12*sin(4.*u+4.*v+j)+.21*sin(5.*u));
        p.xz=rot(j+spin*t)*p.xz;p.yz=rot(a+j+.85*t)*p.yz;p.xy=rot(theta+u*.26+spin)*p.xy;
        return off+p;
    }
    return vec3(0.);
}
// C1 propagation along real geometry, before perspective division.
// Centre of the strip and its threaded edges sample the same carrier.
// The four samples give the angular, transverse and depth history.
vec3 guided(float u,float v,float instance){
    vec3 p=object*(trim.x*surface(u,v,instance)+axle)+vec3(0.,0.,trim.z);
    if(guideOn==0)return p;
    float x=clamp(1.-u,0.,1.);
    float y=1.-x;
    vec4 q=y*y*y*guide0+3.*x*y*y*guide1+3.*x*x*y*guide2+x*x*x*guide3;
    p.xy=rot(q.z)*p.xy+q.xy;
    p.z+=q.w;
    return p;
}
void main(){
    float k=float(gl_InstanceID);
    seed=gl_InstanceID;
    float u=grid.x,v=grid.y;
    vec3 p=guided(u,v,k);
    const float eps=.00096;
    vec3 U=guided(min(u+eps,1.),v,k)-guided(max(0.,u-eps),v,k);
    vec3 V=guided(u,min(v+eps,1.),k)-guided(u,max(0.,v-eps),k);
    tangent=normalize(U+vec3(1.e-10));
    normal=normalize(cross(U,V)+vec3(1.e-13));
    local=surface(u,v,k);
    fragmentPos=p;
    uv=grid;
    float w=1.-p.z/stage.w;
    vec2 pos=(stage.xy-vec2(960.,540.))*w+p.xy*stage.z;
    gl_Position=vec4(pos/vec2(960.,-540.),w-.0625,w);
}