#version 330
#include night
in vec3 point,normal;
in vec2 tag;
uniform vec3 eye;
uniform float lens;
uniform mat3 camera;
uniform mat4 joints[45];
out vec3 p,n,q;
flat out int metal,actor,bone;
flat out mat3 basis;
void main(){
    actor=gl_InstanceID/2;
    bool reflection=gl_InstanceID%2==1;
    metal=int(tag.x);
    bone=int(tag.y);
    mat4 m=joints[bone+(reflection?15:(actor!=0&&actor%2==1?30:0))];
    q=point;
    basis=mat3(m);
    float escaped=smoothstep(56.,56.7,score.x);
    if(bone==2&&(metal==1||metal==4||(metal==6&&length(q)>.14))){
        // Leave the eye behind. The split tracks an octave and the two answers in the solo.
        float y=sign(q.y+.002);
        float opening=escaped*(.024+.061*club.y+.044*solo.x+.109*smoothstep(105.,110.,score.x));
        if(reflection)opening*=.19;
        vec3 moved=q;
        moved.y+=opening*y;
        moved.xz=rot(y*opening*4.9)*moved.xz;
        p=(m*vec4(moved,1.)).xyz;
    }else p=(m*vec4(q,1.)).xyz;
    if(bone==2&&metal==2&&q.z>.132)p.y-=escaped*.083;
    if(score.x>55.9 && actor!=0 && !reflection){
        float slip=smoothstep(56.,60.,score.x)*(.027+.099*solo.y+smoothstep(86.,100.,score.x)*.063);
        p.y+=slip*(float(bone>=2)+float(bone==2)*2.);
    }
    if(actor>0){
        float row=float((actor+1)/2);
        float side=actor%2==1?-1.:1.;
        if((actor+1)/2%2==1){p.x=-p.x;basis[0].x*=-1.;basis[1].x*=-1.;basis[2].x*=-1.;}
        mat2 r=rot(.236*side+.061*row);
        p.xz=r*p.xz;
        for(int i=0;i<3;i++)basis[i].xz=r*basis[i].xz;
        p*=1.-.051*row;
        p+=stage(actor);
    }
    n=basis*normal;
    vec3 world=p;
    if(reflection)world.y=-world.y;
    vec3 v=camera*(world-eye);
    gl_Position=vec4(lens*.5625*v.x,lens*v.y,-1.001*v.z-.08004,-v.z);
    if(reflection)metal+=32;
}
