#version 330
// pose
in vec3 point,normal,tag;
out vec3 N,P;
out vec3 info;
void main(){
    vec3 q=point;
    info=tag;
    float t=music[0].x,station=tag.x,kind=tag.y,s=tag.z;
    if(kind==6.){
        float d=max(0.,q.y-.39);
        q.x+=s*d*(.117*sin(music[7].y+.4*s-7.*d)+.087*music[1].z);
        q.y+=.12*d*(music[5].w+music[6].y);
    }
    if(kind==5.)q.y+=station*station*.071*(s<0.?music[1].x:music[1].y);
    if(kind==7.)q.x+=station*.016*sin(t*13.+point.y*31.)*(music[5].x+.47);
    q.x+=max(-q.y,0.)*(.051*sin(6.*q.y+music[7].y)+.07*music[3].w);
    N=normal;P=q;gl_Position=plate(q);
}
