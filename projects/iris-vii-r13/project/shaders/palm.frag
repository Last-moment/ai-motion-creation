#version 410 core
in vec3 cell;
noperspective in vec2 coatXY;
uniform float lamp;
out vec4 result;
void main(){
    float id=cell.x,s=cell.y,y=cell.z;

    vec3 ink=vec3(.065,.035,.073);
    vec3 gold=vec3(1.,.686,.195);
    float k=0.;
    if(id<4.){
        // A single pool of light on the carrier and the sleeve cap. Using
        // the ray through this fragment, evaluate exactly the same light
        // as the torso at z=0 before letting it fall off past the elbow.
        vec2 q=coatXY;
        float time=lamp;
        float wave=.5+.3*sin(.011*q.x-.004*q.y+.053*time)+.2*cos(.026*q.y+.017*q.x-.031*time);
        float sweep=.71*pow(clamp(1.-abs(q.x+.23*q.y-(-950.+(time+20.)*54.))*.00234,0.,1.),2.8);
        vec3 torso=vec3(.074,.036,.081)+vec3(.016,.003,.007)*wave;
        torso+=vec3(.356,.189,.049)*sweep*.12;
        ink=mix(torso,vec3(.074,.036,.081),smoothstep(-469.,-224.,s));
    }
    if(id>2.5 && id<3.5){
        float a=abs(fract(y*5.5+.17)-.5);
        float v=abs(s+224.+58.*a);
        k=.83*(1.-smoothstep(.6,2.5,abs(s+184.)));
        k=max(k,.62*(1.-smoothstep(.38,1.46,abs(s+190.))));
        k=max(k,.62*(1.-smoothstep(.65,2.1,v)));
        k=max(k,.98*(1.-smoothstep(.75,1.7,abs(v-11.))));
        k=max(k,.82*(1.-smoothstep(1.,3.,abs(s+202.)+abs(a-.12)*90.)));
        k*=1.-smoothstep(.40,.474,abs(y-.5));
        k*=1.-smoothstep(1.9,5.5,fwidth(s));
    }
    if(id>4.5 && id<5.5){
        ink=vec3(.041,.054,.076);
        float wrap=abs(s+104.);
        float a=abs(fract(y*6.5-.21)-.5);
        k=max(k,(1.-smoothstep(1.45,2.74,abs(wrap-35.)))*.91);
        k=max(k,(1.-smoothstep(.7,1.93,abs(wrap-25.)))*.82);
        float v=wrap+36.*a;
        k=max(k,1.-smoothstep(.72,2.31,abs(v-13.2)));
        k=max(k,1.-smoothstep(3.1,6.,v));
        if(v<5.)gold=vec3(.337,.994,.787);
    }
    if(id>2.5 && id<3.5){
        // Two short folds catch the same gold as the creases in the crane.
        float u=clamp((s+590.)/285.,0.,1.);
        float edge=sin(3.14159*u);
        float d=290.*(y-(.11+.206*(1.-u)*(1.-u)));
        float hair=1.-smoothstep(.31,1.54+fwidth(d)*.38,abs(d));
        float twin=1.-smoothstep(.37,1.43+fwidth(d)*.29,abs(d-6.2-9.3*edge));
        float fall=smoothstep(.018,.04,y)*(1.-smoothstep(.83,.96,y));
        float f=.41*edge*hair+.235*edge*edge*twin;
        float V=(s+387.)*.014;
        float p=202.*(y-(.204+.05*V+.048*V*V));
        float dash=1.-smoothstep(.26,1.38+fwidth(p)*.32,abs(p));
        f+=.33*(1.-smoothstep(.42,1.0,abs(V)))*dash;
        ink=mix(ink,vec3(.87,.415,.091),f*fall);
    }
    result=vec4(mix(ink,gold,k),id<3.5?.55+.45*smoothstep(-565.,-365.,s):1.);
}
