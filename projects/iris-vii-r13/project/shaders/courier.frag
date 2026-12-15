#version 410 core
uniform sampler2D mail,signet;
uniform vec4 adv;
uniform int over;
in vec2 coord;
in vec3 world;
in float edge;
out vec4 color;
float boxSDF(vec2 a,vec2 b){
 vec2 z=abs(a)-b;return length(max(z,0.))+min(max(z.x,z.y),0.);
}
void main(){
    if(edge<.0005||edge>.9995)discard;
    if(over==1 && (world.z<24. || (world.x>532.&&world.x<1370.&&world.y>346.&&world.y<684.)))discard;
    float u=coord.x,v=coord.y;
    vec3 sky=vec3(.291,.885,1.);
    vec3 paper=vec3(1.,.955,.816);
    vec3 veil=vec3(.09,.036,.19);
    vec3 normal=normalize(cross(dFdx(world),dFdy(world)));
    float t=adv.x;
    float face=abs(normal.z);
    float light=clamp(normal.y*.43+normal.x*.28+.65*face+.27,.19,1.04);
    vec2 uv0=coord-.5;
    vec2 core=vec2(.448,.334);
    float distance=boxSDF(uv0,core);
    vec3 c=mix(paper,sky,step(.61,mod(adv.y*.334+.43,1.))*.452);
    float holes=boxSDF(vec2((fract(9.*u)-.5)*.174,abs(uv0.y)-.427),vec2(.029,.025));
    if(holes<.0)discard;
    float corner=abs(uv0.y);
    if(corner>.472||abs(corner-.381)<.006)c=veil;
    if(abs(uv0.x)>.493&&fract(.3+v*21.)<.49)c=veil;
    vec2 inside=uv0/(core*2.)+.5;
    vec3 impression=texture(mail,clamp(inside,0.,1.)).rgb;
    float perc=texture(signet,(coord-vec2(.027,.25))/vec2(.058,.13)).r;
    if(distance<.014)c=veil;
    if(distance<=0.)c=mix(sky*.46,impression,adv.w);
    if(u>.027&&u<.084&&v>.25&&v<.38)c=mix(c,paper,perc);
    if(corner>.378&&u<.054)c=vec3(1.,.198,.33);
    // An iridescent crease travels through consecutive images.
    float shine=pow(.5+.5*cos(27.*edge-normal.x*1.61-.069*(t-1097.)),23.);
    c*=light*vec3(.987,1.,1.019);
    c+=.614*shine*vec3(.619,.795,.964)+.131*vec3(.694,.481,.914)*(1.-face);
    color=vec4(c,1.);
}