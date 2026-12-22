#version 330
in vec2 uv;
out vec4 color;
uniform sampler2D plate,skin,chart,ice,crack,tissue;
uniform vec4 action[6],pane;
const vec3 cyan=vec3(.37,.78,1.),gold=vec3(1.,.447,.123),ultra=vec3(.084,.276,.55);
float sat(float x){return clamp(x,0.,1.);}
float sq(float x){return x*x;}
float ray(float x,float w){return 1./(1.+sq(x/w));}
float noise(vec2 p){return textureLod(chart,p/512.,0.).r;}
mat2 rotate(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
vec4 readIce(sampler2D surface,vec2 at,float f,float delay){
    vec2 s=vec2(textureSize(surface,0));
    vec2 q=clamp(at*s-.5,vec2(0.),s-2.);
    ivec2 k=ivec2(q);
    vec4 a=texelFetch(surface,k,0),b=texelFetch(surface,k+ivec2(1,0),0);
    vec4 c=texelFetch(surface,k+ivec2(0,1),0),d=texelFetch(surface,k+ivec2(1,1),0);
    vec4 keep=smoothstep(vec4(0.),vec4(delay),f-vec4(a.w,b.w,c.w,d.w)+.55);
    vec2 w=fract(q);
    return mix(mix(vec4(a.xyz,1.)*keep.x,vec4(b.xyz,1.)*keep.y,w.x),mix(vec4(c.xyz,1.)*keep.z,vec4(d.xyz,1.)*keep.w,w.x),w.y);
}
void main(){
    float f=action[0].x,t=f/60.,glass=action[0].y,pitch=action[0].z,pluck=action[0].w;
    float vapor=action[1].x,wind=action[1].y,press=action[1].z,wire=action[1].w;
    float clutch=action[2].x,reach=action[2].y,low=action[2].z,high=action[2].w;
    float jab=action[3].x,answer=action[3].y,breakup=action[3].z,draw=action[3].w;
    float throb=action[5].x,shock=action[5].y,gong=action[5].z,still=action[5].w;
    vec2 gate=(uv-.5)*vec2(3.555556,2.);
    vec2 p=rotate(pane.w)*gate/pane.z;
    p/=1.+p.x*(.062-.036*wind);p+=pane.xy;
    float wet=noise(p*vec2(98.,6.));
    float cloud=.48*noise(p*3.5)+.32*noise(p*12.1)+.2*noise(p*64.1);
    float grit=noise(p*647.),dust=noise(p*228.);
    float haze=smoothstep(0.,112.,f)*(.86+.23*vapor);
    // Thin facets catch on pits in the pane. Wobble their neighbourhood,
    // never rotate the lattice under the camera.
    vec2 pit=vec2(dust,grit)-.5;
    vec2 bend=vec2(noise(32.*p),noise(29.*p+.4))-.5;
    vec2 field=.5+(p+.00147*pit+.0041*bend)/vec2(4.25,2.5);
    vec4 branch=readIce(ice,field,f,14.);
    vec4 split=readIce(crack,field,f,.65);
    float surround=1.-smoothstep(.471,.497,max(abs(field.x-.5),abs(field.y-.5)));
    split*=surround;branch*=surround;
    // The wet negative sits still on the pane. A second, living hand rises to fill it.
    vec2 palm=p-vec2(.058,.024);
    vec2 drift=vec2(-.32,.44)*(1.-reach)+vec2(.025*throb,.021*low);
    drift+=vec2(.31,.71)*draw;
    vec4 printD=texture(skin,.5+palm/vec2(1.66,2.45));
    vec2 live=palm+drift;
    float lateral=1.-smoothstep(-.146,.19,live.x);
    float piston=mix(high,low,lateral);
    // Toms press the two halves of the hand in alternation. The wet
    // negative doesn't move with it, even when the fingers slide.
    float slack=(1.-reach)*smoothstep(.09,.71,live.y);
    live.x+=slack*(live.x-.049)*.36;
    live.y+=slack*(.09+.071*sin(16.*live.x));
    live.y-=smoothstep(-.13,.53,live.y)*(.039*piston+.022*clutch);
    vec4 actual=texture(skin,.5+live/vec2(1.66,2.45));
    float u=printD.x+.016*(dust-.5)+.004*(grit-.5);
    float stamp=1.-smoothstep(-.018,.012,u);
    float contact=smoothstep(604.,791.,f)*(1.-smoothstep(.26,.97,draw));
    float spread=.0017+.053*(1.-reach)+.013*draw;
    float hand=contact*(1.-smoothstep(-spread,spread,actual.x-.008*low));
    float finger=clamp(round(printD.w)-1.,0.,3.);
    float pad=printD.w>.5?action[4][int(finger)]:press;
    float growth=smoothstep(205.,486.,f+.71*66.*cloud-.31*palm.y*180.);
    float film=max(growth*.72,pad);
    float ridges=printD.y*(.31+.91*printD.z);
    float clear=stamp*film*(.74+.205*ridges);
    clear=mix(clear,stamp*.984,reach);
    float border=ray(u,.006+.004*dust)*film;
    float memory=stamp*film*(1.-hand);
    float cold=smoothstep(53.,343.,f);
    float shade=1.-smoothstep(.0,.49,abs(u));
    float edge=branch.a*(1.-clear*.99)*(1.-.26*cloud);
    float rime=cold*(1.-clear);
    float streak=ray(u+.026,.006);
    float sweat=smoothstep(.12,.56,printD.y)*smoothstep(.63,.89,printD.z);
    float thick=branch.z*(1.-clear);
    vec2 N=branch.xy*(1.-clear)+.071*vec2(wet-.5,grit-.5)*(1.-.94*stamp)+split.xy*1.13;
    vec2 v=uv+N*(.027+.023*thick)+.003*vec2(wind,throb);
    vec2 gap=vec2(-.212,.41);
    vec2 shiver=p-gap;
    float wave=ray(length(shiver)-.053*max(f-966.,0.),.052)*breakup*(1.-draw);
    v+=.019*shiver*wave+.057*split.xy;
    vec3 mist=textureLod(plate,v,5.1).rgb;
    float focus=smoothstep(20.,206.,f)*(1.-smoothstep(.14,.83,draw));
    float occlusion=sat((cloud*.61+.18*wet+.11*grit+.12*vapor)*haze*(1.-clear));
    float blur=focus*(1.37+3.1*occlusion+1.14*edge);
    vec3 raw=textureLod(plate,v,blur).rgb;
    vec3 room=raw;
    if(edge+split.a>.01){
        room.r=textureLod(plate,v+.012*N,blur).r;
        room.b=textureLod(plate,v-.009*N,blur).b;
    }
    // The reflected slit follows the top note, not the bass envelope.
    float slit=ray(p.x+1.07-.22*p.y-2.06*pitch,.097);
    float fire=ray(p.x+.46*p.y-1.54+f*.0031,.23);
    float sidelight=ray(p.y+.197*p.x-.41*sin(t*.57),.26);
    vec2 key=vec2(cos(.48*t),sin(.48*t));
    float flash=pow(sat(dot(N,key)+.23),9.);
    float facets=sat(.35+.63*dot(N,vec2(-.71,.69)));
    float fill=.058+.84*sidelight+.72*fire;
    float bore=ray(p.x+.37*t-5.4-.54*p.y,.11);
    float lace=smoothstep(.56,.95,noise(p*394.+wet*3.));
    float speck=lace*ray(u-.032-.024*bend.y,.017);
    vec3 body=room*(1.-.65*occlusion)*(.51+.27*(1.-focus)+.12*gong);
    body+=ultra*(.06+.25*cloud+.12*grit)*occlusion;
    body+=.036*mist*(1.-clear);
    // The lock light through clear finger tracks is two stops hotter than
    // the light scattered back by frozen condensate on either side.
    body*=mix(vec3(1.),vec3(.238,.335,.427),cold);
    body*=1.-.66*rime*(.45+.55*cloud);
    body+=vec3(.39,.79,1.)*.029*dust*rime;
    body=mix(body,raw*(.46+.37*ridges+.19*pluck)+.041*cyan*ridges,memory*.95);
    body+=stamp*film*ridges*gold*(.037+.098*wire);
    body*=1.-.43*shade*film*(1.-stamp);
    body=mix(body,vec3(.001,.002,.004)+.006*ultra*actual.y,hand*.998);
    float blood=ray(actual.x+.017,.019)*(.018+.057*low+.14*high+.052*clutch);
    float soft=ray(actual.x+.022,.034);
    vec3 red=vec3(1.,.09,.027);
    body+=red*hand*(.55*blood+.011*actual.y*actual.z+.037*piston*soft);
    vec2 place=.5+live/vec2(1.66,2.45);
    vec3 xray=textureLod(tissue,place,1.37+3.*(1.-reach)).xyz;
    float marrow=textureLod(tissue,place,3.12).r;
    float pressure=hand*(.42+.58*smoothstep(-.64,-.014,live.y));
    float flame=clutch+.61*piston;
    body+=red*soft*sq(flame)*(.34+.31*actual.y)*(.31*hand+.69*pressure);
    body*=1.-.64*hand*min(1.,.55*xray.y+.64*xray.x);
    // The first relay's X-ray, now inside what reaches for the glass.
    float strike=sat(1.18*clutch+.72*piston+.96*jab+answer);
    body+=pressure*vec3(1.,.61,.22)*sq(strike)*(.29*xray.x+.058*marrow);
    body+=hand*vec3(1.,.22,.08)*(.021+.044*strike)*xray.z*actual.z;
    body+=cyan*speck*(.08+.28*sidelight)*film;
    body+=gold*border*reach*(piston*.83+clutch*.49);
    body+=cyan*ray(actual.x,.013)*contact*(.016+.05*bore);
    body+=hand*gold*(.043+.076*clutch)*sweat*reach;
    body+=streak*memory*gold*(.026+.049*pad);
    body+=ray(actual.x,spread)*contact*gold*(.016+.063*actual.y+.093*clutch);
    body+=stamp*film*(.009+.032*ridges+.017*pluck)*cyan*(1.-.97*hand);
    body+=border*(.031+.087*printD.y+.064*wire)*mix(cyan,gold,.37+.29*low);
    vec3 reflected=mix(cyan,gold,sat(fire+.52*high+.31*answer));
    vec3 fern=ultra*(.027+.071*facets)+reflected*(.11+.75*facets)*(.57+.43*dust)*fill;
    fern+=cyan*(.13*thick+.21*flash+.25*glass*slit)+gold*flash*(fire+1.61*slit*glass+.64*pluck);
    fern+=reflected*(2.6*flash+.45)*slit*glass;
    fern*=.37+1.84*thick+.64*flash;
    fern*=.47+.91*dust+.21*bend.y;
    fern+=cyan*(lace+.23)*(.044+.17*bore+.21*flash);
    fern+=gold*bore*flash*(.37+.98*pluck);
    body=mix(body,body*.17+fern,edge*.98);
    body*=1.-.36*(1.-edge)*shade*rime*(.39+.61*dust);
    body+=cyan*pow(grit,18.)*occlusion*(.14+.44*slit*glass+.33*wire);
    body+=mist*.009*wet*(1.-hand)+gold*.018*slit*glass;
    body+=gold*(low*ray(p.x+.26,.29)+high*ray(p.x-.36,.27))*(.21*edge+.054*border+.036*occlusion);
    body+=vec3(.87,.71,.42)*wave*(.14+.33*edge);
    body*=1.-.8*split.a;
    body+=split.a*mix(cyan,gold,.56+.41*split.x)*(.038+.91*split.z+.51*jab+.81*answer+.21*flash);
    body+=(cyan*jab*ray(length(shiver),.19)+gold*answer*ray(length(p-vec2(.308,-.23)),.24))*.87;
    body*=1.-.59*still;
    body*=1.-.33*contact;
    body*=1.-.69*smoothstep(.06,.94,reach)*(1.-stamp)*(.74+.26*cloud);
    body+=gold*fire*edge*.034;
    body+=vec3(.24,.53,.75)*sat(.016+.09*bore)*border;
    body*=1.-.78*draw*(1.-memory);
    body*=1.-.53*smoothstep(.78,1.99,length(gate));
    color=vec4(body,4.);
}
