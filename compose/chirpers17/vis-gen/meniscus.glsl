#define UNDERTREAD
uniform sampler2D bed;
// Texel centres represent metres on the water plane. Return slope and
// convergence in that frame; no UV jitter is tied to the sensor.
vec4 slopeAt(vec2 p){
    vec2 st=(p+vec2(3.,4.))/vec2(6.,12.);
    vec2 texel=vec2(1./192.,1./384.);
    float mask=smoothstep(.0,.31,min(3.-abs(p.x),6.-abs(p.y-2.)));
    st+=.5*texel;
    vec2 h=textureLod(bed,st,0.).rg;
    vec2 du=vec2(texel.x,0.),dv=vec2(0.,texel.y);
    float l=textureLod(bed,st-du,0.).r,r=textureLod(bed,st+du,0.).r;
    float b=textureLod(bed,st-dv,0.).r,t=textureLod(bed,st+dv,0.).r;
    float compression=(l+r+b+t-4.*h.x)*1024.;
    return vec4(16.*vec2(l-r,b-t),compression,h.y)*mask;
}
vec3 tarnish(vec4 slope,vec3 n,vec3 ray){
    // Thin-film interference: three wavelengths, geometric optical path in oil.
    float c=clamp(dot(-ray,n),.0,1.);
    float transmitted=sqrt(1.-(.454*(1.-c*c)));
    float thickness=296.+144.*slope.w+17.*clamp(slope.z,-1.,1.);
    vec3 phaseShift=6.2831853*2.*1.484*thickness*transmitted/vec3(655.,545.,447.);
    vec3 oil=.5+.5*cos(phaseShift);
    float slopeLight=smoothstep(.001,.029,length(slope.xy));
    float caustic=.016/(.016+pow(abs(1.-slope.z*1.85),2.));
    vec3 wet=vec3(.83,.65,.417)*caustic*(.16+.31*slopeLight)*smoothstep(.01,.27,abs(slope.z));
    return wet+(.13+.21*oil)*slope.w+vec3(.094,.147,.16)*slopeLight;
}
