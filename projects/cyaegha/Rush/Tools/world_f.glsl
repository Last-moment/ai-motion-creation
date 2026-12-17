in vec3 N,P,V;
in vec4 M;
layout(location=0) out vec4 result;
uniform vec3 eye;
uniform vec3 sun;
uniform sampler2D quince;
uniform float bend;
uniform int style;
float band(float v,float pos,float lo,float hi){return 1.-sm(lo,hi,abs(v-pos));}
float glaze(float a,float b,float c){return exp(-sq((a-b)*c));}
vec3 chrome(vec3 r,vec3 t,float f,float l){
 // Bright strips and dark gaps in a curved silver surface. 
 float y=r.y+.21*r.x+.096*sin(r.x*4.+r.z*3.)+.065*sin(r.z*9.-r.y*4.);
 float x=.72*r.x-.49*r.z+.14*sin(r.z*5.);
 float i=sm(-.45,1.,y);
 vec3 h=mix(vec3(.021,.023,.061),vec3(.39,.45,.57),i);
 h+=vec3(.23,.25,.31)*sm(-.94,-.98,y);
 h*=1.-.91*band(y,.076,.12,.158);
 h*=1.-.90*band(y,.49,.064,.086);
 h+=vec3(.76,.84,.92)*band(y,.326,.031,.114);
 h+=vec3(.95,1.,1.)*band(y,.216,.007,.015);
 h+=vec3(.85,.67,.69)*band(y,-.44,.045,.095);
 h*=1.-band(x,-.007,.041,.081)*.61;
 h+=vec3(.57,.85,1.)*band(x,.63,.017,.083);
 h+=vec3(.59,.12,.21)*sm(.47,.99,r.z)*band(x,-.47,.057,.24);
 h+=vec3(.29,.56,1.)*band(y,-.073,.009,.054);
 h+=ecru*pow(max(0.,dot(r,vec3(.413,.795,-.444))),29.)*1.4;
 h=h*t+f*vec3(.26,.26,.38);
 return h*l;
}
void main(){
 int m=int(M.x+.1);float ao=M.y;vec2 st=M.zw;
 vec4 tex=vec4(1.);
 if(m==12){tex=texture(quince,vec2(st.x,st.y));if(tex.a<.47)discard;}
 vec3 e=normalize(P-eye);
 vec3 n=normalize(N);
 if(dot(e,n)>0.)n=-n;
 float f=pow(1.+dot(e,n),3.);
 vec3 r=reflect(e,n);
 float dist=length(V);
 vec3 L=normalize(sun-P);
 float diff=max(0.,dot(L,n));
 float rim=pow(max(dot(L,r),0.),27.);
 float bounce=dot(n,normalize(vec3(-.84,.43,-.21)))*.5+.5;
 float lam=.19+.19*bounce+.36*diff+.08*ao;
 vec3 c;
 float shine=clamp(.7+.23*n.y+.24*r.z,.26,1.);
 vec3 ch=chrome(r,vec3(1.),f,.88);
 float tg=sin(P.z*4.+P.y*.6+P.x*-2.+F*.074);
 float sector=dist;
 bool passage=style==0||style==1;
 bool court=style==2||style==4;
 bool hall=style==3;
 float att=clamp(1.-abs(P.z-eye.z-7.)*.04,.15,1.);
 float edge=1.-sm(.018,.026,min(st.y,1.-st.y));
 if(m>=40){
   if(m==40)c=ch*vec3(.065,.103,.19)+f*vec3(.09,.19,.32);
   else if(m==41)c=ch*(1.-.65*sm(.014,.00,abs(abs(st.y-.5)-.426)));
   else if(m==42)c=vec3(.014,.008,.024)+pow(ch,vec3(2.))*vec3(.17,.117,.158);
   else if(m==43)c=mix(mint,ice,.38)*(.78+amp*.54+tg*.21);
   else if(m==44)c=ecru*(.41+lam*.58)+ch*.21;
   else if(m==45)c=ch*vec3(1.04,.61,.42)+vec3(.077,.032,.018);
   else if(m==46)c=ch*vec3(1.,.408,.551)+vec3(.11,.022,.052)+vec3(.41,.07,.095)*f;
   else if(m==47)c=mix(rose,peach,.29+tg*.19)*(1.+.7*amp);
   else if(m==48)c=vec3(.015,.065,.087)+ch*vec3(.072,.648,.672);
   else if(m==49)c=vec3(.91,.98,1.)*(1.+.4*amp+.21*tg);
   else if(m==50)c=(.43+.21*tg)*ice;
   else c=.135*ch+mix(vec3(.055,.068,.112),ecru,lam)*(.35+.69*bounce);
   if(passage){
     vec3 cc=(style==0)?mint:peach;
     c+=cc*(rim*(.65+amp)+diff*f*.23);
     c*=.65+.23*sm(.5,2.5,dist)+.27*att+.22*amp;
     if(m==46)c*=1.06;
     if(m==43||m==47||m==49)c*=1.11;
     if(style==1){
        c=mix(c,c.bgr*.53+vec3(.32,.014,.051),.15);
        c*=vec3(1.14,.82,.76);
     }
   }
 }else{
   if(m==0||m==8||m==10)c=ch*vec3(.103,.108,.16)+f*.122;
   else if(m==1||m==18)c=ch*vec3(.98,.67,.44)+ecru*.057;
   else if(m==2||m==3||m==25||m==26)c=ch*ice*.82+.15*vec3(.41,.56,.7)+ice*rim*.81+(.21+.6*f)*diff;
   else if(m==4||m==27||m==21){
       float tooth=.68+.25*bounce+.17*n.y;
       c=mix(vec3(.047,.056,.104),vec3(.83,.8,.77),.11+.82*diff+.12*bounce)*tooth+.161*ch;
       if(m==21)c*=.237;
       if(m==27)c*=1.05;
   }
   else if(m==7||m==29){
       float b=sm(.036,.91,st.x);
       vec3 tip=m==29?ice:mix(peach,ecru,.57);
       c=mix(vec3(.44,.056,.144),tip,.35+.77*b)*(.41+.48*bounce+.26*diff);
       c+=(.12+.53*rim)*ecru*(.75+f);
   }else if(m==28)c=vec3(.031,.076,.17)+ch*vec3(.14,.28,.74)+ice*f*.16;
   else if(m==12)c=tex.rgb*(.5+.35*bounce+.31*diff);
   else if(m==11)c=vec3(.53,.511,.516)*(.31+bounce+.36*diff)+ch*.26;
   else if(m==13){
      float h=sm(.04,.7,st.y);
      float p=sm(.27,.81,fract(st.x*16.));
      c=mix(vec3(.098,.237,.34),vec3(.52,.69,.72),h*.86+p*.066);
      if(hall)c=mix(vec3(.052,.061,.118),vec3(.411,.15,.16),.31*h+.16*p);
   }
   else if(m==14)c=ecru*2.3+peach;
   else c=ch*.41;
 }
 if(hall){
    float X=abs(P.x);float d=min(abs(mod(P.z-2.5+3.5,7.)-3.5),3.5);
    float glow=1.1/(.49+sq(X-3.06)*.97+d*d*.62+sq(P.y-.12));
    float opt=sm(2.1,3.1,cos((P.z-F*.025)*.7)+2.)*sm(2.,5.,X);
    vec3 sunCol=vec3(1.,.31,.22);
    vec3 overhead=vec3(.566,.721,1.)*(.27+.7*pow(max(0.,n.y),2.));
    vec3 light=overhead*.65+sunCol*(.16+.71*diff+glow*(.53+.6*amp)+.19*amp)+mint*.34*opt;
    c*=light;
    c+=ch*(.07+.23*glow)*sunCol+rim*peach*.54;
    c+=vec3(.22,.055,.019)*glow*(.32+bounce);
    c*=.874;
    c+=vec3(.16,.19,.32)*pow(max(.0,bounce),2.)*diff;
    if(m==14)c=ecru*3.;
 }
 if(court){
    float contrast=sm(-2.,4.,P.z-eye.z);
    float ex=.71+.59*(.5+.5*sin(.165*P.x+.49*P.y-.5*P.z)); 
    c*=.24+.51*ex;
    if(m==51||m==4||m==27)c=c*vec3(.54,.69,.81)+.055*bounce*ice;
    if(m==13)c+=mix(ice,ecru,.59)*.29;
    c+=rim*ecru*.83+diff*f*.28;
    if(m==43||m==49||m==14)c=mix(mint,ice,.33)*1.15;
 }
 c*=.28+.72*clamp(ao,0.,1.);
 vec3 air=style==0?vec3(.075,.215,.28):style==1?vec3(.39,.086,.126):style==3?vec3(.537,.211,.183):vec3(.823,.87,.913);
 float fog=1.-exp(-pow(dist*(passage?.039:court?.031:.038),1.52));
 vec3 dir=normalize(sun-eye);
 float a=dot(e,dir);
 if(court)air+=vec3(.38,.26,.21)*sm(.79,.99,a);
 else air+=vec3(.76,.84,.91)*(.116*pow(max(0.,a),33.)+.84*pow(max(0.,a),190.));
 c=mix(c,air,fog);
 if(style==4)c=mix(c,vec3(dot(c,vec3(.284,.578,.138))),.75);
 result=vec4(c,1.);
}