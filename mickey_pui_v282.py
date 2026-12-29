from pathlib import Path

MODEL=r'''
// Pui Pui: reference-based plush character, black hood worn UP, independent of Mickey.
const npcX=4,npcZ=-12;
const puiParts282={},puiStats282={triangles:0,vertices:0,hoodUp:true,style:'black hoodie'};
function makePuiPart282(name,kind,build){let v=[],i=[];build(v,i);let g=makeGroup(v,i,kind,'Pui Pui '+name),m={groups:[g]};sources.push(m);puiParts282[name]=m;puiStats282.triangles+=i.length/3;puiStats282.vertices+=v.length/9;}
const plush282=uvSphere(24,32),detail282=uvSphere(12,16),tiny282=uvSphere(7,10);
function puiEll282(v,i,x,y,z,sx,sy,sz,c,rz=0,rx=0,small=false){add(small?detail282:plush282,x,y,z,sx,sy,sz,c,0,rx,rz,v,i);}
// Swept round cloth welts and embroidered curves; continuous, rather than floating dots.
function puiLine282(v,ii,points,r,color){let n=safe261?5:8,off=v.length/9,C=col(color);for(let j=0;j<points.length;j++){let p=points[j],tangent=norm(sub(points[Math.min(j+1,points.length-1)],points[Math.max(j-1,0)])),a=norm(cross(tangent,Math.abs(tangent[2])>.88?[0,1,0]:[0,0,1])),b=norm(cross(tangent,a));for(let k=0;k<=n;k++){let th=k*TAU/n,nn=a.map((x,l)=>x*Math.cos(th)+b[l]*Math.sin(th));v.push(...p.map((x,l)=>x+nn[l]*r),...nn,...C);if(j<points.length-1&&k<n){let o=off+j*(n+1)+k;ii.push(o,o+n+1,o+1,o+n+1,o+n+2,o+1);}}}}
makePuiPart282('bodyFur','fur',(v,i)=>{for(let side of [-1,1]){puiEll282(v,i,side*.255,.27,.02,.255,.31,.30,'b58a5e');puiEll282(v,i,side*.275,.17,.21,.27,.19,.36,'e9d9bd');puiEll282(v,i,side*.53,.67,.23,.17,.20,.20,'f0dfc1',side*.2);}});
makePuiPart282('soles','cloth',(v,i)=>{for(let side of [-1,1]){puiEll282(v,i,side*.275,.095,.33,.19,.08,.25,'624837',0,0,true);}});
makePuiPart282('hoodie','cloth',(v,i)=>{puiEll282(v,i,0,.83,-.015,.49,.55,.39,'27262b');puiEll282(v,i,0,1.19,-.045,.42,.26,.35,'28272c');puiEll282(v,i,0,.45,.0,.485,.115,.385,'333137');puiEll282(v,i,0,.70,.32,.31,.19,.11,'302e34');for(let side of [-1,1]){puiEll282(v,i,side*.44,.93,.025,.205,.37,.22,'29282e',side*.32,-.19);puiEll282(v,i,side*.52,.72,.18,.18,.115,.195,'35343a',side*.25,-.2);let pts=[];for(let j=0;j<=10;j++){let q=j/10;pts.push([side*(.29-.10*q),.81-.21*q,.396+.025*Math.sin(q*PI)]);}puiLine282(v,i,pts,.012,'414047');}let seam=[];for(let j=0;j<=36;j++){let a=j*TAU/36;seam.push([.47*Math.cos(a),.49,.37*Math.sin(a)]);}puiLine282(v,i,seam,.015,'414047');});
makePuiPart282('face','fur',(v,i)=>{puiEll282(v,i,0,1.68,.045,.51,.51,.45,'b88f66');puiEll282(v,i,0,1.76,.265,.345,.435,.26,'e5d5b7');for(let side of [-1,1]){puiEll282(v,i,side*.443,1.60,.235,.146,.33,.135,'a87d55',side*.15,0);puiEll282(v,i,side*.205,1.52,.41,.247,.245,.23,'e6d5b9');}puiEll282(v,i,0,1.47,.47,.315,.23,.235,'eee0c6');puiEll282(v,i,0,1.29,.44,.25,.12,.19,'dfcdb1');});
makePuiPart282('hood','cloth',(v,ii)=>{
  // A shaped cloth shell with a real open face, extended back, rounded pointed crown and thick rolled edge.
  let R=safe261?14:28,C=safe261?28:52,start=1.10,end=PI-.002;
  const point=(th,a)=>{let s=Math.sin(th),h=Math.sin(a),x=Math.cos(a);return [.655*s*x*(1-.065*h),1.70+.665*s*h+.085*Math.pow(Math.max(0,h),7)*s,-.04+.64*Math.cos(th)+.115*Math.max(0,h)*s]};
  const nrm=(th,a)=>{let p=point(th,a),n=norm(cross(sub(point(th,a+.0004),point(th,a-.0004)),sub(point(th+.0004,a),point(th-.0004,a))));return dot(n,[p[0],p[1]-1.70,p[2]+.04])<0?n.map(x=>-x):n};
  for(let j=0;j<=R;j++){let th=start+(end-start)*j/R;for(let k=0;k<=C;k++){let a=k*TAU/C,p=point(th,a),n=nrm(th,a),f=.008*Math.sin(a*13+th*17)+.006*Math.sin(th*43-a*9);v.push(...p,...n,.15+f,.145+f,.17+f);if(j<R&&k<C){let o=j*(C+1)+k;ii.push(o,o+C+1,o+1,o+C+1,o+C+2,o+1);}}}
  let rim=[];for(let k=0;k<=C;k++)rim.push(point(start,k*TAU/C));puiLine282(v,ii,rim,.041,'343238');
  let seam=[];for(let j=0;j<=R;j++){let th=start+.04+(end-start-.07)*j/R,p=point(th,PI/2),n=nrm(th,PI/2);seam.push(p.map((x,k)=>x+n[k]*.013));}puiLine282(v,ii,seam,.012,'38363d');
  puiEll282(v,ii,0,1.23,-.19,.48,.18,.38,'29282e');
});
makePuiPart282('features','eye',(v,i)=>{for(let side of [-1,1]){puiEll282(v,i,side*.195,1.79,.448,.079,.092,.065,'201b18',0,0,true);}puiEll282(v,i,0,1.54,.702,.127,.090,.075,'211d1b',0,0,true);});
makePuiPart282('embroidery','cloth',(v,i)=>{puiLine282(v,i,[[0,1.49,.756],[0,1.43,.718],[0,1.405,.705]],.013,'514035');for(let side of [-1,1]){let pts=[];for(let j=0;j<=10;j++){let q=j/10;pts.push([side*q*.21,1.405+.042*q*q,.705-.08*q*q]);}puiLine282(v,i,pts,.012,'514035');}});
function drawPui282(base,expression='idle',clock=0){let playful=expression==='play'||expression==='reunion',still=expression==='owner'||expression==='ownerLeave'||expression==='still',sad=expression==='steal'||expression==='sad';let nod=still?0:sad?.10:playful?-.065+Math.sin(clock*5)*.045:Math.sin(clock*1.8)*.025,tilt=still?0:sad?-.045:Math.sin(clock*(playful?4:1.3))*(playful?.075:.025);let head=mul(base,mul(T(0,1.33,0),mul(RZ(tilt),mul(RX(nod),T(0,-1.33,0)))));for(let key of ['bodyFur','soles','hoodie'])draw(puiParts282[key],base);for(let key of ['face','hood','features','embroidery'])draw(puiParts282[key],head);}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a))
  html=html.replace(a,b,1)
 a=html.index('const npcX=4,npcZ=-12;');b=html.index('const npcMesh=mesh(npcV,npcI);',a)+len('const npcMesh=mesh(npcV,npcI);')
 html=html[:a]+MODEL+html[b:]
 rep('draw(npcMesh,mul(T(px,f===\'play\'?Math.sin(a*PI*4)*.12:0,pz),RY(-1.1)));',"let yaw282=cine29?Math.atan2(eye[0]-px,eye[2]-pz):Math.atan2(player.x-px,player.z-pz);drawPui282(mul(T(px,f==='play'?Math.sin(a*PI*4)*.12:0,pz),RY(yaw282)),f|| (story29.stage===2?'sad':'idle'),t);")
 rep('draw(npcMesh,mul(T(npcX,ground(npcX,npcZ)+Math.sin(t*2)*.025,npcZ),RY(-.65)));',"if(dist(npcX,npcZ,player.x,player.z)<48)drawPui282(mul(T(npcX,ground(npcX,npcZ)+Math.sin(t*2)*.025,npcZ),RY(Math.atan2(player.x-npcX,player.z-npcZ))),'idle',t);")
 rep('ADVENTURE · v2.8.1 MEMORY OF PUI PUI','ADVENTURE · v2.8.2 PUI PUI REMASTER')
 rep('story29:{...story29,scene:cine29?.i??null,homeBuilt:homeBuilt29},','pui282:{...puiStats282},story29:{...story29,scene:cine29?.i??null,homeBuilt:homeBuilt29},')
 html=html.replace('?v=2.8.1','?v=2.8.2').replace("safe.searchParams.set('v','2.8.1')","safe.searchParams.set('v','2.8.2')")
 return html

def build_v282(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v281.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');print('v2.8.2 Pui Pui black hood plush remaster; v2.8.1 retained',flush=True)
