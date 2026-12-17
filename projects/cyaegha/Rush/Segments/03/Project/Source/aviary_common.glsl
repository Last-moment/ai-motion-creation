// One world-space lighting rig for the garden, its backdrop and the engraved metal.
uniform vec3 eye,sun;
uniform mat3 view,lightBase;
uniform vec4 lens,stage;
uniform float beat,now;
const vec3 pale=vec3(1.,.871,.706),inkblue=vec3(.029,.047,.102),warm=vec3(.936,.176,.162),aqua=vec3(.162,.809,.779);
float billows(vec2 p) {
 float v=0.,w=.51;
 for(int i=0;i<5;i++) {v+=w*noise(p);p=mat2(1.683,1.089,-1.089,1.683)*p+vec2(12.434,-13.976);w*=.5;}
 return v;
}
vec3 air(vec3 d) {
 float a=clamp(.516+d.y*.416,0.,1.);
 vec3 base=mix(vec3(.079,.087,.167),vec3(.027,.118,.211),a);
 float b=clamp(dot(sun,d),.0,1.);
 float up=sm(-.11,.832,d.y);
 vec3 band=mix(vec3(.489,.125,.181),vec3(.967,.53,.312),sm(-.748,.547,d.x));
 vec3 dusk=mix(base,band,exp(-sq((d.y-.03)*2.711))*.786);
 dusk+=vec3(.415,.504,.335)*pow(b,5.)+.63*pow(b,31.)*pale;
 vec3 dawn=mix(vec3(.991,.741,.676),vec3(.189,.536,.741),up);
 dawn=mix(dawn,vec3(.303,.326,.544),sm(-.191,-.746,d.y));
 dawn+=pow(b,4.)*.329*pale+pow(b,49.)*.637*pale;
 return mix(dusk,dawn,stage.x);
}
vec3 skyRef(vec3 d) {
 float m=sin(d.x*11.1+d.z*2.4)*.087+.107*sin(d.z*5.);
 float H=d.y+m;
 float V=d.x+.112*sin(d.y*5.5+d.z*6.352);
 vec3 c=air(d)*.513;
 c+=sm(-.26,.09,H)*sm(.73,.63,H)*vec3(.179,.257,.427);
 c+=sm(.05,.006,abs(H+.651))*vec3(.837,.542,.413);
 c+=sm(.218,.109,abs(V-.651))*sm(-.241,.22,H)*vec3(.761,.854,.928);
 c+=sm(.12,.08,abs(V+.547))*sm(.109,-.323,H)*vec3(.078,.671,.634);
 c+=sm(.038,.018,abs(V+.719))*vec3(.894,.924,.997);
 c*=1.-.763*sm(.113,.081,abs(H-.168));
 return c+sm(.109,.043,abs(H+.23))*vec3(.779,.276,.296);
}
