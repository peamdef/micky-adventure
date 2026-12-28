from pathlib import Path

RIG = r'''
// Procedural character remaster. A real Babylon Skeleton drives weighted PBR meshes.
function buildRemaster(){
 const sk=new B.Skeleton('Mickey plush skeleton','mickey21',scene),bones={},rest={},indices={};
 function bone(name,parent,x,y,z){let p=parent?rest[parent]:[0,0,0];rest[name]=[x,y,z];indices[name]=sk.bones.length;return bones[name]=new B.Bone(name,sk,parent?bones[parent]:null,B.Matrix.Translation(x-p[0],y-p[1],z-p[2]));}
 bone('root',null,0,0,0);bone('hips','root',0,.76,0);bone('spine','hips',0,1.06,0);bone('chest','spine',0,1.48,0);bone('head','chest',0,1.71,.015);bone('tail','hips',0,.68,-.39);
 for(let side of [-1,1]){let s=side<0?'L':'R';bone('upper'+s,'chest',side*.43,1.48,.015);bone('elbow'+s,'upper'+s,side*.70,1.20,.055);bone('paw'+s,'elbow'+s,side*.89,1.05,.20);bone('thigh'+s,'hips',side*.30,.76,0);bone('knee'+s,'thigh'+s,side*.34,.45,.02);bone('foot'+s,'knee'+s,side*.36,.19,.17);bone('ear'+s,'head',side*.49,2.32,.03);bone('eye'+s,'head',side*.245,2.19,.475);}
 const batches=new Map();let tris=0,vertices=0,softVertices=0;
 function batch(kind){if(!batches.has(kind))batches.set(kind,{p:[],n:[],c:[],uv:[],i:[],j:[],w:[]});return batches.get(kind);}
 const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),smooth=(a,b,x)=>{let t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t);};
 function blend(a,b,t){return [[a,1-t],[b,t]];}
 function push(g,p,n,c,uv,weights){g.p.push(...p);g.n.push(...n);g.c.push(...c.map(x=>Math.pow(clamp(x,0,1),1.65)),1);g.uv.push(...uv);let sum=weights.reduce((a,b)=>a+b[1],0);if(weights.filter(x=>x[1]>.001).length>1)softVertices++;for(let k=0;k<4;k++){g.j.push(k<weights.length?indices[weights[k][0]]:0);g.w.push(k<weights.length?weights[k][1]/sum:0);}vertices++;}
 // High-resolution parametric surface, gentle plush silhouette, per-vertex coat markings.
 function oval(kind,center,scale,color,weight,options={}){let g=batch(kind),rows=options.rows||24,cols=options.cols||36,o=g.p.length/3,rz=options.rz||0,rx=options.rx||0,cz=Math.cos(rz),sz=Math.sin(rz),cx=Math.cos(rx),sx=Math.sin(rx);const rot=(x,y,z)=>{let a=x*cz-y*sz,b=x*sz+y*cz;return[a,b*cx-z*sx,b*sx+z*cx]};for(let j=0;j<=rows;j++){let th=PI*j/rows;for(let k=0;k<=cols;k++){let ph=TAU*k/cols,x=Math.sin(th)*Math.cos(ph),y=Math.cos(th),z=Math.sin(th)*Math.sin(ph),rr=kind==='fur'?1+.005*Math.sin(21*th+12*ph)*Math.sin(17*ph-8*th):1;let q=rot(x*scale[0]*rr,y*scale[1]*rr,z*scale[2]*rr),p=q.map((v,i)=>v+center[i]),n=norm(rot(x/scale[0],y/scale[1],z/scale[2]));let C=typeof color==='function'?color(x,y,z,p):col(color);if(kind==='fur'){let f=1+.023*Math.sin(ph*17+th*21)*Math.sin(ph*9-th*34);C=C.map(v=>v*f);}push(g,p,n,C,[k/cols*(options.tile||3),j/rows*(options.tile||3)],typeof weight==='function'?weight(p):[[weight,1]]);if(j<rows&&k<cols){let a=o+j*(cols+1)+k,b=a+cols+1;g.i.push(a,b,a+1,b,b+1,a+1);tris+=2;}}}}
 function line(kind,pts,r,color,weight){let g=batch(kind),o=g.p.length/3,sides=10;for(let j=0;j<pts.length;j++){let p=pts[j],a=pts[Math.max(0,j-1)],b=pts[Math.min(pts.length-1,j+1)],v=norm(sub(b,a)),u=norm(cross(v,Math.abs(v[1])>.92?[1,0,0]:[0,1,0])),w=norm(cross(v,u));for(let k=0;k<=sides;k++){let ph=TAU*k/sides,n=u.map((x,i)=>x*Math.cos(ph)+w[i]*Math.sin(ph));push(g,p.map((x,i)=>x+r*n[i]),n,col(color),[k/sides,j*.25],typeof weight==='function'?weight(p):[[weight,1]]);if(j<pts.length-1&&k<sides){let a=o+j*(sides+1)+k,b=a+sides+1;g.i.push(a,a+1,b,b,a+1,b+1);tris+=2;}}}}
 function loop(kind,x,y,z,rx,rz,r,color,weight){let pts=[];for(let j=0;j<=64;j++){let a=j*TAU/64;pts.push([x+Math.cos(a)*rx,y,z+Math.sin(a)*rz]);}line(kind,pts,r,color,weight)}
 const torsoW=p=>p[1]<1.10?blend('hips','spine',smooth(.72,1.10,p[1])):blend('spine','chest',smooth(1.10,1.48,p[1]));
 oval('fur',[0,.72,-.015],[.52,.43,.38],'b98a55','hips');
 oval('cloth',[0,1.10,.015],[.59,.56,.44],'797a7b',torsoW,{rows:40,cols:56,tile:5});
 loop('rib',0,.68,.015,.48,.31,.065,'777777','hips');loop('rib',0,1.52,.015,.385,.315,.085,'888889','chest');
 oval('cloth',[0,.95,.403],[.35,.19,.062],'858586',torsoW,{rows:22,cols:32});
 line('seam',[[-.30,.96,.433],[-.23,.83,.455],[0,.79,.46],[.23,.83,.455],[.30,.96,.433]],.012,'636467',torsoW);
 // Ribbing and stitching are physical geometry, not a flat decal.
 for(let j=0;j<48;j++){let a=j*TAU/48,x=Math.cos(a)*.48,z=.015+Math.sin(a)*.31;line('rib',[[x,.65,z],[x*1.04,.71,.015+(z-.015)*1.06]],.012,'969698','hips')}
 const tan=col('ba8956'),cream=col('f3dfb8');
 oval('fur',[0,2.075,.02],[.565,.565,.49],(x,y,z)=>{let blaze=(1-smooth(.28,.39,Math.abs(x)))*smooth(.08,.48,z)*smooth(-.20,.16,y);return mix(tan,cream,blaze)},'head',{rows:52,cols:72,tile:5});
 oval('fur',[0,1.945,.465],[.408,.305,.305],'f1dfbc','head',{rows:40,cols:56,tile:3});
 oval('eye',[0,2.065,.738],[.155,.112,.085],'26201e','head',{rows:24,cols:36});
 for(let side of [-1,1]){let s=side<0?'L':'R';
   oval('fur',[side*.25,2.205,.444],[.136,.146,.072],'ae7b47','head',{rows:22,cols:30});
   oval('eye',[side*.25,2.20,.504],[.105,.116,.075],'181716','eye'+s,{rows:28,cols:40});
   oval('glint',[side*.25-.032,2.241,.568],[.024,.024,.010],'fff3d9','eye'+s,{rows:12,cols:16});
   oval('fur',[side*.575,2.09,.055],[.217,.38,.185],'be905c','ear'+s,{rz:side*.30,rx:-.12,rows:42,cols:56,tile:4});
   oval('fur',[side*.612,2.055,.194],[.132,.253,.052],'ac784a','ear'+s,{rz:side*.30,rows:28,cols:40,tile:3});
   line('thread',[[0,1.99,.760],[0,1.925,.769],[side*.065,1.898,.757],[side*.14,1.875,.728],[side*.23,1.877,.687]],.013,'34231b','head');
   // Arms are smoothly weighted through the elbow; separate cuff/paw follow wrist bone.
   const aw=p=>blend('upper'+s,'elbow'+s,1-smooth(1.12,1.32,p[1]));
   oval('cloth',[side*.67,1.255,.045],[.24,.38,.255],'797a7b',aw,{rz:side*.60,rows:40,cols:52,tile:4});
   oval('rib',[side*.865,1.075,.145],[.215,.115,.232],'858587','paw'+s,{rz:side*.6,rows:22,cols:36});
   oval('fur',[side*.90,1.00,.255],[.212,.192,.225],'eedbb5','paw'+s,{rows:30,cols:42});
   oval('pad',[side*.90,.986,.458],[.108,.098,.023],'614331','paw'+s,{rows:18,cols:28});
   for(let j=0;j<4;j++)oval('pad',[side*.90+(j-1.5)*.065,1.081+.025*Math.cos(j-1.5),.438],[.025,.033,.019],'614331','paw'+s,{rows:10,cols:16});
   const lw=p=>blend('thigh'+s,'knee'+s,1-smooth(.38,.56,p[1]));
   oval('fur',[side*.34,.50,.015],[.245,.36,.25],'ba8957',lw,{rows:36,cols:48});
   oval('fur',[side*.36,.205,.20],[.296,.204,.37],'f1ddb6','foot'+s,{rows:32,cols:44});
   oval('pad',[side*.36,.071,.28],[.225,.067,.25],'5e4030','foot'+s,{rows:20,cols:32});
 }
 oval('fur',[0,.72,-.55],[.145,.20,.27],'bd8a52','tail',{rx:.28,rows:24,cols:36});
 oval('fur',[0,.78,-.72],[.12,.12,.14],'eddbb7','tail',{rows:20,cols:28});
 const materials={};for(let kind of ['rib','pad','thread','glint']){let m=new B.PBRMaterial('Mickey '+kind,scene);m.metallic=0;m.roughness=kind==='glint'?.20:kind==='pad'?.87:.94;m.albedoColor=B.Color3.White();m.backFaceCulling=false;m.twoSidedLighting=true;if(kind==='rib'){m.albedoTexture=texMaps('cloth').albedo;m.bumpTexture=texMaps('cloth').bump;}if(kind==='glint')m.emissiveColor=new B.Color3(.35,.30,.23);materials[kind]=m;}
 const meshes=[];for(let [kind,g] of batches){let m=new B.Mesh('Mickey remastered '+kind,scene),d=new B.VertexData();d.positions=new Float32Array(g.p);d.normals=new Float32Array(g.n);d.colors=new Float32Array(g.c);d.uvs=new Float32Array(g.uv);d.indices=new Uint32Array(g.i);d.matricesIndices=new Float32Array(g.j);d.matricesWeights=new Float32Array(g.w);d.applyToMesh(m,false);m.skeleton=sk;m.numBoneInfluencers=2;m.computeBonesUsingShaders=true;m.material=materials[kind]||material(kind);m.isPickable=false;m.receiveShadows=true;m.alwaysSelectAsActiveMesh=true;if(shadows)shadows.addShadowCaster(m,false);meshes.push(m);}
 return {sk,bones,meshes,vertices,tris,softVertices,pose:{},state:'idle'};
}
let remaster=null;
function animateRemaster(base,walk){if(!remaster)remaster=buildRemaster();let r=remaster,p=r.pose,air=player.y>floorAt(player.x,player.z)+.13,run=moving&&(keys.shift||runHeld)&&player.energy>1;let hit=attackTime>0?Math.sin(PI*clamp((.42-attackTime)/.42,0,1)):0;r.state=hit>0?'punch':air?'jump':walk>.15?(run?'run':'walk'):'idle';const dt=remasterDt,alpha=1-Math.exp(-dt*18);function rot(name,x=0,y=0,z=0){let old=p[name]||[0,0,0];p[name]=old.map((v,i)=>v+([x,y,z][i]-v)*alpha);r.bones[name].setRotation(new B.Vector3(...p[name]),B.Space.LOCAL);}
 rot('hips',0,Math.sin(phase)*walk*.055,Math.sin(phase)*walk*.035);rot('spine',run?.13:walk*.035,0,-Math.sin(phase)*walk*.03);rot('chest',-.05*hit,attackSide*hit*.17,0);rot('head',Math.sin(t*1.6)*.025+(air?-.09:0),-attackSide*hit*.10,Math.sin(t*1.8)*.025+Math.sin(phase)*walk*.035);rot('tail',.12*Math.sin(t*4),Math.sin(t*(run?12:5))*(.22+walk*.20),0);
 for(let side of [-1,1]){let s=side<0?'L':'R',a=phase+(side<0?0:PI),swing=Math.sin(a),stride=walk*(run?.76:.48),active=side===attackSide?hit:0;rot('thigh'+s,air?-.42:swing*stride,0,side*.035*walk);rot('knee'+s,air?.55:Math.max(0,-swing)*stride*.68,0,0);rot('foot'+s,air?-.12:-Math.max(0,-swing)*stride*.34,0,0);rot('upper'+s,air?-.54:-swing*stride*.72-active*1.38,side*active*.24,side*(-.06-active*.38));rot('elbow'+s,air?-.40:-.12-walk*.12-active*.35,0,0);rot('paw'+s,active*.10,0,0);rot('ear'+s,Math.sin(a-.55)*walk*.13+(air?.13:0),0,side*(Math.sin(t*2.2+side)*.035+Math.cos(a)*walk*.12));let blink=Math.pow(Math.max(0,Math.cos(t*1.37+.6)),180);r.bones['eye'+s].setScale(new B.Vector3(1,1-.91*blink,1));}
 let world=B.Matrix.FromArray(base);for(let m of r.meshes)m.freezeWorldMatrix(world);
}
let remasterDt=1/60;
'''

