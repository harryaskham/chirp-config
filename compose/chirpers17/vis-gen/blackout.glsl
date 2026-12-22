// A moving occlusion passes behind the facade. The cable jackets are wound
// with two contrary lays, so their highlights slide in opposite directions.
uniform vec4 fault[2];
vec3 blackout(vec3 c,int m,vec3 p,vec3 local,vec3 size,float id,float current,
              vec3 ice,vec3 fire,float rim,float fine,float exposed,float glint){
    vec4 strain=p.y<0.?fault[1]:fault[0];
    if(strain.w<=0.)return c;
    float fall=abs(p.y);
    float wave=length(vec2(p.z+8.,.71*fall))-.63*strain.x;
    float tongue=1./(1.+.91*wave*wave);
    float passing=clamp(tongue*strain.y,0.,1.);
    if(m==0){
        // Steel mullions cast a small blind across each bay. Fade gratings
        // out optically rather than letting fine lines alias at the far end.
        float coord=abs(local.x/size.x)>.964?local.z:local.x;
        vec2 q=vec2(coord*3.21,local.y*3.3);
        vec2 cell=fract(q);vec2 footprint=fwidth(q);
        vec2 line=1.-smoothstep(vec2(.013),vec2(.038)+footprint,abs(cell-.5));
        float mask=1.-smoothstep(.12,.63,max(footprint.x,footprint.y));
        float grill=mask*max(line.x,.67*line.y);
        float glow=step(.61,fract((id*.79+floor(q.x))*.752+floor(q.y)*.13));
        float blind=smoothstep(-.5,.5,wave-.12*floor(q.x));
        c*=1.-strain.w*(.29*grill+.63*passing);
        c+=strain.w*(ice*.027*grill*(.1+exposed)+fire*(.14+.49*strain.z)
              *glow*mask*(1.-grill)*passing*blind);
    }else if(m==7||m==8){
        vec3 core=mix(ice,vec3(.69,.33,.134),step(.5,fract(id*.71)));
        float helix=fract((local.z+size.z)*16.+.38*atan(local.x,local.y+.00001));
        float lay=m==7?.43+.57*smoothstep(.22,.87,helix):.61+.31*fine;
        vec3 jacket=core*(.081+.41*glint+.42*rim)*(.54+.46*exposed)*lay;
        c=jacket+fire*(.041+.48*current+.63*passing)*(m==7?.38:1.);
    }else if(m<5){
        float hot=peak(fract(3.9*local.y+.2*id)-.5,.07);
        c*=1.-strain.w*passing*(.24+.38*hot);
        c+=strain.w*(ice*.21*passing*rim+fire*hot*(.024+.13*strain.z)*glint);
    }
    return c;
}
