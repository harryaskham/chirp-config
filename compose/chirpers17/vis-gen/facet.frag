#version 330
#include night
uniform vec3 eye;
uniform mat3 camera;
uniform float lens;
uniform vec4 seq[5];
uniform sampler2D house;
in vec3 P;
in vec2 st;
in float bevel;
flat in vec3 N,edge;
flat in vec4 data;
flat in int face;
out vec4 color;
vec2 screen(vec3 p){vec3 d=camera*(p-eye);return .5+.5*lens*vec2(.5625,1.)*d.xy/max(.12,-d.z);}
vec3 rig(vec3 r){
    float phase=atan(r.x,r.z);
    float f=seq[2].z*1.35;
    float arc=ray(r.y-.41-.14*sin(phase*3.+f),.042);
    float lo=ray(r.y+.16,.035)+.3*ray(r.y+.23,.013);
    float truss=smoothstep(.57,.83,cos(phase*16.+f));
    float pin=ray(r.x+.39,.092)*ray(r.y-.63,.096);
    vec3 key=mix(ink(),vec3(.028,.31,.81),.51+.44*sin(phase-f));
    vec3 silver=mix(fill(),milk,.75);
    vec3 sky=key*(.029+.48*lo+.17*truss*ray(r.y,.36));
    sky+=silver*(arc*(.21+2.8*truss)+pin*(3.07+1.6*seq[3].y));
    sky+=vec3(.17,.78,1.)*ray(r.y+.61,.014)*(.26+club.x);
    sky+=vec3(1.,.13,.021)*ray(r.x-.71,.034)*(.27+seq[4].w);
    return sky;
}
vec3 readGlass(vec2 tc,vec2 offset,float rough){
    vec2 middle=tc+offset;
    vec2 spread=offset*.057;
    return vec3(textureLod(house,middle+spread,rough).r,textureLod(house,middle,rough).g,textureLod(house,middle-spread,rough).b);
}
void main(){
    vec3 grad=normalize(cross(dFdx(P),dFdy(P)));
    vec3 L=normalize(eye-P);
    vec3 n=(face==1||face==2)?grad:N;
    if(dot(n,L)<0.)n=-n;
    vec3 reflected=reflect(-L,n);
    float cosI=abs(dot(n,L));
    float f=.048+.952*pow(max(0.,1.-cosI),5.);
    float glass=data.x,fracture=data.y,blow=data.z,seed=data.w;
    vec2 tc=gl_FragCoord.xy/vec2(textureSize(house,0));
    vec4 dry=textureLod(house,tc,0.);
    float grain=noise(st*vec2(59.,261.));
    float rough=.035+.175*grain;
    // Ray through the front and back surfaces of lead glass. Extend it
    // to the parallel back face before projecting back onto the clean plate.
    vec3 rayIn=refract(-L,n,1./1.67);
    vec3 exitPoint=P+(.022+.016*seed)*rayIn/max(.23,-dot(n,rayIn));
    vec2 shift=screen(exitPoint)-tc;
    vec3 through=readGlass(tc,shift*(2.8+1.9*blow),rough);
    // Unfold the reflected path about the floor. The reflected company was
    // posed a measure early, not a vertical flip of the living one.
    vec3 unfold=reflected*vec3(1.,-1.,1.);
    vec3 virtualHit=P+unfold*clamp(-P.z/min(-.01,unfold.z),.0,4.6);
    vec2 sampleAt=screen(virtualHit);
    float safe=1.-smoothstep(.41,.50,max(abs(sampleAt.x-.5),abs(sampleAt.y-.5)));
    vec3 phantom=readGlass(tc,clamp(sampleAt-tc,vec2(-.37),vec2(.37)),rough+.21);
    vec3 sky=rig(reflected);

    float etch=ray(length(st)-1.83,.009)+ray(length(st)-1.86,.003);
    float cut=ray(fract(atan(st.y,st.x)*7.958)-.5,.046)*ray(length(st)-1.71,.104);
    float rim=ray(bevel-.86,.021)+.64*ray(bevel-.81,.009);
    vec3 edgeTint=mix(vec3(.071,.79,.98),vec3(1.,.17,.021),smoothstep(-.23,.29,edge.z));
    vec3 draw=mix(dry.rgb,phantom,safe*.88);
    vec3 floorInk=draw*(.81+.15*grain)+sky*(.046+.42*f);
    floorInk+=edgeTint*(.14*etch+.42*cut+.061*rim)*fracture;
    float punch=seq[0].z+seq[0].w;
    float traverse=ray(length(st)-.19-2.54*seq[0].y,.103);
    floorInk+=milk*(.034*fracture+.32*traverse)*punch*(.4+.6*grain);
    vec3 tin=mix(vec3(.86,.92,.99),edgeTint,.23);
    vec3 ball=mix(through*(.57+.19*seed),sky*tin,.24+.54*f)+.21*sky;
    ball+=phantom*safe*(.108+.086*seq[3].x);
    // Keep the performer's dark centre legible through the rotating shell.
    ball=mix(ball,mix(through,dry.rgb,.68)*1.07+sky*.056,.94*smoothstep(.78,.99,dry.a));
    // Each facet glints in the light of one of two moving shutters.
    float arc=atan(N.x,N.z);
    float ribbon=ray(N.y-.14-.59*cos(arc*2.+seq[2].z*2.6),.061);
    float follow=ray(N.y+.49+seq[2].w*.31,.041);
    float iris=smoothstep(.22,.93,seed)*ribbon+follow*.51;
    vec3 gold=vec3(1.,.58,.19);
    ball+=mix(edgeTint,gold,seed)*iris*(.39+seq[3].y+1.31*blow);
    ball+=edgeTint*rim*(.115+.38*blow)*(.46+grain);
    ball+=gold*(.092+.5*blow)*pow(f,1.2);
    ball+=vec3(.079,.39,.71)*(.51+.49*seed)*ray(cosI-.24,.12);
    // Four mirrored scratch tracks in the silvering. Let each high Beam
    // note pick out one fresh latitude. Only the curved surface carries it.
    float engraved=0.;
    for(int j=0;j<4;j++){
        float groove=abs(length(st)-(.63+.51*float(j)));
        float head=ray(4.*seq[3].x-(.48+float(j)),.41)*seq[4].w;
        float markings=smoothstep(.04,.83,cos(32.*atan(st.y,st.x)+.71*float(j)));
        float line=ray(groove,.006)+.59*ray(groove-.033,.004)*markings;
        engraved+=line*(.081+5.34*head);
    }
    ball+=mix(gold,vec3(.171,.73,1.),step(.5,seed))*engraved;
    ball+=edgeTint*.15*blow*ray(edge.y-.36,.11);
    vec3 c=mix(floorInk,ball,glass);
    if(face==1)c=sky*.91+milk*(.086+.32*blow+.21*punch)*(.58+.42*grain)+edgeTint*(.043+.19*fracture);
    if(face==2)c=.008+edgeTint*(.073+.12*f+.044*grain);
    c*=.943+.079*grain;
    if(glass<.01)c=mix(dry.rgb,c,.19+.81*fracture);
    // Past RETURN - STEP, the cold silver surrounds the reflection only.
    if(seq[0].x>529. && P.y<0.){
        c*=vec3(.56,.817,1.)*.52;
        c+=vec3(.068,.241,.49)*ray(cosI-.23,.061);
        c=mix(c,2.01*dry.rgb,smoothstep(.39,.475,dry.a)*(1.-smoothstep(.5,.59,dry.a))*.79);
    }
    color=vec4(c,1.);
}
