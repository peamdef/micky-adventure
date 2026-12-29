from pathlib import Path

SCULPT=r'''
 // Reference-driven sculpt-like surfaces. Continuous deformable meshes, not a photo billboard.
 const tan293=col('b78856'),cream293=col('f0dfc1'),grey293=col('858286');
 const bell293=(x)=>Math.exp(-x*x);
 function sculpt293(kind,point,paint,weight,rows,cols,tile=3){
   if(safe261){rows=Math.max(10,Math.round(rows*.57));cols=Math.max(12,Math.round(cols*.57));}
   let g=batch(kind),o=g.p.length/3;
   for(let j=0;j<=rows;j++)for(let k=0;k<=cols;k++){
     let u=j/rows,a=k*TAU/cols,p=point(u,a),v=clamp(u,.0002,.9998),du=sub(point(Math.min(1,v+.0001),a),point(Math.max(0,v-.0001),a)),da=sub(point(v,a+.0005),point(v,a-.0005)),n=norm(cross(da,du));
     push(g,p,n,paint(u,a,p),[k/cols*tile,j/rows*tile],typeof weight==='function'?weight(p):[[weight,1]]);
     if(j<rows&&k<cols){let i=o+j*(cols+1)+k,b=i+cols+1;g.i.push(i,b,i+1,b,b+1,i+1);tris+=2;}
   }
 }
 const sph293=(u,a)=>[Math.sin(PI*u)*Math.cos(a),Math.cos(PI*u),Math.sin(PI*u)*Math.sin(a)];
 const torsoW=p=>p[1]<1.10?blend('hips','spine',smooth(.72,1.10,p[1])):blend('spine','chest',smooth(1.10,1.48,p[1]));
 // Rounded sweatshirt with individually shaped cloth folds and a knitted crew neck (hood OFF).
 oval('fur',[0,.77,-.025],[.39,.255,.30],'be905e','hips',{rows:26,cols:36});
 function shirt293(u,a){let [x,y,z]=sph293(u,a),f=1+.027*Math.sin(u*PI*12+1.4*Math.sin(a*2))*Math.pow(Math.sin(PI*u),2)+.018*Math.sin(5*a+u*6)*Math.sin(PI*u);return [.615*x*f,1.095+.555*y,.015+.435*z*f];}
 sculpt293('cloth',shirt293,(u,a)=>grey293.map(v=>v*(1+.035*Math.sin(12*PI*u+Math.sin(a*2)))),torsoW,48,64,4);
 loop('rib',0,.64,.015,.473,.315,.061,'77757a','hips');loop('rib',0,1.52,.015,.35,.282,.057,'77757a','chest');
 for(let j=0;j<52;j++){let a=j*TAU/52;line('rib',[[.473*Math.cos(a),.594,.015+.315*Math.sin(a)],[.481*Math.cos(a),.686,.015+.322*Math.sin(a)]],.009,'8e8b8e','hips');}
 // Kangaroo pocket with seam tracing the sweatshirt surface; not a bulbous separate pouch.
 let pocket293=[];for(let j=0;j<=32;j++){let q=j/32,x,y;if(q<.25){let f=q*4;x=-.30+.085*f;y=.81+.22*f;}else if(q<.75){let f=(q-.25)*2;x=-.215+.43*f;y=1.03+.018*Math.sin(PI*f);}else{let f=(q-.75)*4;x=.215+.085*f;y=1.03-.22*f;}let z=.015+.435*Math.sqrt(Math.max(.03,1-(x/.615)**2-((y-1.095)/.555)**2))+.018;pocket293.push([x,y,z]);}line('seam',pocket293,.011,'6d6b70',torsoW);
 // A single sculpted head: the broad cream muzzle flows into the forehead, with a narrower blaze.
 const cy293=2.105,rx293=.603,ry293=.607,rz293=.48;
 function muzzle293(x,y){return .49*Math.exp(-1.45*((x/.425)**2+((y-1.955)/.345)**2));}
 function faceZ293(x,y){let f=Math.sqrt(Math.max(0,1-(x/rx293)**2-((y-cy293)/ry293)**2));return .018+rz293*f+muzzle293(x,y)*smooth(.10,.68,f);}
 function head293(u,a){let [x,y,z]=sph293(u,a),px=x*rx293,py=cy293+y*ry293,pz=.018+rz293*z+muzzle293(px,py)*smooth(.10,.68,z);return [px,py,pz];}
 sculpt293('fur',head293,(u,a,p)=>{let [x,y,z]=p,f=sph293(u,a)[2],mask=smooth(.14,.43,f),blaze=(1-smooth(.135,.205+Math.max(0,2.28-y)*.13,Math.abs(x)))*smooth(1.98,2.23,y),muzzle=1-smooth(.77,1.18,(x/.455)**2+((y-1.96)/.365)**2);let c=mix(tan293,cream293,mask*Math.max(blaze,muzzle));return c.map(v=>v*(1+.017*Math.sin(a*37+u*67)*Math.sin(u*91-a*21)));},'head',86,112,4);
 // Nose: rounded triangular black plastic shape, actual surface indentations and two nostrils.
 const noseY293=2.105,noseZ293=faceZ293(0,noseY293)+.019;
 function nose293(u,a){let [x,y,z]=sph293(u,a),xx=x*.175*(.90+.13*y),yy=y*.112,front=Math.max(0,z),indent=.034*(bell293((xx-.057)/.032)*bell293((yy-.012)/.035)+bell293((xx+.057)/.032)*bell293((yy-.012)/.035))*smooth(.55,.9,front);return [xx,noseY293+yy,noseZ293+z*.105-indent];}
 sculpt293('eye',nose293,(u,a,p)=>{let d=Math.max(bell293((p[0]-.057)/.025),bell293((p[0]+.057)/.025))*bell293((p[1]-noseY293-.012)/.027)*smooth(.65,.9,sph293(u,a)[2]);return mix(col('242122'),col('0a0809'),d);},'head',34,48,1);
 // Embroidered mouth sits on the continuous muzzle; one vertical stitch and two curved branches.
 let stem293=[];for(let j=0;j<=12;j++){let q=j/12,y=1.987-.116*q;stem293.push([0,y,faceZ293(0,y)+.009]);}line('thread',stem293,.0115,'382a25','head');
 for(let side of [-1,1]){let s=side<0?'L':'R';
   let ey=2.285,ex=side*.255,ez=faceZ293(ex,ey)+.045;
   oval('eye',[ex,ey,ez],[.095,.100,.084],'141213','eye'+s,{rows:30,cols:42});
   oval('glint',[ex-.026,ey+.032,ez+.074],[.019,.014,.007],'faf3df','eye'+s,{rows:12,cols:18});
   // Broad, bent, flattened floppy ear with a rolled edge and depressed inner front.
   function ear293(u,a){let w=Math.pow(Math.sin(PI*u),.48),c=side*(.48+.25*u+.078*Math.sin(PI*u)),y=2.405-.665*u+.035*Math.sin(PI*u),z=.024+.265*Math.sin(u*PI*.85);let dx=.252*w*Math.cos(a),front=Math.sin(a),depth=.120*w*front;return [c+dx,y+side*dx*.21,z+depth-.054*w*bell293(dx/.105)*smooth(.15,.8,front)];}
   sculpt293('fur',ear293,(u,a,p)=>{let edge=smooth(.60,.98,Math.abs(Math.cos(a))),inside=smooth(.0,.85,Math.sin(a));return mix(col('b78452'),col('d2a273'),edge*.58+inside*.13);},'ear'+s,46,64,3);
   let branch=[];for(let j=0;j<=20;j++){let q=j/20,x=side*.275*q,y=1.871-.105*q+.027*q*q;branch.push([x,y,faceZ293(x,y)+.009]);}line('thread',branch,.0115,'382a25','head');
   const aw=p=>blend('upper'+s,'elbow'+s,1-smooth(1.12,1.32,p[1]));
   // Knit sleeves, weighted across the elbow. A soft rounded mitten-like paw with one brown pad.
   oval('cloth',[side*.67,1.255,.045],[.235,.375,.25],'858286',aw,{rz:side*.60,rows:38,cols:48,tile:3});
   oval('rib',[side*.852,1.075,.145],[.213,.11,.224],'77757b','paw'+s,{rz:side*.6,rows:24,cols:36});
   oval('fur',[side*.90,1.00,.255],[.217,.196,.232],'efddbf','paw'+s,{rows:32,cols:42});
   oval('pad',[side*.90,.995,.465],[.151,.137,.024],'654532','paw'+s,{rows:22,cols:32});
   const lw=p=>blend('thigh'+s,'knee'+s,1-smooth(.38,.56,p[1]));
   oval('fur',[side*.34,.50,.015],[.255,.36,.262],(x,y,z)=>mix(cream293,tan293,smooth(-.24,.07,y+.15*Math.cos(z*4+x*3))),lw,{rows:36,cols:48});
   oval('fur',[side*.36,.205,.20],[.294,.204,.37],(x,y,z)=>mix(cream293,tan293,smooth(.28,.48,y-.22*z)*smooth(.12,.4,-z+.25)), 'foot'+s,{rows:34,cols:46});
   oval('pad',[side*.36,.072,.28],[.226,.066,.261],'604331','foot'+s,{rows:24,cols:34});
 }
 oval('fur',[0,.72,-.55],[.145,.20,.27],'bd8a52','tail',{rx:.28,rows:26,cols:36});oval('fur',[0,.78,-.72],[.12,.12,.14],'eddbb7','tail',{rows:18,cols:26});
'''

