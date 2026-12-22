#version 330
in vec3 point,normal,centre;
in vec2 tag;
#ifdef FILING
in vec3 bed;
in vec2 phase;
#endif
uniform vec3 eye;
uniform mat3 camera;
uniform float lens;
uniform vec4 beat,kit,peal,trade,audio,cue;
out vec3 p,n,q;
flat out int metal,group;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
void main(){
    p=point;n=normal;q=p;
    #ifdef FILING
    // Same bell profile, polar coordinate and displacement as the solid bronze.
    float level=1.-(bed.y-.57)/2.76;
    float outer=1.238+.852*pow(level,3.45);
    vec3 axis=vec3(cos(bed.x),0.,sin(bed.x));
    vec3 tangent=vec3(-axis.z,0.,axis.x);
    vec3 outward=normalize(axis+vec3(0.,1.065*pow(level,2.45),0.));
    vec3 up=cross(tangent,outward);
    mat3 frame=mat3(tangent,up,outward);
    vec3 size=vec3(1.,.66,.49);
    vec3 vertex=point*size;
    vec3 face=normal/size;
    vertex.xy=rot(phase.x)*vertex.xy;
    face.xy=rot(phase.x)*face.xy;
    n=normalize(frame*face);
    p=outer*axis+vec3(0.,bed.y,0.)+frame*vertex*bed.z+outward*(.0043+phase.y);
    q=vec3(phase.x,phase.y,bed.z);
    metal=0;group=1;
    #else
    metal=int(tag.x);group=int(tag.y);
    #endif
    int mode=int(cue.x);
    bool furnace=mode==1;
    bool city=mode==3;
    bool section=mode==4;
    float sway=beat.z*(furnace?.018:.067);
    if(group==1 || group==2){
        if(group==1){
            // The oval and trefoil modes have different speeds. The lower skirt moves furthest.
            float a=atan(p.z,p.x);
            float mode2=sin(beat.x*46.)*cos(2.*a+beat.y);
            float mode3=sin(beat.x*73.+1.)*cos(3.*a-beat.y);
            float flex=(.024*mode2+.013*mode3)*peal.x+.019*kit.x;
            p.xz*=1.+flex*max(.0,1.-p.y*.29);
            float yaw=.23*beat.y+.056*beat.z;
            p.xz=rot(yaw)*p.xz;n.xz=rot(yaw)*n.xz;
            #ifndef FILING
            if(section || mode==5){
                // Fracture the skirt into 22 radial sectors and 11 uneven horizontal courses.
                float sector=floor(atan(centre.x,centre.z)*3.501409);
                float course=floor(centre.y*2.67+.32*sin(sector*13.9));
                float seed=fract(sin(sector*284.618+course*71.8)*3127.13);
                float split=section?.38+.37*sin(cue.z*3.14)+.21*kit.x:.12+.38*peal.y;
                if(beat.x>=96.)split=.28+smoothstep(96.,98.,beat.x)*.75;
                if(beat.x>=99.)split=1.25+smoothstep(99.,99.75,beat.x)*1.68;
                split*=1.-smoothstep(3.1,4.3,centre.y);
                float shear=(seed-.5)*split;
                p.xz=rot(shear*.47)*p.xz*(1.+split*(.17+.47*seed));
                n.xz=rot(shear*.47)*n.xz;
                p.y+=split*(centre.y-2.)*.36+shear*.27;
            }
            #endif
            if(city){p*=3.8;p.y-=1.47;}
        }else{
            sway+=beat.w*.36+.11*(kit.z-kit.w);
            if(city){p*=.38;p.y+=2.12;}
        }
        p.y-=4.34;
        p.xy=rot(sway)*p.xy;
        n.xy=rot(sway)*n.xy;
        p.y+=4.34;
    }
    if(group==3 || group==4){
        float side=group==3?-1.:1.;
        float force=group==3?kit.z:kit.w;
        p.x+=side*(.91-1.04*force);
        p.y+=.047*kit.y;
        if(city||mode==5)p.y+=41.;
    }
    if(group==10){
        if(metal==12){
            float a=atan(p.x,p.z),h=6.11-p.y;
            float flow=beat.x*26.-h*2.+a*23.;
            p.xz*=1.+(.01*sin(flow)+.005*sin(flow*2.3)+.003*cos(flow*3.41))*smoothstep(.0,1.,h);
            p.xz*=1.-.052*kit.x*smoothstep(.0,4.,h);
        }
        if((mode!=1 && mode!=2 && mode!=4 && !(beat.x>=8. && beat.x<12.))||city)p.y+=30.;
    }
    if(group==11){
        p.xy=rot(beat.z*.22)*p.xy;
        p.xz=rot(.54*beat.x)*p.xz;
        p+=vec3(.0,city?.3:-1.64,.11);
        if(beat.x>=96.)p.y+=min(6.,(beat.x-96.)*1.14);
    }
    if(group==5||group==9||group==12||group==13){
        float angle=atan(p.z,p.x);
        float spin=.087*beat.y;
        if(city){
            p.y=3.39-p.y-.067*peal.y;
            n.y=-n.y;
            spin=.114*beat.y+cue.z*.2;
            if(group==13 && beat.x>=94.)p.y+=25.;
            if(group>=12)p.x+=.26*sin(.9*beat.x)*.76;
        }else{
            p.y=p.y*.61-5.48+smoothstep(4.33,5.,length(p.xz))*2.73;
            if(mode==5 && length(p.xz)>4.)p.y-=1.8;
            if(mode==5)p.y+=1.06;
        }
        p.xz=rot(spin)*p.xz;n.xz=rot(spin)*n.xz;
    }
    if(group==7||group==8){
        float angle=beat.y*(group==7?.38:-.63);
        p.xz=rot(angle)*p.xz;n.xz=rot(angle)*n.xz;
        p.y+=trade.x*.112;
        if(city)p.y+=28.;
    }
    #ifdef SHADOW
    gl_Position=vec4((p.xz+vec2(.603,.551)*p.y)/9.,-p.y/16.,1.);
    #else
    vec3 v=camera*(p-eye);
    gl_Position=vec4(v.x*lens*.5625,v.y*lens,-1.001*v.z-.08004,-v.z);
    #endif
}
