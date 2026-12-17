// Additional under-plate. Directional sliding plates on a snare, plus very brief
// ink-only impressions on the tail of the camera move.
in vec2 uv;
out vec4 frag;
uniform sampler2D plate;
uniform vec4 impulse;
uniform vec4 stamp;
uniform vec4 phase;
uniform vec2 jitter;
float value(vec3 c){return dot(c,vec3(.23,.686,.084));}
float shade(vec2 p){return value(texture(plate,uvOf(p)).rgb);}
float line(float x,float t){return sm(t+.00091,t-.00082,abs(x));}
void main(){
 vec2 x=pt(uv)-jitter;
 vec3 c0=texture(plate,uv).rgb;
 float h=phase.x;
 float u=phase.y;
 float slide=impulse.x;
 float pull=impulse.y;
 float a=impulse.z;
 float way=impulse.w;
 float target=stamp.x;
 float print=stamp.y;
 vec3 dark=vec3(.062,.036,.112);
 vec3 red=vec3(.907,.113,.216);
 vec3 white=vec3(1.043,.921,.751);
 vec3 teal=vec3(.366,.993,.897);
 vec2 anchor=phase.zw;
 vec2 q=R(a)*(x-anchor);
 float gate=sm(.019,.027,abs(q.y-.136))*sm(.148,.139,abs(q.y-.136));
 gate=max(gate,sm(.071,.067,abs(q.y+.263)));
 float carry=way*slide;
 float slit=carry*(.341*gate+.091*sm(.011,.0,abs(q.y-.008))+.17*sm(.012,.008,abs(q.y+.383)));
 vec2 axis=R(-a)*vec2(1.,0.);
 vec2 p=(x-anchor)/(1.+pull)+anchor;
 p-=axis*slit;
 // Confine the displaced plate to the canvas, with actual off-frame image behind it.
 float valid=sm(.889,.881,abs(p.x))*sm(.5,.493,abs(p.y));
 vec3 c=texture(plate,uvOf(p)).rgb;
 float y=value(c);
 vec2 delta=axis*.0176*carry;
 float shadow=shade(p+delta)-y;
 float glint=shade(p-delta)-y;
 c+=mix(red,teal,.212)*shadow*.73+teal*glint*.627;
 c=mix(c0,c,valid);
 if(print>.001){
    float d=.00161+.00136*stamp.z;
    vec2 e=vec2(d,.0);
    vec2 grad=vec2(shade(p+e)-shade(p-e),shade(p+e.yx)-shade(p-e.yx));
    float edges=sm(.033,.168,length(grad));
    float lum=sm(.249,.348,y);
    float negative=sm(.471,.537,y);
    vec3 ink=mix(dark,red,lum);
    ink=mix(ink,white,negative);
    vec3 stk=mix(dark,teal,sm(.427,.641,y)*.247+edges*.939);
    if(stamp.z<.0)stk=mix(dark,white,sm(.33,.418,y))*(1.-edges*.644);
    float delta=abs(q.y+.147*q.x-.057*cos(2.87*q.x)-.146);
    vec3 tritone=stamp.z>1.5?mix(ink,white,.173*lum):ink;
    vec3 z=mix(tritone,stk,sm(.114,.121,delta));
    z=mix(z,teal,.621*line(delta-.092,.0019));
    c=mix(c,z,print);
 }
 float s=abs(q.y+q.x*.147+.274);
 if(target>.0){
    vec2 loc=R(-.257)*q;
    float slot=abs(loc.y-.148);
    float sliver=sm(.019,.013,abs(slot-.166));
    float t=sm(.127,.115,slot);
    float f=sm(.073,.071,abs(loc.y+.352));
    vec2 sub=vec2(-.811*(x.x-.037),-.852*x.y+.03);
    vec3 other=texture(plate,uvOf(sub)).rgb;
    float inner=.891+.109*sm(.878,.873,abs(sub.x));
    float pressure=sm(.41,.24,u);
    c=mix(c,mix(dark,other,inner),max(t,.93*f)*target);
    c=mix(c,white,sliver*.39*target);
    c=mix(c,teal,max(line(slot-.122,.002),line(loc.y+.271,.001))*target);
 }
 frag=vec4(c,1.);
}