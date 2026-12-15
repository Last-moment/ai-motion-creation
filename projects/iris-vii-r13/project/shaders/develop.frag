#version 410 core
// Wet inks and optical overlays are evaluated on each moving sheet.
// The 4 reference vertices come from the true incoming triangle stream.
// RGB interface carries a display-referred print; only the small light pass
// is summed before the highlight shoulder.
uniform sampler2D baseTex,wireTex;
uniform vec4 spot,dynamics,dimensions;
uniform vec3 pigment,lamp,keyInk,sheet;
uniform vec2 vertices[4];
in vec2 UV;
out vec4 result;
const vec3 Y=vec3(.2126,.7152,.0722);
const vec2 gate=vec2(1920.,1080.);
float lum(vec3 x){return dot(x,Y);}
float clamp1(float x){return clamp(x,0.,1.);}
mat2 rotation(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 sample0(vec2 p){return texture(baseTex,vec2(p.x,1080.-p.y)/gate).rgb;}
float hash(vec2 p){
  vec3 q=fract(p.xyx*vec3(.1031,.1057,.1241));
  q+=dot(q,q.yzx+31.03);
  return fract((q.x+q.y)*q.z);
}
vec3 softlight(vec3 b,vec3 t){
   vec3 d=mix(((16.*b-12.)*b+4.)*b,sqrt(max(b,0.)),step(vec3(.25),b));
   return mix(b-(1.-2.*t)*b*(1.-b),b+(2.*t-1.)*(d-b),step(vec3(.5),t));
}
vec3 overlay(vec3 b,vec3 t){
   return mix(2.*b*t,1.-2.*(1.-b)*(1.-t),step(vec3(.5),b));
}
vec3 screen(vec3 b,vec3 t){return b+t-b*t;}
vec3 chemistry(int id,vec3 b,vec3 t){
    if(id==0)return b*t;
    if(id==1)return screen(b,t);
    if(id==2)return overlay(b,t);
    if(id==3)return abs(b-t);
    if(id==4)return softlight(b,t);
    if(id==5)return min(vec3(1.),b+t);
    if(id==6)return b+t-2.*b*t;
    return min(vec3(1.),b/max(1.-t,.011));
}
void main(){
    vec2 p=vec2(UV.x,1.-UV.y)*gate;
    vec3 original=texture(baseTex,UV).rgb;
    vec4 wire=texture(wireTex,UV);
    float f=spot.z,pass=spot.w;
    float theta=dimensions.x;
    float speed=clamp1(dimensions.z*.0096);
    float elapsed=dimensions.w;
    mat2 toLocal=rotation(-theta);
    vec2 z=toLocal*(p-spot.xy);
    int mode=int(.5+dynamics.x),structure=int(.5+dynamics.y);
    float centre=-668.+pass*1338.;
    float delta=z.x-centre;
    float slope=74.*sin(z.y*.006+pass*2.);
    float local=1.-smoothstep(278.,507.,length(vec2((delta-slope)*1.34,z.y*.82)));
    float under=0.;
    for(int i=0;i<4;i++){
        vec2 d=toLocal*(p-vertices[i]);
        float weight=1.-smoothstep(57.,246.,length(d*vec2(.87,1.24)));
        under=max(under,weight);
    }
    // The moving coating is local. Preserve the subject centre, folios,
    // scale marks, and any open paper beyond the print bed.
    float margin=smoothstep(68.,144.,p.y)*(1.-smoothstep(927.,1008.,p.y));
    float guard=smoothstep(49.,162.,length(z));
    float amount=max(.854*local,.682*under)*margin*guard;
    vec3 c=original;
    if(amount>.002) {
        vec2 field=z-vec2(centre*.157,39.*pass);
        vec2 normal=vec2(cos(theta),sin(theta));
        vec2 tangent=vec2(-normal.y,normal.x);
        float y=lum(original);
        vec3 hi=sample0(p+normal*3.6+tangent*.72);
        vec3 lo=sample0(p-normal*2.71);
        vec3 offset=sample0(p-normal*(5.+speed*10.6)+tangent*2.);
        float contrast=lum(hi-lo);
        float edge=clamp1(abs(contrast)*3.7);
        // Local relief. The key ink and the offset highlight have different
        // transfer functions so the paper can show through a silver mark.
        float curl=(.58+.42*sin(z.y*.032+elapsed*2.17));
        float ridge=1.-smoothstep(26.,171.,abs(delta*.812+slope*.517));
        vec3 ink;
        float alpha;
        if(mode==0){
            ink=mix(pigment,keyInk,.39)+.072;
            alpha=.17*edge+.196*ridge+.33*abs(lum(offset)-y);
        } else if(mode==1||mode==5){
            ink=mix(offset*.64,lamp,.415)*(.58+curl*.3);
            alpha=.262*edge+.199*ridge+.089*max(0.,lum(offset)-y);
            if(mode==5)alpha*=.76;
        } else if(mode==2||mode==4){
            ink=clamp(.35*offset+.217*lamp+vec3(.241+contrast*.75),0.,1.);
            alpha=.66*edge+.48*ridge;
        } else if(mode==3||mode==6){
            ink=mix(sheet,lamp,.433);
            alpha=.252*edge+.344*ridge+.081*curl;
        } else {
            ink=clamp(.295*offset+.39*lamp+.155*edge,0.,.829);
            alpha=.61*edge+.304*ridge;
        }
        c=mix(c,chemistry(mode,c,ink),min(.93,dynamics.z*amount*alpha));
        float screenA=dynamics.w*amount;
        // Print localized intensity samples, height isolines or a field
        // of variable-length strokes. These read the original plate and
        // track the object; no procedural TV noise is used as a driver.
        vec2 pitch=structure==4?vec2(9.,13.):(structure==3?vec2(14.,7.):vec2(17.,16.));
        vec2 cell=floor(field/pitch);
        vec2 xy=(fract(field/pitch)-.5)*pitch;
        vec2 readPosition=p-transpose(toLocal)*xy;
        vec3 texel=sample0(readPosition);
        float h=lum(texel);
        float hole=hash(cell);
        float shape=0.,negative=0.,mark=0.;
        float step_=mix(.058,.671,h);
        if(structure==0){
            // Grainy overprinting with reversals at the small burr.
            float tooth=fract(field.y*.162+pass*.65+contrast*.121);
            shape=smoothstep(.834,.992,tooth)*(.27+.597*edge);
            negative=.36*edge;
        }else if(structure==1){
            float dist=length(xy);
            float radius=1.06+2.43*abs(h-.533);
            shape=1.-smoothstep(radius-.43,radius+.55,dist);
            float cross=max(abs(xy.x),abs(xy.y));
            if(hole>.883)shape=1.-smoothstep(.39,1.48,abs(cross-4.33));
            shape*=.65+.3*edge;
            negative=step(.62,h);
            mark=.16*edge;
        }else if(structure==2){
            float contour=fract(y*6.42+.181*pass);
            float aa=fwidth(y);
            float topo=(1.-smoothstep(.045,.193,abs(contour-.5)))*(1.-smoothstep(.06,.19,aa));
            shape=topo*.317+edge*.12;
            if(hole>.61)shape+=.62*(1.-smoothstep(.45,1.6,length(xy)));
            negative=step(.595,h);
        }else if(structure==3){
            float r=abs(xy.x)-(.53+.435*abs(hole-.3))*step_*9.;
            shape=(1.-smoothstep(-.49,.67,r))*(1.-smoothstep(.39,1.52,abs(xy.y)));
            negative=step(.49,h);
        }else if(structure==4){
            // A local collision of two line screens with a small pitch
            // difference, with the luma channel determining the contact.
            float k=.54*cos(.821*field.y+.146*field.x+1.73*y);
            k+=.46*cos(.776*field.y+.163*field.x+1.49*elapsed);
            shape=smoothstep(.37,.9,k)*(.143+.372*edge);
            negative=step(.44,y);
        }else{
            float dim=2.16+4.66*step_;
            float w=abs(max(abs(xy.x),abs(xy.y))-dim);
            shape=(1.-smoothstep(.13,1.34,w))*smoothstep(.51,.84,hole)*.74;
            negative=step(.54,y);
        }
        vec3 positive=mix(screen(c,lamp),sheet,.46);
        vec3 minus=chemistry(0,c,keyInk+.079);
        vec3 channel=mix(positive,minus,negative);
        c=mix(c,channel,min(.88,(shape+mark)*screenA*1.145));
        float inkEdge=clamp(abs(contrast),0.,1.);
        c+=dynamics.z*amount*.051*inkEdge*vec3(1.,.63,.28)*sign(contrast);
    }
    // The signal line has independent ink. A black trap around its small
    // text survives the two colourways and compression to 4:2:0.
    if(wire.a>.002) {
        vec3 w=clamp(wire.rgb/max(wire.a,.001),0.,1.);
        float alpha=min(1.,wire.a*dimensions.y*1.22);
        vec3 hit=lum(w)>.47?screen(original,w):w*original;
        w=mix(w,hit,.106);
        c=mix(c,w,alpha);
    }
    result=vec4(clamp(c,0.,1.),1.);
}
