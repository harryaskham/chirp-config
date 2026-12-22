#version 330
in vec3 P,N;
in vec2 stock;
flat in vec4 heat;
out vec4 color;
uniform int kind;
uniform sampler2D steel;
uniform vec3 age;
uniform vec4 drive[3];
// Integrate the strip over a screen footprint on tight radii. Widen and
// lower the lobe together so a single hot sample cannot light a whole tip.
float lobe(float d,float w){float width=sqrt(w*w+min(.024,.061*pow(fwidth(d),2.)));float a=d/width;return (w/width)/(1.+a*a);}
vec3 blue=vec3(.099,.476,1.),amber=vec3(1.,.226,.041),white=vec3(.783,.909,1.);
void main(){
    vec3 v=normalize(vec3(.0,.0,2.33-.21*age.z)-P),n=normalize(N);
    if(dot(n,v)<0.)n=-n;
    float nv=max(.0,dot(n,v));
    vec3 r=reflect(-v,n);
    float f=pow(1.-nv,5.);
    float stripe=lobe(r.y-.54+.22*r.x,.043)+.24*lobe(r.y-.67+.22*r.x,.009);
    float floorLight=lobe(r.y+.61+.1*r.x,.058);
    float pole=lobe(r.x*heat.w+.49,.061);
    float rim=lobe(r.z+.21,.094);
    float flare=heat.x+.83*heat.y;
    vec3 strike=mix(amber,blue,step(.0,heat.w));
    vec3 c;
    if(kind==0){
        // A nanometre-scale film on nearly black fluid. The thin reflected
        // strips, not a diffuse fill, describe the tips of the spikes.
        float phase=(356.+52.*sin(34.*P.x+9.*P.y)+23.*heat.z)*sqrt(.48+.52*nv*nv);
        vec3 oxide=.55+.45*cos(12.56637*1.43*phase/vec3(650.,538.,439.));
        vec3 sky=white*stripe*1.52+blue*(.41*floorLight+.33*rim);
        float seam=lobe(r.y+.14*sin(11.*r.x)+.06,.019);
        sky+=strike*(.23+flare*2.5)*(pole+.36*seam);
        float glint=pow(max(.0,dot(r,normalize(vec3(.21,.32,.711)))),108.);
        c=vec3(.003,.008,.016)+(.32+.68*f+.16*oxide)*sky+white*(glint+.18*f)*(.44+heat.z);
        c+=vec3(.46,.77,1.)*heat.y*(.046*oxide+.47*rim+glint);
        c+=strike*heat.x*.14*pow(1.-nv,2.);
        // Blue-white heat at the liquid neck, never on a solitary stroke.
        float lock=smoothstep(.28,.83,min(drive[0].x,drive[1].x)*1.55+drive[2].x*1.26);
        c+=white*flare*lock*lobe(P.x,.014)*(.24+f*.51);
    }else{
        float wear=texture(steel,vec2(stock.x*2.1,stock.y*.026)).r;
        float pits=texture(steel,stock*vec2(1.1,2.)).r;
        float brush=.54+.49*wear+.16*pits;
        float thread=sin(1194.*stock.x)*max(.0,1.-fwidth(stock.x)*219.);
        float edge=lobe(stock.x-.036,.0018)+lobe(stock.x-.058,.0011)+lobe(stock.x-.451,.0016);
        vec3 bronze=vec3(1.,.392,.141),gun=vec3(.197,.246,.291);
        vec3 base=kind==2?bronze:kind==4?vec3(.78,.624,.442):gun;
        float cut=kind==1?.14*thread:0.;
        c=base*(.033+.18*max(.0,n.y)+.28*max(.0,-n.x*heat.w))*(.79+cut);
        c+=mix(white,base,.69)*brush*(stripe*.84+.46*rim+.16*floorLight+.23*f);
        c+=blue*(.32*floorLight+.041*f);
        if(kind==2)c+=bronze*(.04+.32*flare)*(.09+.91*max(.0,n.z));
        if(kind==1)c+=strike*edge*(.45+1.47*flare);
        c+=strike*(.054+flare)*(.16+pole+.79*stripe)*exp(-4.*abs(stock.x));
        c*=.91+.13*wear;
    }
    color=vec4(c,1.);
}
