vec3 shadowUV(vec3 p){
 return vec3((p.xy+vec2(-.79,.69)*p.z)*.389+.5,p.z*.873+.42);
}