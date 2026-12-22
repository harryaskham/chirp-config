// Shared optics. RGB is scene-linear until the lens pass. Times are fractions of a bar.
uniform vec4 score,kit,club,solo,band,cue;
uniform sampler2D grainMap;
const float pi=3.14159265;
const vec3 milk=vec3(1.,.931,.781),red=vec3(1.,.019,.005),amber=vec3(1.,.386,.034),cyan=vec3(.023,.703,1.),rose=vec3(1.,.024,.371);
float sq(float x){return x*x;}
float ray(float x,float w){float t=x/w;return 1./(1.+t*t);}
float noise(vec2 p){return textureLod(grainMap,p/512.,0.).r;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec3 ink(){int j=int(cue.x);return j==0?red:(j==1?vec3(.651,.047,1.):(j==2?vec3(.024,.228,1.):(j==3?vec3(.042,.551,.591):(j==4?rose:amber))));}
vec3 fill(){int j=int(cue.x);return j==0?amber:(j==1?vec3(.699,1.,.087):(j==2?cyan:(j==3?vec3(.903,.097,.052):(j==4?cyan:milk))));}
vec3 stage(int j){float row=float((j+1)/2);return vec3(j%2==1?-1.48*row:1.48*row,0.,-.57*row);}
