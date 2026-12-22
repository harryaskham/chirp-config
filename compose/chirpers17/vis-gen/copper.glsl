#define CLERESTORY
uniform vec4 contacts[6]; // head Y, head heat, anvil Y, anvil heat
float curve(float d, float falloff){return 1./(1.+falloff*d*d);}
vec3 pressLight(vec3 c,int m,vec3 P,vec3 n,vec3 v,vec3 r,vec3 local,vec3 scale,vec3 tag,float light,float grain){
    float heat=tag.y;
    vec3 coal=vec3(.027,.006,.003), copper=vec3(1.,.239,.041);
    vec3 glaze=vec3(.203,.777,.84), core=vec3(1.,.871,.589);
    if(m==7){
        // Directional lapping. A second, much wider lobe shines through the tarnish.
        vec3 t=normalize(cross(n,abs(n.z)<.91?vec3(0.,0.,1.):vec3(0.,1.,0.)));
        vec3 b=cross(n,t);
        vec3 h=normalize(v+normalize(vec3(.39,.72,.47)));
        vec2 scratch=vec2(dot(h,t),dot(h,b))/vec2(.347,.063);
        float ndh=max(.0,dot(h,n));
        float aniso=1./pow(dot(scratch,scratch)+ndh*ndh+.015,2.);
        float rim=pow(1.-clamp(dot(n,v),0.,1.),4.);
        float ring=220.*(local.y+.21*local.z+.061*local.x);
        float lathe=.5+.5*cos(ring)*(1.-smoothstep(1.,3.,fwidth(ring)));
        float wear=smoothstep(.72,.97,max(abs(local.x/scale.x),abs(local.y/scale.y)));
        float patch=clamp(.39*grain+.25*lathe+.41*wear,0.,1.);
        c=coal*(.28+.72*patch)+glaze*(.008+.27*rim+.21*curve(r.x+.44,376.));
        c+=mix(copper,core,patch*.56)*(.013+.79*aniso+.33*curve(r.y-.21,477.))*(.37+.69*light);
        float edge=curve(max(abs(local.z/scale.z),abs(local.x/scale.x))-.847,419.);
        c+=copper*edge*.069*(.4+.61*lathe);
        c+=copper*heat*(.092+rim*.36+.21*wear);
    }else if(m==8){
        float load=min(1.,heat);
        vec3 glow=mix(copper,core,load*load);
        c=mix(coal,glaze,.071)+glow*heat*(.63+load*1.97)*(.74+.43*grain);
    }
    // Evaluate the two nearest moving light sources in the local bay, even
    // on the existing travellers and architecture, without lifting the whole frame.
    int j=int(clamp(floor((3.88-P.z)/2.66+.5),0.,5.));
    vec4 pair=contacts[j];
    float z=3.88-2.66*float(j);
    vec3 a=vec3(clamp(P.x,-.73,.73),pair.x-.29,z)-P;
    vec3 d=vec3(P.x<0.?-1.58:1.58,pair.z+.29,z)-P;
    float hi=1./(.091+dot(a,a)),lo=1./(.098+dot(d,d));
    vec3 ta=a*sqrt(hi),td=d*sqrt(lo);
    float flame=(.031+.113*max(.0,dot(n,ta))+.66*pow(max(.0,dot(r,ta)),12.))*pair.y*hi;
    float ember=(.021+.226*max(.0,dot(n,td))+.47*pow(max(.0,dot(r,td)),7.))*pair.w*lo;
    return c+core*flame+mix(glaze,copper,.23)*ember;
}
