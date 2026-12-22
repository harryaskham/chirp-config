#version 330
in vec2 point;
flat in vec4 ends;
flat in vec4 data;
out vec4 dose;
void main(){
    vec2 ab=ends.zw-ends.xy;
    float u=clamp(dot(point-ends.xy,ab)/max(.000001,dot(ab,ab)),0.,1.);
    float radius=mix(data.x,data.y,u);
    float dist=length(point-ends.xy-u*ab);
    float aa=max(.001,length(dFdx(point))*.71);
    float mask=1.-smoothstep(radius-aa,radius+aa,dist);
    if(mask==0.)discard;
    float wall=dist/radius;
    float through=sqrt(max(0.,1.-wall*wall));
    float r=pow(max(0.,1.-abs(wall-.86)),8.);
    int material=int(data.z);
    vec4 c=vec4(0.);
    if(material==0)c.r=.24*through+.62*r+.117;
    else if(material==1)c.g=.44*through+.38*r;
    else if(material==2)c.b=.32+.37*through+.71*r;
    else if(material==3)c.b=1.24*through+.21;
    else c.a=.36*through+.37*r;
    dose=c*mask*data.w;
}
