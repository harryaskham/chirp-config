uniform vec4 music[8],crop;
uniform vec2 tilt;
uniform float negative;
mat2 rot(float r){float c=cos(r),s=sin(r);return mat2(c,s,-s,c);}
vec3 perch(vec3 p){
    vec4 clock=music[0],wind=music[1],stain=music[4],free=music[6];
    float s=negative,l=clock.w,t=clock.x;
    float lift=s*(l+.27*free.x);
    float drift=sin(.96*t);
    p.xy*=1.+.018*music[5].y+.009*music[3].w;
    p.y+=.019*wind.z+.031*music[3].z+.007*sin(9.*t);
    p.x+=.018*(wind.x-wind.y);
    p.xz=rot(tilt.x)*p.xz;p.yz=rot(tilt.y)*p.yz;
    p.xy=rot(crop.w)*p.xy;
    // The second print is set behind glass. When its pin breaks it
    // banks right and comes forward; the positive cannot follow.
    p.xy=rot(s*(.032*drift+.099*stain.z-.57*lift))*p.xy;
    p*=1.+s*(.034+.06*drift+.029*stain.z)+1.73*lift;
    p.xy+=s*vec2(.027+.049*drift+.206*stain.z,-.037-.064*free.z-.083*stain.z);
    float climb=smoothstep(.61,1.08,lift);
    p.xy+=vec2(.71*lift*lift+.42*climb,1.99*lift*lift+3.19*climb);
    return p;
}
vec4 plate(vec3 p){
    p=perch(p);
    return vec4((p.xy-crop.yz)*vec2(2.,3.55555556)/crop.x,0.,1.);
}
float beat(float side,float hind,float radius){
    vec4 clock=music[0],wind=music[1],cut=music[3],mark=music[4];
    float sideHit=side<0.?wind.x:wind.y;
    float shear=side<0.?cut.x:cut.y;
    float arc=side<0.?mark.x:mark.y;
    float t=clock.x,wait=music[6].w;
    float phase=music[7].x-1.23*radius+.61*hind;
    float fold=.67*(1.-wind.w)+.135*hind+.09+.082*sin(phase);
    fold+=.291*sideHit+.061*wind.z+.25*shear+.129*arc+.023*music[2].w;
    fold+=.072*sin(t*7.4+4.*radius)*music[2].x;
    fold+=negative*(.047*cos(phase*2.)+.13*mark.z+.25*wait);
    fold=mix(fold,.043+.101*sin(phase),wait*(1.-negative));
    return mix(fold,.87+.819*sin(13.*clock.w-.73*radius+.31*hind),negative*min(1.,clock.w*6.));
}
vec3 fan(vec3 p,float side,float hind,float radius){
    float r=beat(side,hind,radius);
    p.xz=rot(side*r)*p.xz;
    p.y+=radius*radius*(.087*sin(3.*radius-2.*r+music[7].y)+.037*music[3].z);
    return p;
}
