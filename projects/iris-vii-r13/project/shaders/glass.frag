#version 410 core
// Depth of field for the physical lens, before foreground overprinting.
// Radius is calibrated in *final artboard pixels*, not framebuffer pixels.
in vec2 UV;
out vec4 plate;
uniform sampler2D source;
uniform sampler2D distanceMap;
uniform vec4 optics;           // reciprocal focus distance, strength, cap, background blur
uniform float bloom;
float proximity(vec2 p){
    float d=texture(distanceMap,p).r;
    return 32.*(1.-d);
}
float coc(float z){
    if(z<.012)return optics.w;
    return clamp(abs(z-optics.x)*optics.y-.22,0.,optics.z);
}
vec3 point(vec2 p){return texture(source,p).rgb;}
void main(){
    vec2 px=vec2(1./1920.,1./1080.);
    vec2 stepSize=px*optics.z;
    vec3 col=point(UV);
    float z=proximity(UV);
    float circle=coc(z);
    float spread=0.;
    float p=0.;
    // Conservative screen-space expansion at the silhouette of a near leaf.
    for(int k=0;k<8;k++){
        float a=float(k)*2.39996323;
        float d=(.25+.68*float(k)/7.);
        vec2 uv=UV+vec2(cos(a),sin(a))*stepSize*d;
        float t=proximity(uv);
        if(t<=z+.015 || t<=optics.x)continue;
        float radius=coc(t);
        if(radius>=d*optics.z*.82)spread=max(spread,radius);
    }
    float radius=max(circle,spread);
    if(radius<.34){plate=vec4(col,1.);return;}
    vec3 accum=vec3(0.);float weight=0.;
    for(int i=0;i<28;i++){
        float a=float(i)*2.39996323;
        float d=radius*sqrt((float(i)+.33)/28.);
        vec2 uv=UV+vec2(cos(a),sin(a))*px*d;
        float t=proximity(uv),q=coc(t);
        vec3 c=point(uv);
        float overlap=1.-smoothstep(max(.0,q-.75),q+.76,d);
        float sel=t>z+.006?overlap:1.-smoothstep(max(0.,circle-.75),circle+.76,d);
        if(t<z-.016 && z>optics.x)sel*=mix(.8,1.,overlap);
        float bright=max(c.g,max(c.r,c.b));
        float weighted=sel*(1.+bloom*bright*bright);
        weight+=weighted;accum+=weighted*c;
    }
    float center=1.+(1.-smoothstep(1.,3.,circle))*9.;
    plate=vec4((accum+col*center)/(weight+center),1.);
}