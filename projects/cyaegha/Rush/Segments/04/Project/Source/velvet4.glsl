// Sunset key, cool fill and transmitted light along the silk and hair edges.
// The silhouette comes entirely from the supplied animation.
in vec2 uv;in vec2 xy;
out vec4 frag;
uniform sampler2D subj;
uniform vec4 zone;  // sun position, phase, forward/back
uniform vec4 power; // lift, reveal, flare, silhouette
void main(){
 vec4 src=texture(subj,uv);
 if(src.a<.001)discard;
 vec2 p=pt(gl_FragCoord.xy/res);
 vec2 L=normalize(zone.xy-p);
 vec3 rgb=src.rgb/max(.0001,src.a);
 vec2 d=vec2(L.x,-L.y);
 vec2 u0=uv;
 float top=textureLod(subj,u0+d*.0014,.81).a;
 float mid=textureLod(subj,u0+d*.0047,1.84).a;
 float broad=textureLod(subj,u0+d*.017,3.99).a;
 float rim1=textureLod(subj,u0+vec2(.0037,.0007),1.646).a;
 float l=dot(rgb,vec3(.253,.669,.078));
 vec3 teal=vec3(.316,.801,1.169),gold=vec3(1.578,.908,.426),pink=vec3(1.,.313,.336);
 vec3 rim=mix(gold,pink,.527*sm(-.711,.29,p.x));
 float edge=.337*(1.-top)+.373*(1.-mid)+.34*(1.-broad);
 float shadow=mix(.561,.714,zone.z)*sm(.107,.787,uv.y);
 float mask=sm(-.42,.345,p.y-.17*p.x);
 float body=sm(.52,.136,uv.y);
 float sweep=sm(.218,.0,abs(p.y+.233*p.x-zone.w+.026*sin(p.y*6.7)));
 vec3 tone=mix(vec3(.433,.374,.673),vec3(.986,.841,.846),.551*mask+.391*body);
 vec3 shade=mix(vec3(.017,.022,.057),vec3(.142,.133,.261),l);
 vec3 c=mix(vec3(l),rgb,1.294);
 c=(c-.364)*1.04+.364;
 vec3 wash=vec3(.038,.016,.089)*(1.-l);
 c=c*power.x*tone*(1.+.286*sweep)+wash;
 float hot=.403*sm(.14,.99,l);
 c+=.051*power.z*hot*gold;
 c=mix(shade,c,power.y);
 c=mix(c,shade,power.w*.766);
 c+=.256*teal*(1.-rim1)*(.62+.38*mask);
 c+=rim*edge*(.49+.31*mask+.341*power.z+.063*amp);
 c+=rim*sm(.314,.0,length(p-zone.xy))*.216*power.z;
 c+=mix(pink,gold,.58)*.063*sweep*body;
 frag=vec4(c*src.a,src.a);
}