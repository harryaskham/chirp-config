#version 330
flat in vec4 hue;
in vec2 uv;
out vec4 result;
void main(){
    float a=hue.a>.5?.37+.41*abs(uv.y)+.53*pow(abs(uv.y),9.):max(0.,1.-dot(uv,uv));
    result=vec4(a*hue.rgb,0.);
}
