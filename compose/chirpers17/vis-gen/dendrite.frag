#version 330
flat in vec4 prism;
in vec2 section;
in float onset;
out vec4 ice;
void main(){
    float x=section.x,y=section.y;
    float taper=min(1.,(1.-x)*10.)*(1.-.47*x);
    float distance=taper-abs(y);
    if(distance<=0.)discard;
    float offset=clamp(distance/.67,0.,1.);
    float face=sign(y)*(.64+.31*step(.26,abs(y)));
    vec2 slope=prism.xy*face*prism.w;
    float h=prism.z*min(.8,offset+.25);
    gl_FragDepth=clamp(1.-h*48.,0.,1.);
    ice=vec4(slope,h*76.,onset);
}
