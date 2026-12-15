#version 410 core
uniform vec4 clock0;
uniform vec3 oxide,celadon,porcelain;
in vec2 uv;
in float cell;
flat in float id;
out vec4 rgba;
void main(){
    float u=abs(uv.x), v=uv.y;
    float n=mod(id,7.), layer=floor(id/7.);
    float fan=step(.5,mod(layer,3.));
    float fluting=sin(21.*uv.x+7.*v+layer);
    float ridge=1.-smoothstep(.009,.069,abs(u-.805));
    float vein=1.-smoothstep(.02,.11,abs(u-.553));
    float heat=.43+.19*sin(n+layer+.13*clock0.x-5.*v)+.23*cell+.2*fluting;
    vec3 dye=mix(oxide,celadon,clamp(heat+.12*(1.-v),0.,1.));
    dye=mix(dye,porcelain,clamp(.1+.79*ridge+.23*vein+.17*cell-.16*uv.x+.58*pow(v,4.)+.6*(1.-fan),0.,1.));
    float gloss=(.64+.36*max(0.,fluting));
    float k=mix(.904,gloss*(.28+.55*ridge+.25*vein+.15*cell),fan);
    if(layer==7.){
        float nest=abs(uv.x+.29*sin(v*11.+n+.105*clock0.x));
        float notch=smoothstep(.418,.48,nest+v*.66);
        k=.27+.69*notch;
        dye=mix(oxide,celadon,step(.15,uv.x));
        dye=mix(dye,porcelain,smoothstep(.66,.69,u-.03*fluting+.19*v)+.48*smoothstep(.83,.99,v));
    }
    k*=smoothstep(0.,.22,v)*(1.-smoothstep(.957,1.,v));
    rgba=vec4(dye,clock0.z*k*(1.-smoothstep(.88,1.,u)));
}