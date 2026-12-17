in vec3 V,N;
in vec4 seedUV;
uniform vec4 silk; // scarlet, light power, diffusion, opacity
out vec4 frag;
void main(){
 vec3 dir=normalize(V),n=normalize(N);
 float u=seedUV.x,v=seedUV.y,d=seedUV.z;
 vec3 L=normalize(vec3(-.57,.343,.68));
 if(dot(n,dir)<0.)n=-n;
 float r=max(0.,dot(n,dir)),b=dot(L,n)*.5+.5;
 float inner=sm(.0,.821,u);
 float vein=v*(5.2+u*4.1-.54*pow(u,2.))+.24*sin(u*6.+1.26*d+v*2.)+.079*sin(v*19.+u);
 float fold=pow(.5+.5*cos(vein*TAU),7.)*sm(.949,.512,u);
 float thread=pow(.5+.5*sin(vein*TAU*2.18+.016*noise(seedUV.xy*31.)),9.);
 float edge=min(min(1.-u,u),.44*(1.-abs(v)));
 vec3 dark=vec3(.258,.078,.205);
 vec3 root=mix(vec3(.74,.39,.482),vec3(.317,.019,.117),silk.x);
 vec3 tip=mix(vec3(1.037,.971,.986),vec3(1.136,.381,.389),silk.x);
 float through=.38+.49*b+.28*(1.-r);
 vec3 base=mix(root,tip,sm(.005,.842,u+.128*cos(v*3.1)));
 base*=.746+.322*b+.154*through;
 base+=vec3(.262,.208,.187)*sm(.388,-.26,v)*inner*(.54+.41*sin(6.*v-2.*u+d));
 base*=1.-.053*fold-.018*thread-.028*noise(seedUV.xy*342.)-.048*exp(-sq(v*11.))*sm(.93,.17,u);
 base+=vec3(.081,.121,.124)*pow(1.-r,2.);
 base=mix(base,vec3(.813,.837,.994),silk.z);
 base*=silk.y;
 base=mix(base,dark,.6*sm(.005+fwidth(edge),0.,edge));
 base+=vec3(.166,.103,.106)*sm(.033,.009,edge)*inner;
 frag=vec4(base*silk.w,silk.w);
}