// Coordinates belong to the room, not the screen. Both the shards and their
// light on the floor evaluate these frames. Downstage is +Z. Local y is height.
uniform vec3 eye;
uniform mat3 camera;
uniform float lens,radius;
// 0: frames since Step, click travel, click, Toms
// 1: inside four rings; 2: outer ring, lift, turn, Neon accent
// 3: aperture, Thumb, left and right Sidekick
// 4: centre Sidekick, Spring travel, Spring, Beam
uniform vec4 seq[5];
in vec3 site;
struct Piece{vec3 center,across,up,along;float seal,edge,hit;};
vec4 project(vec3 p){
    vec3 v=camera*(p-eye);
    return vec4(lens*.5625*v.x,lens*v.y,-1.001*v.z-.08004,-v.z);
}
Piece raiseGlass(){
    vec2 x=site.xy;float t=seq[0].x,h=site.z;
    float r=length(x);vec2 v=x/max(r,.0001);
    float a=atan(v.y,v.x);
    float latch=seq[0].y;
    float drum=r<.2?seq[1].x:(r<.4?seq[1].y:(r<.6?seq[1].z:(r<.8?seq[1].w:seq[2].x)));
    float phase=seq[2].y;
    float bank=seq[2].z+smoothstep(.57,.98,seq[4].y)*.63;
    float bend=seq[2].w;
    float window=seq[3].x;
    float bass=seq[3].y;
    float snap=seq[3].z;
    float stepR=seq[3].w;
    float release=seq[4].x;
    float settle=seq[4].y;
    float rim=seq[4].z;
    float high=seq[4].w;
    // An equal-area disc wraps from the south pole. Delay the rim; the
    // silhouette over the performer's head closes on the fourth Neon note.
    float rise=smoothstep(.33*r,.64+.36*r,phase);
    float theta=acos(clamp(1.-1.93*r*r,-1.,1.));
    float az=a+bank+.091*window*(2.*r-1.);
    vec2 front=vec2(cos(az),sin(az));
    float side=smoothstep(-.12,.12,front.x);
    float blow=mix(snap,stepR,side);
    // The last Sidekick falls at BURST - STEP = 423.
    float spring=clamp((t-423.+.5)/48.,0.,1.);
    float rip=1.-pow(1.-spring,2.37);
    float sink=smoothstep(.255+.076*h,.477+.089*h,settle);
    float fly=rip*(1.-sink);
    float ball=rise;
    // Pull the front into a narrow slit. Alternating halves answer the two
    // shocks. A tessera remains attached to its own polar frame throughout.
    float split=(1.-smoothstep(.1,.69,abs(front.x)))*smoothstep(.17,.81,front.y);
    float open=window*(1.-smoothstep(.0,.31,rip));
    float hinge=mix(-1.,1.,side)*split*(.94*open+.37*blow);
    float yaw=az-hinge;
    float wobble=(h-.5)*(.043+.11*bend+.21*high+.49*blow);
    float mid=1.245;
    float rad=mid+.054*bend+.21*blow*(.67+h)+.034*bass;
    vec3 p=vec3(0.,mid-cos(theta)*rad,0.);
    // Spin and translate in one polar frame to keep the rising panels out
    // of the performer's knees. The last stroke hurls them past the lens.
    vec2 sweep=rot((yaw-a)*ball)*v;
    p.xz=sweep*mix(radius*r,sin(theta)*rad,ball);
    p.y=mix(-.007+.019*drum+.073*seq[0].w*drum,p.y,ball);
    p.y+=.31*sin(pi*ball)*(.6+.4*r)+.025*blow;
    float spill=1.54+2.92*fract(h*18.37);
    p.xz+=fly*sweep*spill;
    p.xz=rot(fly*.311*sin(h*137.71))*p.xz;
    p.y*=1.-2.*sink;
    p.y+=fly*(.31+1.52*sin(h*735.)+.33*release)-2.53*fly*settle;
    float face=theta*ball+drum*(1.-rise)*(.041+.15*h)*seq[0].w+wobble*ball;
    face+=fly*(3.91+10.1*h)+.13*rim;
    face*=1.-2.*sink;
    vec3 across=vec3(sweep.x*cos(face),sin(face),sweep.y*cos(face));
    vec3 up=vec3(-sweep.x*sin(face),cos(face),-sweep.y*sin(face));
    vec3 along=vec3(-sweep.y,0.,sweep.x);
    float tilt=(.3+.17*h)*blow*sweep.x+fly*(8.*h-4.);
    vec3 N=up*cos(tilt)+along*sin(tilt);
    along=along*cos(tilt)-up*sin(tilt);
    float gate=fract((a+pi)/(2.*pi)+.11*r+.017*h);
    float crack=smoothstep(gate-.04,gate+.056,latch);
    return Piece(p,across,N,along,ball,crack,blow+.63*high+.37*release);
}
