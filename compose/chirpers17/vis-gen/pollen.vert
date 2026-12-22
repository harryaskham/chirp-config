#version 330
// pose
out vec2 uv;
out vec2 strength;
float seed(float k){return fract(443.897*fract(k*.1031)*fract((k+17.)*.0973));}
void main(){
    float i=float(gl_InstanceID);
    float side=mod(i,2.)<1.?-1.:1.;
    float v=seed(i+42.),r=seed(i+7.);
    float lag=music[4].z-r;
    float age=max(0.,lag)*1.06+music[0].w*.46;
    float u=.65+.344*seed(i+121.);
    vec3 p=fan(vec3(side*(.049+u*(1.62-.95*pow(v,1.38))),.17-.215*v+u*(.76-v),0.),side,0.,u);
    float angle=6.28*seed(i+83.)+age*7.+music[0].x*(1.+r);
    p.x+=side*age*(.43+.57*seed(i+350.)+.39*sin(angle));
    p.y+=age*age*(1.47+seed(i+9.))+.27*music[6].w*(1.+r)+.121*music[0].w*sin(17.*v+3.*r)+age*(.48*cos(angle)-.42);
    p.z+=age*(2.*v-1.);
    uv=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
    p.xy+=rot(angle)*uv*vec2(.006,.019)*(.54+seed(i+9.)+.43*age);
    gl_Position=plate(p);
    strength=vec2(smoothstep(-.013,.042,lag)*(.29+.69*seed(i+5.)),.58*age+.18*music[3].z);
}
