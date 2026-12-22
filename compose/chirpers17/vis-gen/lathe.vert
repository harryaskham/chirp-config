#version 330
uniform mat4 poses[12],vp;
uniform vec4 pulse,reply,music,hits,brake;
in vec3 coord,normal;
in vec2 tags;
out vec3 P,N,local;
flat out int id;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    int part=int(tags.y);
    mat4 model=poses[part];
    local=coord;id=int(tags.x);
    P=(model*vec4(local,1.)).xyz;N=mat3(model)*normal;
    float b=pulse.x;
    float shear=smoothstep(44.,46.,b)*(1.-smoothstep(58.,60.,b));
    float loose=smoothstep(60.,64.,b)*(1.-smoothstep(68.,68.1,b));
    float runaway=smoothstep(96.,100.,b)*(1.-smoothstep(110.,112.,b));
    float arrest=smoothstep(112.,119.8,b);
    if(part>=2&&part<=5){
        float r=length(coord.xy);
        float wave=sin(7.*r+.81*music.x+float(part));
        P.z+=shear*(.241*wave+.29*pulse.y);
        P.xy=rot((shear*.16+runaway*.23)*sin(3.*r+pulse.x)*pulse.z)*P.xy;
        P.xy*=1.+runaway*(.11*wave+.17*reply.z)+loose*.14;
        if(part==2){
            float section=atan(coord.y,coord.x);
            float outwards=.51*runaway+.23*shear*reply.x;
            P.xy+=normalize(P.xy)*outwards;
            if(abs(section)<.192){
                P.z+=loose*1.67;
                P.xy-=normalize(P.xy)*1.94*loose;
            }
        }
    }
    if(part>=7&&part<=10){
        P.xy*=1.+.71*loose+.46*runaway;
        P.xy=rot(arrest*.37)*P.xy;
        P.x-=.72*brake.x*step(.0,P.x*brake.x);
        P.z+=.43*brake.z;
    }
    if(part==5||part==6)P.z+=1.24*brake.y+.29*brake.w;
    if(part==11)P.z+=3.*loose+2.*runaway;
    gl_Position=vp*vec4(P,1.);
}
