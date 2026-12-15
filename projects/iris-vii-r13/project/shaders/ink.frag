#version 410 core
in vec2 UV;
in vec2 XY;
out vec4 outcolor;
uniform sampler2D ART, MATTE;
uniform int KEY_REVERSE;
uniform vec4 LOW, HIGH;
uniform vec4 BOX, CROP;
uniform ivec4 MODE;         // source, local outline, window, matte
uniform vec4 TRIM;          // radius or blade count, inner line, tilt, opacity
uniform vec4 TONE;          // contrast, lift, screen spacing, screen amount
uniform vec4 WINDOW, WINDOWR;  // centre w h; cos,sin,radius,special
uniform vec4 MBOX, MBASIS;
uniform vec4 pulp;      // edge wear, heat displacement, fibre blur radius, local time
uniform vec4 FINISH;        // diffractive sheen, time, stripes, phase
const float PI=3.141592654;
const float TAU=6.283185307;
vec2 inverseTurn(vec2 p,vec2 r){return mat2(r.x,-r.y,r.y,r.x)*p;}
float sd(vec2 p, vec2 extent, int type, float radius,float special){
    int k=abs(type);
    vec2 h=.5*extent;
    if(k==2){
        vec2 q=p/h;
        return (length(q)-1.)*min(h.x,h.y);
    }
    if(k==3){
        // symmetric eyelids, meeting smoothly in a pointed almond
        vec2 q=abs(p/h);
        return (q.y+q.x*q.x*(.74+.26*q.x)-1.)*min(h.x,h.y);
    }
    if(k==4){
        vec2 q=p/h;
        float n=max(3.,radius);
        float theta=atan(q.y,q.x)+special;
        float a=mod(theta+PI/n,TAU/n)-PI/n;
        return (length(q)*cos(a)-cos(PI/n))*min(h.x,h.y);
    }
    if(k==5){
        vec2 q=abs(p/h);
        return (sqrt(q.x)+sqrt(q.y)-1.)*min(h.x,h.y);
    }
    if(k==6){
        vec2 q=abs(p/h);
        float n=max(2.,radius);
        return (pow(pow(q.x,n)+pow(q.y,n),1./n)-1.)*min(h.x,h.y);
    }
    float r=min(radius,min(h.x,h.y));
    vec2 d=abs(p)-h+r;
    return min(max(d.x,d.y),0.)+length(max(d,0.))-r;
}
float inside(float d){
    float aa=max(.35,fwidth(d)*.61);
    return 1.-smoothstep(-aa,aa,d);
}
float tone(float luma, vec2 xy){
    float v=clamp((luma-.5)*TONE.x+.5+TONE.y,0.,1.);
    if(TONE.z==0.)return v;
    vec2 p=mat2(.906308,.422618,-.422618,.906308)*xy/abs(TONE.z);
    float aa=min(.32,.58*fwidth(p.x));
    if(TONE.z<0.){
        float d=abs(fract(p.y)-.5)-.5*v;
        return mix(v,1.-smoothstep(-aa,aa,d),TONE.w);
    }
    vec2 q=fract(p)-.5;
    float low=sqrt(v/PI)-length(q);
    float high=length(.5-abs(q))-sqrt((1.-v)/PI);
    float ink=smoothstep(-aa,aa,mix(low,high,smoothstep(.36,.64,v)));
    return mix(v,ink,TONE.w);
}
float fibreHash(vec2 p){
    vec3 d=fract(p.xyx*vec3(.1031,.1317,.169));
    d+=dot(d,d.yzx+19.19);
    return fract((d.x+d.z)*d.y);
}
float fleck(vec2 p){
    vec2 a=floor(p),u=fract(p);
    u=u*u*(3.-2.*u);
    return mix(mix(fibreHash(a),fibreHash(a+vec2(1.,0.)),u.x),
               mix(fibreHash(a+vec2(0.,1.)),fibreHash(a+1.),u.x),u.y)-.5;
}
vec2 field(vec2 p){
    return vec2(fleck(p),fleck(p+vec2(47.9,13.6)));
}
void main(){
    vec4 src=LOW;
    float alpha=TRIM.w;
    vec2 uv=CROP.xy+UV*CROP.zw;
    if(MODE.x!=0){
        vec2 strand=vec2(0.);
        if(pulp.x>0. || abs(pulp.y)>0. || pulp.z>0.){
            vec2 units=max(abs(BOX.zw),vec2(1.));
            vec2 loc=(UV-.5)*units;
            float t=pulp.w;
            vec2 off=vec2(0.);
            if(pulp.y!=0. || pulp.z>0.){
                vec2 p=loc/vec2(103.,77.)+t*vec2(-.77,1.17);
                strand=field(p)+.36*field(p*2.1+t*.46);
                off+=pulp.y*(strand+.33*field(p*4.13-.38*t));
            }
            if(pulp.x>0.){
                vec2 fine=field(loc/3.16+vec2(0.,t*.53));
                off+=pulp.x*(1.29*fine+.96*field(loc*.104)+.44*field(loc*.74));
            }
            uv+=off*CROP.zw/units;
        }
        vec4 tex=texture(ART,uv);
        if(pulp.z>0.){
            vec2 p=normalize(strand+vec2(.0002,0.))*pulp.z*CROP.zw/max(abs(BOX.zw),vec2(1.));
            p*=.18+1.5*min(.7,length(strand));
            tex*=.4;
            for(int j=1;j<=3;j++){
                float w=.15-float(j-1)*.05;
                tex+=w*(texture(ART,uv+p*(float(j)/3.))+texture(ART,uv-p*(float(j)/3.)));
            }
        }
        if(MODE.x==7)src=vec4(tex.rgb,1.);
        if(MODE.x==8 || MODE.x==9 || MODE.x==10){
            src=vec4(tex.rgb,1.);
            float feather=smoothstep(.018,.13,tex.a);
            alpha*=feather*min(1.,tex.a*1.031);
            if(MODE.x!=8){
                vec2 v=uv*vec2(1536.,1024.);
                float wing=smoothstep(1140.,1175.,v.x)*(1.-smoothstep(377.,390.,v.y));
                alpha*=(MODE.x==9?1.-wing:wing);
            }
        }
        if(MODE.x==1)alpha*=tex.r;
        if(MODE.x==11){
            // Erode positive ink by a fraction of a design pixel. The centre
            // of a filled wedge is untouched, as are the finest single dots.
            vec2 dd=.355/max(abs(BOX.zw),vec2(1.));
            vec2 A=vec2(dd.x,0.),B=vec2(0.,dd.y);
            float e=min(min(texture(ART,uv+A).r,texture(ART,uv-A).r),
                        min(texture(ART,uv+B).r,texture(ART,uv-B).r));
            float change=min(.413*tex.r,max(tex.r-e,0.)*.772);
            alpha*=tex.r-change;
        }
        if(MODE.x==2 || MODE.x==3 || MODE.x==4){
            float t=tone(tex.r,XY);
            if(MODE.x==4)alpha*=1.-t;
            else src=mix(LOW,HIGH,t);
            if(MODE.x==3)alpha*=tex.a;
        }
        if(MODE.x==5){
            vec2 g=vec2(uv.x,uv.y);
            float d=length(g-.5)*2.;
            src=mix(LOW,HIGH,clamp(d*TONE.x+TONE.y,0.,1.));
        }
        if(MODE.x==6)src=mix(LOW,HIGH,clamp(uv.y*TONE.x+TONE.y,0.,1.));
    }
    if(MODE.y!=0){
        float d=sd((UV-.5)*abs(BOX.zw),abs(BOX.zw),MODE.y,TRIM.x,TRIM.z);
        if(TRIM.y>0.)d=abs(d+TRIM.y*.5)-TRIM.y*.5;
        alpha*=inside(d);
    }
    if(MODE.z!=0){
        vec2 q=inverseTurn(XY-WINDOW.xy,WINDOWR.xy);
        float d=sd(q,WINDOW.zw,MODE.z,WINDOWR.z,WINDOWR.w);
        alpha*=inside(MODE.z<0?-d:d);
    }
    if(MODE.w!=0){
        vec2 p=inverseTurn(XY-MBOX.xy,MBASIS.xy);
        vec2 m=(p-p.yx*MBASIS.zw)/MBOX.zw+.5;
        vec4 ma=texture(MATTE,m);
        float b=(abs(MODE.w)==2?ma.a:ma.r);
        if(abs(MODE.w)==3)b=1.-ma.r;
        if(any(lessThan(m,vec2(0.)))||any(greaterThan(m,vec2(1.))))b=0.;
        alpha*=MODE.w<0?1.-b:b;
    }
    if(FINISH.x!=0.){
        float v=dot(XY,vec2(.00167,.0010))+.1*sin(XY.y*.0101)+FINISH.y;
        vec3 spec=.69+.31*cos(TAU*(v+vec3(.08,.36,.65)));
        spec+=pow(max(0.,sin(v*10.)),19.)*.5;
        src.rgb=mix(src.rgb,spec*src.rgb,FINISH.x);
    }
    if(FINISH.z!=0.){
        float t=fract(XY.y/abs(FINISH.z)+FINISH.w);
        alpha*=smoothstep(.27,.38,t);
    }
    outcolor=vec4((KEY_REVERSE!=0 ? src.a*alpha : 1.)*src.rgb,src.a*alpha);
}