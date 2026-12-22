#version 330
uniform vec4 music[18];
uniform mat3 basis;
uniform float lens;
uniform vec3 eye;
uniform sampler2D wood;
in vec2 uv;
out vec4 result;
const float R=9.167324722;
const float tau=6.2831853;
float ink(vec2 p){return texture(wood,p).r;}
float line(float p,float w){return 1.-smoothstep(w,w+.001+fwidth(p),abs(fract(p)-.5));}
void main(){
    vec2 q=(uv-.5)*vec2(1.77778,1.);
    vec3 d=normalize(transpose(basis)*vec3(q,-lens));vec3 o=eye-vec3(0,R,0);
    float t=music[16].x,second=music[16].z,ring=music[15].z;
    vec3 c=vec3(.003,.001,.004);
    float A=max(.000001,dot(d.xy,d.xy)),B=dot(o.xy,d.xy);
    float h=(sqrt(max(0.,B*B-A*(dot(o.xy,o.xy)-1764.)))-B)/A;
    vec3 wall=o+h*d;
    float a=atan(wall.y,wall.x+.0001)/tau;
    vec2 tile=vec2(a*62.,wall.z*.0617);
    float dust=ink(wall.xz*.004)+ink(wall.yz*.034)*.47;
    float fog=.3+.33*dust+.26*ink(q*.077);
    float open=abs(fract(tile.x)-.5);
    float arch=abs(fract(tile.y)-.5);
    float window=(1.-smoothstep(.23,.269,open+.499*arch*arch))*(1.-smoothstep(.29,.49,arch));
    float cage=line(tile.x+.19,.006)+line(tile.x-.19,.006)+line(tile.y,.012);
    float vent=music[12].y+.45*music[12].z;
    float rise=exp(-abs(wall.z+23.+11.*sin(6.283*a*2.+.44*t)+.82*music[17].x)*.057);
    float coal=(.5+.5*sin(a*31.+1.84*t))*(.3+.34*music[14].x);
    vec3 color=mix(vec3(.91,.033,.006),vec3(.07,.379,.62),second*(.61+.29*sin(12.*a)));
    c+=color*(window*.15+.05*cage+.043)*rise*(coal+.6+ring*.53)*fog;
    c+=vec3(.069,.103,.173)*(.064+second*.21)*fog;
    float well=max(0.,dot(d,normalize(vec3(-o.xy,-74.))));
    c+=vec3(.78,.091,.013)*pow(well,127.)*.24*(.42+.41*fog+vent);
    c+=vec3(1.,.4,.081)*pow(well,630.)*.391;
    c*=1.-.59*music[16].w;
    result=vec4(max(vec3(0),c),1.);
}
