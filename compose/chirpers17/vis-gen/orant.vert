#version 330
in vec2 tex;
uniform sampler2D die;
uniform vec4 score[8];
uniform vec3 eye;
uniform mat3 basis,sun;
uniform float lens;
uniform bool depthOnly;
out vec3 wp;
out vec2 pos;
out float mould;
void main(){
    vec2 p=(tex-.5)*vec2(5.6,3.5);
    pos=tex;
    vec4 h=textureLod(die,tex,0.);
    vec4 clock=score[0],taper=score[5],bow=score[6];
    vec4 work=score[2];
    float x=mix(work.x,work.z,smoothstep(-.16,.16,p.x));
    float y=mix(work.y,work.w,smoothstep(-.16,.16,p.x));
    float press=mix(y,x,smoothstep(-.23,.23,p.y));
    mould=clock.w>.5?-.86:.124+.91*press+.081*bow.x;
    float r=length(p);
    float a=atan(p.y,p.x);
    float ripple=sin(28.*r-14.6*clock.x+2.*sin(3.*a))*.023*(score[3].x+taper.y+.47*bow.w);
    float struck=dot(score[1],vec4(cos(a-2.45),cos(a+2.45),cos(a-.69),cos(a+.69)));
    wp=vec3(p,h.x*mould+h.y+ripple+.037*struck*(1.-h.z)-.034*r*r);
    // Curled wings breathe apart over the sustained bow, then flare
    // independently with the wire/flame exchange on the reverse.
    float span=smoothstep(.44,1.57,abs(p.x))*(1.-h.z);
    float side=sign(p.x);
    float fingering=side<0.?score[4].x:score[4].y;
    float flare=span*(.26*bow.x+.15*taper.y+.21*fingering+.068*struck);
    wp.z+=flare+.03*span*sin(9.*r-6.*clock.x)*score[4].w;
    wp.y+=flare*.48;
    wp.x-=side*flare*.23;
    wp.xy+=p*.014*taper.x*exp(-r*r);
    wp.z+=.072*score[5].w*sin(11.*r-15.*clock.x);
    if(depthOnly){
        vec3 v=sun*wp;
        gl_Position=vec4(v.xy/vec2(2.68,2.22),-v.z/4.,1.);
    }else{
        vec3 v=basis*(wp-eye);
        gl_Position=vec4(v.xy*vec2(1.125,2.)*lens,-1.002*v.z-.072,-v.z);
    }
}
