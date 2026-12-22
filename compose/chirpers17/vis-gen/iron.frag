#version 330
in vec3 p,n,q;
uniform sampler2DShadow shadowMap;
uniform vec3 eye;
uniform vec4 beat,peal;
out vec4 color;
void main(){
    vec3 v=normalize(eye-p);
    vec3 N=normalize(n);
    if(dot(N,v)<0.)N=-N;
    vec3 r=reflect(-v,N);
    float key=pow(max(0.,dot(r,normalize(vec3(-.44,.91,.25)))),26.);
    float streak=.022/(.022+pow(abs(r.y+.32),2.));
    vec2 shadow=(p.xz+p.y*vec2(.603,.551))/18.+.5;
    float shade=texture(shadowMap,vec3(shadow,.5-p.y/32.-.0013));
    float grain=.52+.41*sin(q.x*17.);
    vec3 ash=vec3(.006,.019,.024)*(.35+grain);
    vec3 cold=vec3(.26,.78,.86)*(key+.063*streak)*(.14+.61*peal.z);
    vec3 fire=vec3(1.,.264,.022)*(.23*streak+.73*key)*(.34+.67*peal.y);
    vec3 light=beat.x<50.?cold:fire;
    color=vec4(ash+light*(.21+.79*shade)*(.27+.66*grain+16.*q.y),length(eye-p));
}
