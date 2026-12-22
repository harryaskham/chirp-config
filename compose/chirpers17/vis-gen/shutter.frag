#version 330
// Variable shutter for the responsive print scenes. Do not hold a whole frame when
// the new shot differs sharply: integrate only the fast-changing parts of the frame.
in vec2 uv;
out vec4 color;
uniform sampler2D fresh, history;
uniform bool reset;
void main(){
    vec3 target=texture(fresh,uv).rgb;
    if(reset){color=vec4(target,0.);return;}
    vec4 old=texture(history,uv);
    vec3 diff=target-old.rgb;
    float movement=max(max(abs(diff.r),abs(diff.g)),abs(diff.b));
    float limit=mix(.34,.088,smoothstep(.51,1.91,old.a));
    float mixin=min(.86,limit/max(movement,.001));
    float energy=old.a*.913+movement*mixin;
    color=vec4(old.rgb+diff*mixin,energy);
}
