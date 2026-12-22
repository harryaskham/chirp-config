#version 330
uniform vec3 eye;
uniform mat3 sun;
uniform sampler2D chart,depths;
uniform vec4 score[12];
in vec3 world,N,local;
flat in vec4 label;
flat in vec3 stroke;
out vec4 result;
float vis(vec3 p){
    vec3 q=sun*p;
    vec2 xy=.5+q.xy/vec2(9.04,6.84);
    float z=.5-q.z/24.-.00065;
    vec4 v=vec4(texture(depths,xy+vec2(.00039,0)).r,texture(depths,xy-vec2(.00039,0)).r,
                texture(depths,xy+vec2(0,.00055)).r,texture(depths,xy-vec2(0,.00055)).r);
    return .25*dot(smoothstep(vec4(z-.0005),vec4(z+.0005),v),vec4(1));
}
float line(float a,float w){return 1.-smoothstep(w,w+max(.0001,fwidth(a)),abs(a));}
float band(float a,float w){return 1.-smoothstep(w,w+max(.003,fwidth(a)),abs(fract(a)-.5));}
void main(){
    if(stroke.z<.5){result=vec4(0);return;}
    float t=score[7].x,m=score[7].y,f=label.x,id=label.y,h=stroke.x;
    bool water=stroke.z>1.5;
    bool soul=water&&(id==7.||id==12.)&&score[11].z>.01;
    if(m>.5&&world.y< -1.13&&!soul)discard;
    vec3 n=normalize(N+vec3(.000001)),v=normalize((water?vec3(eye.x,-2.26-eye.y,eye.z):eye)-world);
    if(dot(n,v)<0.)n=-n;
    vec3 l=sun[0];l=vec3(l.z,sun[1].z,sun[2].z);
    float facing=max(dot(n,v),0.),edge=pow(1.-min(1.,facing),3.),nl=max(dot(n,l),0.);
    vec2 uv=local.xy+local.z*vec2(.53,.38)+.27*label.z;
    float grain=texture(chart,uv*.37).r,patina=texture(chart,uv*.026).r;
    n=normalize(n+(.5-grain)*.067);
    vec3 r=reflect(-v,n);
    float spec=pow(max(0.,dot(r,l)),72.)+pow(max(0.,dot(r,normalize(vec3(.85,.65,.43)))),91.);
    float strip=pow(1.-min(1.,abs(r.x-.47)),21.)+.76*pow(1.-min(1.,abs(r.x+.54)),28.);
    float glint=pow(1.-min(1.,abs(r.y+.42)),34.);
    float lit=vis(world+.003*n);
    float curve=abs(local.y);
    float hot=h*h+.25*h;
    vec3 dye=mix(vec3(1.,.142,.02),vec3(.04,.71,1.),stroke.y);
    float scroll=score[11].x;
    float pinstripe=band((local.y+.071*local.x)*27.,.046);
    vec3 c;
    if(m<.5){
        vec3 ivory=vec3(1.15,.874,.47),gold=vec3(.91,.47,.111),lacquer=vec3(.021,.106,.087);
        vec3 base=f==1.||f==8.?gold:f==2.?ivory:lacquer;
        float shade=.28+.42*nl*lit+.16*lit+.11*max(n.y,0.);
        c=base*(shade+.081*floor(5.*max(dot(n,vec3(.57,.5,.65)),0.)));
        c+=gold*(.46*strip+.41*glint+.73*spec*lit+.29*edge);
        // Three stepped gold bands and engraving, always in part space.
        if(f==9.)c=mix(ivory*.89,gold*.35,.21*pinstripe+.56*smoothstep(.14,.43,abs(local.x)));
        if(f==3.)c=ivory*1.28;
        if(f==12.)c=gold*(.26+band(local.y*18.+scroll,.25));
        if(id>=20.&&id<26.&&f==0.){
            vec2 ab=vec2(local.x*19.,local.y*5.+scroll);
            float key=band(ab.y+abs(ab.x)*.43,.059);
            c+=gold*(.114+.52*key+.23*pinstripe);
        }
        if(f==10.) c=ivory*(.47+.43*nl+.21*pinstripe);
        if(f==11.)c=vec3(.047,.29,.19)*(1.+5.*hot)+hot*ivory;
        if(id>=5.&&id<10.)c=f==6.||f==1.?gold*(.53+glint):vec3(.006,.021,.019)+vec3(.02,.067,.05)*nl+.019*edge;
        if(f==4.||f==7.)c=vec3(.83,.038,.008)*(.72+.53*nl)+.064*spec;
        if(f==9.)c+=ivory*(.099*band(local.x*16.,.17)+.12*score[10].z+.045*score[9].x);
        if(world.z<-.5)c*=.3;
        if(id>=15.)c*=.58+.51*hot;
        c*=.78+.25*patina+.21*grain;
    }else{
        vec3 sky=vec3(.31,.651,.96),fire=vec3(1.,.265,.042);
        vec3 base=f==1.?vec3(.51,.255,.097):f==8.?vec3(.125,.221,.239):vec3(.038,.085,.116);
        float wet=.21+.79*smoothstep(.26,.85,patina);
        float wash=smoothstep(-1.11,1.4,world.y);
        float cone=pow(max(0.,.5+.5*sin(world.x*4.92+.76*world.y+t*.84)),5.);
        c=base*(.133+(.8+cone)*lit*nl+.23*max(0.,n.y));
        c+=wet*(sky*(.62*strip+.27*glint+spec*lit+edge*.36)+fire*(glint*.65+.86*edge*nl));
        c*=.38+.41*wash+.55*patina;
        if(f==0.||f==8.)c+=base*(pinstripe*.28+.08*grain);
        if(f==12.)c+=sky*band(local.y*23.-scroll,.15)*.6;
        if(f==3.)c=sky*(.33+1.3*score[10].x);
        if(f==9.)c=sky*(.19+.19*score[11].y+.19*cone+.34*h)*(.77+.35*pinstripe);
        if(f==11.)c=fire*(.46+2.28*hot+.44*score[10].y);
        if(f==10.)c=fire*(.072+.68*strip+.5*h+.4*score[10].z);
        if(id>=5.&&id<10.)c=f==6.||f==1.?fire*.21:vec3(.004,.009,.018)+.092*sky*(nl+edge);
        if(f==4.||f==7.)c=fire*(.6+.3*glint+.25*score[8].x);
        if(soul){
            // The returned passenger is a thinning skin of red-hot iron. The
            // dark side of each pleat burns through first, from the feet up.
            float heat=score[11].z;
            float fleck=texture(chart,uv*vec2(.28,.11)).r;
            float scar=texture(chart,uv*vec2(.066,.032)+.004*t).r;
            float linework=abs(scar-.46+.18*sin(16.*local.x+3.*local.y+t*2.));
            float vein=exp(-linework*49.);
            float filigree=.35*fleck+.19*scar+.24*nl+.24*edge;
            if(heat>.76&&filigree+.35*local.y<.46*score[7].w-.26)discard;
            vec3 ember=vec3(.61,.005,.001)*(.125+filigree)*(1.+edge);
            ember+=vec3(1.71,.078,.007)*vein+vec3(1.84,.289,.019)*pow(edge,3.);
            ember+=vec3(.15,.007,.0)*pinstripe;
            c=mix(c,(f==7.?2.64*fire:ember),heat);
        }
        // Pairs of intersecting ripples refract the organ stops.
        float wave=sin(world.x*9.+sin(world.z*7.)+t*4.)+sin(world.y*18.+t*3.+world.x*4.);
        c+=sky*(.023+.17*exp(-5.*abs(wave)))*(1.-wash);
        c=mix(c,vec3(.012,.054,.073),.6*smoothstep(0.,8.,-world.z));
        if(id>=15.)c*=.169+.48*hot+.099*cone;
        if(f==12.)c*=.4;
        if(f==9.)c*=.61+.41*score[10].x;
        if(id<5.&&f!=4.)c*=.58;
        if(id>=5.&&id<15.&&!soul)c*=.42;
    }
    if(id<5.){
        float rim=smoothstep(.301,.42,abs(local.x));
        if(f==4.)c+=dye*(6.2*hot+.091+.14*(1.-m)*score[10].y);
        else c+=dye*hot*(.09+rim*.84+edge*.43);
    }
    if(f==9.)c+=dye*hot*.79;
    c+=vec3(1.,.19,.03)*exp(-abs(world.y+.67)*3.)*.11*score[8].y;
    result=vec4(c,water?1.:0.);
}
