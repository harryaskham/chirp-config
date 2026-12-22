#version 330
#include night
in vec3 p,n,q;
flat in int metal,actor,bone;
flat in mat3 basis;
uniform vec3 eye;
uniform bool separate;
out vec4 color;
vec3 panels(vec3 r,vec3 left,vec3 right){
    // Panoramic studio reflection: strip boxes, a truss, the mercury horizon and hard kickers.
    float a=atan(r.z,r.x);
    float drive=score.y*.29;
    float window=.09+.91*smoothstep(.42,.71,cos(11.*a+drive));
    float truss=ray(r.y-.31,.134)*window;
    float slot=ray(r.x-.56,.073)*smoothstep(-.49,.06,r.z);
    float back=ray(r.x+.63,.094)*smoothstep(.04,.39,r.y);
    float glint=ray(r.y+.195+.061*cos(7.*a+drive),.021);
    float bar=ray(r.z+.39,.046)*smoothstep(.0,.56,r.y);
    return (truss*1.8+slot*3.73+glint*.59)*left+right*(back*4.7+bar*4.61+ray(r.y+.19,.32)*.154)+milk*(glint*2.4+window*ray(r.y-.631,.021)*6.48+ray(r.z-.819,.014)*1.3);
}
void main(){
    bool reflection=metal>=32;
    int surface=metal%32;
    if(separate && actor==0 && !reflection && bone==2 && surface==1)discard;
    vec3 e=eye;
    if(reflection)e.y*=-1.;
    vec3 v=normalize(e-p);
    vec3 N=normalize(n);
    vec3 key=ink(),edge=fill();
    float seam=0.;
    float crystal=.0;
    if(bone==2 && surface==1){
        // Each silver tile reflects its own part of the house. Leave a hairline of black grout.
        vec2 a=vec2(atan(q.x,q.z),asin(clamp(normalize(q).y,-1.,1.)));
        vec2 index=a*vec2(9.,9.)/1.571;
        vec2 snap=(floor(index)+.5)*1.571/9.;
        vec3 tile=vec3(sin(snap.x)*cos(snap.y),sin(snap.y),cos(snap.x)*cos(snap.y));
        vec2 f=abs(fract(index)-.5);
        seam=smoothstep(.405,.493,max(f.x,f.y));
        N=normalize(basis*tile);
        crystal=1.;
    }
    if(dot(N,v)<0.)N=-N;
    float rim=pow(clamp(1.-dot(v,N),0.,1.),2.4);
    vec3 R=reflect(-v,N);
    vec3 sky=panels(R,key,edge);
    float shine=surface==1?1.:(surface==8?.059:(surface==4?.19:.28));
    float pale=float(surface==3||surface==6);
    if(surface==0 && (actor==2||actor==5))pale=.37;
    float side=max(.0,dot(N,normalize(vec3(-.76,.55,.291))));
    float upper=max(.0,dot(N,normalize(vec3(.82,.58,-.88))));
    vec3 silk=mix(vec3(.023,.018,.03),vec3(.56,.51,.48),pale);
    vec3 c=silk*(.27+key*(side*.94+.26)+edge*upper*.91);
    if(surface==7){
        vec2 st=vec2(atan(q.x,q.z)*5.,q.y*129.);
        vec2 id=floor(st);
        float flicker=noise(id+.5);
        float bead=length(fract(st)-.5);
        c+=mix(edge,milk,flicker)*ray(dot(R,vec3(.71,.41,.53))-.73+.21*flicker,.021)*ray(bead,.276)*2.33;
    }
    if(surface==4)c=vec3(.001,.003,.008);
    c+=sky*(shine*.52+rim*.263)*(.89+.23*club.z);
    c+=key*side*.114+edge*rim*(.37+.68*club.y);
    if(surface==2)c=(bone==2?milk:mix(key,edge,.37))*(1.47+1.45*kit.y+.84*club.y);
    if(surface==6)c+=edge*(.72+kit.z*.4);
    if(surface==5)c*=.217;
    if(crystal>.5)c=(c+sky*.39+edge*.061)*(1.-.92*seam);
    if(surface>=9){
        float polish=.92+.08*noise(q.xy*vec2(7.,43.));
        float facet=max(abs(q.x),abs(q.y));
        vec3 field=(sky*.87+edge*.094+key*(.047+.09*side))*polish;
        field+=milk*.23*ray(facet-.796,.021);
        if(surface==10)field=(.24+sky*1.35)*mix(edge,milk,.58);
        if(surface==11)field=key*.044+vec3(.003);
        if(surface==12)field=(edge*.09+sky*.14)*(.48+.52*polish);
        c=field;
        if(score.x>=48. && score.x<56.)c*=2.8;
    }
    if(actor>0)c*=.59/(1.+.092*float(actor));
    if(reflection){
        vec3 floorHit=mix(e,p,-e.y/(p.y-e.y));
        vec2 seam=abs(fract(floorHit.xz*1.25)-.5);
        float grout=smoothstep(.452,.496,max(seam.x,seam.y));
        float dark=cue.x==3.?1.:.39;
        if(score.x>=48.&&score.x<56.)dark=1.;
        c=mix(c,edge*dot(c,vec3(.29,.56,.15)),.37)*dark*(1.-grout*.61);
        c+=key*.013;
    }else if(cue.x==3.){
        c*=.39;
        if(score.x>=48.&&score.x<56.)c*=surface==2?.28:.167;
    }
    if(score.x>=110. && reflection)c*=1.-smoothstep(110.,110.44,score.x);
    color=vec4(c,reflection?.49:1.);
}
