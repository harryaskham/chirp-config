#version 330
// Overprint. Hold a method for four bars, never repeat the one just used across a cut.
in vec2 uv;
out vec4 color;
uniform sampler2D plate;
uniform vec4 score,cue,band;
float hash(vec2 p){vec3 v=fract(p.xyx*vec3(.1031,.103,.0973)); v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);}
float noise(vec2 p){vec2 i=floor(p),a=fract(p);a=a*a*(3.-2.*a);return mix(mix(hash(i),hash(i+vec2(1,0)),a.x),mix(hash(i+vec2(0,1)),hash(i+1.),a.x),a.y);}
float sq(float v){return v*v;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float luma(vec3 x){return dot(x,vec3(.3,.53,.17));}
float h(vec2 p){return luma(textureLod(plate,p,1.).rgb);}
float tile(vec2 p,vec2 b){return max(abs(p.x)-b.x,abs(p.y)-b.y);}
float pilgrim(vec2 p,float size,float stepper){
    p/=size;
    p.x-=p.y*.045;
    float head=length(p-vec2(.05,.91))-.081;
    float coat=tile(p-vec2(0.,.58),vec2(.165-p.y*.069,.24));
    p.x=abs(p.x)-.05-sin(stepper)*.133*(.39-p.y);
    return min(min(head,coat),tile(p-vec2(.0,.19),vec2(.039,.2)))*size;
}
void main(){
    float song=score.x,b=score.z,sec=cue.x,run=cue.w;
    float beat=score.y,foot=band.z,snap=band.w;
    float reel=floor(b*.25)+song*3.;
    float progress=fract(b*.25);
    int mode=int(mod(3.*reel,7.));
    if(cue.z>.0)mode=0;
    vec2 f=(uv-.5)*vec2(1.777778,1.);
    vec2 px=1./vec2(textureSize(plate,0));
    float grit=hash(gl_FragCoord.xy+floor(beat*24.));
    vec3 bone=vec3(.94,.82,.68),blood=vec3(1.,.084,.026);
    vec2 st=uv;
    if(mode==3){
        // Wet glass, an ascending meniscus.
        float surface=.12+.72*progress+.036*sin(run*3.);
        if(uv.y<surface){
            st.y=surface+(surface-uv.y)*(.73+.08*foot);
            st.x+=(noise(vec2(uv.x*3.,uv.y*111.-beat*3.))-.5)*(.041+.124*snap);
        }else st.y-=surface*.4;
        st.y=fract(st.y);
    }
    if(mode==4){
        // Six offset animation cels advancing through the gate.
        float cell=floor(uv.x*6.);
        st.x=fract(uv.x*6.);
        st.y=fract(uv.y+cell*.167+run*.23);
        if(mod(cell,2.)==0.)st.y=1.-st.y;
    }
    if(mode==5){
        vec2 p=f;
        float z=1./(.15+abs(p.y));
        st=vec2(fract(.5+p.x*z*.61),fract(.6*z+run*.21));
    }
    vec3 c=texture(plate,st).rgb;
    vec3 bloom=textureLod(plate,st,4.).rgb;
    float k=luma(c),grain=noise(f*vec2(141.,54.));
    if(mode==0){
        c+=bloom*.31;
    }else if(mode==1){
        // Relief in gunmetal, rake light reflecting into the lens.
        vec2 d=vec2(h(st+vec2(px.x,0))-h(st-vec2(px.x,0)),h(st+vec2(0,px.y))-h(st-vec2(0,px.y)));
        vec3 n=normalize(vec3(-d*4.,.63));
        vec2 drift=f-vec2(progress*2.2-1.1,.21*cos(run));
        vec3 L=normalize(vec3(-drift,.64));
        float strip=exp(-sq(9.*(reflect(-L,n).x-.24)));
        float spec=pow(max(0.,dot(n,normalize(L+vec3(0,0,1)))),38.);
        c=(c*.28+vec3(.075,.104,.126)*(.26+k*1.6))*(.34+.65*max(0.,dot(n,L)));
        c+=(strip*.64+spec*.4)*vec3(.76,.92,1.)*(.21+.71*k+.27*grain);
        c+=length(n.xy)*(.34+.37*foot)*bone;
    }else if(mode==2){
        vec2 dots=rot(.57)*f*96.;
        float offset=sin(dots.x*3.14)*sin(dots.y*3.14);
        float paper=smoothstep(.14,.28,k+.18*offset+.065*grain);
        c=mix(vec3(.02,.014,.009),bone*(.75+.24*grain),paper);
        c=mix(c,blood,smoothstep(.33,.43,h(st+vec2(.014+.014*snap,0)))*(.75-.63*paper));
    }else if(mode==3){
        c=c.bgr+vec3(.29,.62,.86)*bloom.g*.83;
        float d=uv.y-(.12+.72*progress+.036*sin(run*3.));
        if(d<0.)c*=vec3(.47,.87,1.);
        c+=exp(-abs(d)*179.)*bone;
    }else if(mode==4){
        c*=smoothstep(.0,.073,min(st.x,1.-st.x));
        c+=bone*exp(-sq(22.*st.x))*.22;
    }else if(mode==5){
        c*=smoothstep(.0,.38,abs(f.y));
        c+=bloom*.16+vec3(.86,.22,.025)*exp(-abs(f.y)*21.)*(.52+.48*band.x);
    }else{
        vec3 trail=vec3(0.);
        for(int j=1;j<=9;j++){
            float z=float(j);
            vec2 q=rot(z*.035*sin(run))*((uv-.5)*exp(-.077*z))+.5;
            trail+=textureLod(plate,q,z*.28).rgb*.096;
        }
        c=c*.68+trail*vec3(.73,.86,1.31)*(.71+.59*band.y);
    }
    // A small procession on a ledge. Early: a lagging shadow. Late: the wrong owner.
    float chance=hash(vec2(song,sec));
    if(chance<.26 && score.w>.17 && score.w<.89 && cue.z==0.){
        float t=(score.w-.17)/.72;
        float show=smoothstep(0.,.13,t)*(1.-smoothstep(.81,1.,t));
        float fall=(song-1.)/9.;
        vec2 p=f;
        if(chance<.13)p.x=-p.x;
        if(song>=8.)p.y=-p.y;
        p.y+=.26+.1*chance;
        p.x+=.71-.33*t;
        float first=pilgrim(p,.097,b*4.8);
        float other=pilgrim(p+vec2(.129-.18*fall,.0),.071,b*5.33);
        vec2 inv=vec2(p.x,-p.y*.69);
        inv.x+=.016*sin(106.*p.y+run)-.15*fall;
        float echo=pilgrim(inv,.097,b*4.8+2.*fall);
        float shaft=exp(-13.*abs(p.x+.018-.28*p.y))*exp(-9.*abs(p.y-.06));
        c+=bone*.59*shaft*show;
        float silhouette=1.-smoothstep(-.0015,.0015,min(first,other));
        c=mix(c,vec3(.01),show*max(silhouette,.72*(1.-smoothstep(-.002,.002,echo))));
        c+=bone*.49*exp(-abs(p.y)*457.)*show*exp(-14.*abs(p.x));
    }
    // A repeated breach in the press. Only a few bars in each song.
    if(chance>.76 && cue.z==0.){
        float z=fract(score.w*1.29+.03);
        vec2 q=rot(.49+z*3.7)*((f-vec2(.31*sin(sec),.83-1.76*z))*(.95+.27*band.x));
        float d=tile(q,vec2(.055+q.y*.072,.174));
        d=max(d,.026-length(q-vec2(0,.103)));
        d=max(d,-tile(vec2(q.x-.055,abs(q.y+.008)-.032),vec2(.024,.011)));
        c=mix(c,vec3(.024,.013,.007),1.-smoothstep(-.002,.002,d));
        c+=exp(-abs(d)*155.)*mix(blood,bone,.51+.47*foot);
    }
    color=vec4(c+(grit-.5)*.037,1.);
}
