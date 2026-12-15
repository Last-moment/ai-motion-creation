#version 410 core
uniform sampler2D image;
uniform float weight;
in vec2 UV;
out vec4 film;
void main(){film=texture(image,UV)*weight;}