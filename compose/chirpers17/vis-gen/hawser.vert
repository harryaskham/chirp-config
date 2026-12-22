#version 330
uniform vec4 clockwork[4];
uniform mat3 basis,sun;
uniform float lens;
uniform vec3 eye;
uniform bool depthOnly;
in vec3 at,normal,tag;
out vec3 P,N,local,lightSpace;
flat out vec3 id;
const float pi=3.14159265;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
void main(){
    vec4 clock=clockwork[0],feed=clockwork[1],strain=clockwork[2],tool=clockwork[3];
    float t=clock.x,m=clock.y,impact=clock.z,vib=clock.w;
    float gap=strain.x,exit=tool.w;
    vec3 p=at,n=normal;id=tag;local=at;
    int part=int(tag.y);
    if(part==1 || part==2){
        float side=part==1?-1.:1.;
        float answer=part==1?feed.x:feed.y;
        mat2 lean=rot(side*(.104+.11*gap-.041*answer)+.051*vib);
        p.xy=lean*p.xy+vec2(side*(2.41+.23*gap-.082*answer),.074*vib);
        n.xy=lean*n.xy;
    }else if(part==3 || part==4){
        float side=part==3?1.:-1.;
        float closing=part==3?feed.x:feed.y;
        float angle=side*(.061*t+.64*feed.w+.031*vib);
        float offset=1.51+.25*gap-.109*closing-.149*impact+.32*exit;
        p.xy=rot(angle)*p.xy+vec2(0.,side*offset);
        n.xy=rot(angle)*n.xy;
    }else if(part>=6){
        float side=part==6?-1.:1.;
        float x=abs(p.x);
        // No new free ends at the frame edge as the camera rolls.
        p.x+=side*4.1*smoothstep(3.37,4.85,x);
        float hold=1.-smoothstep(.0,2.44,x);
        float answer=part==6?feed.x:feed.y;
        // The skin winds with the feed, but the end of each free strand
        // opens along a different spiral. A short wave runs out to the posts.
        float matchEnds=m*gap;
        float turn=mix(feed.w,1.55,matchEnds);
        float torsion=turn*1.94+hold*(.58*feed.z+vib*.39)+gap*hold*3.74*side;
        // Keep the collar barbs out of the nip. In the hot half they
        // flatten as the rollers close, leaving the lay of the copper.
        if(tag.x==3.)p.yz*=1.-m*(1.-gap)*mix(.23,.81,smoothstep(-.56,.56,p.x));
        // A short feed stroke, a longer slip back into the nip. Opposed
        // cams compress the cable and flatten the barbs on the way out.
        float haul=m*(1.-gap);
        p.x+=haul*(.146*sin(4.38*feed.w-.91)+.038*vib);
        p.y*=1.-haul*(.32*impact+.16*strain.z)*hold;
        p.z*=1.+haul*.18*impact*hold;
        p.yz=rot(torsion)*p.yz;n.yz=rot(torsion)*n.yz;
        float fray=gap*pow(max(0.,1.-x/.99),2.);
        if(tag.z>0. && tag.x<1.5){
            float a=tag.z*31.17+2.4*x*side+.46*mix(t,5.31667,matchEnds);
            p.yz+=vec2(cos(a),sin(a))*fray*(.18+.31*tag.z);
            p.x+=fray*side*(tag.z-.44)*.43;
        }
        float k=sin(x*7.4-27.*t)*.11*vib+sin(4.*x)*answer*.14;
        float sag=mix(.038,.19,1.-m+matchEnds);
        float dip=hold*(.47*feed.z+.109*vib+k-sag-.12*strain.z);
        dip=mix(dip,-.19*hold,matchEnds);
        dip+=gap*hold*(-.45+.57*side+.19*sin(4.*x+3.*mix(t,5.31667,matchEnds)));
        p.x+=side*gap*(1.26+.37*max(exit,matchEnds))*hold;
        p.y+=dip*(1.-.76*m*(1.-matchEnds))+.19*side*(1.-m+matchEnds)*gap;
        p.z+=.36+.113*hold*vib+.15*gap*side;
    }
    P=p;N=n;
    lightSpace=(sun*p)*vec3(.215,.215,-.131);
    vec3 v=basis*(p-eye);
    gl_Position=depthOnly?vec4(lightSpace,1.):vec4(lens*.5625*v.x,lens*v.y,-1.001*v.z-.08004,-v.z);
}
