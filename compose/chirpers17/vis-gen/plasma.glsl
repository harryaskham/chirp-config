#define PLASMA
uniform vec2 charge[6];
// The same current lighting the filament must reach the bridge, the men in
// their coats and the china on the opposite rail. Keep the sources local.
vec3 arcLight(vec3 old,int kind,vec3 p,vec3 n,vec3 v,vec3 r,vec3 stock,vec3 mark,float fine,float sunlit){
    vec3 upper=vec3(.192,.53,1.),lower=vec3(1.,.197,.018),white=vec3(.91,1.,1.);
    vec3 bank=mark.z>0.?upper:lower;
    float power=mark.y;
    if(kind==10)return mix(bank,white,.51*smoothstep(.39,.99,power))*(.19+power*7.1);
    float edge=pow(max(.0,1.-abs(dot(n,v))),3.);
    vec3 pool=vec3(0.);
    for(int j=0;j<6;j++){
        vec3 src=vec3((float(j)-2.5)*.934,clamp(p.y,.96,3.62),-2.);
        vec3 to=src-p;
        float d2=dot(to,to);
        vec3 light=to*inversesqrt(max(.00001,d2));
        float l=.031+.46*max(0.,dot(n,light))+.21*edge+.94*pow(max(0.,dot(r,light)),12.);
        vec2 a=charge[j];
        pool+=l*(a.x*upper+a.y*lower)*(.86+.61*fine)/(.23+d2);
    }
    vec3 c=old*.24;
    if(kind==5)return .21*old+.22*edge*pool;
    if(kind>=7){
        float grazing=pow(max(.0,dot(r,normalize(vec3(-.37,.82,.11)))),18.);
        float line=1./(1.+271.*pow(abs(r.y)-.493,2.));
        vec3 nickel=vec3(.34,.37,.43),china=vec3(.84,.79,.66);
        vec3 metal=kind==7?china:nickel;
        c=metal*(.021+.12*sunlit+.4*grazing+.14*edge+.087*line)*(.67+.41*fine);
        c+=bank*(.03+.27*power)*(edge+line);
        if(kind==9)c+=mix(bank,white,power)*(.034+1.6*power);
    }
    return c+pool*(kind==7?.77:.46);
}
