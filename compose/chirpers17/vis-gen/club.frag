#version 330
#include night
in vec2 uv;
uniform vec3 eye;
uniform float lens;
uniform mat3 camera;
uniform vec4 feet;
uniform int count;
#ifdef MIRRORS
uniform vec4 field[5];
uniform bool dim;
#endif
out vec4 color;
float tooth(vec2 p){
    float a=atan(p.y,p.x), d=length(p);
    float notch=smoothstep(.27,.32,abs(p.x))*(1.-smoothstep(.041,.051,abs(p.y)));
    return max(0.,ray(d-.33,.008)*(1.-notch)+ray(d-.097,.019)+.22*ray(d-.29,.017)*step(.63,cos(a*20.)));
}
vec3 floorplate(vec2 p,vec3 r,float dist,vec3 A,vec3 B){
    vec2 t=p*1.25;
    vec2 cell=floor(t),f=fract(t)-.5;
    float grain=noise(cell+32.5);
    float beat=score.x*4.;
    float lit=fract(beat*.25-.099*length(cell)+.23*grain);
    float trace=ray(lit-.21,.072);
    float distTile=length(f);
    vec2 d=abs(f);
    float line=ray(.5-max(d.x,d.y),.007+.0007*dist);
    float glint=ray(.5-max(d.x,d.y),.027)*(.07+.91*trace);
    float feetDist=min(length(p-feet.xy),length(p-feet.zw));
    for(int j=1;j<count;j++)feetDist=min(feetDist,length(p-stage(j).xz));
    float ring=ray(feetDist-.077-.7*(1.-kit.x),.023+.006*dist)*kit.x;
    vec3 tint=mix(A,B,step(.66,grain));
    float pattern=step(.64,grain+.117*club.w);
    float plate=tooth(f)*pattern;
    float hit=.17+trace*.69+.43*club.x;
    float halo=ray(1.-abs(dot(normalize(vec2(p.x,p.y+1.e-4)),normalize(vec2(.92,.61)))),.029);
    vec3 c=tint*(.006+.056*trace+.038*glint+.064*halo)+B*(.015+.012*grain);
    c+=tint*pattern*ray(distTile,.205)*trace*.38;
    c+=mix(tint,milk,.09)*(line*(.117+trace*.55+club.w*.18)+plate*hit*(.33+solo.y*.45));
    c+=B*ring*1.13;
    c+=A*ray(feetDist,.52)*.185*(.41+kit.x);
    c*=.39+.61*smoothstep(.0,.215,feetDist);
    float top=cue.y==4.?1.:.27;
    float wheel=length(p);
    float theta=atan(p.y,p.x)+score.y*.13;
    c+=B*(ray(wheel-1.09,.01)+ray(wheel-2.63,.019)*step(.35,cos(theta*21.)))*top;
    c+=A*ray(wheel-2.51,.031)*(.53+solo.x)*top;
    if(cue.x==3.)c*=.21;
    return c;
}
void main(){
    vec2 xy=uv*2.-1.;
    vec3 r=normalize(transpose(camera)*vec3(xy.x*1.777778,xy.y,-lens));
    float t=score.y*.36,beat=score.x*4.;
    vec3 A=ink(),B=fill();
    vec3 C=mix(A,B,.31);
    float dist=eye.y/max(-r.y,1.e-4);
    vec3 ground=eye+dist*r;
    vec3 c=vec3(0.);
    bool under=r.y<0.&&length(ground.xz)<8.;
    vec3 origin=eye;
    if(under){r.y*=-1.;origin.y*=-1.;}
    // A cylindrical house, photographed twice about the plane of the dance floor.
    float a=dot(r.xz,r.xz)+.00001;
    float b=dot(origin.xz,r.xz);
    float depth=(-b+sqrt(b*b+a*(64.-dot(origin.xz,origin.xz))))/a;
    vec3 p=origin+depth*r;
    float arc=atan(p.x,p.z);
    vec2 f=vec2(arc*18./pi,p.y*1.5);
    float amp=noise(floor(f)+.5);
    float blades=abs(fract(f.x)-.5);
    float lights=smoothstep(.39,.41,blades);
    float dotBar=abs(fract(25.*p.y)-.5);
    float window=smoothstep(-.01,.63,p.y)*(1.-smoothstep(3.1,3.27,p.y));
    float stripe=ray(p.y-2.16,.017)+.51*ray(p.y-2.3,.03);
    float mask=step(.0,cos(arc*7.+t));
    float fire=pow(max(0.,cos(arc*9.+t+sin(p.y*.84))),6.);
    float bars=step(.1,fract(p.y*2.4))*(1.-smoothstep(.4,.7,dotBar));
    c=A*(.076+.53*fire+.059*amp)*window;
    c+=mix(B,A,mask)*(lights*(.35+club.w)*(.43+amp)*bars*window+stripe*(.166+.92*fire));
    c+=B*ray(p.y-.31,.05)*(.17+.31*kit.y);
    c+=C*.043*ray(p.y-1.51,3.);
    // Limelight: two banks of motorised cutters at different focus distances.
    vec3 shaft=vec3(0.);
    for(int j=0;j<5;j++){
        float side=float(j-2);
        float ph=t+side*1.45;
        float u=side*2.21+.94*sin(ph);
        vec3 o=vec3(u,3.61+.76*cos(side),-3.71-.36*cos(ph));
        vec3 axis=normalize(vec3(-.44*u+.96*sin(ph)+.19*score.z,-3.54,3.8+.99*cos(ph)));
        vec3 cp=cross(axis,r);
        vec3 diff=o-origin;
        float inv=1./(.00003+dot(cp,cp));
        float sep=dot(diff,cp);
        float along=dot(diff,cross(r,cp))*inv;
        float lit=smoothstep(-.32,.39,-along)*(1.-smoothstep(4.2,7.,-along));
        float width=.038+.033*abs(along);
        float smoke=.84+.15*sin(20.*p.x+p.y+ph);
        shaft+=mix(A,B,float(j%2))*(.24+.61*club.w+.37*solo.x+.36*band.w)*lit*smoke/(1.+sep*sep*inv/(width*width));
    }
    // Rim and back wall fade into one another behind the performer.
    float halo=ray(p.x,2.31)*ray(p.y-1.71,1.53);
    c+=A*(.16+kit.x*.21)*(1.-smoothstep(.02,.57,r.y))+B*halo*(.63+club.y*.81);
    c*=.65;
    if(score.x>11.9 && p.y<3.){
        // A second row, tall and short, appears only where the light goes through the bleachers.
        vec2 pos=vec2(arc*26./pi,p.y);
        float lane=floor(pos.x);
        float h=noise(vec2(lane+.5,13.5));
        float twos=mod(lane,2.);
        vec2 seat=vec2(fract(pos.x)-.5,pos.y-.51-.254*h-.147*twos);
        seat.x+=.084*seat.y*sin(6.283*h+score.y*.57);
        float head=length((seat-vec2(0.,.61))*vec2(1.,.88))-.133;
        float coat=max(abs(seat.x)-(.19-.108*seat.y),seat.y-.479);
        float hole=1.-smoothstep(-.018,.014,min(head,coat));
        float presence=smoothstep(12.,16.,score.x)*mix(.31,.99,smoothstep(46.,64.,score.x));
        if(cue.x==3.)presence=1.;
        c*=1.-presence*hole;
        c+=ray(head,.009)*presence*B*(.17+.38*kit.w);
        c+=ray(seat.y-.62,.004)*step(abs(seat.x),.08)*B*presence*(.14+.58*club.z);
    }
    c+=shaft;
    if(under){
        c*=.14+.23*pow(max(0.,1.-r.y),4.);
        c+=floorplate(ground.xz,r,dist,A,B);
    }
    // Blackout. Only the footlights and their doubles still have power.
    if(cue.x==3.){
        float z=under?ground.z:p.z;
        float foot=under?ray(z-.1,.033)*.13:ray(p.y-.084,.029)*.41;
        c=c*(under?.304:.068)+B*foot*(.49+solo.y)+A*.008;
    }
    #ifdef MIRRORS
    if(dim){
        float hit=field[3].z+field[3].w+field[4].x;
        if(cue.y==4.)c*=.32;
        else if(cue.x==5.){
            // The walls go dark as the first ten floor circuits fail.
            float moving=field[2].z;
            float rimLight=ray(abs(p.x)-4.89,.21)*ray(p.y-1.36,2.41);
            float banding=ray(p.y-2.41+.71*cos(arc*4.+moving),.021);
            vec3 wall=c*vec3(.034,.019,.029)*(.24+.59*field[2].w+.59*hit);
            wall+=vec3(.053,.31,.63)*(rimLight*(.22+hit)+banding*(.11+field[3].y*.33));
            wall+=vec3(1.,.14,.019)*(ray(p.y-.081,.016)*(.27+.074*kit.x)+ray(abs(p.x)-4.02,.095)*.13);
            wall+=vec3(.73,.29,.059)*ray(p.y-.86,.67)*ray(p.x,3.)*(.12+.32*field[4].w);
            wall+=vec3(.01,.035,.08)*ray(p.y-1.3,2.1);
            wall*=.31+.69*smoothstep(.0,2.31,p.y);
            wall+=vec3(.161,.064,.018)*exp(-abs(p.y-.19)*.91)*ray(p.x,4.1);
            float strut=abs(fract(arc*39./pi)-.5);
            float vertical=ray(strut-.22,.031)*ray(p.y-.67,1.18);
            float roof=ray(p.y-2.49-.13*sqrt(max(0.,1.-4.*strut*strut)),.026);
            wall+=mix(vec3(.051,.16,.34),vec3(.59,.23,.06),.5+.5*cos(arc*17.))*
                (vertical+.51*roof)*(.071+.36*hit+.23*field[4].w);
            wall*=1.-.87*smoothstep(.08,.83,ray(arc,.67));
            float shade=min(length(ground.xz-feet.xy),length(ground.xz-feet.zw));
            c=under?c*vec3(.23,.136,.075)*(.42+.58*smoothstep(.01,.24,shade)):wall;
        }
        if(cue.x==2.)c*=under?.096:.21;
        if(cue.x==1.)c*=.44+.41*field[4].y+.18*field[4].z;
    }
    #endif
    color=vec4(c,under?.24:.0);
}
