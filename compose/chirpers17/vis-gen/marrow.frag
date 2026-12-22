#version 330
in vec3 start;
flat in vec3 ray;
flat in vec2 station;
flat in float doseScale;
uniform sampler3D atlas;
uniform sampler2D nerves;
uniform float now;
uniform float subtraction;
out vec4 dose;
void main(){
    // Intersect an orthographic ray with the unit box in *bone* space.
    vec3 inv=vec3(ray.x>=0.?1.:-1.,ray.y>=0.?1.:-1.,ray.z>=0.?1.:-1.)/max(abs(ray),vec3(.000001));
    vec3 a=-start*inv,b=(1.-start)*inv;
    vec3 lo=min(a,b),hi=max(a,b);
    float front=max(lo.x,max(lo.y,lo.z));
    float back=min(hi.x,min(hi.y,hi.z));
    if(front>=back)discard;
    vec3 p=start+front*ray;
    vec3 chord=(back-front)*ray;
    // Cross the cancellous interior rather than merely drawing the projected silhouette.
    // Capped, length-adaptive quadrature; half-float film accumulates before development.
    int steps=clamp(int(ceil(length(chord*vec3(54.,29.,29.)))),6,52);
    vec3 stepRay=chord/float(steps);
    float dx=(back-front)*doseScale/float(steps);
    vec2 ink=vec2(0.);
    p+=.5*stepRay;
    for(int j=0;j<steps;j++){
        ink+=textureLod(atlas,p,0.).rg;
        p+=stepRay;
    }
    if(ink.r+ink.g<.00001)discard;
    ink*=dx;
    float u=start.x+.5*(front+back)*ray.x;
    float s=mix(station.x,station.y,u);
    float live=textureLod(nerves,vec2(s,now),0.).r;
    float bone=ink.x*(1.-.87*subtraction);
    float nerve=ink.y*(.072+(3.69+4.37*subtraction)*live);
    dose=vec4(bone,0.,nerve,0.);
}
