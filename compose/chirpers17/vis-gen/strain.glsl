// A thin oil film on the thrust plate. Its fringes travel in the coordinates
// of the turning steel. The slit and the grazing reflection stay in the room.
uniform vec4 strain[3];
vec3 temper(vec3 lit,vec3 p,vec3 at,vec3 n,vec3 v,float rough,float wear,int m) {
    float pressure=strain[0].x+strain[1].x+strain[2].x;
    if(pressure<=.00001 || m==3 || m==4)return lit;
    float angle=atan(at.y,at.x+.00001);
    float radius=length(at.xy);
    float face=abs(dot(n,v));
    float falloff=1.-smoothstep(2.6,6.9,length(p.xy));
    float ridge=cos(12.*angle+radius*.48);
    float load=0.;vec3 edgeLight=vec3(0.);
    for(int i=0;i<3;i++){
        vec4 a=strain[i];
        float phase=angle-a.y;
        float dip=cos(phase);
        float lobe=pow(max(0.,dip),5.)+.42*pow(max(0.,-dip),9.);
        float distance=radius-.29-.36*cos(phase*2.)-.27*a.z;
        float wave=distance-a.w;
        float cap=1./(1.+wave*wave*19.);
        float bands=cos(23.*wave+1.71*ridge+.38*rough);
        float ring=pow(.5+.5*bands,6.)*cap;
        load+=a.x*(.39*cap+.66*lobe+.24*ring);
        vec3 dye=i==0?vec3(1.,.46,.071):i==1?vec3(.18,.54,.94):vec3(.69,.93,1.);
        edgeLight+=dye*a.x*(ring*(.32+.41*lobe)+.075*lobe);
    }
    // Analytic RGB optical paths: grazing steel takes blue before amber.
    float thickness=.27+.12*load+.017*ridge+.021*rough+.017*sin(5.*radius+4.*angle);
    float optical=4.*3.141593*1.46*thickness*sqrt(.531+.469*face*face);
    vec3 interference=.5+.5*cos(optical/vec3(.655,.538,.449)+.69*wear);
    float facet=clamp(.39+wear*.42+.53*(1.-face),0.,1.);
    lit*=1.+clamp(load,0.,1.)*falloff*(interference-.56)*.62;
    return lit+falloff*facet*(.97*edgeLight+.173*interference*load);
}
