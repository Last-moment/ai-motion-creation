
uniform vec3 sunD,eye;
uniform mat3 view,sbase;
uniform vec4 lens;
uniform float pulse,veil;
const vec3 cream=vec3(.999,.897,.803),pruss=vec3(.045,.153,.218),chrome=vec3(.41,.62,.72);
const vec3 jade=vec3(.152,.898,.805);
float fb(vec2 p){
 float s=0.,k=.51;
 for(int i=0;i<6;i++){s+=k*noise(p);p=mat2(1.75,1.33,-1.33,1.75)*p+vec2(12.2,17.63);k*=.494;}
 return s;
}
vec3 haze(vec3 e){
 float w=clamp(dot(e,sunD),0.,1.);
 float b=sm(-.31,.79,e.y);
 vec3 c=mix(vec3(.728,.884,.889),vec3(.012,.11,.21),b);
 c=mix(c,vec3(.945,.834,.745),.49*exp(-sq((e.y-.094)*6.)));
 c=mix(c,vec3(.201,.464,.565),sm(-.28,-.84,e.y)*.57);
 c+=cream*(.23*pow(w,6.)+.43*pow(w,52.));
 return c;
}
