#version 330
uniform sampler2D chart;
uniform vec4 score[12];
in vec2 uv;
out vec4 result;
float hair(float v,float w){return 1.-smoothstep(w,w+fwidth(v)+.0001,abs(v));}
void main(){
    float t=score[7].x,m=score[7].y;
    vec2 a=(uv-.5)*vec2(1.77778,1.);
    vec3 c;
    float haze=texture(chart,uv*.023+vec2(0.,t*.007)).r;
    if(m<.5){
        float angle=atan(a.y+.25,abs(a.x)+.0001);
        float r=length(a+vec2(0.,.25));
        float fan=hair(sin(angle*59.),.082);
        float step1=hair(fract((r+.014*sin(angle*25.))*16.)-.5,.037);
        c=vec3(.03,.116,.104)+vec3(.82,.38,.076)*(.21*fan+.47*step1+.13*haze);
    }else{
        float lane=sin(uv.x*51.+uv.y*5.+t*.74);
        c=vec3(.044,.136,.214)*(.54+haze+.4*lane+.38*score[8].x);
        // Remote lifts travelling between shafts in the mist.
        vec2 grid=vec2(uv.x*57.+.063*score[11].x,uv.y*7.);
        float shaft=floor(grid.x);
        grid.y+=sin(shaft*117.)*t*.58+shaft*.49;
        vec2 v=abs(fract(grid)-.5);
        float rim=hair(v.x-.276,.012)*step(v.y,.31)+hair(v.y-.309,.017)*step(v.x,.29);
        float lamp=(1.-smoothstep(.138,.17,v.x))*(1.-smoothstep(.071,.081,v.y));
        c=c*(.16+.18*haze)+vec3(.117,.31,.46)*(.185*rim+.11*hair(v.x-.431,.02))+vec3(.58,.117,.037)*lamp*max(0.,sin(shaft*29.));
        c+=vec3(.91,.18,.026)*pow(max(0.,1.-abs(a.y+.07)),8.)*(.086+.24*score[9].w);
    }
    result=vec4(c,0.);
}
