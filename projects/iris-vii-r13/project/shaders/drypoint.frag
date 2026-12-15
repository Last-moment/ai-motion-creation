#version 410 core
in vec2 UV;in vec2 XY;
uniform sampler2D specimen;
uniform vec4 style,bounds;
uniform vec3 soot,stock,foil,light;
out vec4 ink;
// lobe = 1 where a cut is wet and the grain catches the lamp.
float curve(vec2 q,float t){
    float z=1.11*sin(q.x*1.86+q.y*.47+t)+.58*sin(q.y*3.39-.38*q.x-1.18*t);
    return z+.42*sin(4.2*q.x+2.13*q.y+1.16*t+.68*z)+.233*cos(3.19*q.x-4.94*q.y-t-z);
}
float stripe(float a,float l){
    float d=abs(fract(a)-.5);
    float h=.5*clamp(l,.011,.985);
    float blur=min(.23,max(.028,fwidth(a)*.47));
    return 1.-smoothstep(h-blur,h+blur,d);
}
void main() {
    float ph=style.y,t=style.z,op=style.w;
    int k=int(style.x+.5);
    vec2 u=UV-.5;
    float rad=length(u)*2.;
    vec3 co=stock;
    vec2 tc=UV*bounds.zw+bounds.xy;
    float key=texture(specimen,tc).r;
    if(k==0){
        float f=length(vec2(1.04,.92)*(u-vec2(.012,.016)))*95.-ph*4.;
        float w=1.-textureLod(specimen,tc,1.35).r;
        float a=stripe(f,clamp(w*1.05,.052,.984));
        co=mix(stock,soot,a);
        co=mix(co,mix(light,foil,.6),.41*key*key);
        op*=1.-smoothstep(.985,1.,rad);
    }else if(k==1){
        float w=textureLod(specimen,tc,1.15).r;
        float g=curve(u*4.71,ph)*.495;
        float p=stripe(dot(u,vec2(146.,83.))+g,clamp(1.22-1.44*w,0.,1.));
        float q=stripe(dot(u,vec2(-91.,125.))-g*.42,clamp(1.1-2.43*w,0.,1.));
        float a=max(p,q);
        co=mix(soot,stock,a);
        co=mix(co,light,.24*max(.0,1.-key));
        op*=smoothstep(.06,.36,1.-key);
    }else if(k==2){
        // A changing heightfield and the local Jacobian of the refracted
        // ray map. Its two principal curvatures bunch lines into a caustic.
        vec2 v=vec2(.027,0.);
        vec2 q=u*6.24;
        float z=curve(q,ph);
        float x=curve(q+v,ph),y=curve(q+v.yx,ph);
        float xx=(x+curve(q-v,ph)-2.*z)*88.;
        float yy=(y+curve(q-v.yx,ph)-2.*z)*88.;
        float xy=(curve(q+v+v.yx,ph)-x-y+z)*88.;
        float det=abs((1.+xx)*(1.+yy)-xy*xy);
        float gain=clamp(.29/max(.162,det)-.166,0.,1.);
        float glint=smoothstep(.52,1.,gain);
        co=mix(foil,light,gain);co=mix(co,stock,.93*glint);
        op*=clamp(gain,0.,1.)*(1.-smoothstep(.71,1.,rad));
    }else{
        float cuts=2.1*atan(u.y,u.x)+.14*ph;
        float d=.435+.13*sin(4.*cuts)+.032*cos(11.*cuts+ph);
        float z=abs(rad-d);
        float reach=exp(-13.*z);
        co=mix(light,stock,.45+sin(cuts)*.45);
        op*=reach*(.23+.77*key);
    }
    ink=vec4(co,op);
}