def patch(html):
    def rep(a,b):
        nonlocal html
        if html.count(a)!=1:raise ValueError((a[:100],html.count(a)))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.0.1 BETA','ADVENTURE · v2.1 CHARACTER REMASTER')
    rep("const dog={};for(let [k,[v,i]] of Object.entries(MODEL))", "const classicCharacter=new URLSearchParams(location.search).get('character')==='classic';const dog={};if(classicCharacter)for(let [k,[v,i]] of Object.entries(MODEL))")
    rep('function dogDraw(base,walk,anim){','function dogDrawClassic(base,walk,anim){')
    rep("const map=$('map'),mc=map.getContext('2d');", RIG+"\nfunction dogDraw(base,walk,anim){if(classicCharacter)dogDrawClassic(base,walk,anim);else animateRemaster(base,walk)}\nconst map=$('map'),mc=map.getContext('2d');")
    rep('function render(dt){frameBegin();','function render(dt){remasterDt=Math.max(1/120,dt||1/60);frameBegin();')
    rep('const n=256;let seed=986731',"const n=(kind==='fur'||kind==='cloth')?512:256;let seed=986731")
    rep("graphics:{engine:'Babylon.js',backend,quality,", "character:{mode:classicCharacter?'classic':'remastered',bones:remaster?.sk.bones.length||0,vertices:remaster?.vertices||0,triangles:remaster?.tris||0,weightedVertices:remaster?.softVertices||0,animation:remaster?.state||'classic'},graphics:{engine:'Babylon.js',backend,quality,")
    rep('>กลับเกม v1.6</a>','>กลับเกม v1.6</a><a class="legacy-link" href="?v=2.1&amp;character=classic">เล่นด้วยโมเดลเดิม</a>')
    rep('?v=2.0.1&backend=webgl','?v=2.1&backend=webgl')
    return html

def build_v21(out):
    p=Path(out)/'v2'/'index.html';p.write_text(patch(p.read_text(encoding='utf-8')),encoding='utf-8');print('v2.1 remastered Mickey, weighted skeleton and blended poses')
