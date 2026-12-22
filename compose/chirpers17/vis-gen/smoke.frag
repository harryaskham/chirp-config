#version 330
in vec2 uv;
uniform vec3 eye;
uniform mat3 camera;
uniform float lens;
uniform vec4 beat,kit,peal,trade,audio,cue;
uniform sampler2D grainMap;
out vec4 color;
float noise(vec2 p){return textureLod(grainMap,p/1024.,0.).r;}
float cloud(vec2 p){float a=0.,w=.51;for(int j=0;j<6;j++){a+=noise(p)*w;w*=.51;p=mat2(1.68,-1.23,1.23,1.68)*p+74.;}return a;}
void main(){
    vec3 dir=transpose(camera)*normalize(vec3((uv-.5)*vec2(3.55556,2.),-lens));
    vec2 p=vec2(atan(dir.x,dir.z),dir.y);
    float dust=cloud(p*vec2(7.,6.)+vec2(beat.y*.58,-beat.x*.46));
    float mist=cloud(p*vec2(14.,2.)+vec2(dust+beat.y*.16,beat.x*.17));
    float rim=exp(-6.*abs(dir.y+.061));
    vec3 sky=mix(vec3(.056,.113,.159),vec3(.82,.59,.22),rim)*(.26+dust*2.);
    sky+=vec3(1.,.281,.044)*smoothstep(-.41,.23,-dir.y)*mist*.92;
    sky*=.154;
    if(cue.y==2.)sky=mix(sky,vec3(.27,.42,.53),.48);
    if(cue.x==3.)sky*=.33;
    if(cue.x==5.)sky*=.04;
    color=vec4(sky,48.);
}
