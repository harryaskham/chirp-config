#version 330
in vec3 p,n,local;
flat in int surface,actor;
uniform vec3 eye;
uniform vec4 clock,kit,band,sign,spoor;
uniform float mirror,broken;
uniform sampler2D scaleMap;
uniform sampler2DShadow depthMap;
float occlusion(vec3 p){
    vec2 uv=vec2(p.x+.6*p.y+1.,p.z+.8*p.y+1.)/13.+.5;
    float lit=0.;
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
        lit+=texture(depthMap,vec3(uv+vec2(i,j)/1536.,(.5-p.y/10.)-.0026));
    return lit/9.;
}
out vec4 color;
const vec3 bone=vec3(.93,.831,.64),red=vec3(1.,.024,.006),ice=vec3(.41,.7,1.);
float sq(float v){return v*v;}
float film(vec2 q){return texture(scaleMap,q).x;}
void main(){
    vec3 view=vec3(eye.x,eye.y*mirror,eye.z)-p;
    float depth=length(view);
    vec3 v=normalize(view);
    vec3 N=normalize(n);
    if(dot(N,v)<0.)N=-N;
    vec2 st=vec2(local.x-local.z*.73,local.y+.29*local.z);
    float pore=film(st*.084);
    float dirt=film(st*.012)+.35*pore;
    float abrasion=film(st*vec2(.036,.32))-.5;
    N=normalize(N+vec3(.057*abrasion,.046*(pore-.5),.067*(dirt-.65)));
    vec3 R=reflect(-v,N);
    vec3 L=normalize(vec3(-3.,5.,-4.));
    float facing=max(0.,dot(N,L));
    float edge=pow(1.-abs(dot(v,N)),3.);
    float top=max(0.,N.y);
    float back=pow(max(.0,dot(N,normalize(vec3(.74,.54,.67)))),2.);
    float spec=pow(max(0.,dot(R,L)),36.);
    float slit=exp(-sq((R.y-.31*R.z-.41)*16.));
    float torch=exp(-sq((R.x+.66-.08*kit.x)*11.));
    float teeth=.36+.65*smoothstep(.19,.52,cos(2.4*p.x-4.32*clock.y));
    vec3 albedo=vec3(.052,.059,.065);
    if(surface==1)albedo=actor==0?bone:(actor==1?vec3(.22,.263,.29):vec3(.56,.032,.013));
    if(surface==2)albedo=vec3(.42,.22,.082);
    if(surface==5)albedo=vec3(.012,.012,.017);
    if(surface==7)albedo=vec3(.57,.51,.45);
    float wear=clamp(.2+.83*dirt+.52*abrasion,.18,1.2);
    float sh=clamp((p.y-.032)*1.36,.07,1.);
    vec3 lit=albedo*wear*(.065+top*.27+bone*1.11*facing+ice*back*(.23+.32*kit.x));
    lit+=albedo*red*max(0.,dot(N,normalize(vec3(-.2,-1.,.42))))*(.44+clock.w*.65);
    lit+=(surface==5?.19:.55)*(bone*(.8*slit+spec*2.)+red*torch*1.23+ice*edge*.65)*wear;
    float shade=occlusion(p);
    // A turned reflection no longer belongs in the dry animal's light map.
    if(actor==0 && mirror<0.)shade=mix(shade,.82,broken);
    lit*=mix(.46,teeth,.78)*sh*(.31+.81*shade);
    lit+=.19*ice*pow(edge,.83)*sh;
    if(surface==3)lit=red*(1.15+kit.z*2.9+sign.y*1.8);
    if(surface==4)lit=vec3(1.,.46,.11)*(5.+7.*kit.w);
    // The water carries a colder, dimmer image.
    float smoke=1.-exp(-.008*depth*depth);
    lit=mix(lit,vec3(.136,.079,.068),smoke*.49);
    if(mirror<0.)lit*=vec3(.36,.41,.48);
    // The high string picks teeth along the spine of the reflection.
    // The low string pulls a slit through the shoulder of the real animal.
    if(actor==0 && (spoor.x>0. || spoor.z>0. || spoor.w>0.)){
        float pick=spoor.x;
        float key=spoor.y;
        float scent=spoor.z;
        float draw=spoor.w;
        if(mirror<0.){
            float caustic=exp(-sq((p.y-1.12-key*.81)*13.));
            float glint=.14+.86*edge;
            lit+=ice*glint*(1.77*pick*caustic+.19*scent+.15*broken);
            lit+=ice*broken*pow(max(0.,-N.z),4.)*.05;
            if(surface==3 || surface==4)
                lit=mix(lit,ice*(1.34+pick),clamp(.84*pick+.8*scent,0.,1.));
        }else{
            float cut=p.x+.35*p.y-1.83+draw*2.7;
            float rim=exp(-sq(cut*17.));
            lit+=bone*(.29+edge)*scent*rim*(.42+.55*dirt);
        }
    }
    color=vec4(lit,mirror<0.?depth+80.:depth);
}
