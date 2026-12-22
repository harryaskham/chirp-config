#version 330
in vec3 N,P,info;
uniform vec4 music[8];
out vec4 density;
float bell(float a,float w){a/=w;return exp(-a*a);}
void main(){
    float k=info.y,s=info.x,y=P.y;
    float wall=.16+.79*pow(1.-min(1.,abs(N.z)),2.);
    float charge=music[1].x+music[1].y+.7*music[3].z;
    float eq=bell(s-.5,.063),path=bell(y-.58+1.44*fract(music[7].y*.16),.12);
    vec4 d;
    if(k==1.)d=vec4(.26*wall+.058*eq,.041*wall,.008*charge,.46);
    else if(k==2.)d=vec4(.19*wall+.104*eq,.14*wall,.108*path+.021*charge,.29);
    else if(k==3.){
        vec2 q=N.xy*6.6;
        q.y+=.5*mod(floor(q.x),2.);
        float dots=bell(length(fract(q)-.5)-.32,.11);
        d=vec4(.29*wall+.28*dots,.13*dots,(.174+.72*music[5].w+.29*charge+.49*dots)*(.114+wall),.71);
    }
    else if(k==4.)d=vec4(.29*wall,.06,.106+.29*path+.27*charge+.26*music[3].z,.19);
    else if(k==5.)d=vec4(.39+.37*wall,.13,.23*charge,.46);
    else if(k==6.)d=vec4(.31+.26*wall,.137,.075+.46*music[5].w+music[2].x*.27,.38);
    else d=vec4(.059,.053,(.018+.052*charge+.088*music[2].y),.094)*(1.-.48*s);
    density=d;
}
