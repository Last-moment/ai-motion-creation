uniform vec3 eye,sourceDir,pivot;
uniform mat3 view,sbase;
uniform vec4 lens;
uniform vec4 riff;
uniform vec2 wax;
uniform float extent;
uniform vec3 locket;
const vec3 pale=vec3(.977,.826,.673);
const vec3 vermilion=vec3(.863,.088,.146);
const vec3 aquamarine=vec3(.131,.843,.803);
const vec3 lamp=vec3(1.00,.788,.513);
const vec3 midnight=vec3(.011,.025,.048);
float band(float x,float centre,float span){return sm(span,.381*span,abs(x-centre));}
vec3 haze(vec3 d){
  float u=pow(max(.0,dot(d,vec3(.61,.643,.464))),3.);
  float z=pow(max(.0,dot(d,vec3(-.729,.4,.561))),7.);
  return midnight*(.53+.88*sm(-.79,.83,d.y))+vec3(.057,.226,.247)*u+vec3(.202,.046,.064)*z;
}
