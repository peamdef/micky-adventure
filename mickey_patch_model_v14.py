def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:100],html.count(a))
        html=html.replace(a,b,1)
    rep(".replace('frag=','gl_FragColor=')", ".replace(/frag=/g,'gl_FragColor=')")
    html=html.replace('vec3 vP,vN,vC;', 'vec3 vP,vN,vC,vLocal;')
    rep('vP=p.xyz;vec3 a=', 'vP=p.xyz;vLocal=pos;vec3 a=')
    rep('if(uEffect>1.5){','if(uEffect>1.5&&uEffect<2.5){')
    rep('if(uEffect>.5){','if(uEffect>.5&&uEffect<1.5){')
    rep('c=mix(c,base*1.7,uGlow*.7);', '''if(uEffect>2.5){float grey=1.-smoothstep(.045,.15,abs(vC.r-vC.b));float dark=1.-smoothstep(.075,.20,max(max(vC.r,vC.g),vC.b));float yarn=sin(vLocal.x*196.+sin(vLocal.y*118.)*1.2)*sin(vLocal.y*154.+vLocal.z*103.);float pile=sin(dot(vLocal,vec3(113.,173.,71.)))*sin(dot(vLocal,vec3(137.,-87.,153.)));float detail=mix(pile*.095,yarn*.075,grey);float nearDetail=1.-smoothstep(4.,13.,length(uEye-vP));c*=1.+detail*nearDetail*(1.-dark);c+=vec3(.22,.15,.075)*rim*.11*(1.-grey)*(1.-dark);c=mix(c,base*.64+vec3(.99,.94,.85)*pow(max(dot(n,normalize(sun+view)),0.),62.)*.68+vec3(.035)*rim,dark*.95);}c=mix(c,base*1.7,uGlow*.7);''')
    rep("const ringMesh=simple(ringGeo,'edb448')", '''const outfit={};
function outfitMesh(k,fn){let v=[],i=[];fn(v,i);outfit[k]=mesh(v,i)}
function ellipsoid(v,i,x,y,z,sx,sy,sz,color,rz=0,rx=0){add(bigSphere,x,y,z,sx,sy,sz,color,0,rx,rz,v,i)}
function makeHood(v,ii){
  const R=36,C=64,start=1.02,end=Math.PI-.008;
  const point=(theta,a)=>{let s=Math.sin(theta),h=Math.sin(a),x=Math.cos(a);return [.82*s*x*(1-.055*h),2.12+.715*s*h+.067*Math.pow(Math.max(0,h),6)*s,.02+.72*Math.cos(theta)+.075*Math.max(0,h)*s]};
  const normAt=(theta,a)=>{let p=point(theta,a),u=sub(point(theta+.0005,a),point(theta-.0005,a)),w=sub(point(theta,a+.0005),point(theta,a-.0005));let n=norm(cross(w,u));let outward=[p[0],p[1]-2.12,p[2]-.02];return dot(n,outward)<0?n.map(x=>-x):n};
  for(let j=0;j<=R;j++){let theta=start+(end-start)*j/R;for(let k=0;k<=C;k++){let a=k*TAU/C,p=point(theta,a),n=normAt(theta,a),grain=.014*Math.sin(a*49+theta*63)+.01*Math.sin(a*103-theta*43);v.push(...p,...n,.46+grain,.445+grain,.43+grain);}}
  for(let j=0;j<R;j++)for(let k=0;k<C;k++){let p=j*(C+1)+k,q=p+C+1;ii.push(p,q,p+1,q,q+1,p+1)}
  let offset=v.length/9;for(let k=0;k<=C;k++){let a=k*TAU/C,p=point(start,a),n=normAt(start,a),tangent=norm(sub(point(start,a+.001),point(start,a-.001))),side=norm(cross(tangent,n));for(let j=0;j<=10;j++){let b=j*TAU/10,nn=n.map((x,i)=>x*Math.cos(b)+side[i]*Math.sin(b)),r=.044+.007*Math.sin(a*64),c=.52+.022*Math.cos(a*64);v.push(...p.map((x,i)=>x+nn[i]*r),...nn,c,c-.012,c-.025);if(k<C&&j<10){let o=offset+k*11+j;ii.push(o,o+11,o+1,o+11,o+12,o+1)}}}
  for(let j=0;j<25;j++){let th=start+.045+j*.062,p=point(th,Math.PI/2),n=normAt(th,Math.PI/2);ellipsoid(v,ii,p[0]+n[0]*.016,p[1]+n[1]*.016,p[2]+n[2]*.016,.015,.014,.022,'aaa6a1');}
}
outfitMesh('head',makeHood);
outfitMesh('body',(v,i)=>{for(let side of [-1,1])for(let k=0;k<8;k++){let q=k/7;ellipsoid(v,i,side*(.285-.08*q),.86-.24*q,.443+.035*Math.sin(q*Math.PI),.017,.026,.013,'77736f',side*.3);}for(let k=0;k<12;k++){let x=-.41+k*.075;ellipsoid(v,i,x,.47+.022*Math.cos(x*4),.386+.06*Math.cos(x*3),.016,.057,.023,'85817c');}});
for(let side of [-1,1])outfitMesh(side<0?'armL':'armR',(v,i)=>{let x=side*.845;ellipsoid(v,i,x,1.245,.619,.10,.084,.038,'654b39');for(let k=0;k<4;k++)ellipsoid(v,i,x+(k-1.5)*.061,1.345+.018*Math.cos(k-1.5),.598,.026,.029,.025,'654b39');});
const ringMesh=simple(ringGeo,'edb448')''')
    rep('draw(dog[k],m,invuln>0&&Math.sin(t*35)>0?.12:0)', 'draw(dog[k],m,invuln>0&&Math.sin(t*35)>0?.12:0,3);if(outfit[k])draw(outfit[k],m,0,3)')
    return html