# Dedicated tileable terry/knit maps; different from the shared world materials.
TEXTURE=r'''
 function heroTex293(kind){let n=safe261?128:256,heights=new Float32Array(n*n),seed=7351;
   const rand=()=>((seed=(seed*1664525+1013904223)>>>0)/4294967296);
   let cells=kind==='cloth'?18:kind==='rib'?24:22;
   for(let y=0;y<n;y++)for(let x=0;x<n;x++){let u=x/n*cells,v=y/n*cells,fy=v-Math.floor(v),fx=(u+(Math.floor(v)%2)*.5)%1,loop= Math.exp(-Math.pow((Math.hypot((fx-.5)*1.6,(fy-.5)*1.25)-.39)/.12,2));let rib=.5+.5*Math.cos(TAU*u);heights[y*n+x]=kind==='rib'?.60*rib+.20*loop+.20*rand():.55*loop+.23*Math.sin(TAU*(u+v*.5))**2+.22*rand();}
   let h=(x,y)=>heights[((y+n)%n)*n+(x+n)%n];function make(label,normal){let tx=new B.DynamicTexture('Mickey 293 '+label,{width:n,height:n},scene,true,B.Texture.TRILINEAR_SAMPLINGMODE),ctx=tx.getContext(),im=ctx.createImageData(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){let k=(y*n+x)*4,v=h(x,y);if(normal){let dx=(h(x+1,y)-h(x-1,y))*.85,dy=(h(x,y+1)-h(x,y-1))*.85,l=Math.hypot(dx,dy,1);im.data[k]=127.5-dx/l*127.5;im.data[k+1]=127.5-dy/l*127.5;im.data[k+2]=127.5+127.5/l;}else im.data[k]=im.data[k+1]=im.data[k+2]=Math.round(215+36*v);im.data[k+3]=255;}ctx.putImageData(im,0,0);tx.update(false);tx.wrapU=tx.wrapV=B.Texture.WRAP_ADDRESSMODE;if(normal){tx.gammaSpace=false;tx.level=.36;}return tx;}
   return {albedo:make(kind,false),bump:safe261?null:make(kind+' normal',true)};
 }
 const heroMaterials293={};for(let kind of ['fur','cloth','rib','pad','eye','thread','seam','glint']){let m=safe261?new B.StandardMaterial('Mickey sculpt '+kind,scene):new B.PBRMaterial('Mickey sculpt '+kind,scene);m.backFaceCulling=false;m.twoSidedLighting=true;m.metallic=0;m.roughness=kind==='eye'?.18:kind==='glint'?.25:.91;m.albedoColor=B.Color3.White();m.diffuseColor=B.Color3.White();m.specularColor=kind==='eye'?new B.Color3(.72,.72,.72):new B.Color3(.055,.055,.055);m.specularPower=kind==='eye'?100:24;m.specularIntensity=kind==='eye'?.85:.16;if(['fur','cloth','rib','pad'].includes(kind)){let tx=heroTex293(kind==='pad'?'fur':kind);if(safe261)m.diffuseTexture=tx.albedo;else{m.albedoTexture=tx.albedo;m.bumpTexture=tx.bump;}}if(kind==='glint')m.emissiveColor=new B.Color3(.24,.22,.19);heroMaterials293[kind]=m;}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a))
  html=html.replace(a,b,1)
 rep('ADVENTURE · v2.9.2 SOFT FANTASY','ADVENTURE · v2.9.3 MICKEY SCULPT REMAKE')
 # Eye / ear pivots align with the revised head, preserving the same 22-bone rig and animation contract.
 rep("bone('ear'+s,'head',side*.49,2.32,.03);bone('eye'+s,'head',side*.245,2.19,.475);", "bone('ear'+s,'head',side*.48,2.405,.024);bone('eye'+s,'head',side*.255,2.285,.52);")
 a=html.index(' const torsoW=p=>',html.index('function buildRemaster()'));b=html.index(' const meshes=[];',a)
 html=html[:a]+SCULPT+'\n'+TEXTURE+'\n'+html[b:]
 rep('m.material=materials[kind]||material(kind);','m.material=heroMaterials293[kind]||material(kind);')
 rep("mode:classicCharacter?'classic':'remastered'", "mode:classicCharacter?'classic':'sculpt-remake',hoodUp:false,revision:'2.9.3'")
 html=html.replace('?v=2.9.2','?v=2.9.3').replace("safe.searchParams.set('v','2.9.2')","safe.searchParams.set('v','2.9.3')")
 return html

def build_v293(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v292.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v292-core','mickey-v293-core'),encoding='utf-8');print('v2.9.3 Mickey sculpt-like remake: hood off, reference face, curved ears, knit materials and original skeleton',flush=True)
